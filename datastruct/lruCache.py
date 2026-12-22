from collections import OrderedDict


class LRUCache:
    """容量制限付きキャッシュ。最終アクセスが最古のキーを追い出す。

    capacity >= 1。キーは hashable。各操作 O(1) 平均、空間 O(capacity)。
    in / peek は使用順を更新しない。get のヒットは使用順を更新する。
    """
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data = OrderedDict()

    def __len__(self):
        return len(self._data)

    def __contains__(self, key):
        return key in self._data

    def peek(self, key, default=None):
        """使用順を変更せず値を返す。未登録なら default。"""
        return self._data.get(key, default)

    def get(self, key, default=None):
        """値を返し、ヒットした場合は最新に移動する。"""
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value=None):
        """追加・更新。追い出した (key, value) または None を返す。"""
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            return self._data.popitem(last=False)
        return None

    def access(self, key, value=None):
        """ヒットなら値を保持して最新へ、ミスなら value を追加する。

        (hit: bool, evicted: tuple または None) を返す。
        """
        if key in self._data:
            self._data.move_to_end(key)
            return True, None
        return False, self.put(key, value)

    def items(self):
        """古い順の (key, value) を列挙する。列挙中の変更は禁止。"""
        return iter(self._data.items())
