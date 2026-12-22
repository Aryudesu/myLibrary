import importlib.util
import pathlib
import unittest
from itertools import accumulate
from random import Random

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TreeComponentPartition = load("graph/treeComponentPartition.py").TreeComponentPartition
NonCrossingMatching = load("dp/nonCrossingMatching.py").NonCrossingMatching
Window = load("func/disjointWindowPairCounter.py").DisjointWindowPairCounter
LRUCache = load("datastruct/lruCache.py").LRUCache
SplitFrequency = load("data/splitFrequency.py").SplitFrequency
PrefixSum = load("grid/PrefixSum1D.py").PrefixSum


class UtilitiesTest(unittest.TestCase):
    def test_tree(self):
        rng = Random(226227)
        for n in range(1, 10):
            for _ in range(65):
                edges = [(v, rng.randrange(v)) for v in range(1, n)]
                g = [[] for _ in range(n)]
                for v, u in edges:
                    g[v].append(u)
                    g[u].append(v)
                A = [rng.randrange(4) for _ in range(n)]
                k = rng.randrange(7)
                want = 0
                for mask in range(1 << (n-1)):
                    parent = list(range(n))
                    def find(v):
                        while parent[v] != v:
                            v = parent[v]
                        return v
                    for i, (v, u) in enumerate(edges):
                        if not mask >> i & 1:
                            parent[find(v)] = find(u)
                    counts = {}
                    for v, a in enumerate(A):
                        r = find(v)
                        counts[r] = counts.get(r, 0) + a
                    want += all(x == k for x in counts.values())
                root = rng.randrange(n)
                self.assertEqual(TreeComponentPartition(g, A, k, None).solve(root), want)
                self.assertEqual(TreeComponentPartition(g, A, k, 7).solve(root), want % 7)
        star = [[1, 2, 3, 4], [0], [0], [0], [0]]
        self.assertEqual(TreeComponentPartition(star, [0, 1, 1, 1, 1]).solve(), 0)
        path = [[1], [0, 2], [1, 3], [2]]
        self.assertEqual(TreeComponentPartition(path, [0]*4, 0, None).solve(), 8)
        self.assertEqual(TreeComponentPartition(path, [1]*4).solve(), 1)
        self.assertEqual(TreeComponentPartition(path, [1]*4, mod=1).solve(), 0)
        self.assertEqual(TreeComponentPartition([[1], [0, 2], [1]], [1, 0, 1]).solve(), 1)
        with self.assertRaises(ValueError):
            TreeComponentPartition(path, [1, -1, 1, 1])
        with self.assertRaises(ValueError):
            TreeComponentPartition([[], []], [1, 1]).solve()

    def test_matching(self):
        def matchings(vs):
            if not vs:
                yield []
                return
            i = vs[0]
            for idx in range(1, len(vs)):
                j = vs[idx]
                for tail in matchings(vs[1:idx] + vs[idx+1:]):
                    yield [(i, j)] + tail

        def valid(pairs, C):
            if any(C[i][j] is None for i, j in pairs):
                return False
            for i, j in pairs:
                for a, b in pairs:
                    if i < a < j < b or a < i < b < j:
                        return False
            return True

        rng = Random(226)
        for n in range(0, 11):
            all_pairs = list(matchings(list(range(n)))) if not n % 2 else []
            for _ in range(18):
                C = [[None if rng.randrange(5) == 0 else rng.randrange(-9, 10)
                      for _ in range(n)] for _ in range(n)]
                good = [p for p in all_pairs if valid(p, C)]
                values = [sum(C[i][j] for i, j in p) for p in good]
                m = NonCrossingMatching(C)
                self.assertEqual(m.count(), len(good))
                self.assertEqual(m.count(7), len(good) % 7)
                for maximize in (False, True):
                    optimum = (max if maximize else min)(values) if values else None
                    got, pairs = m.solve(maximize=maximize, restore=True)
                    self.assertEqual(got, optimum)
                    self.assertEqual(m.solve(maximize=maximize), optimum)
                    if got is not None:
                        self.assertEqual(sorted(v for ab in pairs for v in ab), list(range(n)))
                        self.assertTrue(valid(pairs, C))
                        self.assertEqual(sum(C[i][j] for i, j in pairs), got)
        self.assertEqual(NonCrossingMatching([[0]*8 for _ in range(8)]).count(), 14)
        self.assertEqual(NonCrossingMatching([]).count(1), 0)
        self.assertIsNone(NonCrossingMatching([[0,None],[None,0]]).minCost())

    def test_windows(self):
        rng = Random(227)
        for n in range(18):
            for _ in range(90):
                A = [rng.randrange(-4, 5) for _ in range(n)]
                k, m = rng.randrange(1, n+3), rng.randrange(1, n+3)
                gap, target = rng.randrange(4), rng.randrange(-12, 13)
                want = sum(sum(A[l:l+k])+sum(A[r:r+m]) == target
                           for l in range(n-k+1)
                           for r in range(l+k+gap, n-m+1))
                self.assertEqual(Window.count(iter(A), k, target, m, gap), want)
                same = sum(sum(A[l:l+k])+sum(A[r:r+k]) == target
                           for l in range(n-k+1) for r in range(l+k, n-k+1))
                self.assertEqual(Window.count(A, k, target), same)
        self.assertEqual(Window.count([0]*12, 2, 0), 45)
        self.assertEqual(Window.count([0, 1, 0, 1, 0], 2, 2), 3)
        with self.assertRaises(ValueError):
            Window.count([], 0, 0)

    def test_lru(self):
        rng = Random(226)
        for k in range(1, 7):
            cache = LRUCache(k)
            model = []
            values = {}
            for _ in range(700):
                key = rng.choice([None, -1, 0, 1, 2, 3, 4, 5])
                value = rng.choice([None, -1, 7, 23])
                op = rng.randrange(4)
                hit = key in model
                evicted = None
                if op <= 1:
                    if hit:
                        model.remove(key)
                    model.append(key)
                    if not hit or op == 0:
                        values[key] = value
                    if len(model) > k:
                        old = model.pop(0)
                        evicted = (old, values.pop(old))
                    self.assertEqual(cache.put(key, value) if op == 0 else cache.access(key, value),
                                     evicted if op == 0 else (hit, evicted))
                elif op == 2:
                    self.assertEqual(cache.get(key, "miss"), values.get(key, "miss"))
                    if hit:
                        model.remove(key)
                        model.append(key)
                else:
                    self.assertEqual(cache.peek(key, "miss"), values.get(key, "miss"))
                self.assertEqual(list(cache.items()), [(a, values[a]) for a in model])
                self.assertEqual(len(cache), len(model))
                self.assertEqual(key in cache, key in model)
        with self.assertRaises(ValueError):
            LRUCache(0)

    def test_split_and_prefix(self):
        rng = Random(227)
        for n in range(30):
            A = [rng.randrange(-5, 6) for _ in range(n)]
            sf = SplitFrequency(iter(A), n)
            for _ in range(100):
                p = rng.randrange(n+1)
                sf.moveTo(p)
                self.assertEqual(sf.p, p)
                for x in range(-6, 7):
                    self.assertEqual(sf.countLeft(x), A[:p].count(x))
                    self.assertEqual(sf.countRight(x), A[p:].count(x))
                if p < n:
                    self.assertEqual(sf.advance(), A[p])
                    self.assertEqual(sf.retreat(), A[p])
            ps = PrefixSum(A)
            prefix = list(accumulate(A, initial=0))
            self.assertEqual(ps.minPrefix(), min(prefix))
            self.assertEqual(ps.maxPrefix(), max(prefix))
            self.assertEqual(ps.allSum(), sum(A))
            self.assertEqual(ps.pref, prefix)
            if n:
                self.assertEqual(ps.minPrefix(False), min(prefix[1:]))
                self.assertEqual(ps.maxPrefix(False), max(prefix[1:]))
            for l in range(n+1):
                for r in range(l, n+1):
                    self.assertEqual(ps.sum(l,r), sum(A[l:r]))
                    self.assertEqual(ps[l:r], sum(A[l:r]))
            for k in range(1,n+1):
                self.assertEqual(list(ps.windowSums(k)), [sum(A[l:l+k]) for l in range(n-k+1)])
            sf.moveTo(0)
            with self.assertRaises(IndexError):
                sf.retreat()
            sf.moveTo(n)
            with self.assertRaises(IndexError):
                sf.advance()
        with self.assertRaises(ValueError):
            PrefixSum([]).minPrefix(False)
        with self.assertRaises(ValueError):
            PrefixSum([]).maxPrefix(False)


if __name__ == "__main__":
    unittest.main()
