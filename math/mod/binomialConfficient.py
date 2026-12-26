class BinomialCoefficient:
    def __init__(self, n: int, mod: int=998244353):
        self.mod = mod
        self.n = n
        self.inv_data = []
        self.data = []
        self.init_data()

    def init_data(self):
        tmp = 1
        for i in range(1, self.n + 1):
            self.data.append(tmp)
            tmp = (tmp * i) % self.mod
        self.data.append(tmp)
        tmp = pow(tmp, self.mod - 2, self.mod)
        for i in range(self.n):
            self.inv_data.append(tmp)
            tmp = (tmp * (self.n - i)) % self.mod
        self.inv_data.append(tmp)
        self.inv_data.reverse()

    def calc(self, n, k):
        if k < 0:
            return 0
        if n >= 0:
            if n < k:
                return 0
            return (((self.data[n] * self.inv_data[n-k]) % self.mod) * self.inv_data[k]) % self.mod
        if n < 0:
            return self.calc(k-n-1, k) if k % 2 == 0 else -self.calc(k-n-1, k)

    def calcLarge(self, n, k):
        """階乗表の範囲外でも、巨大な n と小さい k の二項係数を計算。"""
        return binomialLarge(n, k, self.mod)


def binomialLarge(n, k, mod=998244353):
    """非負整数 n の二項係数。素数 mod を仮定し、min(k,n-k) < mod。
    mod=None は厳密整数。n が mod 以上でも可。
    時間 O(min(k,n-k)+log mod)、補助領域 O(1)（固定精度 mod 時）。
    """
    if n < 0:
        raise ValueError("n must be nonnegative")
    if mod is not None and mod < 2:
        raise ValueError("mod must be prime >= 2, or None")
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    if mod is None:
        from math import comb
        return comb(n, k)
    if k >= mod:
        raise ValueError("require min(k,n-k) < mod")
    num = den = 1
    for i in range(1, k + 1):
        num = num * ((n - k + i) % mod) % mod
        den = den * i % mod
    return num * pow(den, -1, mod) % mod


def starsAndBars(total, parts, minimum=0, mod=998244353):
    """和 total の parts 個の整数解の個数（上限なし）。
    minimum は各変数の共通下限、または長さ parts の下限列。
    mod は binomialLarge と同じ条件。mod=None は厳密整数。
    parts=0 は total=0 のときのみ1。
    """
    if parts < 0:
        raise ValueError("negative number of parts")
    if mod is not None and mod < 2:
        raise ValueError("mod must be prime >= 2, or None")
    if isinstance(minimum, int):
        total -= minimum * parts
    else:
        lower = list(minimum)
        if len(lower) != parts:
            raise ValueError("wrong number of lower bounds")
        total -= sum(lower)
    if parts == 0:
        return int(total == 0)
    if total < 0:
        return 0
    return binomialLarge(total + parts - 1, parts - 1, mod)


if __name__ == "__main__":
    bc = BinomialCoefficient(100)
    for i in range(101):
        for j in range(i + 1):
            print(bc.calc(i, j), end=" ")
        print()
