from sortedcontainers import SortedList


class AffineSortedList:
    """整数の順序付き多重集合。全体加算・中心 c での反転は O(1)。"""

    def __init__(self, A=()):
        self.data = SortedList(A)
        self.sgn = 1
        self.offset = 0

    def __len__(self):
        return len(self.data)

    def _encode(self, x):
        return self.sgn * (x - self.offset)

    def _decode(self, x):
        return self.sgn * x + self.offset

    def add(self, x):
        self.data.add(self._encode(x))

    def addAll(self, x):
        self.offset += x

    def reflect(self, c=0):
        self.sgn = -self.sgn
        self.offset = 2 * c - self.offset

    def min(self):
        return self[0]

    def max(self):
        return self[-1]

    def popMin(self):
        return self.pop(0)

    def popMax(self):
        return self.pop(-1)

    def pop(self, k=-1):
        return self._decode(self.data.pop(k if self.sgn == 1 else -1-k))

    def discard(self, x):
        self.data.discard(self._encode(x))

    def remove(self, x):
        self.data.remove(self._encode(x))

    def count(self, x):
        return self.data.count(self._encode(x))

    def bisect_left(self, x):
        v = self._encode(x)
        if self.sgn == 1:
            return self.data.bisect_left(v)
        return len(self) - self.data.bisect_right(v)

    def bisect_right(self, x):
        v = self._encode(x)
        if self.sgn == 1:
            return self.data.bisect_right(v)
        return len(self) - self.data.bisect_left(v)

    def __contains__(self, x):
        return self._encode(x) in self.data

    def __getitem__(self, k):
        return self._decode(self.data[k if self.sgn == 1 else -1-k])

    def __iter__(self):
        it = iter(self.data) if self.sgn == 1 else reversed(self.data)
        return (self._decode(x) for x in it)
