# 2026-12-21〜22 精進ライブラリ

| ライブラリ | キーワード | 計算量 |
| --- | --- | --- |
| [TreeComponentPartition](../graph/treeComponentPartition.py) | 木DP、辺切断、連結成分、頂点重み、数え上げ | O(N(K+1)^2)、固定 K で O(N) |
| [NonCrossingMatching](../dp/nonCrossingMatching.py) | 区間DP、円周、非交差、カタラン数、完全マッチング | O(N^3) |
| [DisjointWindowPairCounter](../func/disjointWindowPairCounter.py) | 累積和、Two Sum、非重複区間、固定長、度数 | 平均 O(N) |
| [LRUCache](../datastruct/lruCache.py) | キャッシュ、最終使用順、追い出し | 平均 O(1)/操作 |
| [PrefixSum](../grid/PrefixSum1D.py)（改修） | 累積和、最大値、最小値、一斉加算 | O(N)/極値取得 |
| [SplitFrequency](../data/splitFrequency.py) | 度数、左右分割、境界移動、負数対応 | 平均 O(1)/1要素の移動・度数取得 |

## TreeComponentPartition

非空の0-indexed無向木 graph、非負整数の頂点重み A、目標和 k を受け取る。
辺集合を切断し全連結成分の和が k になる通り数を数える。mod=None で厳密整数。
k=0 の場合、全重みが0なら全辺について切断するかを自由に選べる。
非再帰で、任意の根を指定可。空間 O(N(K+1))、k=2 は専用遷移を利用。

```python
graph = [[1], [0, 2], [1, 3], [2]]
assert TreeComponentPartition(graph, [1, 1, 1, 1], k=2).solve() == 1
```

## NonCrossingMatching

円周順の頂点に対して costs[i][j] (i<j) がコスト。None は接続禁止、負のコストも可。
下三角と対角は参照しない。奇数頂点や完全マッチング不能時は費用 None・通り数0。
空集合は費用0・通り数1。

- solve(maximize=False, restore=False): 最小/最大費用。restore=True は (費用, 接続の一覧)。
- minCost(), maxCost(): 最小/最大費用。
- count(mod=None): 許された完全マッチングの数。費用の大小は考慮しない。
- 空間 O(N^2)。

```python
m = NonCrossingMatching([[0, 9, 0, 9], [9, 0, 9, 0],
                         [0, 9, 0, 9], [9, 0, 9, 0]])
assert m.minCost() == 18
assert m.count() == 2
```

## DisjointWindowPairCounter

count(A,k,target,rightK=None,gap=0): 左側の長さkの区間と右側の長さrightK（省略時k）の区間について、
離れているマス数が gap 以上で、区間和の合計が target となる組の数。
区間長は正、gap は非負。負の値や重複を許す。配置不可能な長さなら0。空間 O(N)。

```python
assert DisjointWindowPairCounter.count([0, 1, 0, 1, 0], 2, 2) == 3
```

## LRUCache

容量は正。古い順に OrderedDict で管理。
- access(key,value=None): (hit, evicted) を返す。ヒット時は元の値を保持して最新へ移動する。
- put(key,value=None): 追加・更新して最新へ。追い出した (key,value) または None。
- get(key,default=None): 値を取得し使用順を更新。peek は順序を更新しない。
- in / len / items(): メンバーシップ、個数、古い順のイテレータ。

```python
cache = LRUCache(2)
washed = 0
for a in [1, 2, 1, 3, 2]:
    hit, evicted = cache.access(a)
    washed += evicted is not None
assert washed == 2
```

## PrefixSum

既存の sum(l,r)、slice、allSum、windowSums は変更せず、
minPrefix(includeEmpty=True)、maxPrefix(includeEmpty=True) を追加。
初期値0を含む。False のときは非空の接頭辞のみ（空配列なら ValueError）。
既存の構築コストを増やさないよう極値の取得時に走査する。

```python
ps = PrefixSum([-2, 3, -4])
assert ps.minPrefix() == -3
assert ps.maxPrefix() == 1
```

## SplitFrequency

SplitFrequency(A,p=0): 境界 p で左 [0,p)、右 [p,N) の度数を保持。値は hashable。
countLeft(x), countRight(x): 左右の度数（未出現なら0）。
advance()/retreat(): 境界を1つ動かし移した値を返す（端なら IndexError）。
moveTo(p): 任意の境界へ移動、計算量は移動距離に比例する。p は読み取り専用。
空間 O(N)。既存 OccurrenceIndex は任意区間を二分探索する用途であり、こちらは境界移動用。

```python
sf = SplitFrequency([2, 2, 0, 3, 3])
result = sf.countRight(0)
for _ in range(len(sf)):
    x = sf.advance()
    result = max(result, sf.countLeft(0) + sf.countRight(x))
assert result == 2
```

## テスト

`python -m unittest discover -s tests -p test_awc0226_0227_utilities.py`

ランダムな木の辺切断全探索、弦の交差判定による完全マッチングの全探索、
区間対の愚直列挙、LRUリストモデル、左右境界の度数比較、累積和の既存APIと極値を検証する。
