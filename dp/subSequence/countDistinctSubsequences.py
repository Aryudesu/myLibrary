def countDistinctSubsequences(
    A: list[int], D: list[int], mod: int | None = 998244353
) -> int:
    """要素ごとの最小間隔を満たす相異なる空でない部分列の種類数。

    K = len(D), 0 <= A[i] < K, D[c] >= 1。
    次に要素 c を選ぶとき、直前の選択位置との差が D[c] 以上必要。
    最初の選択には制約なし。同じ要素列は一度だけ数える。
    mod=None なら厳密整数。剰余演算を定数時間とみなして O(N+K)。
    """
    if mod is not None and mod <= 0:
        raise ValueError("mod must be positive")
    if any(d < 1 for d in D):
        raise ValueError("spacing must be positive")
    N, K = len(A), len(D)
    dp = [0] * (N+1)
    dp[0] = 1 if mod is None else 1 % mod
    prev = [0] * K
    for i, a in enumerate(A, 1):
        if not 0 <= a < K:
            raise ValueError("element out of range")
        now = dp[max(0, i-D[a])]
        val = dp[i-1] + now - prev[a]
        dp[i] = val if mod is None else val % mod
        prev[a] = now
    result = dp[N]-1
    return result if mod is None else result % mod
