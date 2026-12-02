import importlib.util
import itertools
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

Manacher = load("string/manacher.py").Manacher
countDistinctSubsequences = load("dp/subSequence/countDistinctSubsequences.py").countDistinctSubsequences

class TestStringUtilities(unittest.TestCase):
    def test_manacher(self):
        for n in range(8):
            for a in itertools.product(range(2), repeat=n):
                mc = Manacher(a)
                pal = []
                for l in range(n+1):
                    for r in range(l,n+1):
                        ok = a[l:r] == a[l:r][::-1]
                        self.assertEqual(mc.judge(l,r),ok)
                        if ok and l < r:
                            pal.append((l,r))
                self.assertEqual(mc.count_palindromes(),len(pal))
                self.assertEqual(mc.longest_palindrome(),min(pal,key=lambda p:(p[0]-p[1],p[0])) if pal else (0,0))
        self.assertTrue(Manacher("a&a").judge(0,3))

    def test_subsequences(self):
        for n in range(7):
            for a in itertools.product(range(2),repeat=n):
                for d in itertools.product(range(1,4),repeat=2):
                    found = set()
                    for mask in range(1,1<<n):
                        p = [i for i in range(n) if mask>>i&1]
                        if all(y-x >= d[a[y]] for x,y in zip(p,p[1:])):
                            found.add(tuple(a[i] for i in p))
                    for mod in (None,1,7,998244353):
                        self.assertEqual(countDistinctSubsequences(a,d,mod),len(found) if mod is None else len(found)%mod)

if __name__ == "__main__":
    unittest.main()
