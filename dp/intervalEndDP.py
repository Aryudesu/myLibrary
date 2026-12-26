class IntervalEndDP:
    """左右の端から全要素を取り出す区間DP。O(N^2) 時間・O(N) 補助領域。
    左=0、右=1。最後の要素も左右のどちらかを選んだとする。
    """

    def __init__(self, A):
        self.A = list(A)

    def solve(self, transition, maximize=False):
        """隣接する取り出し間の費用の最小/最大値。不能なら None。
        transition(prev, cur, prevSide, curSide) -> 費用、不能なら None。
        費用は取り出す順に渡す（非対称・負費用も可）。初回費用は0。
        """
        A = self.A
        n = len(A)
        if n == 0:
            return 0
        left = [0] * n
        right = [0] * n
        better = max if maximize else min
        for k in range(2, n + 1):
            for l in range(n - k + 1):
                r = l + k - 1
                # [l,r] の先頭（取り出す側）を新たに付ける。
                vl = vr = None
                for cost, cur, side in ((left[l+1], A[l+1], 0),
                                        (right[l+1], A[r], 1)):
                    if cost is not None:
                        extra = transition(A[l], cur, 0, side)
                        if extra is not None:
                            v = cost + extra
                            vl = v if vl is None else better(vl, v)
                for cost, cur, side in ((left[l], A[l], 0),
                                        (right[l], A[r-1], 1)):
                    if cost is not None:
                        extra = transition(A[r], cur, 1, side)
                        if extra is not None:
                            v = cost + extra
                            vr = v if vr is None else better(vr, v)
                left[l], right[l] = vl, vr
        if left[0] is None:
            return right[0]
        if right[0] is None:
            return left[0]
        return better(left[0], right[0])

    def minSwitches(self, L=0, R=float("inf")):
        """L <= |連続して取り出す値の差| <= R で左右の切替回数最小。
        不能時 -1。隣接条件を前計算した高速版。R=None は上限なし。
        """
        if R is None:
            R = float("inf")
        if L < 0 or R < L:
            raise ValueError("require 0 <= L <= R")
        A = self.A
        n = len(A)
        if n <= 1:
            return 0
        inf = n + 1
        left = [0] * n
        right = [0] * n
        ok = [L <= abs(A[i] - A[i+1]) <= R for i in range(n-1)]
        for k in range(2, n + 1):
            for l in range(n-k+1):
                r = l+k-1
                vl = left[l+1] if ok[l] else inf
                vr = right[l] if ok[r-1] else inf
                if L <= abs(A[l]-A[r]) <= R:
                    v = right[l+1] + 1
                    if v < vl:
                        vl = v
                    v = left[l] + 1
                    if v < vr:
                        vr = v
                left[l] = vl
                right[l] = vr
        result = min(left[0], right[0])
        return result if result < inf else -1
