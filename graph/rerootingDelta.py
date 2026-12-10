class RerootingDelta:
    """RootTree互換の木で初期根の答えを辺ごとの差分で伝播。
    transition(value,parent,child)は新しい根の答えを返す。
    入力を変更しないcallbackを使用。O(N)回のtransition。
    """
    def __init__(self,tree): self.tree=tree
    def solve(self,initial,transition):
        ans=[None]*len(self.tree.order)
        ans[self.tree.root]=initial
        for v in self.tree.order:
            for u in self.tree.children[v]:
                ans[u]=transition(ans[v],v,u)
        return ans
