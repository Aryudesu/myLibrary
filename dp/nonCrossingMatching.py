class NonCrossingMatching:
    """円周順の頂点を交差しない弦で完全マッチングする区間DP。

    costs[i][j] (i<j): 接続費用（負数可）、None は接続禁止。
    下三角と対角成分は参照しない。空集合の費用0・通り数1。
    時間 O(N^3)、空間 O(N^2)。頂点番号は0-indexed。
    """
    def __init__(self, costs):
        self.costs = [list(row) for row in costs]
        self.n = len(self.costs)
        if any(len(row) != self.n for row in self.costs):
            raise ValueError("costs must be square")

    def solve(self, maximize=False, restore=False):
        """最小費用（maximize=True で最大費用）。不可能なら None。

        restore=True なら (費用, 接続した (i,j) のリスト)。
        不可能な場合は (None, []) を返す。
        """
        n, C = self.n, self.costs
        if n % 2:
            return (None, []) if restore else None
        dp = [[None] * (n+1) for _ in range(n+1)]
        split = [[-1] * (n+1) for _ in range(n+1)] if restore else None
        for i in range(n+1):
            dp[i][i] = 0
        for length in range(2, n+1, 2):
            for l in range(n-length+1):
                r = l+length
                best = None
                partner = -1
                for j in range(l+1, r, 2):
                    cost = C[l][j]
                    a, b = dp[l+1][j], dp[j+1][r]
                    if cost is None or a is None or b is None:
                        continue
                    x = cost+a+b
                    if best is None or (x > best if maximize else x < best):
                        best, partner = x, j
                dp[l][r] = best
                if restore:
                    split[l][r] = partner
        result = dp[0][n]
        if not restore:
            return result
        if result is None:
            return None, []
        pairs = []
        stack = [(0, n)]
        while stack:
            l, r = stack.pop()
            if l == r:
                continue
            j = split[l][r]
            pairs.append((l, j))
            stack.append((j+1, r))
            stack.append((l+1, j))
        return result, pairs

    def minCost(self):
        return self.solve()

    def maxCost(self):
        return self.solve(maximize=True)

    def count(self, mod=None):
        """費用に関係なく許可された完全マッチングを数える。"""
        if mod is not None and mod <= 0:
            raise ValueError("mod must be positive")
        n, C = self.n, self.costs
        if n % 2:
            return 0
        dp = [[0] * (n+1) for _ in range(n+1)]
        for i in range(n+1):
            dp[i][i] = 1 if mod is None else 1 % mod
        for length in range(2, n+1, 2):
            for l in range(n-length+1):
                r = l+length
                result = 0
                for j in range(l+1, r, 2):
                    if C[l][j] is not None:
                        result += dp[l+1][j] * dp[j+1][r]
                dp[l][r] = result if mod is None else result % mod
        return dp[0][n]
