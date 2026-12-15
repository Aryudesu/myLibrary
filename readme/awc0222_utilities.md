# AWC0222 振り返りライブラリ

| ファイル | 内容 |
| --- | --- |
| [binaryMatrix.py](../math/binaryMatrix.py) | 整数 bitset による 0/1 行列 |
| [matrix_gpt.py](../math/matrix_gpt.py) | 既存 Matrix の累乗最適化・整数行列式 |
| [modPairCounter.py](../datastruct/modPairCounter.py) | 動的な剰余ペア数 |
| [eventSimulation.py](../algorithm/eventSimulation.py) | 再予約可能なイベントキュー |
| [paddedGrid.py](../grid/paddedGrid.py) | 番兵付きグリッド |
| [permutationCrossingCounter.py](../math/permutationCrossingCounter.py) | 区切り通過数から順列を数える |

## BinaryMatrix

`BinaryMatrix(["010", "001", "100"])` のように文字列から直接構築できる。
`rows` は列 j を第 j ビットに格納した整数タプル。
整数積は `matmulData(B)`（二次元リスト）または `A @ B`（Matrix）。
後者は同じディレクトリを import パスに置いた状態で使用する。
`booleanMatmul` / `gf2Matmul` は BinaryMatrix を返す。
`booleanPow` / `gf2Pow`、`rankGF2` / `detGF2` / `inverseGF2` も用意。
逆行列が存在しない場合は None。
通常の積は O(HK+KW+HW ceil(K/w)) 程度（転置・出力含む、w は内部ワード幅）。
`traceCube()` は積を構築せずトレースを計算し、自己ループなしの有向三角形数は `countDirectedTriangles()`。
総当たり戦に特化した場合は勝数 d_i から C(N,3)-ΣC(d_i,2) の方が高速。

## Matrix

現行の matrix_gpt.py の公開 API を維持。旧版 matrix.py と SemiringMatrix は変更しない。
累乗の初回単位行列との積および末尾の不要な二乗を省略。
det は整数の場合 Bareiss 法、非整数は通常の消去法。detMod は素数 mod 専用。

## その他

- ModPairCounter(K, R=0, values=()): add/discard/remove/count、平均 O(1)。削除は元の値単位。静的版 countModPairs(A,K,R=0)。
- EventSimulation: schedule(key,time), cancel(key), peekTime(), pop()。キーごとに最新予約のみ有効。過去への予約は禁止。ヒープは古い予約も一時保持するため、計算量は予約回数に依存する。
- PaddedGrid(data,pad=0,border=1): data は番兵込み、get/set は元の 0-indexed 座標、inner は内部のコピー。
- countPermutationCrossings(H,mod=998244353): H は内部の区切りのみ。高さ遷移の重みは 1, 2h+1, h²。mod=None は厳密整数。

## テスト

`python -m unittest discover -s tests -p test_awc0222_utilities.py`
