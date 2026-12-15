class PaddedGrid:
    """番兵付きグリッド。g.data はパディング済み配列。
    get/set は元のグリッドの 0-indexed 座標を使用する。
    pad は不変値を想定（例えば 0, '#', INF）。
    """

    def __init__(self, data, pad=0, border=1):
        data = [list(row) for row in data]
        if not data or not data[0] or border < 0:
            raise ValueError("invalid grid or border")
        self.H, self.W = len(data), len(data[0])
        if any(len(row) != self.W for row in data):
            raise ValueError("ragged grid")
        self.border = border
        w = self.W + 2 * border
        self.data = (
            [[pad] * w for _ in range(border)]
            + [[pad] * border + row + [pad] * border for row in data]
            + [[pad] * w for _ in range(border)]
        )

    def get(self, i, j):
        if not (0 <= i < self.H and 0 <= j < self.W):
            raise IndexError((i, j))
        return self.data[i + self.border][j + self.border]

    def set(self, i, j, value):
        if not (0 <= i < self.H and 0 <= j < self.W):
            raise IndexError((i, j))
        self.data[i + self.border][j + self.border] = value

    def inner(self):
        b = self.border
        return [row[b:b + self.W] for row in self.data[b:b + self.H]]
