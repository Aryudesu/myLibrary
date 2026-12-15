class BinaryMatrix:
    """0/1 行列。第 j 列を整数の第 j ビット（LSB = 0列目）に格納。

    入力は 0/1 の整数配列または '0'/'1' の文字列の列。
    rows は読み取り専用のタプルとして扱う。各演算は新しい行列を返す。
    """

    __slots__ = ("rows", "H", "W")

    def __init__(self, data):
        data = list(data)
        if not data or not len(data[0]):
            raise ValueError("matrix must be nonempty")
        w = len(data[0])
        rows = []
        for row in data:
            if len(row) != w or any(x not in (0, 1, "0", "1") for x in row):
                raise ValueError("expected rectangular binary matrix")
            s = row if isinstance(row, str) else "".join(str(int(x)) for x in row)
            rows.append(int(s[::-1], 2))
        self.rows = tuple(rows)
        self.H, self.W = len(rows), w

    @classmethod
    def fromBits(cls, rows, w):
        rows = tuple(rows)
        if not rows or w <= 0 or any(x < 0 or x.bit_length() > w for x in rows):
            raise ValueError("invalid bit rows or width")
        obj = cls.__new__(cls)
        obj.rows, obj.H, obj.W = rows, len(rows), w
        return obj

    @classmethod
    def zeros(cls, h, w):
        return cls.fromBits([0] * h, w)

    @classmethod
    def identity(cls, n):
        return cls.fromBits((1 << i for i in range(n)), n)

    def toList(self):
        return [[int(c) for c in s] for s in self._strings()]

    def _strings(self):
        return [format(row, "0{}b".format(self.W))[::-1] for row in self.rows]

    def __getitem__(self, i):
        return [int(c) for c in format(self.rows[i], "0{}b".format(self.W))[::-1]]

    def get(self, i, j):
        if not 0 <= j < self.W:
            raise IndexError(j)
        return (self.rows[i] >> j) & 1

    def transpose(self):
        cols = (int("".join(c)[::-1], 2) for c in zip(*self._strings()))
        return BinaryMatrix.fromBits(cols, self.H)

    def _cols(self, other):
        if self.W != other.H:
            raise ValueError("shape mismatch")
        return other.transpose().rows

    def matmulData(self, other):
        """通常の整数行列積を二次元リストで返す（単体利用可）。"""
        cols = self._cols(other)
        return [[(a & b).bit_count() for b in cols] for a in self.rows]

    def matmul(self, other):
        """通常の整数行列積。matrix_gpt.py の Matrix を返す。

        両ファイルを同じ import パスに配置するか、matmulData を利用する。
        """
        from matrix_gpt import Matrix
        return Matrix(self.matmulData(other))

    def __matmul__(self, other):
        return self.matmul(other)

    def booleanMatmul(self, other):
        """OR-AND 半環上の積。"""
        cols = self._cols(other)
        return BinaryMatrix.fromBits(
            (int("".join("1" if a & b else "0" for b in reversed(cols)), 2)
             for a in self.rows), other.W)

    def gf2Matmul(self, other):
        """XOR-AND（GF(2)）上の積。"""
        cols = self._cols(other)
        return BinaryMatrix.fromBits(
            (int("".join("1" if (a & b).bit_count() & 1 else "0"
                         for b in reversed(cols)), 2) for a in self.rows), other.W)

    def _pow(self, n, gf2):
        if self.H != self.W or n < 0:
            raise ValueError("expected square matrix and nonnegative exponent")
        if n == 0:
            return BinaryMatrix.identity(self.H)
        base = self
        res = None
        while n:
            if n & 1:
                res = base if res is None else (
                    res.gf2Matmul(base) if gf2 else res.booleanMatmul(base))
            n >>= 1
            if n:
                base = base.gf2Matmul(base) if gf2 else base.booleanMatmul(base)
        return BinaryMatrix.fromBits(res.rows, res.W)

    def booleanPow(self, n):
        return self._pow(n, False)

    def gf2Pow(self, n):
        return self._pow(n, True)

    def traceCube(self):
        """整数としての tr(A^3)。自己ループを含む場合も正しい。"""
        if self.H != self.W:
            raise ValueError("expected square matrix")
        cols = self.transpose().rows
        result = 0
        for s, col in zip(self._strings(), cols):
            for j, c in enumerate(s):
                if c == "1":
                    result += (self.rows[j] & col).bit_count()
        return result

    def countDirectedTriangles(self):
        """自己ループのない有向グラフの長さ3の有向閉路数。"""
        if self.H != self.W or any((a >> i) & 1 for i, a in enumerate(self.rows)):
            raise ValueError("expected square adjacency matrix without loops")
        return self.traceCube() // 3

    def rankGF2(self):
        """GF(2) 上の階数。整数 XOR による消去。"""
        basis = {}
        for x in self.rows:
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        return len(basis)

    def detGF2(self):
        if self.H != self.W:
            raise ValueError("expected square matrix")
        return int(self.rankGF2() == self.H)

    def inverseGF2(self):
        """GF(2) 上の逆行列。特異行列の場合 None。"""
        if self.H != self.W:
            raise ValueError("expected square matrix")
        n = self.H
        a = [x | (1 << (n + i)) for i, x in enumerate(self.rows)]
        for i in range(n):
            p = next((j for j in range(i, n) if (a[j] >> i) & 1), None)
            if p is None:
                return None
            a[i], a[p] = a[p], a[i]
            for j in range(n):
                if j != i and (a[j] >> i) & 1:
                    a[j] ^= a[i]
        return BinaryMatrix.fromBits((x >> n for x in a), n)
