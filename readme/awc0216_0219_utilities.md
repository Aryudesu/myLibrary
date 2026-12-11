# 4日分の精進から追加したライブラリ

| ファイル | API・用途 | 計算量 |
|---|---|---|
| [sparseImos](../grid/sparseImos.py) | SparseImos.add(l,r,x), addClosed(l,r,x), build(), get(x) | 構築 O(M log M)、取得 O(log M) |
| [paretoFrontier](../algorithm/paretoFrontier.py) | paretoFrontier(points,minimizeX=True,minimizeY=True) | O(N log N) |
| [groupBFS](../graph/groupBFS.py) | GroupBFS(n,groups).solve(start) | O(N+所属数+グループ数) |
| [occurrenceIndex](../data/occurrenceIndex.py) | RangeFrequency = OccurrenceIndex、count(l,r,x) | 平均構築 O(N)、取得 O(log N) |
| [linearCongruence](../math/mod/linearCongruence.py) | LinearCongruence(a,b,m).solve(), count(l,r), first(l,r), last(l,r) | gcd・逆元、区間操作 O(1) |
| [plusConvolution](../dp/plusConvolution.py) | minPlusConvolution(A,B,K), maxPlusConvolution(A,B,K) | O(len(A)len(B)) |
| [prefixMinSegTree](../datastruct/segmentTree/prefixMinSegTree.py) | PrefixMinSegTree(A).set(i,x), prod(l,r) | 更新・取得 O(log N) |
| [distinctBoundary](../data/distinctBoundary.py) | DistinctBoundary(A).left/right, countRemovals() | 平均 O(N) |
| [dice](../grid/dice.py) | Dice().rollNorth(), rollSouth(), rollEast(), rollWest(), rotate(), getOrientations() | 24状態 |
| [treePathDP](../graph/treePathDP.py) | TreePathDP(tree,singleton,lift,cross,merge).solve() | callback依存 |
| [rerootingDelta](../graph/rerootingDelta.py) | RerootingDelta(tree).solve(initial,transition) | O(N)回の遷移 |
| [rectangleFrameCounter](../grid/rectangleFrameCounter.py) | RectangleFrameCounter(grid).count() | O(HW min(H,W)) |
| [slidingWindowSum](../func/slidingWindowSum.py) | slidingWindowSum(A,k) | O(N) |
| [weightedMean](../math/weightedMean.py) | WeightedMean().add/remove/get/isInRange | O(1) |
| [PrefixSum1D](../grid/PrefixSum1D.py) | PrefixSum(A).windowSums(k)、slice修正 | 各区間 O(1) |
| [PrefixSum2D](../grid/PrefixSum2D.py) | frameSum(u,l,d,r) | O(1) |
| [CoordinateCompress](../util/CoordinateCompress.py) | lowerBound/upperBound | O(log N) |

## 使用例

```python
s = SparseImos()
s.addClosed(-1,5)
s.addClosed(4,6)
s.build()
assert s.get(4) == 2

assert paretoFrontier([(1,5),(2,6),(3,2)]) == [(1,5),(3,2)]

assert GroupBFS(4, [[0,1,2],[2,3]]).solve(0) == [0,1,1,2]

assert LinearCongruence(6,4,10).solve() == (4,5)
assert DistinctBoundary([1,2,1,3,2]).countRemovals() == 8
assert RectangleFrameCounter(["...",".#.","..."]).count() == 1
```

木DPの2クラスは既存 RootTree の order, children, root を使用する。
TreePathDP は異なる端点の非順序対をLCAで一度だけ集計する。
RerootingDelta は根変更時の答えを直接更新できる場合に限る。
既存Rerootingを置き換えるものではない。

## 区間仕様・互換性

- SparseImos.add は半開区間。整数閉区間には addClosed。
- PrefixSum2D.frameSum は既存 sum と同じ両端を含む座標。
- PrefixSum の整数添字は従来通り累積和表を参照。スライスのみ元配列の範囲に正規化し、step は1のみ。
- CoordinateCompress は追加登録後に再度buildが必要。未登録 getId は KeyError。
- RangeFrequency は既存 OccurrenceIndex と完全に同一のクラス。
- PlusConvolution は一般の高速畳み込みではない。木上ナップサックでは子部分木のサイズに合わせて配列長を制限する。
- WeightedMean は削除対象の存在を呼び出し側が保証する。

テスト: `python -m unittest discover -s tests -p test_awc0216_0219_utilities.py`
