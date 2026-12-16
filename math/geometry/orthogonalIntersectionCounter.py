from bisect import bisect_left, bisect_right


class OrthogonalIntersectionCounter:
    """水平線分と垂直線分の交差ペア数。重複線分も別扱い。"""

    def __init__(self):
        self.horizontal = []
        self.vertical = []

    def addHorizontal(self, x1, x2, y):
        self.horizontal.append((min(x1, x2), max(x1, x2), y))

    def addVertical(self, x, y1, y2):
        self.vertical.append((x, min(y1, y2), max(y1, y2)))

    def count(self, includeEndpoints=False):
        """端点を両方含むか両方除くかを指定。O(M log M)、M は全線分数。"""
        ys = sorted({y for l, r, y in self.horizontal if includeEndpoints or l < r})
        ids = {y: i+1 for i, y in enumerate(ys)}
        n = len(ys)
        bit = [0] * (n+1)
        events = []
        start, end = (0, 2) if includeEndpoints else (2, 0)
        for l, r, y in self.horizontal:
            if not includeEndpoints and l == r:
                continue
            i = ids[y]
            events.append((l, start, i, 1))
            events.append((r, end, i, -1))
        for x, l, r in self.vertical:
            if not includeEndpoints and l == r:
                continue
            a = bisect_left(ys, l) if includeEndpoints else bisect_right(ys, l)
            b = bisect_right(ys, r) if includeEndpoints else bisect_left(ys, r)
            if a < b:
                events.append((x, 1, a, b))
        events.sort()
        ans = 0
        for _, mode, i, v in events:
            if mode == 1:
                while v:
                    ans += bit[v]
                    v -= v & -v
                while i:
                    ans -= bit[i]
                    i -= i & -i
            else:
                while i <= n:
                    bit[i] += v
                    i += i & -i
        return ans
