class AlternatingThresholdSubsequence:
    """段差が交互に上り・下りとなる部分列の判定・倍率最大化。
    B[j] > 0、j番目の必要段差 B[j]*X。firstUp=False なら下りから。
    判定 O(N)、復元 O(N)、倍率最大化 O(N log(高さ範囲+2))。
    """

    def __init__(self, A, B, firstUp=True):
        self.A = list(A)
        self.B = list(B)
        self.firstUp = bool(firstUp)
        if not self.B or any(b <= 0 for b in self.B):
            raise ValueError("B must be nonempty and positive")

    def _scan(self, X, restore):
        if X < 0:
            raise ValueError("X must be nonnegative")
        A, B = self.A, self.B
        if len(A) <= len(B):
            return None if restore else False
        best = A[0]
        path = [0] if restore else None
        j = 0
        up = self.firstUp
        m = len(B)
        need = B[0] * X
        for i in range(1, len(A)):
            a = A[i]
            d = a - best if up else best - a
            if d < 0:
                best = a
                if restore:
                    path[-1] = i
            elif d >= need:
                j += 1
                if restore:
                    path.append(i)
                if j == m:
                    return path if restore else True
                best = a
                up = not up
                need = B[j] * X
        return None if restore else False

    def isFeasible(self, X):
        """指定倍率で選択可能か。X=0 は等値も可。補助領域 O(1)。"""
        return self._scan(X, False)

    def find(self, X):
        """条件を満たす0-indexedの添字列、または None。空間 O(K)。"""
        return self._scan(X, True)

    def maxMultiplier(self):
        """可能な正整数倍率の最大値。正整数が不可能なら0。"""
        if len(self.A) <= len(self.B):
            return 0
        lo = 0
        hi = (max(self.A) - min(self.A)) // max(self.B) + 1
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if self.isFeasible(mid):
                lo = mid
            else:
                hi = mid
        return lo
