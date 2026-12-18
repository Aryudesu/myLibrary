# 2026-12-18 精進ライブラリ

| ライブラリ | キーワード | 計算量 |
| --- | --- | --- |
| [TransformableGrid](../grid/transformableGrid.py) | 盤面、回転、反転、転置、座標変換 | 構築 O(HW)、変換・点取得・点更新 O(1) |
| [LineUtil](../math/geometry/lineUtil.py)（改修） | 直線、厳密距離、内積、整数演算 | O(1) 算術演算 |
| [SegmentUtil](../math/geometry/segmentUtil.py)（改修） | 線分、最短距離、最近点、外積、円環、交差 | O(1) 算術演算 |
| [SlidingWindowDP](../dp/slidingWindowDP.py) | 単調キュー、区間最小・最大、ジャンプ、街灯、DP | 全体 O(N)、固定幅なら補助領域 O(K) |

整数演算の計算量は座標等のビット長を固定とした場合。最近点の Fraction 生成には約分が伴う。

## TransformableGrid

- TransformableGrid(data): 非空の長方形を受け取り、各行をコピーして構築する。
- rotateRight(), rotateLeft(): 時計回り・反時計回りに90度回転。
- flipHorizontal(), flipVertical(): 左右・上下反転。transpose(): 転置。
- shape(), H, W: 現在の縦横サイズ。
- get(r,c), set(r,c,value), g[r,c]: 現在の見た目で0-indexed。負の添字は対象外。
- to_list(): 現在の盤面を実体化する（O(HW)）。

```python
g = TransformableGrid([[1, 2, 3], [4, 5, 6]])
g.rotateRight()
assert g.shape() == (3, 2)
assert g.to_list() == [[4, 1], [5, 2], [6, 3]]
g[0, 0] = 10
g.rotateLeft()
assert g.to_list() == [[1, 2, 3], [10, 5, 6]]
```

## LineUtil / SegmentUtil

既存の浮動小数点距離 API はそのまま。境界判定で使える厳密演算を追加。

- distance_squared_to_point(line_or_segment,p): 距離の二乗を (分子, 分母) で返す。約分なし、分母は正。
- compare_distance(line_or_segment,p,radius): 距離が非負整数 radius より短い/等しい/長いとき -1/0/1。
- SegmentUtil.farthest_distance_squared(segment,p): 最長距離の二乗（整数）。
- SegmentUtil.closest_point(segment,p): 最近点を Fraction の座標で返す。
- SegmentUtil.inside_annulus(segment,center,inner,outer): 閉線分全体が閉環状領域に含まれるか。境界に接しても True。

SegmentUtil は長さ0の線分にも対応。2つの点線分を交差判定する際の不具合も修正した。

```python
s = ((-4, 3), (4, 3))
assert SegmentUtil.compare_distance(s, (0, 0), 3) == 0
assert SegmentUtil.inside_annulus(s, (0, 0), 3, 5)
```

## SlidingWindowDP

dp[0] = initial、dp[i] = cost[i] + opt(dp[left[i]:i])。
i は1始まり、半開区間の左端 left[i] は単調非減少で 0 <= left[i] <= i。
opt は min（デフォルト）または max（maximize=True）。
到達不能は None で表す。

- solve(costs,left_bounds,*,maximize=False,initial=0): dp[0] を含む全 DP 値を返す。入力は長さが等しい iterable。
- iter_steps(steps,*,maximize=False,initial=0): (left,cost) の iterable から全 DP 値を逐次生成。
- fixed_window(costs,k,*,maximize=False,initial=0): 過去 k 個から遷移する全 DP 値。
- iter_fixed(costs,k,*,maximize=False,initial=0): 固定幅版の逐次生成。補助領域 O(K)。
- min_cover(costs,k): 任意の連続 k 要素に少なくとも1つ選択点を置く最小コスト。入力をコピーせず、仮想終点を使う。k >= 1。

```python
assert SlidingWindowDP.fixed_window([3, 1, 4, 1, 5], 2) == [0, 3, 1, 5, 2, 7]
assert SlidingWindowDP.min_cover([3, 1, 4, 1, 5], 2) == 2
```

既存の [slidingMinMax](../func/slidingMinMax.py) は値が既知の配列用であり、こちらは窓の最適値から次の値を生成する DP 用。
全 DP 値を保存するメソッドでは出力領域 O(N) が必要。

## テスト

`python -m unittest discover -s tests -p test_awc0225_utilities.py`

固定シードのランダムテスト、回転の愚直実装、Fraction による厳密計算、DPの愚直遷移、全探索による区間被覆の比較を含む。外部パッケージ不要。
