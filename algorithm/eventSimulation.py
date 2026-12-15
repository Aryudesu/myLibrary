from heapq import heappush, heappop
from itertools import count


class EventSimulation:
    """キーごとにイベントを1つ管理する時刻順キュー。

    schedule(key, time) で再予約、cancel(key) で取り消し。
    pop() は (time, key) を返し、now を進める。
    peekTime() は次の有効時刻（空なら None）。同時刻は登録順。
    過去への予約は禁止。古いイベントは遅延削除する。
    """

    def __init__(self, start=0):
        self.now = start
        self._heap = []
        self._active = {}
        self._seq = count()

    def __len__(self):
        return len(self._active)

    def schedule(self, key, time):
        if time < self.now:
            raise ValueError("cannot schedule in the past")
        seq = next(self._seq)
        self._active[key] = seq
        heappush(self._heap, (time, seq, key))

    def cancel(self, key):
        return self._active.pop(key, None) is not None

    def _clean(self):
        while self._heap and self._active.get(self._heap[0][2]) != self._heap[0][1]:
            heappop(self._heap)

    def peekTime(self):
        self._clean()
        return self._heap[0][0] if self._heap else None

    def pop(self):
        self._clean()
        if not self._heap:
            raise IndexError("empty event queue")
        time, seq, key = heappop(self._heap)
        del self._active[key]
        self.now = time
        return time, key
