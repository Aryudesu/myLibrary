from bisect import bisect_left, bisect_right
from collections import Counter


class _IntervalBIT:
    def __init__(self, n):
        self.n = n
        self.data = [0] * (n + 1)

    def add(self, i, value):
        i += 1
        while i <= self.n:
            self.data[i] += value
            i += i & -i

    def sum(self, r):
        s = 0
        while r:
            s += self.data[r]
            r -= r & -r
        return s


class IntervalPairCounter:
    """数直線上の区間の非順序ペア数。重複区間も別の要素。
    l <= r。端点は比較可能な数値。各集計 O(N log N)、空間 O(N)。
    """

    def __init__(self, intervals=()):
        self.intervals = []
        for l, r in intervals:
            self.add(l, r)

    def add(self, l, r):
        """区間を追加 O(1)。"""
        if l > r:
            raise ValueError("invalid interval")
        self.intervals.append((l, r))

    def countIntersections(self, includeTouch=True):
        """共通部分を持つペア。False なら共通部分が正の長さを持つペア。"""
        I = self.intervals if includeTouch else [(l, r) for l, r in self.intervals if l < r]
        ends = sorted(r for l, r in I)
        n = len(I)
        bound = bisect_left if includeTouch else bisect_right
        return n * (n - 1) // 2 - sum(bound(ends, l) for l, r in I)

    def countContainments(self, strict=False):
        """一方が他方を包含する非順序ペア。
        strict=True は両端とも厳密に内側。同一区間は通常1ペア、strictでは0。
        """
        I = sorted(self.intervals, key=lambda p: (p[0], -p[1]))
        ends = sorted(set(r for l, r in I))
        ids = {r: i for i, r in enumerate(ends)}
        bit = _IntervalBIT(len(ends))
        ans = seen = 0
        if not strict:
            for l, r in I:
                i = ids[r]
                ans += seen - bit.sum(i)
                bit.add(i, 1)
                seen += 1
        else:
            # 左端が等しい区間同士は厳密包含にならない。
            start = 0
            while start < len(I):
                end = start + 1
                while end < len(I) and I[end][0] == I[start][0]:
                    end += 1
                for k in range(start, end):
                    ans += seen - bit.sum(ids[I[k][1]] + 1)
                for k in range(start, end):
                    bit.add(ids[I[k][1]], 1)
                    seen += 1
                start = end
        return ans

    def countEndpointXor(self, includeTouch=True):
        """長い区間の両端のちょうど一方だけが短い区間に含まれるペア。
        同じ長さならどちらを長い側としても同じ結果。
        False は短い区間の内部に厳密に入る場合のみ（接点を除く）。
        同一区間は0、点区間も可。
        """
        I = sorted(self.intervals, key=lambda p: p[1] - p[0])
        coords = sorted(set(x for pair in I for x in pair))
        ids = {x: i for i, x in enumerate(coords)}
        bit = _IntervalBIT(len(coords))
        same = Counter()
        ans = 0
        for l, r in I:
            li, ri = ids[l], ids[r]
            ans += bit.sum(li + 1) + bit.sum(ri + 1)
            if includeTouch:
                # 長さ順なので両端が入るのは同一区間だけ。
                ans -= 2 * same[l, r]
                same[l, r] += 1
                bit.add(li, 1)
                bit.add(ri + 1, -1)
            elif li + 1 < ri:
                bit.add(li + 1, 1)
                bit.add(ri, -1)
        return ans

    @staticmethod
    def countCircleIntersections(circles, includeTouch=True):
        """中心 (x,0)、半径 r >= 0 の円周の交差ペア数。
        circles は (x,r) の列。True は接円・同一円・点円も含む。
        False は 2 交点を持つ異なる円のみ（接円・同一円を除く）。
        """
        intervals = []
        for x, r in circles:
            if r < 0:
                raise ValueError("negative radius")
            intervals.append((x - r, x + r))
        ans = IntervalPairCounter(intervals).countEndpointXor(includeTouch)
        if includeTouch:
            ans += sum(c * (c - 1) // 2 for c in Counter(intervals).values())
        return ans
