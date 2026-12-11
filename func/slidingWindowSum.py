def slidingWindowSum(A,k):
    """固定長kの区間和を列挙。O(N)、追加空間O(1)。"""
    if not 1<=k<=len(A): raise ValueError("invalid window size")
    sm=sum(A[i] for i in range(k))
    yield sm
    for i in range(k,len(A)):
        sm+=A[i]-A[i-k]
        yield sm
