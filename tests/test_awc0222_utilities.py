"""python -m unittest discover -s tests -p test_awc0222_utilities.py"""
import importlib.util
import pathlib
import sys
import unittest
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "math"))

def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class UtilitiesTest(unittest.TestCase):
    def test_matrix(self):
        M = load("math/matrix_gpt.py").Matrix
        a = M([[1, 2], [3, 4]])
        self.assertEqual((a ** 3).data, [[37, 54], [81, 118]])
        self.assertEqual(a.modPow(3, 7).data, [[2, 5], [4, 6]])
        self.assertEqual(a.modPow(0, 1).data, [[0, 0], [0, 0]])
        b = a ** 1
        b[0][0] = 9
        self.assertEqual(a[0][0], 1)
        rng = Random(22)
        for n in range(1, 5):
            for _ in range(20):
                a = [[rng.randrange(-9, 10) for _ in range(n)] for _ in range(n)]
                exact = 0
                for p in permutations(range(n)):
                    v = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i+1,n))
                    for i in range(n):
                        v *= a[i][p[i]]
                    exact += v
                self.assertEqual(M(a).det(), exact)
                self.assertEqual(M(a).detMod(7), exact % 7)
        self.assertEqual(M([[10**30, 1], [10**30 + 1, 1]]).det(), -1)

    def test_binary(self):
        B = load("math/binaryMatrix.py").BinaryMatrix
        a = B(["101", "011"])
        b = B(["11", "01", "10"])
        self.assertEqual(a.matmulData(b), [[2, 1], [1, 1]])
        self.assertEqual((a @ b).data, [[2, 1], [1, 1]])
        self.assertEqual(a.booleanMatmul(b).toList(), [[1, 1], [1, 1]])
        self.assertEqual(a.gf2Matmul(b).toList(), [[0, 1], [1, 1]])
        self.assertEqual(a.transpose().transpose().rows, a.rows)
        for values in product(range(2), repeat=9):
            a = B([values[i:i+3] for i in range(0, 9, 3)])
            x = a.toList()
            self.assertEqual(a.traceCube(), sum(x[i][j]*x[j][k]*x[k][i]
                             for i,j,k in product(range(3), repeat=3)))
            self.assertEqual(a.gf2Pow(2).rows, a.gf2Matmul(a).rows)
            self.assertEqual(a.booleanPow(0).rows, B.identity(3).rows)
            self.assertEqual(a.booleanPow(3).rows,
                             a.booleanMatmul(a).booleanMatmul(a).rows)
            inv = a.inverseGF2()
            self.assertEqual(inv is not None, bool(a.detGF2()))
            if inv is not None:
                self.assertEqual(a.gf2Matmul(inv).rows, B.identity(3).rows)
        self.assertEqual(B(["010","001","100"]).countDirectedTriangles(), 1)

    def test_pairs(self):
        m = load("datastruct/modPairCounter.py")
        rng = Random(22)
        for k in range(1, 8):
            for r in range(k):
                a = []
                s = m.ModPairCounter(k, r)
                for _ in range(100):
                    x = rng.randrange(-8, 9)
                    if rng.randrange(2):
                        a.append(x)
                        s.add(x)
                    else:
                        self.assertEqual(s.discard(x), x in a)
                        if x in a:
                            a.remove(x)
                    want = sum((x+y-r)%k == 0 for x,y in combinations(a,2))
                    self.assertEqual(s.count(), want)
                    self.assertEqual(m.countModPairs(a,k,r), want)
                    self.assertEqual(len(s), len(a))

    def test_event_grid(self):
        E = load("algorithm/eventSimulation.py").EventSimulation
        e = E()
        e.schedule("a", 5)
        e.schedule("b", 2)
        e.schedule("a", 1)
        e.schedule("c", 1)
        self.assertEqual(e.pop(), (1, "a"))
        self.assertEqual(e.pop(), (1, "c"))
        self.assertTrue(e.cancel("b"))
        self.assertIsNone(e.peekTime())
        with self.assertRaises(ValueError):
            e.schedule("past", 0)
        G = load("grid/paddedGrid.py").PaddedGrid
        g = G([[1,2],[3,4]], -1, 2)
        self.assertEqual(g.data[0], [-1]*6)
        g.set(0,1,8)
        self.assertEqual(g.inner(), [[1,8],[3,4]])
        self.assertEqual(g.get(0,1),8)

    def test_crossings(self):
        f = load("math/permutationCrossingCounter.py").countPermutationCrossings
        for n in range(1, 8):
            c = Counter(tuple(sum(j < i <= p[j] for j in range(n))
                              for i in range(1,n)) for p in permutations(range(n)))
            for h in product(*(range(min(i,n-i)+1) for i in range(1,n))):
                self.assertEqual(f(h, None), c[h])
        self.assertEqual(f([1,1,1]), 9)
        self.assertEqual(f([1,2,3,2,1]), 36)

if __name__ == "__main__":
    unittest.main()
