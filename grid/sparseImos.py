from bisect import bisect_right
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
