class ModPairCounter:
    """多重集合内の x+y ≡ R (mod K) となる位置のペア数。平均 O(1)。

    discard/remove は剰余ではなく、追加した値そのものを1個削除する。
    """

    def __init__(self, K, R=0, values=()):
        if K <= 0:
            raise ValueError("K must be positive")
        self.K, self.R = K, R % K
        self._freq = {}
        self._values = {}
        self._pairs = 0
        self._size = 0
        for x in values:
            self.add(x)

    def __len__(self):
        return self._size

    def count(self):
        return self._pairs

    def add(self, x):
        r = x % self.K
        self._pairs += self._freq.get((self.R - r) % self.K, 0)
        self._freq[r] = self._freq.get(r, 0) + 1
        self._values[x] = self._values.get(x, 0) + 1
        self._size += 1

    def discard(self, x):
        if not self._values.get(x, 0):
            return False
        r = x % self.K
        self._values[x] -= 1
        if not self._values[x]:
            del self._values[x]
        self._freq[r] -= 1
        if not self._freq[r]:
            del self._freq[r]
        self._pairs -= self._freq.get((self.R - r) % self.K, 0)
        self._size -= 1
        return True

    def remove(self, x):
        if not self.discard(x):
            raise KeyError(x)


def countModPairs(A, K, R=0):
    """静的なペア数。余りの出現回数だけを管理する。"""
    if K <= 0:
        raise ValueError("K must be positive")
    freq = {}
    result = 0
    for x in A:
        r = x % K
        result += freq.get((R - r) % K, 0)
        freq[r] = freq.get(r, 0) + 1
    return result
