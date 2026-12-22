from collections import defaultdict


class DisjointWindowPairCounter:
    """重ならない2つの固定長区間の区間和の合計を数える。

    左区間長 k、右区間長 rightK（省略時 k）、間隔 gap 以上。
    左右は位置順なので、同じ長さの場合も二重に数えない。
    負の値・重複可。時間 O(N) 平均、空間 O(N)。
    """
    @staticmethod
    def count(A, k, target, rightK=None, gap=0):
        if rightK is None:
            rightK = k
        if k <= 0 or rightK <= 0 or gap < 0:
            raise ValueError("invalid window sizes or gap")
        pref = [0]
        for a in A:
            pref.append(pref[-1] + a)
        n = len(pref)-1
        freq = defaultdict(int)
        result = 0
        for r in range(k+gap, n-rightK+1):
            l = r-gap-k
            freq[pref[l+k]-pref[l]] += 1
            right = pref[r+rightK]-pref[r]
            result += freq.get(target-right, 0)
        return result
