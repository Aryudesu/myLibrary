class Matrix:
    """競プロ向けの行列クラス"""

    __slots__ = ("data", "H", "W")

    def __init__(self, data: list[list[int]]):
        assert data and data[0]
        w = len(data[0])
        assert all(len(row) == w for row in data)
        self.data = [row[:] for row in data]
        self.H = len(data)
        self.W = w

    @staticmethod
    def zeros(h: int, w: int) -> "Matrix":
        return Matrix([[0] * w for _ in range(h)])

    @staticmethod
    def identity(n: int) -> "Matrix":
        res = [[0] * n for _ in range(n)]
        for i in range(n):
            res[i][i] = 1
        return Matrix(res)

    def copy(self) -> "Matrix":
        return Matrix(self.data)

    def __getitem__(self, i: int) -> list[int]:
        return self.data[i]

    def __repr__(self) -> str:
        return "\n".join(map(str, self.data))

    def transpose(self) -> "Matrix":
        return Matrix([list(col) for col in zip(*self.data)])

    def __add__(self, other: "Matrix") -> "Matrix":
        assert self.H == other.H and self.W == other.W
        return Matrix([
            [self.data[i][j] + other.data[i][j] for j in range(self.W)]
            for i in range(self.H)
        ])

    def __sub__(self, other: "Matrix") -> "Matrix":
        assert self.H == other.H and self.W == other.W
        return Matrix([
            [self.data[i][j] - other.data[i][j] for j in range(self.W)]
            for i in range(self.H)
        ])

    def hadamard(self, other: "Matrix") -> "Matrix":
        assert self.H == other.H and self.W == other.W
        return Matrix([
            [self.data[i][j] * other.data[i][j] for j in range(self.W)]
            for i in range(self.H)
        ])

    @staticmethod
    def _from_owned(data):
        """内部で生成した配列の所有権を受け取る。"""
        obj = Matrix.__new__(Matrix)
        obj.data = data
        obj.H = len(data)
        obj.W = len(data[0])
        return obj

    def __matmul__(self, other: "Matrix") -> "Matrix":
        assert self.W == other.H
        cols = list(zip(*other.data))
        w = self.W
        res = []
        for row in self.data:
            out = []
            for col in cols:
                s = 0
                for k in range(w):
                    s += row[k] * col[k]
                out.append(s)
            res.append(out)
        return Matrix._from_owned(res)

    def matmulMod(self, other: "Matrix", mod: int) -> "Matrix":
        assert self.W == other.H and mod > 0
        cols = list(zip(*other.data))
        w = self.W
        res = []
        for row in self.data:
            out = []
            for col in cols:
                s = 0
                for k in range(w):
                    s += row[k] * col[k]
                out.append(s % mod)
            res.append(out)
        return Matrix._from_owned(res)

    def __pow__(self, n: int) -> "Matrix":
        assert self.H == self.W and n >= 0
        if n == 0:
            return Matrix.identity(self.H)
        res = None
        base = self
        while n:
            if n & 1:
                res = base if res is None else res @ base
            n >>= 1
            if n:
                base = base @ base
        return res.copy() if res is self else res

    def modPow(self, n: int, mod: int) -> "Matrix":
        assert self.H == self.W and n >= 0 and mod > 0
        if n == 0:
            return Matrix._from_owned([
                [int(i == j) % mod for j in range(self.W)]
                for i in range(self.H)
            ])
        res = None
        base = Matrix._from_owned([[x % mod for x in row] for row in self.data])
        while n:
            if n & 1:
                res = base if res is None else res.matmulMod(base, mod)
            n >>= 1
            if n:
                base = base.matmulMod(base, mod)
        return res

    def det(self):
        """整数行列は Bareiss 法で厳密計算。その他は通常の消去法。"""
        assert self.H == self.W
        a = [row[:] for row in self.data]
        n = self.H
        if all(isinstance(x, int) for row in a for x in row):
            sign = prev = 1
            for i in range(n - 1):
                p = next((j for j in range(i, n) if a[j][i]), None)
                if p is None:
                    return 0
                if p != i:
                    a[i], a[p] = a[p], a[i]
                    sign = -sign
                v = a[i][i]
                for j in range(i + 1, n):
                    for k in range(i + 1, n):
                        a[j][k] = (v * a[j][k] - a[j][i] * a[i][k]) // prev
                    a[j][i] = 0
                prev = v
            return sign * a[-1][-1]

        result = 1
        for i in range(n):
            p = max(range(i, n), key=lambda j: abs(a[j][i]))
            if a[p][i] == 0:
                return 0
            if p != i:
                a[i], a[p] = a[p], a[i]
                result = -result
            v = a[i][i]
            result *= v
            for j in range(i + 1, n):
                f = a[j][i] / v
                for k in range(i + 1, n):
                    a[j][k] -= a[i][k] * f
                a[j][i] = 0
        return result

    def detMod(self, mod: int) -> int:
        """素数 mod 上の行列式。mod の素数性は呼び出し側で保証。"""
        assert self.H == self.W and mod > 1
        a = [[x % mod for x in row] for row in self.data]
        n = self.H
        result = 1
        for i in range(n):
            p = next((j for j in range(i, n) if a[j][i]), None)
            if p is None:
                return 0
            if p != i:
                a[i], a[p] = a[p], a[i]
                result = -result
            v = a[i][i]
            result = result * v % mod
            inv = pow(v, -1, mod)
            for j in range(i + 1, n):
                f = a[j][i] * inv % mod
                for k in range(i + 1, n):
                    a[j][k] = (a[j][k] - f * a[i][k]) % mod
                a[j][i] = 0
        return result % mod


if __name__ == "__main__":
    # 元の使用例（標準入力は直接実行時のみ）
    S = input()
    L = len(S)
    N = int(S)
    MOD = 998244353
    data = [[10**L, N], [0, 1]]
    lg = Matrix(data)
    lg2 = lg.modPow(N, MOD)
    print(lg2.data[0][1])
