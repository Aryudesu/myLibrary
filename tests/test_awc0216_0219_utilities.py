"""AWC振り返りライブラリの回帰テスト。python -m unittest discover -s tests -p test_awc0216_0219_utilities.py"""
import importlib.util
import pathlib
import unittest
from itertools import product, combinations
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]

def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class UtilitiesTest(unittest.TestCase):
    def test_sparse(self):
        s=load("grid/sparseImos.py").SparseImos()
        s.addClosed(-3,1)
        s.add(0,4,2)
        s.build()
        self.assertEqual([s[x] for x in range(-4,5)],[0,1,1,1,3,3,2,2,0])
        s.add(0,1,-2)
        with self.assertRaises(RuntimeError): s.get(0)
        s.build()
        self.assertEqual(s[0],1)
    def test_pareto(self):
        f=load("algorithm/paretoFrontier.py").paretoFrontier
        p=[(1,3),(2,2),(3,1),(2,3),(1,3),(1,4)]
        self.assertEqual(f(p),[(1,3),(2,2),(3,1)])
        self.assertEqual(f(p,False,False),[(3,1),(2,3),(1,4)])
    def test_group(self):
        g=load("graph/groupBFS.py").GroupBFS(7,[[0,1,2],[2,3,4],[4,5]])
        self.assertEqual(g.solve(0),[0,1,1,2,2,3,-1])
        self.assertEqual(g.solve(5),[3,3,2,2,1,0,-1])
    def test_congruence(self):
        cls=load("math/mod/linearCongruence.py").LinearCongruence
        for a,b,m in product(range(-3,4),range(-3,4),range(1,8)):
            c=cls(a,b,m)
            expected=[x for x in range(-11,13) if (a*x-b)%m==0]
            self.assertEqual(c.count(-11,13),len(expected))
            self.assertEqual(c.first(-11,13),expected[0] if expected else None)
            self.assertEqual(c.last(-11,13),expected[-1] if expected else None)
    def test_convolution(self):
        m=load("dp/plusConvolution.py")
        self.assertEqual(m.minPlusConvolution([0,10,11],[0,7,13],2),[0,7,11])
        self.assertEqual(m.maxPlusConvolution([0,10,11],[0,7,13],2),[0,10,17])
        self.assertEqual(m.minPlusConvolution([], [1]),[])
        self.assertEqual(m.minPlusConvolution([0,float("inf")],[0,3]),[0,3,float("inf")])
    def test_prefix_tree(self):
        cls=load("datastruct/segmentTree/prefixMinSegTree.py").PrefixMinSegTree
        A=[2,-3,1,-5,3]
        s=cls(A)
        for i,x in [(2,7),(0,-9),(4,0)]:
            A[i]=x
            s.set(i,x)
            for l in range(len(A)+1):
                for r in range(l,len(A)+1):
                    self.assertEqual(s.prod(l,r),(sum(A[l:r]),min(sum(A[l:k]) for k in range(l,r+1))))
    def test_distinct(self):
        cls=load("data/distinctBoundary.py").DistinctBoundary
        for n in range(7):
            for A in product(range(3),repeat=n):
                s=cls(A)
                ans=0
                for l in range(n+1):
                    self.assertEqual(s.right[l],max(r for r in range(l,n+1) if len(set(A[l:r]))==r-l))
                    self.assertEqual(s.left[l],min(i for i in range(l+1) if len(set(A[i:l]))==l-i))
                    for r in range(l+1,n+1):
                        B=A[:l]+A[r:]
                        ans+=len(B)==len(set(B))
                self.assertEqual(s.countRemovals(),ans)
    def test_dice(self):
        cls=load("grid/dice.py").Dice
        d=cls()
        init=d.faces
        d.rollNorth()
        self.assertEqual(d.getTop(),5)
        d.rollSouth()
        d.rollEast()
        d.rollWest()
        self.assertEqual(d.faces,init)
        for _ in range(4): d.rotate()
        self.assertEqual(d.faces,init)
        self.assertEqual(len(set(d.getOrientations())),24)
        self.assertEqual(d.distance(1,6),2)
    def test_tree(self):
        root=load("graph/rootTree.py").RootTree([[1,2],[0,3],[0],[1]])
        cls=load("graph/treePathDP.py").TreePathDP
        self.assertEqual(cls(root,lambda v:1,lambda s,u,v:s,lambda a,b,v:a*b,lambda a,b:a+b).solve(),6)
        rr=load("graph/rerootingDelta.py").RerootingDelta(root)
        self.assertEqual(rr.solve(4,lambda val,p,u:val+4-2*({1:2,2:1,3:1}[u])),[4,4,6,6])
    def test_frame(self):
        cls=load("grid/rectangleFrameCounter.py").RectangleFrameCounter
        rng=Random(12)
        for H,W in [(1,3),(3,1),(3,4),(4,3),(5,5)]:
            for _ in range(20):
                A=[[rng.randrange(2) for _ in range(W)] for _ in range(H)]
                ans=0
                for u,d in combinations(range(H),2):
                    for l,r in combinations(range(W),2):
                        ans+=all(A[i][j] for i in range(u,d+1) for j in range(l,r+1) if i in (u,d) or j in (l,r))
                self.assertEqual(cls(A).count(),ans)
        self.assertEqual(cls(["...",".#.","..."]).count(),1)
    def test_other(self):
        f=load("func/slidingWindowSum.py").slidingWindowSum
        self.assertEqual(list(f([1,2,3],2)),[3,5])
        m=load("math/weightedMean.py").WeightedMean()
        m.add(2,3)
        m.add(5,2)
        self.assertEqual(m.get(),(16,5))
        self.assertTrue(m.isInRange(3,4))
        m.remove(2,3)
        self.assertEqual(m.get(),(10,2))
        ps=load("grid/PrefixSum1D.py").PrefixSum([1,2,3])
        self.assertEqual(ps[-2:],5)
        self.assertEqual(ps[2:1],0)
        self.assertEqual(list(ps.windowSums(2)),[3,5])
        with self.assertRaises(ValueError): ps[::2]
        p=load("grid/PrefixSum2D.py").PrefixSum2D.makeData([[1]*3 for _ in range(3)])
        self.assertEqual(p.frameSum(0,0,2,2),8)
        self.assertEqual(p.frameSum(0,0,0,2),3)
        cc=load("util/CoordinateCompress.py").CoordinateCompress()
        for x in [7,2,7,4]: cc.add(x)
        cc.build()
        self.assertEqual(cc.lowerBound(3),1)
        self.assertEqual(cc.upperBound(4),2)
        o=load("data/occurrenceIndex.py")
        self.assertIs(o.RangeFrequency,o.OccurrenceIndex)
        self.assertEqual(o.RangeFrequency([1,2,1]).count(0,3,1),2)

if __name__ == "__main__":
    unittest.main()
