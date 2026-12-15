def countPermutationCrossings(H, mod=998244353):
    """H[i] = #{j <= i+1 < P[j]} (1-indexed P) を満たす順列数。

    H は N-1 個の区切り（両端の0を含めない）。mod=None なら厳密整数。
    左から順に未確定の荷物と移動先を管理する。
    高さ h から +1, 0, -1 への遷移重みは 1, 2*h+1, h*h。
    固定 mod なら O(N) 時間、追加 O(1) 空間。
    """
    if mod is not None and mod <= 0:
        raise ValueError("mod must be positive")
    result = 1 if mod is None else 1 % mod
    h = 0
    from itertools import chain
    for x in chain(H, (0,)):
        if x < 0 or abs(x - h) > 1:
            return 0
        if x == h:
            result *= 2 * h + 1
        elif x == h - 1:
            result *= h * h
        if mod is not None:
            result %= mod
        h = x
    return result
