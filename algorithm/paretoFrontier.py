def paretoFrontier(points,minimizeX=True,minimizeY=True):
    """2次元非劣解。重複除去、優先方向のx順。O(N log N)。"""
    sx=1 if minimizeX else -1
    sy=1 if minimizeY else -1
    result=[]
    best=None
    for x,y in sorted(points,key=lambda p:(sx*p[0],sy*p[1])):
        z=sy*y
        if best is None or z<best:
            result.append((x,y))
            best=z
    return result
