class PrefixMinSegTree:
    """点更新、区間和・最小累積和（空接頭辞を含む）。半開区間。"""
    @staticmethod
    def op(a,b):
        return a[0]+b[0],min(a[1],a[0]+b[1])
    def __init__(self,A):
        self.n=len(A)
        self.size=1<<max(0,(self.n-1).bit_length()) if self.n else 1
        self.data=[(0,0)]*(2*self.size)
        for i,x in enumerate(A): self.data[self.size+i]=(x,min(0,x))
        for i in range(self.size-1,0,-1): self.data[i]=self.op(self.data[2*i],self.data[2*i+1])
    def set(self,i,x):
        if not 0<=i<self.n: raise IndexError(i)
        i+=self.size
        self.data[i]=(x,min(0,x))
        while i>1:
            i//=2
            self.data[i]=self.op(self.data[2*i],self.data[2*i+1])
    def prod(self,l,r):
        if not 0<=l<=r<=self.n: raise ValueError("invalid interval")
        l+=self.size
        r+=self.size
        a=b=(0,0)
        while l<r:
            if l&1:
                a=self.op(a,self.data[l])
                l+=1
            if r&1:
                r-=1
                b=self.op(self.data[r],b)
            l//=2
            r//=2
        return self.op(a,b)
    def allProd(self): return self.data[1]
    def sum(self,l,r): return self.prod(l,r)[0]
    def prefixMin(self,l,r): return self.prod(l,r)[1]
