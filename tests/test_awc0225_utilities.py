import importlib.util
import pathlib
import unittest
from fractions import Fraction
from itertools import product
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


LineUtil = load("math/geometry/lineUtil.py").LineUtil
segment = load("math/geometry/segmentUtil.py")
SegmentUtil = segment.SegmentUtil
Grid = load("grid/transformableGrid.py").TransformableGrid
DP = load("dp/slidingWindowDP.py").SlidingWindowDP


class UtilitiesTest(unittest.TestCase):
    def test_grid(self):
        rng = Random(225)
        for h, w in product(range(1, 6), repeat=2):
            a = [[r*w+c for c in range(w)] for r in range(h)]
            g = Grid(a)
            for _ in range(120):
                op = rng.randrange(7)
                if op == 0:
                    g.rotateRight()
                    a = [list(row) for row in zip(*a[::-1])]
                elif op == 1:
                    g.rotateLeft()
                    a = [list(row) for row in zip(*a)][::-1]
                elif op == 2:
                    g.flipHorizontal()
                    a = [row[::-1] for row in a]
                elif op == 3:
                    g.flipVertical()
                    a = a[::-1]
                elif op == 4:
                    g.transpose()
                    a = [list(row) for row in zip(*a)]
                else:
                    r, c = rng.randrange(len(a)), rng.randrange(len(a[0]))
                    if op == 5:
                        a[r][c] = rng.randrange(10**9)
                        g[r, c] = a[r][c]
                    else:
                        self.assertEqual(g[r, c], a[r][c])
                self.assertEqual(g.shape(), (len(a), len(a[0])))
                self.assertEqual(g.to_list(), a)
        for data in ([], [[]], [[1], [2, 3]]):
            with self.assertRaises(ValueError):
                Grid(data)
        g = Grid([[1, 2]])
        with self.assertRaises(IndexError):
            g.get(0, 2)
        with self.assertRaises(IndexError):
            g.set(-1, 0, 0)

    def test_line(self):
        rng = Random(225)
        for _ in range(1000):
            a, b, c, x, y = (rng.randrange(-10**9, 10**9) for _ in range(5))
            if a == b == 0:
                continue
            p = x, y
            line = a, b, c
            want = Fraction((a*x+b*y+c)**2, a*a+b*b)
            self.assertEqual(Fraction(*LineUtil.distance_squared_to_point(line, p)), want)
            self.assertEqual(Fraction(*LineUtil.distance_squared_to_point(
                LineUtil.normalize(*line), p)), want)
            r = rng.randrange(10**9)
            self.assertEqual(LineUtil.compare_distance(line, p, r),
                             (want > r*r) - (want < r*r))
        self.assertEqual(LineUtil.compare_distance((3, 4, -5), (0, 0), 1), 0)

    def test_segment(self):
        rng = Random(225)
        samples = [((0, 0), (0, 0), (3, 4)),
                   ((-4, 3), (4, 3), (0, 0)),
                   ((0, 0), (4, 4), (0, 1)),
                   ((10**9, 10**9), (10**9-1, 10**9), (0, 0))]
        samples += [tuple((rng.randrange(-10, 11), rng.randrange(-10, 11))
                          for _ in range(3)) for _ in range(2000)]
        for a, b, p in samples:
            s = a, b
            # 独立に f(t) = A*t^2+B*t+C の最小点を求める。
            u, v = b[0]-a[0], b[1]-a[1]
            x, y = a[0]-p[0], a[1]-p[1]
            A, B, C = u*u+v*v, 2*(u*x+v*y), x*x+y*y
            t = max(0, min(1, Fraction(-B, 2*A))) if A else 0
            want = A*t*t+B*t+C
            far = max(C, A+B+C)
            exact = SegmentUtil.distance_squared_to_point(s, p)
            self.assertEqual(Fraction(*exact), want)
            self.assertEqual(Fraction(*SegmentUtil.distance_squared_to_point(s[::-1], p)), want)
            self.assertEqual(SegmentUtil.closest_point(s, p), (a[0]+t*u, a[1]+t*v))
            self.assertEqual(SegmentUtil.farthest_distance_squared(s, p), far)
            inner, outer = sorted([rng.randrange(21), rng.randrange(21)])
            self.assertEqual(SegmentUtil.compare_distance(s, p, inner),
                             (want > inner*inner) - (want < inner*inner))
            self.assertEqual(SegmentUtil.inside_annulus(s, p, inner, outer),
                             inner*inner <= want and far <= outer*outer)
        self.assertTrue(SegmentUtil.inside_annulus(((-4, 3), (4, 3)), (0, 0), 3, 5))
        self.assertFalse(SegmentUtil.inside_annulus(((-4, 2), (4, 2)), (0, 0), 3, 5))
        self.assertFalse(SegmentUtil.inside_annulus(((0, 2), (0, 5)), (0, 0), 3, 5))
        self.assertTrue(SegmentUtil.inside_annulus(((3, 0), (5, 0)), (0, 0), 3, 5))
        self.assertEqual(SegmentUtil.compare_distance(((0, 0), (0, 0)), (3, 4), 5), 0)
        self.assertFalse(SegmentUtil.intersects(((0, 1), (0, 1)), ((2, 1), (2, 1))))
        self.assertTrue(SegmentUtil.intersects(((2, 1), (2, 1)), ((2, 1), (2, 1))))
        self.assertEqual(SegmentUtil.intersection_type(((0, 0), (2, 2)), ((0, 2), (2, 0))),
                         segment.SegmentIntersection.CROSS)
        with self.assertRaises(ValueError):
            SegmentUtil.compare_distance(((0, 0), (1, 1)), (0, 0), -1)

    def test_dp(self):
        rng = Random(225)
        for n in range(35):
            for _ in range(50):
                costs = [rng.randrange(-20, 21) for _ in range(n)]
                bounds = []
                left = 0
                for i in range(1, n+1):
                    left = rng.randrange(left, i+1)
                    bounds.append(left)
                k = rng.randrange(1, n+3)
                for maximize in (False, True):
                    opt = max if maximize else min
                    for l in (bounds, [max(0, i-k) for i in range(1, n+1)]):
                        brute = [0]
                        for i, (a, v) in enumerate(zip(l, costs), 1):
                            active = [x for x in brute[a:i] if x is not None]
                            brute.append(opt(active)+v if active else None)
                        self.assertEqual(DP.solve(costs, l, maximize=maximize), brute)
                        if l == [max(0, i-k) for i in range(1, n+1)]:
                            self.assertEqual(DP.fixed_window(costs, k, maximize=maximize), brute)
        self.assertEqual(DP.solve([2, 3], [0, 0], initial=None), [None]*3)
        with self.assertRaises(ValueError):
            DP.solve([1, 2], [1, 0])
        with self.assertRaises(ValueError):
            DP.solve([1], [])
        with self.assertRaises(ValueError):
            DP.fixed_window([1], 0)

    def test_min_cover(self):
        rng = Random(225)
        for n in range(9):
            for _ in range(25):
                a = [rng.randrange(-5, 11) for _ in range(n)]
                for k in range(1, n+3):
                    valid = []
                    for mask in range(1 << n):
                        if all((mask >> l) & ((1 << k)-1) for l in range(n-k+1)):
                            valid.append(sum(v for i, v in enumerate(a) if mask >> i & 1))
                    self.assertEqual(DP.min_cover(iter(a), k), min(valid))
        self.assertEqual(DP.min_cover([3, 1, 4, 1, 5], 2), 2)
        self.assertEqual(DP.min_cover([8, 12, 10**9, 5, 9, 10**9, 3, 11, 4, 10**9, 7, 6], 4), 12)


if __name__ == "__main__":
    unittest.main()
