class DistinctBoundary:
    """重複なし区間 [l,r) の最大right[l]、最小left[r]。平均O(N)。"""
    def __init__(self,A):
        self.n=n=len(A)
        self.first={}
        self.last={}
        self.left=[0]*(n+1)
        self.right=[n]*(n+1)
        l=0
        for i,x in enumerate(A):
            self.first.setdefault(x,i)
            l=max(l,self.last.get(x,-1)+1)
            self.last[x]=i
            self.left[i+1]=l
        seen=set()
        r=0
        for l,x in enumerate(A):
            while r<n and A[r] not in seen:
                seen.add(A[r])
                r+=1
            self.right[l]=r
            seen.remove(x)
        self.prefixEnd=self.right[0]
        self.suffixStart=self.left[n]
        self._A=list(A)
    def countRemovals(self):
        """非空区間を削除し残りがすべて異なる区間数。"""
        r=self.suffixStart
        result=0
        for l in range(min(self.n,self.prefixEnd+1)):
            result+=self.n-max(r,l+1)+1
            r=max(r,self.last[self._A[l]]+1)
        return result
