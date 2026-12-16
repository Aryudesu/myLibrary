import importlib.util
import pathlib
import unittest
from bisect import bisect_left, bisect_right
from itertools import combinations
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class UtilitiesTest(unittest.TestCase):
    def test_affordable(self):
        C = load('algorithm/maxAffordableCount.py').MaxAffordableCount
        rng = Random(23)
        for n in range(9):
            for _ in range(20):
                a = [rng.randrange(6) for _ in range(n)]
                c = C(a)
                for k in range(16):
                    self.assertEqual(c.query(k), max(i for i in range(n+1)
                        if any(sum(s) <= k for s in combinations(a, i))))
        with self.assertRaises(ValueError):
            C([-1])
        with self.assertRaises(ValueError):
            C([]).query(-1)

    def test_affine(self):
        C = load('datastruct/affineSortedList.py').AffineSortedList
        rng = Random(23)
        a = [0, 0, 1]
        c = C(a)
        for _ in range(2000):
            x, op = rng.randrange(-10, 11), rng.randrange(6)
            if op == 0:
                a.append(x)
                c.add(x)
            elif op == 1:
                a = [v+x for v in a]
                c.addAll(x)
            elif op == 2:
                a = [2*x-v for v in a]
                c.reflect(x)
            elif op == 3:
                if x in a:
                    a.remove(x)
                c.discard(x)
            elif a and op >= 4:
                a.sort()
                k = 0 if op == 4 else -1
                self.assertEqual(c.pop(k), a.pop(k))
            a.sort()
            self.assertEqual(list(c), a)
            self.assertEqual(c.count(x), a.count(x))
            self.assertEqual(x in c, x in a)
            self.assertEqual(c.bisect_left(x), bisect_left(a, x))
            self.assertEqual(c.bisect_right(x), bisect_right(a, x))
            if a:
                self.assertEqual((c.min(), c.max()), (a[0], a[-1]))
                self.assertEqual(c[-1], a[-1])

    def test_bits(self):
        D = load('datastruct/fenwickTree/dynamicImos.py').DynamicImos
        B = load('datastruct/fenwickTree/rangeAddRangeSumBIT.py').RangeAddRangeSumBIT
        rng = Random(23)
        for n in range(25):
            a = [0]*n
            d, b = D(n), B(n)
            for _ in range(100):
                l, r = sorted([rng.randrange(n+1), rng.randrange(n+1)])
                x = rng.randrange(-10, 11)
                d.add(l, r, x)
                b.range_add(l, r, x)
                for i in range(l, r):
                    a[i] += x
                self.assertEqual([d[i] for i in range(n)], a)
                self.assertEqual([b[i] for i in range(n)], a)
                self.assertEqual(b.range_sum(l, r), sum(a[l:r]))
                self.assertEqual(b.all_sum(), sum(a))

    def test_intersections(self):
        C = load('math/geometry/orthogonalIntersectionCounter.py').OrthogonalIntersectionCounter
        rng = Random(23)
        for _ in range(500):
            h = [tuple(rng.randrange(-3, 4) for _ in range(3)) for _ in range(rng.randrange(12))]
            v = [tuple(rng.randrange(-3, 4) for _ in range(3)) for _ in range(rng.randrange(12))]
            c = C()
            for t in h:
                c.addHorizontal(*t)
            for t in v:
                c.addVertical(*t)
            for closed in (False, True):
                def inside(a, b, x):
                    l, r = sorted((a,b))
                    return l <= x <= r if closed else l < x < r
                self.assertEqual(c.count(closed), sum(inside(a,b,x) and inside(l,r,y)
                    for a,b,y in h for x,l,r in v))


if __name__ == '__main__':
    unittest.main()
