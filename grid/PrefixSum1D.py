class PrefixSum:
    """1次元累積和ライブラリ"""
    def __init__(self, arr: list[int]):
        self.pref = [0]
        for x in arr:
            self.pref.append(self.pref[-1] + x)

    def sum(self, l: int, r: int) -> int:
        """[l, r)の累積和を計算します"""
        return self.pref[r] - self.pref[l]

    def allSum(self) -> int:
        """全ての和を計算します"""
        return self.pref[-1]
    
    def __getitem__(self, key):
        if isinstance(key, slice):
            if key.step not in (None, 1):
                raise ValueError('slice step must be 1')
            l, r, _ = key.indices(len(self.pref)-1)
            return self.pref[r] - self.pref[l] if l < r else 0
        return self.pref[key]

    def minPrefix(self, includeEmpty=True):
        """累積和の最小値。初期値0を含む（省略可）。O(N)。"""
        if includeEmpty:
            return min(self.pref)
        return min(self.pref[i] for i in range(1, len(self.pref)))

    def maxPrefix(self, includeEmpty=True):
        """累積和の最大値。初期値0を含む（省略可）。O(N)。"""
        if includeEmpty:
            return max(self.pref)
        return max(self.pref[i] for i in range(1, len(self.pref)))

    def windowSums(self,k):
        """長さkの区間和を列挙。"""
        n=len(self.pref)-1
        if not 1<=k<=n: raise ValueError("invalid window size")
        for l in range(n-k+1):
            yield self.sum(l,l+k)


if __name__ == "__main__":
    # === AWC0072 E
    N, M = map(int, input().split())
    S = list(map(int, input().split()))
    P = list(map(int, input().split()))
    data = [s < p for s, p in zip(S, P)]
    ps = PrefixSum(data)
    for _ in range(M):
        l, r = map(int, input().split())
        print("No" if ps[l-1:r-1] else "Yes")
