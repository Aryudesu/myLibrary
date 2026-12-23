class SparseGrid:
    """巨大な整数グリッドの疎なセル管理。座標の範囲は指定不要。

    default と異なる値だけ保持し、行・列の両方から列挙できる。
    点の読み書きは平均 O(1)、空間は保持セル数に比例する。
    列挙順は未定義。列挙中の更新は不可。
    """

    def __init__(self, default=0):
        self.default = default
        self._rows = {}
        self._cols = {}
        self._size = 0

    def get(self, y, x):
        row = self._rows.get(y)
        return self.default if row is None else row.get(x, self.default)

    def set(self, y, x, value):
        if value == self.default:
            self.discard(y, x)
            return
        row = self._rows.setdefault(y, {})
        if x not in row:
            self._size += 1
        row[x] = value
        self._cols.setdefault(x, {})[y] = value

    def discard(self, y, x):
        """指定セルを初期値に戻す。保持されていた場合は True。"""
        row = self._rows.get(y)
        if row is None or x not in row:
            return False
        del row[x]
        if not row:
            del self._rows[y]
        col = self._cols[x]
        del col[y]
        if not col:
            del self._cols[x]
        self._size -= 1
        return True

    def rowItems(self, y):
        """行 y の保持セル (x, value) を列挙する。"""
        return iter(self._rows.get(y, {}).items())

    def columnItems(self, x):
        """列 x の保持セル (y, value) を列挙する。"""
        return iter(self._cols.get(x, {}).items())

    def items(self):
        """保持している全セル (y, x, value) を列挙する。"""
        for y, row in self._rows.items():
            for x, value in row.items():
                yield y, x, value

    def __getitem__(self, pos):
        return self.get(*pos)

    def __setitem__(self, pos, value):
        y, x = pos
        self.set(y, x, value)

    def __contains__(self, pos):
        y, x = pos
        return x in self._rows.get(y, {})

    def __len__(self):
        return self._size
