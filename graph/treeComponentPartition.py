class TreeComponentPartition:
    """木の辺を切り、全連結成分の頂点重みの和を k にする方法の個数。

    graph: 0-indexed の無向木の隣接リスト（非空）。
    A: 非負整数の頂点重み。k: 非負整数。mod=None なら厳密整数。
    solve(root=0): 切断する辺集合の個数。
    非再帰。時間 O(N*(k+1)^2)、空間 O(N*(k+1))。
    k=2 専用遷移あり。計算量は整数演算を単位としたもの。
    """
    def __init__(self, graph, A, k=2, mod=998244353):
        self.graph = graph
        self.A = list(A)
        self.k = k
        self.mod = mod
        if not graph or len(graph) != len(self.A):
            raise ValueError("invalid graph or weights")
        if k < 0 or any(a < 0 for a in self.A):
            raise ValueError("weights and k must be nonnegative")
        if mod is not None and mod <= 0:
            raise ValueError("mod must be positive")

    def solve(self, root=0):
        g, A, k, mod = self.graph, self.A, self.k, self.mod
        n = len(g)
        if not 0 <= root < n:
            raise IndexError(root)
        parent = [-2] * n
        parent[root] = -1
        order = [root]
        for v in order:
            for u in g[v]:
                if not 0 <= u < n:
                    raise ValueError("invalid vertex")
                if u == parent[v]:
                    continue
                if parent[u] != -2:
                    raise ValueError("graph must be a tree")
                parent[u] = v
                order.append(u)
        if len(order) != n or sum(map(len, g)) != 2 * (n - 1):
            raise ValueError("graph must be a connected undirected tree")

        total = sum(A)
        if k == 0:
            if total:
                return 0
            return 1 << (n-1) if mod is None else pow(2, n-1, mod)
        if total == 0 or total % k or any(a > k for a in A):
            return 0

        one = 1 if mod is None else 1 % mod
        dp = []
        for a in A:
            row = [0] * (k+1)
            row[a] = one
            dp.append(row)

        if k == 2:
            for v in reversed(order[1:]):
                p = parent[v]
                a0, a1, a2 = dp[p]
                b0, b1, b2 = dp[v]
                s = b0 + b2
                row = [a0*s, a1*s+a0*b1, a2*s+a1*b1+a0*b2]
                dp[p] = row if mod is None else [x % mod for x in row]
                dp[v] = None
        else:
            for v in reversed(order[1:]):
                p = parent[v]
                a, b = dp[p], dp[v]
                # 切断: 子の未完成成分の和が k の場合のみ可能。
                row = [x * b[k] for x in a]
                # 接続: 未完成成分の和を加算。
                for i, x in enumerate(a):
                    if x:
                        for j in range(k-i+1):
                            row[i+j] += x * b[j]
                dp[p] = row if mod is None else [x % mod for x in row]
                dp[v] = None
        return dp[root][k]
