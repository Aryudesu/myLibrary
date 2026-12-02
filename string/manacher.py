class Manacher:
    """文字列・数列の回文半径を O(N) で構築する（0-indexed）。"""

    def __init__(self, A):
        self.N = n = len(A)
        self.odd = odd = [0] * n
        self.even = even = [0] * n
        l, r = 0, -1
        for i in range(n):
            k = 1 if i > r else min(odd[l+r-i], r-i+1)
            while i-k >= 0 and i+k < n and A[i-k] == A[i+k]:
                k += 1
            odd[i] = k
            if i+k-1 > r:
                l, r = i-k+1, i+k-1
        l, r = 0, -1
        for i in range(n):
            k = 0 if i > r else min(even[l+r-i+1], r-i+1)
            while i-k-1 >= 0 and i+k < n and A[i-k-1] == A[i+k]:
                k += 1
            even[i] = k
            if i+k-1 > r:
                l, r = i-k, i+k-1

    def odd_radius(self, i: int) -> int:
        """中心 i を含む半径 k（回文長 2*k-1）。"""
        return self.odd[i]

    def even_radius(self, i: int) -> int:
        """i の直前を中心とする半径 k（回文長 2*k）。"""
        return self.even[i]

    def judge(self, l: int, r: int) -> bool:
        """半開区間 [l, r) の回文判定 O(1)。空区間も True。"""
        if not 0 <= l <= r <= self.N:
            raise ValueError("invalid interval")
        length = r-l
        if length == 0:
            return True
        i = (l+r)//2
        if length & 1:
            return self.odd[i] >= length//2+1
        return self.even[i] >= length//2

    def longest_palindrome(self) -> tuple[int, int]:
        """最長回文の半開区間。同長なら左端最小。O(N)。"""
        best = (0, 0)
        for i in range(self.N):
            for l, r in ((i-self.odd[i]+1, i+self.odd[i]),
                         (i-self.even[i], i+self.even[i])):
                if r-l > best[1]-best[0] or (r-l == best[1]-best[0] and l < best[0]):
                    best = (l, r)
        return best

    def count_palindromes(self) -> int:
        """空でない回文連続区間の個数（位置で区別）。O(N)。"""
        return sum(self.odd) + sum(self.even)
