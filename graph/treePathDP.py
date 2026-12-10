class TreePathDP:
    """LCAで異なる子部分木の端点を組み合わせる木DP。
    tree: RootTree互換。singleton(v), lift(state,u,v),
    cross(a,b,v): 数値寄与、merge(a,b): 状態統合。
    callbackは入力を変更しないこと。計算量はcallback依存。
    """
    def __init__(self,tree,singleton,lift,cross,merge):
        self.tree=tree
        self.singleton=singleton
        self.lift=lift
        self.cross=cross
        self.merge=merge
    def solve(self):
        dp=[None]*len(self.tree.order)
        result=0
        for v in reversed(self.tree.order):
            cur=self.singleton(v)
            for u in self.tree.children[v]:
                child=self.lift(dp[u],u,v)
                result+=self.cross(cur,child,v)
                cur=self.merge(cur,child)
                dp[u]=None
            dp[v]=cur
        return result
