# 2026-12-16 精進ライブラリ

| ライブラリ | 検索用キーワード | 計算量 |
| --- | --- | --- |
| [MaxAffordableCount](../algorithm/maxAffordableCount.py) | 貪欲、予算、最大個数、累積和、二分探索 | 構築 O(N log N)、query O(log N) |
| [AffineSortedList](../datastruct/affineSortedList.py) | 順序付き多重集合、全体加算、反転、遅延、最小値、最大値 | 全体変換 O(1)、追加・削除・二分探索は SortedList に準ずる |
| [DynamicImos](../datastruct/fenwickTree/dynamicImos.py) | 動的いもす、区間加算、一点取得、BIT | 各 O(log N) |
| [RangeAddRangeSumBIT](../datastruct/fenwickTree/rangeAddRangeSumBIT.py) | 区間加算、区間和、BIT 2本 | 各 O(log N) |
| [OrthogonalIntersectionCounter](../math/geometry/orthogonalIntersectionCounter.py) | 直交線分、交差数、掃き出し線、座標圧縮、イベント | O(M log M) |

## API

- MaxAffordableCount(A): 非負コスト列。query(K) は非負予算 K で選べる最大個数。ゼロコストも数える。
- AffineSortedList(A=()): sortedcontainers が必要。add(x), addAll(x), reflect(c=0), min(), max(), popMin(), popMax(), pop(k=-1), discard(x), remove(x), count(x), bisect_left(x), bisect_right(x), 整数インデックス、昇順 iteration。負のインデックス対応、スライス非対応。空の pop/min/max は IndexError。
- DynamicImos(N): 初期値 0。add(l,r,x=1), get(i), data[i] 相当のインデックス取得（インスタンス[i]）。半開区間 [l,r)。build 不要。
- RangeAddRangeSumBIT(N): 初期値 0。range_add(l,r,x=1), range_sum(l,r), prefix_sum(r), get(i), all_sum()。add/sum は別名。半開区間 [l,r)。
- OrthogonalIntersectionCounter(): addHorizontal(x1,x2,y), addVertical(x,y1,y2), count(includeEndpoints=False)。端点の順序は任意。デフォルトでは両線分の端点を除外し、長さ 0 の線分も除外。True では両端点を含み、長さ 0 の線分も点として扱う。同一直線上の重なりは対象外。異なる水平・垂直線分のペアを重複も含めて数える。M は登録線分総数。

## いもす系の使い分け

| 用途 | ライブラリ |
| --- | --- |
| 区間加算をまとめて一点取得 | [Imos1D](../grid/imos1D.py)（閉区間） |
| 座標が巨大・疎でオフライン | [SparseImos](../grid/sparseImos.py) |
| 二次元の矩形加算 | [Imos2D](../grid/Imos2D.py) |
| 木上の加算 | [treeImos](../algorithm/treeImos.py) |
| オンライン区間加算・一点取得 | DynamicImos |
| オンライン区間加算・区間和 | RangeAddRangeSumBIT または [RangeAddRangeSum](../datastruct/segmentTree/rangeAddRangeSum.py)（既存遅延セグ木） |

## テスト

`python -m unittest discover -s tests -p test_awc0223_utilities.py`

sortedcontainers が必要。固定シードのランダムテストで愚直実装と比較する。
