# math

## mod/inverse_mod

modについての逆数の計算を行う基本的関数

## mod/modQ

有理数modについてのクラス
基本的な四則演算と整数冪については実装．

## prime/divisor

約数の計算を行うもの

## prime/erats

エラトステネスの篩

## prime/osa_k

osa_k法

## prime/prime

素数表を元に色々操作をするためのもの

## ./matrix

行列

## ./ex_euclid

拡張ユークリッドの互除法

## ./ramanujan_tau

ラマヌジャンのタウ関数

## ./XorBasis

非負整数の部分集合 XOR を管理する線形基底クラス。

- `add(x)`: 要素を追加（線形独立なら True）
- `can_make(x)`: XOR 値 `x` を作れるか判定
- `max_xor(x=0)` / `min_xor(x=0)`: `x XOR y` の最大・最小値
- `rank` / `count_distinct()`: ランクと異なる XOR 値の個数
- `count_ways(x)`: XOR が `x` になる元の要素の部分集合数
- `enumerate_xors()`: 異なる XOR 値を全列挙（数値順とは限らない）
- `merge(other)`: 2 つの基底を結合（新しいインスタンスを返す）

`add`・`can_make` などは O(bit_width)、全列挙は O(2^rank)。
`count_ways` は線形従属な元の要素数も含めて数える。

## floorSum / floorSumConstN

- [floor_sum](../math/floorSum.py): `sum_{i=0}^{n-1} floor((a*i+b)/m)`（整数パラメータ）。
- [sum_floor_linear_denominator](../math/floorSumConstN.py): `sum_{i=l}^r floor(A/(b*i+c))`（分母が等差数列）。

## floorSqrtSum

[math/floorSqrtSum.py](../math/floorSqrtSum.py)

平方根・二次無理数の床関数和。Python の整数演算のみで厳密に計算する。
外部パッケージ不要。競プロ用にこのファイル単体でコピーして使える。

- `floorSqrtSum(n, a, mod=None)`: `sum_{i=1}^n floor(i*sqrt(a))`。n, a >= 0。
- `floorSqrtRangeSum(l, r, a, mod=None)`: `sum_{i=l}^r floor(i*sqrt(a))`。閉区間、0 <= l <= r, a >= 0。
- `floorQuadraticSurdSum(n, a, b=0, c=1, mod=None)`: `sum_{i=1}^n floor(i*(sqrt(a)+b)/c)`。n, a >= 0、b は任意の整数、c > 0。
- `mod=None`（既定値）なら厳密な整数値。正整数 `mod` を指定すると計算途中でも剰余を取り、`0 <= 戻り値 < mod` に正規化する。素数・合成数・1 いずれも指定できる。不正な mod は ValueError。n=0、a=0、平方数、負の傾きにも対応。
- 逆数を取る相反公式で n を縮め、O(log(n+1)) 回の整数演算、補助領域 O(1) 個の整数（任意精度整数のビット演算コストは別途必要）。区間版は O(log(r+1))。

```python
assert floorSqrtSum(3, 2) == 7          # 1 + 2 + 4
assert floorSqrtSum(10, 9) == 165
assert floorSqrtRangeSum(2, 3, 2) == 6
assert floorQuadraticSurdSum(3, 2, 1, 2) == 6
```

```python
assert floorSqrtSum(3, 2, mod=5) == 2
assert floorSqrtRangeSum(2, 3, 2, mod=5) == 1
assert floorQuadraticSurdSum(3, 2, 1, 2, mod=5) == 1
assert floorSqrtSum(98451415, 98024157, mod=998244353) == 491362497
```

参考: [二次無理数の床関数和の相反公式（AtCoder 公式解説）](https://atcoder.jp/contests/abc488/editorial/30018)

テスト: `python -m unittest discover -s tests -p test_floor_sqrt_sum.py`

## mod/binomialConfficient.py

[BinomialCoefficient / binomialLarge / starsAndBars](../math/mod/binomialConfficient.py)：既存の階乗表に加え、巨大 n・小さい k の二項係数、重複組合せ、下限付き整数解の計数。素数 mod、n >= mod 対応（min(k,n-k) < mod）。厳密整数版も可。

## geometry/intervalPairCounter.py

[IntervalPairCounter](../math/geometry/intervalPairCounter.py)：数直線上の区間の交差・包含・片端のみ含むペア数、同一直線上の円周交差。端点一致・同一区間・接円に対応、各 O(N log N)。

[詳しい使い方](awc0229_0230_utilities.md)
