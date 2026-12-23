from bisect import bisect_left, bisect_right


class GridSegmentUnion:
    """整数グリッド上の水平・垂直の閉区間の和集合を数える。

    座標の大きさに依存せず、追加 O(1)、集計 O(N log N)、空間 O(N)。
    同方向の重複・隣接区間はマージし、異なる方向の共通マスは1回だけ数える。
    集計結果は次の追加までキャッシュする。
    """

    def __init__(self):
        self._horizontal = []
        self._vertical = []
        self._counts = None

    def addHorizontal(self, y, l, r):
        """y 行の x=l..r を塗る（両端を含む）。"""
        if l > r:
            raise ValueError("invalid interval")
        self._horizontal.append((y, l, r))
        self._counts = None

    def addVertical(self, x, l, r):
        """x 列の y=l..r を塗る（両端を含む）。"""
        if l > r:
            raise ValueError("invalid interval")
        self._vertical.append((x, l, r))
        self._counts = None

    @staticmethod
    def _merge(segments):
        res = []
        for c, l, r in sorted(segments):
            if res and res[-1][0] == c and l <= res[-1][2] + 1:
                _, a, b = res[-1]
                res[-1] = (c, a, max(b, r))
            else:
                res.append((c, l, r))
        return res

    def _build(self):
        h = self._merge(self._horizontal)
        v = self._merge(self._vertical)
        nh = sum(r - l + 1 for _, l, r in h)
        nv = sum(r - l + 1 for _, l, r in v)

        if not h or not v:
            self._counts = nh, nv, 0
            return

        ys = sorted({y for y, _, _ in h})
        ids = {y: i + 1 for i, y in enumerate(ys)}
        n = len(ys)
        events = []
        # x=r+1 で削除。同一 x では更新が垂直線分のクエリより先。
        for y, l, r in h:
            i = ids[y]
            events.append((l, 0, i, 1))
            events.append((r + 1, 0, i, -1))
        for x, l, r in v:
            a = bisect_left(ys, l)
            b = bisect_right(ys, r)
            if a < b:
                events.append((x, 1, a, b))
        events.sort()

        bit = [0] * (n + 1)
        cross = 0
        for _, typ, a, b in events:
            if typ == 0:
                while a <= n:
                    bit[a] += b
                    a += a & -a
            else:
                while b:
                    cross += bit[b]
                    b -= b & -b
                while a:
                    cross -= bit[a]
                    a -= a & -a
        self._counts = nh, nv, cross

    def counts(self):
        """(横方向のマス数, 縦方向のマス数, 共通マス数)。"""
        if self._counts is None:
            self._build()
        return self._counts

    def countCovered(self):
        """少なくとも1回塗られたマスの個数。"""
        h, v, p = self.counts()
        return h + v - p

    def countIntersections(self):
        """横・縦の両方で塗られた相異なるマスの個数。"""
        return self.counts()[2]
