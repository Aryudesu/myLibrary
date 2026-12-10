class RectangleFrameCounter:
    """外周がすべて真の長方形（幅・高さ2以上）。内部自由。
    文字列は'.'を真とする。O(HW min(H,W))。
    """
    def __init__(self,grid):
        self.grid=[list(row) for row in grid]
        w=len(self.grid[0]) if self.grid else 0
        if any(len(row)!=w for row in self.grid): raise ValueError("ragged grid")
        self.grid=[[x=="." if isinstance(x,str) else bool(x) for x in row] for row in self.grid]
    def count(self):
        A=self.grid
        H=len(A)
        W=len(A[0]) if H else 0
        if H<2 or W<2: return 0
        if H>W:
            A=list(zip(*A))
            H,W=W,H
        result=0
        for u in range(H-1):
            top=A[u]
            vertical=list(top)
            for d in range(u+1,H):
                bottom=A[d]
                cnt=0
                for c in range(W):
                    vertical[c]&=bottom[c]
                    if not top[c] or not bottom[c]: cnt=0
                    elif vertical[c]:
                        result+=cnt
                        cnt+=1
        return result
