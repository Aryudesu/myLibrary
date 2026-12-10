from collections import deque

class GroupBFS:
    """同一グループ内を距離1で移動。O(N+所属数+グループ数)。"""
    def __init__(self,n,groups=()):
        self.n=n
        self.groups=[]
        self.membership=[[] for _ in range(n)]
        for g in groups: self.addGroup(g)
    def addGroup(self,vertices):
        g=list(vertices)
        if any(not 0<=v<self.n for v in g): raise ValueError("invalid vertex")
        i=len(self.groups)
        self.groups.append(g)
        for v in g: self.membership[v].append(i)
    def solve(self,start):
        if not 0<=start<self.n: raise ValueError("invalid start")
        dist=[-1]*self.n
        used=[False]*len(self.groups)
        dist[start]=0
        q=deque([start])
        while q:
            v=q.popleft()
            for g in self.membership[v]:
                if used[g]: continue
                used[g]=True
                for u in self.groups[g]:
                    if dist[u]==-1:
                        dist[u]=dist[v]+1
                        q.append(u)
        return dist
