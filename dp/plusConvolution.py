def _plusConvolution(A,B,K,minimum):
    if K is not None and K<0: raise ValueError("invalid K")
    if not A or not B: return []
    n=len(A)+len(B)-1
    if K is not None: n=min(n,K+1)
    inf=float("inf") if minimum else -float("inf")
    result=[inf]*n
    better=min if minimum else max
    for i,a in enumerate(A[:n]):
        if a==inf: continue
        for j in range(min(len(B),n-i)):
            if B[j]!=inf: result[i+j]=better(result[i+j],a+B[j])
    return result

def minPlusConvolution(A,B,K=None):
    """min(A[i]+B[j]), i+j=k。Kは最大添字。O(len(A)*len(B))。"""
    return _plusConvolution(A,B,K,True)

def maxPlusConvolution(A,B,K=None):
    """最大化版。到達不能は -inf（最小化版は +inf）。"""
    return _plusConvolution(A,B,K,False)
