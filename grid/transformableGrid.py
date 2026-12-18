class TransformableGrid:
    """長方形グリッドの遅延回転・反転・転置。

    元のグリッドをコピーし、原点と二つの座標軸だけを変換する。
    構築・to_list は O(HW)、変換・get/set・shape は O(1)。
    座標は現在の見た目で 0-indexed。空・不揃いのグリッドは対象外。
    """

    def __init__(self, data):
        self._data = [list(row) for row in data]
        if not self._data or not self._data[0]:
            raise ValueError("empty grid")
        self.H = len(self._data)
        self.W = len(self._data[0])
        if any(len(row) != self.W for row in self._data):
            raise ValueError("ragged grid")
        self._origin = (0, 0)
        self._row = (1, 0)
        self._col = (0, 1)

    def shape(self) -> tuple[int, int]:
        return self.H, self.W

    def transpose(self) -> None:
        self.H, self.W = self.W, self.H
        self._row, self._col = self._col, self._row

    def flipHorizontal(self) -> None:
        """左右反転。"""
        x, y = self._origin
        dx, dy = self._col
        self._origin = (x + (self.W - 1) * dx, y + (self.W - 1) * dy)
        self._col = (-dx, -dy)

    def flipVertical(self) -> None:
        """上下反転。"""
        x, y = self._origin
        dx, dy = self._row
        self._origin = (x + (self.H - 1) * dx, y + (self.H - 1) * dy)
        self._row = (-dx, -dy)

    def rotateRight(self) -> None:
        """時計回りに90度回転。"""
        self.transpose()
        self.flipHorizontal()

    def rotateLeft(self) -> None:
        """反時計回りに90度回転。"""
        self.transpose()
        self.flipVertical()

    def _index(self, r: int, c: int) -> tuple[int, int]:
        if not (0 <= r < self.H and 0 <= c < self.W):
            raise IndexError((r, c))
        x, y = self._origin
        rx, ry = self._row
        cx, cy = self._col
        return x + r*rx + c*cx, y + r*ry + c*cy

    def get(self, r: int, c: int):
        x, y = self._index(r, c)
        return self._data[x][y]

    def set(self, r: int, c: int, value) -> None:
        x, y = self._index(r, c)
        self._data[x][y] = value

    def __getitem__(self, key):
        return self.get(*key)

    def __setitem__(self, key, value):
        self.set(*key, value)

    def to_list(self) -> list:
        return [[self.get(r, c) for c in range(self.W)] for r in range(self.H)]
