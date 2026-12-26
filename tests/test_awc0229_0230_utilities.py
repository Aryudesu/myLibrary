import importlib.util
import io
import pathlib
import unittest
from contextlib import redirect_stdout
from itertools import combinations, product
from math import comb
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


Pair = load("math/geometry/intervalPairCounter.py").IntervalPairCounter
imos = load("grid/sparseImos.py")
End = load("dp/intervalEndDP.py").IntervalEndDP
Alt = load("dp/alternatingThresholdSubsequence.py").AlternatingThresholdSubsequence
with redirect_stdout(io.StringIO()) as output:
    binom = load("math/mod/binomialConfficient.py")
variation = load("func/totalVariation.py")


class UtilitiesTest(unittest.TestCase):
    def test_intervals(self):
        rng = Random(229)
        for n in range(15):
            for _ in range(100):
                I = [tuple(sorted((rng.randrange(-4, 5), rng.randrange(-4, 5))))
                     for _ in range(n)]
                p = Pair(I)
                combos = list(combinations(I, 2))
                for strict in (False, True):
                    overlap = sum((max(l,a) < min(r,b) if strict else
                                   max(l,a) <= min(r,b)) for (l,r),(a,b) in combos)
                    contains = sum(((l<a and b<r) or (a<l and r<b)) if strict else
                                   ((l<=a and b<=r) or (a<=l and r<=b))
                                   for (l,r),(a,b) in combos)
                    xor = 0
                    for s, t in combos:
                        (l,r),(a,b) = sorted((s,t), key=lambda p:p[1]-p[0])
                        xor += ((l<a<r) != (l<b<r)) if strict else ((l<=a<=r) != (l<=b<=r))
                    self.assertEqual(p.countIntersections(not strict), overlap)
                    self.assertEqual(p.countContainments(strict), contains)
                    self.assertEqual(p.countEndpointXor(not strict), xor)
        self.assertEqual(Pair([(0,2),(0,2)]).countEndpointXor(), 0)
        self.assertEqual(Pair([(0,2),(2,4)]).countEndpointXor(), 1)
        self.assertEqual(Pair([(0,2),(1,2)]).countEndpointXor(), 1)

    def test_circles(self):
        rng = Random(230)
        for _ in range(1000):
            circles = [(rng.randrange(-4, 5), rng.randrange(5)) for _ in range(10)]
            for touch in (True, False):
                want = 0
                for (x,r),(y,s) in combinations(circles,2):
                    d = abs(x-y)
                    want += abs(r-s) <= d <= r+s if touch else abs(r-s) < d < r+s
                self.assertEqual(Pair.countCircleIntersections(circles,touch), want)
        self.assertEqual(Pair.countCircleIntersections([(0,2),(2,2),(4,2),(7,1)]),4)
        self.assertEqual(Pair.countCircleIntersections([(0,2),(0,2),(0,2)]),3)

    def test_imos(self):
        rng = Random(229230)
        coords = [-10**15,-2,-0.5,0,2,3.5,10**15]
        obj = imos.DynamicSparseImos(coords)
        model = dict.fromkeys(coords, 0)
        for _ in range(1000):
            l,r = sorted(rng.sample(coords + [-9,0.3,7],2))
            x = rng.randrange(-5,6)
            closed = rng.randrange(2)
            if closed:
                obj.addClosed(l,r,x)
            else:
                obj.add(l,r,x)
            for p in coords:
                if l <= p < r or (closed and p == r):
                    model[p] += x
                self.assertEqual(obj[p],model[p])
        obj.addClosed(2,2,9)
        obj.removeClosed(2,2,9)
        obj.add(0,2,8)
        obj.remove(0,2,8)
        self.assertEqual([obj[p] for p in coords],list(model.values()))
        with self.assertRaises(KeyError):
            obj.get(123)
        old = imos.SparseImos()
        old.addClosed(0,2)
        old.add(1,4,2)
        old.build()
        self.assertEqual([old[i] for i in range(5)],[1,3,3,2,0])

    def test_binom_stars_variation(self):
        self.assertEqual(output.getvalue(), "")
        for p in (2,3,7,101,998244353):
            bc = binom.BinomialCoefficient(min(8,p-1),p)
            for n in (0,1,3,10,100,p-1,p,p+1,p*2+2,10**18):
                for k in range(min(n,20)+1):
                    if min(k,n-k)<p:
                        self.assertEqual(binom.binomialLarge(n,k,p), comb(n,k)%p)
                        self.assertEqual(bc.calcLarge(n,k),comb(n,k)%p)
                self.assertEqual(bc.calcLarge(n,n+1),0)
            for n in range(bc.n+1):
                for k in range(n+1):
                    self.assertEqual(bc.calc(n,k), comb(n,k)%p)
        with self.assertRaises(ValueError):
            binom.binomialLarge(8,4,3)
        self.assertEqual(binom.binomialLarge(100,50,None),comb(100,50))
        self.assertEqual(binom.starsAndBars(2,5),15)
        self.assertEqual(binom.starsAndBars(6,3,[1,2,0],None),10)
        self.assertEqual(binom.starsAndBars(1,2,1),0)
        self.assertEqual(binom.starsAndBars(0,0),1)
        self.assertEqual(binom.starsAndBars(1,0),0)
        self.assertEqual(variation.variationComponents(iter([3,4,3,4])),(2,1))
        self.assertEqual(variation.totalVariation([3,4,3,4]),3)
        self.assertEqual(variation.totalVariation([]),0)

    def test_end_dp(self):
        rng = Random(230)
        # 全ての左右選択列を列挙。取り出し方向に非対称な費用も検証。
        for n in range(9):
            for _ in range(70):
                A = [rng.randrange(-4,5) for _ in range(n)]
                L = rng.randrange(4)
                R = rng.randrange(L,6)
                def transition(a,b,s,t):
                    return a-2*b+s-3*t if L <= abs(a-b) <= R else None
                vals = []
                switches = []
                for seq in product((0,1),repeat=n):
                    l,r = 0,n-1
                    prev = None
                    cost = change = 0
                    for d in seq:
                        if d:
                            v=A[r];r-=1
                        else:
                            v=A[l];l+=1
                        if prev is not None:
                            a,s=prev
                            c=transition(a,v,s,d)
                            if c is None:
                                break
                            cost+=c
                            change+=s!=d
                        prev=v,d
                    else:
                        vals.append(cost)
                        switches.append(change)
                dp=End(A)
                self.assertEqual(dp.solve(transition),min(vals) if vals else None)
                self.assertEqual(dp.solve(transition,maximize=True),max(vals) if vals else None)
                self.assertEqual(dp.minSwitches(L,R),min(switches) if switches else -1)
        self.assertEqual(End([1,3,4,2]).minSwitches(1,1),2)
        self.assertEqual(End([1,3,5,7,8,6,4,2]).minSwitches(1,1),6)
        self.assertEqual(End([1]*10).minSwitches(0,None),0)

    def test_alternating(self):
        rng=Random(230229)
        for n in range(1,10):
            for _ in range(100):
                A=[rng.randrange(-4,5) for _ in range(n)]
                k=rng.randrange(2,n+2)
                B=[rng.randrange(1,5) for _ in range(k-1)]
                for first in (True,False):
                    dp=Alt(A,B,first)
                    def valid(path,x):
                        return all((A[b]-A[a])*(1 if (j%2==0)==first else -1)>=B[j]*x
                                   for j,(a,b) in enumerate(zip(path,path[1:])))
                    opts=list(combinations(range(n),k))
                    upper=0
                    for x in range(9):
                        want=any(valid(path,x) for path in opts)
                        self.assertEqual(dp.isFeasible(x),want)
                        path=dp.find(x)
                        self.assertEqual(path is not None,want)
                        if path is not None:
                            self.assertEqual(len(path),k)
                            self.assertEqual(path,sorted(set(path)))
                            self.assertTrue(valid(path,x))
                            upper=x
                    self.assertEqual(dp.maxMultiplier(),upper)
        self.assertEqual(Alt([6,2,9,12,3,7,16],[2,3,4]).maxMultiplier(),3)
        self.assertEqual(Alt([1,8,13,6,2,9],[1,1,1]).maxMultiplier(),7)


if __name__ == "__main__":
    unittest.main()
