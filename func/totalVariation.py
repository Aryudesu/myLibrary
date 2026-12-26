def variationComponents(A):
    """隣接差分の増加量・減少量の総和 (increase, decrease)。O(N)。
    空列・長さ1は (0,0)。イテレータも可。
    """
    it = iter(A)
    try:
        prev = next(it)
    except StopIteration:
        return 0, 0
    inc = dec = 0
    for a in it:
        d = a - prev
        if d > 0:
            inc += d
        else:
            dec -= d
        prev = a
    return inc, dec


def totalVariation(A):
    """隣接差の絶対値の総和。O(N)、補助領域 O(1)。"""
    inc, dec = variationComponents(A)
    return inc + dec
