class GridRectangleUnion:
    """整数グリッド上の閉矩形の和集合に含まれるマス数。

    addRectangle(y1,x1,y2,x2) で追加し countCovered() で一括集計。
    追加 O(1)、集計 O(N log N)、空間 O(N)。座標の大きさに依存しない。
    内部で半開矩形に変換し、掃き出し法と被覆長セグメント木を使う。
    """

    def __init__(self):
        self._rectangles = []
        self._answer = None

    def addRectangle(self, y1, x1, y2, x2):
        """y1..y2 行、x1..x2 列を塗る（両端を含む）。"""
        if y1 > y2 or x1 > x2:
            raise ValueError("invalid rectangle")
        self._rectangles.append((y1, x1, y2 + 1, x2 + 1))
        self._answer = None

    def countCovered(self):
        if self._answer is not None:
            return self._answer
        if not self._rectangles:
            self._answer = 0
            return 0

        ys = sorted({y for a, _, b, _ in self._rectangles for y in (a, b)})
        ids = {y: i for i, y in enumerate(ys)}
        events = []
        for y1, x1, y2, x2 in self._rectangles:
            a, b = ids[y1], ids[y2]
            events.append((x1, a, b, 1))
            events.append((x2, a, b, -1))
        events.sort()

        n = len(ys) - 1
        cover = [0] * (4 * n)
        length = [0] * (4 * n)

        def update(k, l, r, a, b, delta):
            if a <= l and r <= b:
                cover[k] += delta
            else:
                m = (l + r) // 2
                if a < m:
                    update(k * 2, l, m, a, b, delta)
                if m < b:
                    update(k * 2 + 1, m, r, a, b, delta)

            if cover[k] > 0:
                length[k] = ys[r] - ys[l]
            elif r - l == 1:
                length[k] = 0
            else:
                length[k] = length[k * 2] + length[k * 2 + 1]

        answer = 0
        prev = events[0][0]
        for x, a, b, delta in events:
            answer += (x - prev) * length[1]
            update(1, 0, n, a, b, delta)
            prev = x
        self._answer = answer
        return answer
