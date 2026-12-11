class Dice:
    """面順 (top,bottom,north,south,east,west)。"""
    def __init__(self,faces=(1,6,2,5,3,4)):
        self.faces=tuple(faces)
        if len(self.faces)!=6: raise ValueError("six faces required")
    def rollNorth(self):
        t,b,n,s,e,w=self.faces
        self.faces=(s,n,t,b,e,w)
    def rollSouth(self):
        t,b,n,s,e,w=self.faces
        self.faces=(n,s,b,t,e,w)
    def rollEast(self):
        t,b,n,s,e,w=self.faces
        self.faces=(w,e,n,s,t,b)
    def rollWest(self):
        t,b,n,s,e,w=self.faces
        self.faces=(e,w,n,s,b,t)
    def rotate(self):
        """上から見て時計回り90度。"""
        t,b,n,s,e,w=self.faces
        self.faces=(t,b,w,e,n,s)
    def getTop(self): return self.faces[0]
    def getOrientations(self):
        """物理的24方向。同じ面ラベルの場合は重複しうる。"""
        start=tuple(range(6))
        order=[start]
        seen={start}
        for state in order:
            for method in ("rollNorth","rollEast"):
                d=Dice(state)
                getattr(d,method)()
                if d.faces not in seen:
                    seen.add(d.faces)
                    order.append(d.faces)
        return [tuple(self.faces[i] for i in state) for state in order]
    @staticmethod
    def distance(a,b):
        """標準さいころ（対面の和7）の上面変更回数。"""
        if not 1<=a<=6 or not 1<=b<=6: raise ValueError("invalid face")
        return int(a!=b)+int(a+b==7)
