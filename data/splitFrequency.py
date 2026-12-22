from collections import Counter


class SplitFrequency:
    """固定配列を境界 p で [0,p) と [p,N) に分割し、左右の度数を管理。

    値は hashable、負数も可。構築 O(N)、境界を1つ動かす操作は O(1) 平均。
    countLeft/countRight も O(1) 平均。moveTo は移動距離に比例する。
    """
    def __init__(self, A, p=0):
        self._A = list(A)
        self._p = 0
        self._left = Counter()
        self._right = Counter(self._A)
        self.moveTo(p)

    @property
    def p(self):
        return self._p

    def __len__(self):
        return len(self._A)

    def countLeft(self, x):
        return self._left[x]

    def countRight(self, x):
        return self._right[x]

    def advance(self):
        """境界を右に1つ動かし、右から左へ移した値を返す。"""
        if self._p == len(self):
            raise IndexError("already at right end")
        x = self._A[self._p]
        self._right[x] -= 1
        if not self._right[x]:
            del self._right[x]
        self._left[x] += 1
        self._p += 1
        return x

    def retreat(self):
        """境界を左に1つ動かし、左から右へ移した値を返す。"""
        if self._p == 0:
            raise IndexError("already at left end")
        x = self._A[self._p-1]
        self._left[x] -= 1
        if not self._left[x]:
            del self._left[x]
        self._right[x] += 1
        self._p -= 1
        return x

    def moveTo(self, p):
        if not 0 <= p <= len(self):
            raise ValueError("invalid boundary")
        while self._p < p:
            self.advance()
        while self._p > p:
            self.retreat()
