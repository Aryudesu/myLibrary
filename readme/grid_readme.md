# grid ― 格子・二次元平面ライブラリ

## 用途・検索キーワード

| やりたいこと | ライブラリ | 計算量 |
| --- | --- | --- |
| 縦横の線分で塗られたマス数・共通マス数 | [GridSegmentUnion](../grid/gridSegmentUnion.py) | 集計 O(N log N) |
| 矩形で塗られたマス数・矩形の和集合 | [GridRectangleUnion](../grid/gridRectangleUnion.py) | 集計 O(N log N) |
| 矩形内の点数・重み和・二次元範囲クエリ | [GridRangeCounter](../grid/gridRangeCounter.py) | 集計 O((N+Q) log(N+Q)) |
| 巨大なグリッドで点の更新・行列別列挙 | [SparseGrid](../grid/sparseGrid.py) | 平均 O(1) / 点操作 |
| 直交線分の交差ペア数（重複線分も別扱い） | [OrthogonalIntersectionCounter](../math/geometry/orthogonalIntersectionCounter.py) | 集計 O(N log N) |
| 整数数直線上の塗りつぶし区間の動的管理 | [GridIntervalSet](../datastruct/gridIntervalSet.py) | sortedcontainers に準ずる |
| 二次元の矩形加算 | [Imos2D](../grid/Imos2D.py) | 盤面サイズに依存 |
| 疎な座標の区間加算・一点取得 | [SparseImos](../grid/sparseImos.py) | build O(N log N)、get O(log N) |
| 一次元・二次元・三次元の累積和 | [PrefixSum1D](../grid/PrefixSum1D.py) / [PrefixSum2D](../grid/PrefixSum2D.py) / [PrefixSum3D](../grid/PrefixSum3D.py) | 盤面サイズに依存 |
| 外周がすべて真の長方形の数え上げ | [RectangleFrameCounter](../grid/rectangleFrameCounter.py) | O(HW min(H,W)) |

## 巨大な座標に対する使い分け

- 点単位の更新・取得: SparseGrid
- 縦横1マス幅の線分で塗りつぶし: GridSegmentUnion
- 幅・高さが自由な矩形で塗りつぶし: GridRectangleUnion
- あらかじめ配置した点を矩形ごとに数える: GridRangeCounter

以下の4クラスは座標範囲を指定する必要がなく、負の座標や巨大な整数座標にも対応する。
競技プログラミングで単体コピーしやすいよう、各ファイルは標準ライブラリ以外への依存なし。
座標は (y, x) の順、区間・矩形は両端を含む閉区間として扱う。
逆順の区間・矩形は ValueError。矩形は (y1, x1, y2, x2) の順。

### GridSegmentUnion

```python
grid = GridSegmentUnion()
grid.addHorizontal(3, 1, 10)  # y=3, x=1..10
grid.addVertical(5, 1, 8)     # x=5, y=1..8
assert grid.countCovered() == 17
assert grid.countIntersections() == 1
assert grid.counts() == (10, 8, 1)
```

- addHorizontal(y, l, r), addVertical(x, l, r): 追加 O(1)。
- counts(): (横方向の異なるマス数, 縦方向の異なるマス数, 共通マス数)。
- countCovered(): 1回以上塗られたマスの個数。
- countIntersections(): 横・縦両方から塗られた異なるマスの個数。
- 集計 O(N log N)、追加がなければ再取得 O(1)、空間 O(N)。

同一直線の重複・隣接区間を統合し、掃き出し法と BIT で交差を求める。
既存 OrthogonalIntersectionCounter と異なり、線分ペア数ではなく重複を除いたマスの個数を数える。
例えば同じ水平線分を2回、同じ垂直線分を3回追加した場合も交差するマスは1個。

コンテストでの使用例（t=1 が横、t=2 が縦）:

```python
N = int(input())
grid = GridSegmentUnion()
for _ in range(N):
    t, c, l, r = map(int, input().split())
    if t == 1:
        grid.addHorizontal(c, l, r)
    else:
        grid.addVertical(c, l, r)
print(grid.countCovered())
```

### GridRectangleUnion

```python
grid = GridRectangleUnion()
grid.addRectangle(1, 1, 2, 3)
grid.addRectangle(2, 2, 3, 4)
assert grid.countCovered() == 10
```

- addRectangle(y1, x1, y2, x2): 閉矩形の追加 O(1)。
- countCovered(): 重複を除いたマス数。集計 O(N log N)、空間 O(N)。
- 集計後の追加も可。ただし追加後の次の取得では全矩形を再集計する。

半開矩形に変換し、x 方向の掃き出し＋セグメント木で y 方向の被覆長を管理する。
1マスの矩形、同一矩形の重複、矩形の包含にも対応する。
実数座標の面積ではなく整数グリッドのマス数を数える。

### GridRangeCounter

```python
grid = GridRangeCounter()
grid.addPoint(1, 1)
grid.addPoint(2, 3, 5)
grid.addPoint(2, 3)
grid.addQuery(1, 1, 2, 3)
grid.addQuery(2, 3, 2, 3)
assert grid.solve() == [7, 6]
```

- addPoint(y, x, weight=1): 点を追加（既定重み1）。同じ座標の点も合算する。
- addQuery(y1, x1, y2, x2): クエリを追加し、0-indexed の番号を返す。
- solve(): 全ての登録点に対する矩形内の重み和をクエリ登録順に返す。
- 追加 O(1)、solve O((N+Q) log(N+Q))、空間 O(N+Q)。

登録順・点の追加時刻は関係しない静的なオフラインクエリ。負の重みも指定可。

### SparseGrid

```python
grid = SparseGrid(default=0)
grid[10**9, 3] = 5
grid[10**9, 7] = 9
assert dict(grid.rowItems(10**9)) == {3: 5, 7: 9}
assert dict(grid.columnItems(3)) == {10**9: 5}
assert len(grid) == 2
grid[10**9, 3] = 0  # 初期値に戻すと保持しなくなる
assert len(grid) == 1
```

- get(y,x), set(y,x,value), grid[y,x]: 初期値と異なるセルのみ保持。
- discard(y,x): 初期値に戻す。
- (y,x) in grid, len(grid): 保持セルの有無・個数。
- rowItems(y), columnItems(x), items(): 行・列・全体の保持セルを列挙。座標順は保証しない。
- 点操作は平均 O(1)、列挙は対象の保持セル数に比例。

初期値は構築時に指定し、運用中に変更しない。累積加算や矩形のオンライン集計機能は持たない。

## テスト

```sh
python -m unittest discover -s tests -p test_grid_sparse_utilities.py
```

固定シードで愚直な集合・辞書と比較し、重複・隣接・端点・空集合・負座標・巨大座標も検証する。

## DynamicSparseImos

[DynamicSparseImos](../grid/sparseImos.py)：問い合わせ座標をあらかじめ登録し、座標圧縮 + BIT で半開区間・閉区間への加減算と一点取得を O(log N) で行う。
静的 SparseImos の API はそのまま。 [詳しい使い方](awc0229_0230_utilities.md)
