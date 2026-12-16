class DynamicImos:
    """0-indexed 半開区間加算・一点取得。各 O(log N)、build 不要。"""

    def __init__(self, N):
        assert N >= 0
        self.n = N
        self.data = [0] * (N + 1)

    def _add(self, i, x):
        i += 1
        while i <= self.n:
            self.data[i] += x
            i += i & -i

    def add(self, l, r, x=1):
        assert 0 <= l <= r <= self.n
        if l < r:
            self._add(l, x)
            self._add(r, -x)

    def get(self, i):
        assert 0 <= i < self.n
        i += 1
        s = 0
        while i:
            s += self.data[i]
            i -= i & -i
        return s

    __getitem__ = get

    def __len__(self):
        return self.n
