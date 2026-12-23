import importlib.util
import pathlib
import unittest
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GridSegmentUnion = load("grid/gridSegmentUnion.py").GridSegmentUnion
GridRectangleUnion = load("grid/gridRectangleUnion.py").GridRectangleUnion
GridRangeCounter = load("grid/gridRangeCounter.py").GridRangeCounter
SparseGrid = load("grid/sparseGrid.py").SparseGrid


class GridSparseTest(unittest.TestCase):
    def test_segment_union(self):
        rng = Random(228)
        for _ in range(1000):
            grid = GridSegmentUnion()
            h, v = set(), set()
            self.assertEqual(grid.countCovered(), 0)
            for _ in range(rng.randrange(20)):
                c = rng.randrange(-4, 5)
                l, r = sorted(rng.choices(range(-4, 5), k=2))
                if rng.randrange(2):
                    grid.addHorizontal(c, l, r)
                    h.update((c, x) for x in range(l, r + 1))
                else:
                    grid.addVertical(c, l, r)
                    v.update((y, c) for y in range(l, r + 1))
                self.assertEqual(grid.counts(), (len(h), len(v), len(h & v)))
                self.assertEqual(grid.countCovered(), len(h | v))
                self.assertEqual(grid.countIntersections(), len(h & v))
        grid = GridSegmentUnion()
        grid.addHorizontal(3, 1, 10)
        grid.addHorizontal(3, 1, 10)
        grid.addHorizontal(3, 11, 11)
        grid.addVertical(5, 1, 8)
        self.assertEqual(grid.counts(), (11, 8, 1))
        self.assertEqual(grid.countCovered(), 18)
        grid.addVertical(11, 3, 3)
        self.assertEqual(grid.countIntersections(), 2)
        self.assertEqual(grid.countCovered(), 18)
        grid = GridSegmentUnion()
        big = 10**18
        grid.addHorizontal(big, -big, big)
        grid.addVertical(big, -big, big)
        self.assertEqual(grid.countCovered(), 4 * big + 1)
        with self.assertRaises(ValueError):
            grid.addHorizontal(0, 2, 1)
        with self.assertRaises(ValueError):
            grid.addVertical(0, 2, 1)

    def test_rectangle_union(self):
        rng = Random(229)
        for _ in range(1000):
            grid = GridRectangleUnion()
            covered = set()
            self.assertEqual(grid.countCovered(), 0)
            for _ in range(rng.randrange(12)):
                y1, y2 = sorted(rng.choices(range(-4, 5), k=2))
                x1, x2 = sorted(rng.choices(range(-4, 5), k=2))
                grid.addRectangle(y1, x1, y2, x2)
                covered.update((y, x) for y in range(y1, y2 + 1)
                               for x in range(x1, x2 + 1))
                self.assertEqual(grid.countCovered(), len(covered))
                self.assertEqual(grid.countCovered(), len(covered))
        grid = GridRectangleUnion()
        big = 10**18
        grid.addRectangle(-big, -big, big, big)
        grid.addRectangle(-big, -big, big, big)
        grid.addRectangle(0, 0, 0, 0)
        self.assertEqual(grid.countCovered(), (2 * big + 1)**2)
        grid.addRectangle(big + 1, big + 1, big + 1, big + 1)
        self.assertEqual(grid.countCovered(), (2 * big + 1)**2 + 1)
        with self.assertRaises(ValueError):
            grid.addRectangle(2, 0, 1, 1)
        with self.assertRaises(ValueError):
            grid.addRectangle(0, 2, 1, 1)

    def test_range_counter(self):
        rng = Random(230)
        for _ in range(1000):
            grid = GridRangeCounter()
            points = []
            queries = []
            self.assertEqual(grid.solve(), [])
            for _ in range(rng.randrange(20)):
                if rng.randrange(2):
                    p = (rng.randrange(-4, 5), rng.randrange(-4, 5), rng.randrange(-3, 4))
                    points.append(p)
                    grid.addPoint(*p)
                else:
                    y1, y2 = sorted(rng.choices(range(-5, 6), k=2))
                    x1, x2 = sorted(rng.choices(range(-5, 6), k=2))
                    self.assertEqual(grid.addQuery(y1, x1, y2, x2), len(queries))
                    queries.append((y1, x1, y2, x2))
                want = [sum(w for y, x, w in points if y1 <= y <= y2 and x1 <= x <= x2)
                        for y1, x1, y2, x2 in queries]
                self.assertEqual(grid.solve(), want)
        grid = GridRangeCounter()
        grid.addPoint(-10**18, 10**18)
        grid.addPoint(-10**18, 10**18)
        grid.addPoint(0, 0, 5)
        grid.addQuery(-10**18, 10**18, -10**18, 10**18)
        grid.addQuery(-10**18, -10**18, 10**18, 10**18)
        grid.addQuery(1, 1, 2, 2)
        self.assertEqual(grid.solve(), [2, 7, 0])
        with self.assertRaises(ValueError):
            grid.addQuery(0, 2, 1, 1)

    def test_sparse_grid(self):
        rng = Random(231)
        grid = SparseGrid(default=-1)
        model = {}
        for _ in range(2000):
            y, x = rng.randrange(-4, 5), rng.randrange(-4, 5)
            op = rng.randrange(3)
            if op == 0:
                value = rng.randrange(-1, 4)
                grid[y, x] = value
                if value == -1:
                    model.pop((y, x), None)
                else:
                    model[y, x] = value
            elif op == 1:
                self.assertEqual(grid.discard(y, x), (y, x) in model)
                model.pop((y, x), None)
            else:
                self.assertEqual(grid[y, x], model.get((y, x), -1))
            self.assertEqual(len(grid), len(model))
            self.assertEqual((y, x) in grid, (y, x) in model)
            self.assertEqual(dict(grid.rowItems(y)),
                             {b: v for (a, b), v in model.items() if a == y})
            self.assertEqual(dict(grid.columnItems(x)),
                             {a: v for (a, b), v in model.items() if b == x})
            self.assertEqual({(a, b): v for a, b, v in grid.items()}, model)
        grid = SparseGrid()
        grid[10**18, -10**18] = 5
        self.assertEqual(grid[10**18, -10**18], 5)
        grid[10**18, -10**18] = 0
        self.assertEqual(len(grid), 0)


if __name__ == "__main__":
    unittest.main()
