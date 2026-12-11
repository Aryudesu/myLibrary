class WeightedMean:
    """非負整数重みの平均。削除対象の存在は呼び出し側で保証。"""
    def __init__(self):
        self.weight=0
        self.moment=0
    def add(self,x,w=1):
        if w<0: raise ValueError("negative weight")
        self.weight+=w
        self.moment+=x*w
    def remove(self,x,w=1):
        if not 0<=w<=self.weight: raise ValueError("invalid weight")
        moment=self.moment-x*w
        if w==self.weight and moment!=0: raise ValueError("inconsistent removal")
        self.weight-=w
        self.moment=moment
    def get(self):
        """未約分の(分子,分母)。空なら(0,0)。"""
        return self.moment,self.weight
    def isInRange(self,l,r):
        return self.weight>0 and l*self.weight<=self.moment<=r*self.weight
