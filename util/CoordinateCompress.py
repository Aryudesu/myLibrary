from bisect import bisect_left, bisect_right

class CoordinateCompress:
    """座標圧縮用クラス"""
    def __init__(self):
        self.vals = []
        self.id = None
        self.inv = None
    
    def add(self, x)-> None:
        """座標圧縮にデータを追加します"""
        self.vals.append(x)

    def build(self)-> None:
        """座標圧縮を行います"""
        self.inv = sorted(set(self.vals))
        self.id = {x: i for i, x in enumerate(self.inv)}

    def getId(self, data)-> int:
        """座標圧縮後のIDを取得します"""
        return self.id[data]
    
    def getVal(self, id: int):
        """座標圧縮IDに対応するデータを取得します"""
        assert 0 <= id < len(self.inv)
        return self.inv[id]

    def __len__(self):
        return len(self.inv)

    def lowerBound(self,x):
        """x以上の最初のID。なければlen(self)。"""
        return bisect_left(self.inv,x)

    def upperBound(self,x):
        """xより大きい最初のID。なければlen(self)。"""
        return bisect_right(self.inv,x)
