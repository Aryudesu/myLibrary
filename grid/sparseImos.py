from bisect import bisect_left, bisect_right
from collections import defaultdict
from itertools import accumulate

class SparseImos:
    """半開区間加算・一点取得。build O(M log M)、get O(log M)。"""
    def __init__(self):
        self.diff = defaultdict(int)
        self.coords = None
    def add(self,l,r,x=1):
        if l>r: raise ValueError("invalid interval")
        if l==r: return
        self.diff[l]+=x
        self.diff[r]-=x
        self.coords=None
    def addClosed(self,l,r,x=1):
        if l>r: raise ValueError("invalid interval")
        self.add(l,r+1,x)
    def build(self):
        self.coords=sorted(k for k,v in self.diff.items() if v)
        self.values=list(accumulate(self.diff[k] for k in self.coords))
    def get(self,x):
        if self.coords is None: raise RuntimeError("build required")
        i=bisect_right(self.coords,x)-1
        return self.values[i] if i>=0 else 0
    __getitem__=get


class DynamicSparseImos:
    """座標圧縮 + BIT による区間加算・一点取得。
    coords は問い合わせ予定の全座標。加算区間の端点は未登録でも可。
    構築 O(M log M)、更新・取得 O(log M)、空間 O(M)。
    """
    def __init__(self, coords):
        self.coords = sorted(set(coords))
        self.ids = {x: i for i, x in enumerate(self.coords)}
        self.n = len(self.coords)
        self.data = [0] * (self.n + 1)

    def _add(self, i, x):
        i += 1
        while i <= self.n:
            self.data[i] += x
            i += i & -i

    def _rangeAdd(self, l, r, x):
        if l < r:
            self._add(l, x)
            self._add(r, -x)

    def add(self, l, r, x=1):
        """半開区間 [l,r) に加算。"""
        if l > r:
            raise ValueError("invalid interval")
        self._rangeAdd(bisect_left(self.coords, l), bisect_left(self.coords, r), x)

    def addClosed(self, l, r, x=1):
        """閉区間 [l,r] に加算。非整数座標にも対応。"""
        if l > r:
            raise ValueError("invalid interval")
        self._rangeAdd(bisect_left(self.coords, l), bisect_right(self.coords, r), x)

    def remove(self, l, r, x=1):
        self.add(l, r, -x)

    def removeClosed(self, l, r, x=1):
        self.addClosed(l, r, -x)

    def get(self, x):
        """構築時に登録済みの座標を取得。未登録は KeyError。"""
        i = self.ids[x] + 1
        s = 0
        while i:
            s += self.data[i]
            i -= i & -i
        return s

    __getitem__ = get

    def __len__(self):
        return self.n
