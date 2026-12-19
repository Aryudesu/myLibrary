from math import gcd, isqrt


def floorQuadraticSurdSum(n: int, a: int, b: int = 0, c: int = 1) -> int:
    """sum_{i=1}^n floor(i * (sqrt(a) + b) / c) を厳密に計算する。

    n >= 0, a >= 0, b は任意の整数, c > 0。
    平方数・負の傾きにも対応。浮動小数点演算は使わない。
    O(log(n+1)) 回の整数演算、補助領域 O(1) 個の整数。
    任意精度整数のビット演算コストは別途必要。
    """
    if n < 0 or a < 0 or c <= 0:
        raise ValueError("n >= 0, a >= 0, c > 0 required")
    if n == 0:
        return 0

    r = isqrt(a)
    if r * r == a:
        # 有理数の場合も同じ相反公式を使う。
        # j/(alpha-q) が整数となる j について +1 の補正が必要。
        p = r + b
        g = gcd(p, c)
        result, sign = 0, 1
        while n:
            q, p = divmod(p, c)
            k = n * p // c
            result += sign * (q * n * (n + 1) // 2 + n * k)
            if k == 0:
                break
            result += sign * (k // (p // g))
            p, c = c, p
            n = k
            sign = -sign
        return result

    # (a-b*b) が c で割り切れる形に変換する（必要な場合のみ）。
    # (sqrt(a)+b)/c = (sqrt(a*c*c)+b*c)/(c*c)
    if (a - b * b) % c:
        a, b, c = a * c * c, b * c, c * c
        r = isqrt(a)

    result, sign = 0, 1
    while n:
        # c が負になる場合、sqrt(a) の切り上げを使う。
        neg = c < 0
        q = (r + b + neg) // c
        b = q * c - b
        k = (isqrt(a * n * n) - b * n + neg) // c

        # F(n, alpha) = q*n*(n+1)/2 + n*k - F(k, 1/(alpha-q))
        # alpha-q は無理数なので境界の等号は生じない。
        result += sign * (q * n * (n + 1) // 2 + n * k)
        c = (a - b * b) // c
        n = k
        sign = -sign

    return result


def floorSqrtSum(n: int, a: int) -> int:
    """sum_{i=1}^n floor(i * sqrt(a))。n, a >= 0。"""
    return floorQuadraticSurdSum(n, a)


def floorSqrtRangeSum(l: int, r: int, a: int) -> int:
    """sum_{i=l}^r floor(i * sqrt(a))。閉区間、0 <= l <= r, a >= 0。"""
    if not 0 <= l <= r:
        raise ValueError("0 <= l <= r required")
    return floorSqrtSum(r, a) - floorSqrtSum(max(0, l - 1), a)
