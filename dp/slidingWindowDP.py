from collections import deque
from itertools import chain


class SlidingWindowDP:
    """単調キューで dp[i] = cost[i] + opt(dp[left[i]:i]) を計算。

    i は 1 から始まり dp[0] = initial。left[i] は単調非減少で
    0 <= left[i] <= i を満たすこと。opt は min/max。
    到達不能は None。各候補の追加・削除は高々1回で、全体 O(N)。
    """

    @staticmethod
    def iter_steps(steps, *, maximize=False, initial=0):
        """(左端, コスト) の iterable を受け取り、dp[0] から順に yield。

        半開区間 [left, i) が空、または全て到達不能なら dp[i] = None。
        キューのみを保持するため補助領域は最大有効区間幅に比例する。
        """
        q = deque([(0, initial)]) if initial is not None else deque()
        prev_left = 0
        yield initial
        for i, (left, cost) in enumerate(steps, 1):
            if not prev_left <= left <= i:
                raise ValueError("left must be non-decreasing and in [0, i]")
            prev_left = left
            while q and q[0][0] < left:
                q.popleft()
            value = q[0][1] + cost if q else None
            if value is not None:
                if maximize:
                    while q and q[-1][1] <= value:
                        q.pop()
                else:
                    while q and q[-1][1] >= value:
                        q.pop()
                q.append((i, value))
            yield value

    @classmethod
    def solve(cls, costs, left_bounds, *, maximize=False, initial=0) -> list:
        """任意の単調な左端を指定し、dp[0] を含む全 DP 値を返す。"""
        return list(cls.iter_steps(zip(left_bounds, costs, strict=True),
                                   maximize=maximize, initial=initial))

    @classmethod
    def iter_fixed(cls, costs, k: int, *, maximize=False, initial=0):
        """過去 k 個から遷移する DP 値（dp[0] を含む）を逐次生成。補助領域 O(k)。"""
        if k <= 0:
            raise ValueError("k must be positive")
        steps = ((max(0, i-k), cost) for i, cost in enumerate(costs, 1))
        return cls.iter_steps(steps, maximize=maximize, initial=initial)

    @classmethod
    def fixed_window(cls, costs, k: int, *, maximize=False, initial=0) -> list:
        """固定幅 DP の全 DP 値を返す。出力領域 O(N)。"""
        return list(cls.iter_fixed(costs, k, maximize=maximize, initial=initial))

    @classmethod
    def min_cover(cls, costs, k: int) -> int:
        """どの連続 k 要素にも選択点が1つ以上あるようにする最小選択コスト。

        仮想始点・終点のコストは0。入力をコピーせず O(k) の補助領域で計算。
        k が入力長より大きい場合は制約なし（負コストの選択も可）。
        """
        for value in cls.iter_fixed(chain(costs, (0,)), k):
            pass
        return value
