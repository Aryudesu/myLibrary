class RangeAddRangeSumBIT:
    """Fenwick Tree 2本による区間加算・区間和。半開区間、各 O(log N)。"""

    def __init__(self, N):
        assert N >= 0
        self.n = N
        self.b1 = [0] * (N + 1)
        self.b2 = [0] * (N + 1)

    def _add(self, i, x):
        w = i * x
        i += 1
        while i <= self.n:
            self.b1[i] += x
            self.b2[i] += w
            i += i & -i

    def range_add(self, l, r, x=1):
        assert 0 <= l <= r <= self.n
        if l < r:
            self._add(l, x)
            self._add(r, -x)

    def prefix_sum(self, r):
        assert 0 <= r <= self.n
        i = r
        s = t = 0
        while i:
            s += self.b1[i]
            t += self.b2[i]
            i -= i & -i
        return r * s - t

    def range_sum(self, l, r):
        assert 0 <= l <= r <= self.n
        return self.prefix_sum(r) - self.prefix_sum(l)

    def get(self, i):
        assert 0 <= i < self.n
        return self.range_sum(i, i+1)

    def all_sum(self):
        return self.prefix_sum(self.n)

    __getitem__ = get
    add = range_add
    sum = range_sum

    def __len__(self):
        return self.n
