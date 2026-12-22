# graph

## graph/graph

二分グラフかを判定する

## graph/tree

重み付き無向木の基本クラス。

- `add_edge(u, v, weight=1)` で無重み木・重み付き木を統一
- 頂点コストの保持
- 始点から各頂点への重み付き距離
- 最遠点取得
- 木の重み付き直径

Euler Tour や LCA が不要な場合はこちらを使う。

## graph/tree_diameter

`Tree` を継承した直径・中心・離心率ユーティリティ（0-indexed）。
`add_edge(u, v, weight=1)` で辺を追加し、`build()` で解析する。

- `diameter_length`：直径長
- `endpoints`：直径の端点
- `path`：直径パスの頂点列
- `centers` / `radius`：頂点に限定した中心と半径
- `eccentricities`：全頂点の離心率
- `peripheral_vertices`：直径の端点になれる全頂点
- `dist_from_u` / `dist_from_v`：直径端点からの距離
- `get_eccentricity(v)` / `is_peripheral(v)`

辺重みは非負を想定。重み付き木では中心が必ずしも1〜2頂点とは限らない。
計算量は `build()` が `O(N)` 時間・空間。

```python
from graph.tree_diameter import TreeDiameter

td = TreeDiameter(5)
for u, v in [(0, 1), (1, 2), (1, 3), (3, 4)]:
    td.add_edge(u, v)
td.build()
print(td.diameter_length, td.centers, td.peripheral_vertices)
```

## graph/euler_tour

`Tree` を継承した Euler Tour + RMQ による根付き木ユーティリティ。

- LCA
- 祖先判定
- 部分木サイズ
- 2頂点間の辺数
- 2頂点間の重み付き距離
- 根からの重み付き距離
- 静的な頂点コストの部分木和・パス和
- 静的な辺コストの部分木和

辺追加などの基本機能は `Tree` から継承する。

## graph/functionalGraph/functionalGraph

Functional Graph 用クラス。

- サイクル分解
- 各頂点からサイクルまでの距離
- サイクルへの入口
- `jump(v, k)` / `kth(start, k)`
- 到達可能性・最短遷移回数
- 弱連結成分判定
- サイクル列挙
- `orbit(start)` で最初の再訪までの軌道取得
- `distinct_orbit_size(v)`

基本構築は時間・メモリともに `O(N)`。
Doubling は木部分を途中までジャンプする必要が生じたときだけ遅延構築し、追加で `O(N log N)` の時間・メモリを使う。
サイクル情報や `distinct_orbit_size()` だけを使う場合は Doubling を構築しない。

旧 `functional.py` の始点固定解析機能もこのクラスへ統合済み。

## graph/parentTree

`P[v] < v` が保証された親配列形式の根付き木用クラス。

- 親取得
- k 個上の祖先
- LCA
- 距離
- 祖先判定
- パス復元
- 子リスト構築

Functional Graph とは用途が異なるため別クラスとして管理する。

## graph/topology_sort

トポロジカルソート。

- 通常のトポロジカルソート
- 辞書順最小のトポロジカルソート
- 順序の一意性判定
- DAG判定
- 多重辺対応
- 辺・パスの追加削除

## graph/dijkstra_array

配列ベースの隣接リスト `graph[v] = [(to, cost), ...]` 用の軽量 Dijkstra。

- `dijkstra(graph, start)` : 各頂点への最短距離を返す
- `dijkstra_with_prev(graph, start)` : 最短距離と経路復元用 `prev` を返す
- `restore_path(prev, start, goal)` : 最短路を復元する

頂点数が事前に分かる AtCoder 向け。計算量は `O((N + M) log N)`。


## FunctionalGraph の重み集約

既存 FunctionalGraph に getTopologicalOrder() と aggregate(weights) を追加。
サイクル辺を除いた葉から根への順序、各頂点への重み総和と距離付き重み総和を取得する。
どちらも O(N)。円環上の距離和は circularWeightedDistance と組み合わせられる。

## graph/treeKDominatingSet

`TreeKDominatingSet(graph, A, k=2).solve(root=0)`：
非選択頂点の隣接頂点のうち少なくとも k 個が選択される条件で、選択費用の総和を最小化。
k は頂点別配列でも可。非再帰、固定 k で O(N)、一般には O(N log(min(K,N)+2))。

## graph/treeComponentPartition

[TreeComponentPartition](../graph/treeComponentPartition.py)：木の辺切断により全連結成分の頂点重みを指定和にする通り数。非再帰、固定目標和で O(N)。
