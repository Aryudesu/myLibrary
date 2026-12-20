import importlib.util
import pathlib
import unittest
from math import isqrt
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("floorSqrtSum", ROOT / "math/floorSqrtSum.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
floorSqrtSum = mod.floorSqrtSum
floorSqrtRangeSum = mod.floorSqrtRangeSum
floorQuadraticSurdSum = mod.floorQuadraticSurdSum


def brute(n, a, b=0, c=1):
    return sum((isqrt(a * i * i) + b * i) // c for i in range(1, n + 1))


def rational_reference(n, a, b, c):
    # 非平方数なら i*sqrt(a) と直下の整数の距離は
    # 1/(2*i*sqrt(a)) より大きい。十分細かい下側有理数近似で
    # i <= n の床関数値が保たれる（c の倍数も整数）。
    d = 2 * (isqrt(a) + 1) * n * n + 1
    p = isqrt(a * d * d) + b * d
    m, offset = c * d, p
    ans = 0
    # 独立な通常の floor sum（0-indexed）。
    while True:
        q, p = divmod(p, m)
        ans += q * n * (n - 1) // 2
        q, offset = divmod(offset, m)
        ans += q * n
        y = p * n + offset
        if y < m:
            return ans
        n, offset = divmod(y, m)
        p, m = m, p


class FloorSqrtSumTest(unittest.TestCase):
    def test_exhaustive_sqrt(self):
        for a in range(501):
            expected = 0
            for n in range(101):
                if n:
                    expected += isqrt(a * n * n)
                self.assertEqual(floorSqrtSum(n, a), expected)

    def test_range(self):
        rng = Random(488)
        for _ in range(1000):
            l = rng.randrange(100)
            r = rng.randrange(l, 200)
            a = rng.randrange(10**12)
            self.assertEqual(floorSqrtRangeSum(l, r, a),
                             sum(isqrt(a * i * i) for i in range(l, r + 1)))

    def test_general_exhaustive(self):
        # 平方数、負の傾き、c が途中で負になる場合、割り切れない c。
        for a in range(21):
            for b in range(-12, 13):
                for c in range(1, 13):
                    for n in (0, 1, 2, 5, 19):
                        self.assertEqual(floorQuadraticSurdSum(n, a, b, c),
                                         brute(n, a, b, c), (n, a, b, c))

    def test_general_random_large(self):
        rng = Random(20261212)
        for _ in range(1500):
            n = rng.randrange(101)
            a = rng.randrange(10**50)
            b = rng.randrange(-10**30, 10**30)
            c = rng.randrange(1, 10**30)
            self.assertEqual(floorQuadraticSurdSum(n, a, b, c), brute(n, a, b, c))

    def test_samples_large_and_split(self):
        cases = [(3, 2, 7), (1, 1, 1), (27, 44, 2494),
                 (98451415, 98024157, 491362497)]
        for n, a, expected in cases:
            self.assertEqual(floorSqrtSum(n, a) % 998244353, expected)
        self.assertEqual(floorSqrtSum(10**9, 10**8), 10**4 * 10**9 * (10**9 + 1) // 2)
        for n, a in [(10**9, 2), (10**9, 10**9), (10**9, 31622**2-1),
                     (10**9, 31622**2+1)]:
            self.assertEqual(floorSqrtSum(n, a) - floorSqrtSum(n-1, a),
                             isqrt(a*n*n))
        self.assertEqual(floorSqrtSum(10**100, 0), 0)

    def test_independent_large_reference(self):
        rng = Random(488)
        for _ in range(5000):
            n = rng.randrange(1, 10**9 + 1)
            a = rng.randrange(10**9 + 1)
            b = rng.randrange(-10**9, 10**9)
            c = rng.randrange(1, 10**9 + 1)
            self.assertEqual(floorQuadraticSurdSum(n, a, b, c),
                             rational_reference(n, a, b, c))

    def test_modular_sums(self):
        rng = Random(20261220)
        for _ in range(2000):
            n = rng.randrange(101)
            a = rng.choice([rng.randrange(10**12), rng.randrange(10**6)**2])
            b = rng.randrange(-10**7, 10**7)
            c = rng.randrange(1, 10**7)
            l = rng.randrange(n + 1)
            m = rng.choice([1, 2, 6, 998244353, 10**100, rng.randrange(1, 10**9)])
            self.assertEqual(floorSqrtSum(n, a, m), brute(n, a) % m)
            self.assertEqual(floorSqrtRangeSum(l, n, a, mod=m),
                             (brute(n, a) - brute(max(0, l-1), a)) % m)
            self.assertEqual(floorQuadraticSurdSum(n, a, b, c, mod=m),
                             brute(n, a, b, c) % m)

        # 区間差が負になる場合も [0, mod) に正規化。
        self.assertEqual(floorSqrtRangeSum(3, 3, 2, mod=5), 4)
        # 負の傾き、平方数、非平方数、空和、合成数 mod。
        self.assertEqual(floorQuadraticSurdSum(3, 4, -5, 2, 6), 2)
        self.assertEqual(floorSqrtSum(0, 2, mod=1), 0)
        self.assertEqual(floorSqrtSum(10**9, 10**8, mod=998244353),
                         (10**4 * 10**9 * (10**9 + 1) // 2) % 998244353)
        self.assertEqual(floorSqrtSum(98451415, 98024157, mod=998244353), 491362497)
        n, a, b, c = 10**100, 10**80+1, -10**41, 10**32+7
        m = 998244353
        self.assertEqual(floorQuadraticSurdSum(n, a, b, c, mod=m),
                         rational_reference(n, a, b, c) % m)
        self.assertEqual(floorSqrtRangeSum(n-100, n, a, mod=m),
                         sum(isqrt(a*i*i) for i in range(n-100, n+1)) % m)

    def test_invalid_mod(self):
        for m in (0, -1, 1.5, "7"):
            with self.assertRaises(ValueError):
                floorSqrtSum(0, 2, mod=m)
            with self.assertRaises(ValueError):
                floorSqrtRangeSum(0, 0, 2, mod=m)
            with self.assertRaises(ValueError):
                floorQuadraticSurdSum(0, 2, mod=m)
        self.assertEqual(floorSqrtSum(3, 2, mod=None), 7)
        self.assertEqual(floorSqrtRangeSum(2, 3, 2, mod=None), 6)
        self.assertEqual(floorQuadraticSurdSum(3, 2, 1, 2, mod=None), 6)
        with self.assertRaises(ValueError):
            floorSqrtSum(-1, 2, mod=1)

    def test_invalid(self):
        for args in [(-1, 2), (1, -2), (0, 2, 0, 0), (3, 5, 1, -1)]:
            with self.assertRaises(ValueError):
                floorQuadraticSurdSum(*args)
        for args in [(-1, 2, 1), (3, 2, 1), (0, 2, -1)]:
            with self.assertRaises(ValueError):
                floorSqrtRangeSum(*args)


if __name__ == "__main__":
    unittest.main()
