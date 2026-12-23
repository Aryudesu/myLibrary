from bisect import bisect_left, bisect_right


class GridRangeCounter:
    """疎な整数グリッド上の静的な矩形内点数・重み和（オフライン）。

    点と閉矩形クエリを登録し、solve() で登録順に全クエリに回答する。
    同じ座標への点の追加は別々に数える。重みのデフォルトは1。
    追加 O(1)、集計 O((N+Q) log(N+Q))、空間 O(N+Q)。
    """

    def __init__(self):
        self._points = []
        self._queries = []

    def addPoint(self, y, x, weight=1):
        self._points.append((x, y, weight))

    def addQuery(self, y1, x1, y2, x2):
        """閉矩形のクエリを登録し、0-indexed のクエリ番号を返す。"""
        if y1 > y2 or x1 > x2:
            raise ValueError("invalid rectangle")
        i = len(self._queries)
        self._queries.append((y1, x1, y2, x2))
        return i

    def solve(self):
        result = [0] * len(self._queries)
        if not self._points or not self._queries:
            return result
        ys = sorted({y for _, y, _ in self._points})
        ids = {y: i + 1 for i, y in enumerate(ys)}
        n = len(ys)
        bit = [0] * (n + 1)
        points = sorted(self._points)
        events = []
        for i, (y1, x1, y2, x2) in enumerate(self._queries):
            a, b = bisect_left(ys, y1), bisect_right(ys, y2)
            if a < b:
                events.append((x1 - 1, a, b, i, -1))
                events.append((x2, a, b, i, 1))
        events.sort()

        p = 0
        for x, a, b, i, sign in events:
            while p < len(points) and points[p][0] <= x:
                _, y, w = points[p]
                j = ids[y]
                while j <= n:
                    bit[j] += w
                    j += j & -j
                p += 1
            s = 0
            while b:
                s += bit[b]
                b -= b & -b
            while a:
                s -= bit[a]
                a -= a & -a
            result[i] += sign * s
        return result
