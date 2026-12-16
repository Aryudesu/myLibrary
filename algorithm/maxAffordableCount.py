from bisect import bisect_right
from itertools import accumulate


class MaxAffordableCount:
    """非負コスト列の予算内最大選択個数。構築 O(N log N)、query O(log N)。"""

    def __init__(self, A):
        A = sorted(A)
        if A and A[0] < 0:
            raise ValueError("cost must be nonnegative")
        self.prefix = list(accumulate(A, initial=0))

    def query(self, K):
        if K < 0:
            raise ValueError("budget must be nonnegative")
        return bisect_right(self.prefix, K) - 1
