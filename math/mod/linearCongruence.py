from math import gcd

class LinearCongruence:
    """a*x ≡ b (mod m), m>0。解は residue mod period。"""
    def __init__(self,a,b,m):
        if m<=0: raise ValueError("m must be positive")
        g=gcd(a,m)
        self.residue=self.period=None
        if b%g==0:
            self.period=m//g
            self.residue=0 if self.period==1 else (b//g*pow(a//g,-1,self.period))%self.period
    def solve(self):
        return None if self.period is None else (self.residue,self.period)
    def count(self,l,r):
        """整数の半開区間 [l,r) 内の解数。"""
        if l>r: raise ValueError("invalid interval")
        if self.period is None: return 0
        a,m=self.residue,self.period
        return (r-1-a)//m-(l-1-a)//m
    def first(self,l,r):
        return l+(self.residue-l)%self.period if self.count(l,r) else None
    def last(self,l,r):
        return r-1-(r-1-self.residue)%self.period if self.count(l,r) else None
