# 追加・改修ライブラリ（2026-12-24〜25）

| ライブラリ | ファイル | 用途 |
| --- | --- | --- |
| IntervalPairCounter | [math/geometry/intervalPairCounter.py](../math/geometry/intervalPairCounter.py) | 区間・円周の交差、包含、端点 XOR のペア数 |
| DynamicSparseImos | [grid/sparseImos.py](../grid/sparseImos.py) | 座標圧縮 + BIT、区間加算・一点取得 |
| IntervalEndDP | [dp/intervalEndDP.py](../dp/intervalEndDP.py) | 左右の端を取り出す順列の費用最適化 |
| AlternatingThresholdSubsequence | [dp/alternatingThresholdSubsequence.py](../dp/alternatingThresholdSubsequence.py) | 段差が交互になる部分列の判定・倍率最大化 |
| BinomialCoefficient / binomialLarge | [math/mod/binomialConfficient.py](../math/mod/binomialConfficient.py) | 巨大な n・小さな k の二項係数 |
| starsAndBars | 同上 | 重複組合せ・下限付き整数解 |
| totalVariation / variationComponents | [func/totalVariation.py](../func/totalVariation.py) | 隣接差の増加量・減少量・全変動量 |

すべて標準ライブラリだけで動作し、競プロ提出にファイル単体でコピーできる。
同じクラス名・関数名の既存実装は変更せず、新規メソッド・関数または新規クラスを追加。

## 区間と円周の交差

```python
p = IntervalPairCounter([(0, 2), (1, 3), (2, 4)])
assert p.countIntersections() == 3
assert p.countIntersections(includeTouch=False) == 2
assert p.countContainments() == 0
assert p.countEndpointXor() == 3

# (x, 半径)。中心は全て (x,0)。
assert IntervalPairCounter.countCircleIntersections([
    (0,2), (2,2), (4,2), (7,1)
]) == 4
```

区間は l <= r、登録の重複も別の要素と数える。ペアは順序を区別しない。
各集計 O(N log N)、空間 O(N)。

- countIntersections: 閉区間の共通部分が存在するペア。includeTouch=False は共通部分が正の長さであるペア。
- countContainments: 一方が他方を含むペア。同一区間も1ペア。strict=True は両端とも厳密に内側。
- countEndpointXor: 長い側の両端のうちちょうど一方を短い側が含むペア。長さが同じならどちらを選んでも同じ。同一区間は除外。
  includeTouch=False は短い側の内部に端点が厳密に入る場合のみ。
- countCircleIntersections: 円周の共通点を持つペア。半径0、接円、同一円にも対応（既定）。
  includeTouch=False は2交点を持つ異なる円のみ。

円の中心が異なるなら、区間の端点 XOR と円周交差は同値。円が同じときは別途数える。
長さ順掃き出し＋BIT の区間加算・一点取得で数え、同一区間だけ二重カウントを補正する。

## DynamicSparseImos

```python
s = DynamicSparseImos([-10**9, 0, 5, 10**9])
s.addClosed(-1, 5, 2)
s.add(0, 10**9, 1)
assert s[0] == 3
assert s[5] == 3
assert s[10**9] == 0
s.removeClosed(-1, 5, 2)
assert s[5] == 1
```

問い合わせ予定の全座標を構築時に渡す。加算区間の端点は登録不要。
半開区間 add(l,r,x)、閉区間 addClosed(l,r,x)。
remove / removeClosed は逆符号の加算（負の値も保持可能）。
未登録座標の取得は KeyError。構築 O(M log M)、更新・取得 O(log M)。
既存 SparseImos は任意の整数座標を build 後に照会する静的方式のまま。

## IntervalEndDP

```python
dp = IntervalEndDP([1,3,4,2])
assert dp.minSwitches(1,1) == 2

def transition(prev, cur, prevSide, curSide):
    if abs(prev-cur) != 1:
        return None
    return int(prevSide != curSide)

assert dp.solve(transition) == 2
```

左右のフラグは左0・右1。最後の1要素も両方向を選べる。
solve の引数は実際の取り出し順で、非対称費用や負費用も対応。最大化は maximize=True。
遷移不能は None、解なしも None。minSwitches 専用高速経路は解なし -1。
空列は費用0。O(N^2) 時間、O(N) 空間。
区間長を固定すると右端が左端から決まるので、1次元配列2本をその場で更新できる。

## AlternatingThresholdSubsequence

```python
s = AlternatingThresholdSubsequence(
    [6,2,9,12,3,7,16], [2,3,4]
)
assert s.isFeasible(3)
assert not s.isFeasible(4)
assert s.maxMultiplier() == 3
assert s.find(3) == [1,3,4,6]  # 0-indexed
```

B は空でない正整数列。各移動で B[j]*X 以上の段差を要求。
既定は上りから、firstUp=False で下りから。X=0 なら等値も許容。
isFeasible は O(N)・追加 O(1)、find は解の添字列または None（追加 O(K)）。
maxMultiplier は正整数の最大値、なければ0を返す。二分探索で O(N log(高さ範囲+2))。
次の移動に有利な極値（上り前は最小・下り前は最大）だけ保持する。

## 巨大 n の二項係数・重複組合せ・全変動量

```python
assert binomialLarge(10**12, 2) == (10**12*(10**12-1)//2) % 998244353
bc = BinomialCoefficient(100)
assert bc.calcLarge(10**12, 2) == binomialLarge(10**12, 2)
assert starsAndBars(2, 5) == 15
assert starsAndBars(6, 3, minimum=[1,2,0], mod=None) == 10
assert variationComponents([3,4,3,4]) == (2,1)
assert totalVariation([3,4,3,4]) == 3
```

binomialLarge は素数 mod（素数判定なし）、min(k,n-k) < mod が必要。
n >= mod に対応。mod=None は厳密整数。通常の BinomialCoefficient.calc は従来の
階乗テーブル方式で、事前計算範囲内のクエリ用。
starsAndBars は上限なし、共通下限または各変数ごとの下限を指定可能。
固定精度 mod で O(min(k,n-k)+log mod)、追加 O(1)（階乗表不要）。

例えば目標列 A を両端から加算して作る計画の数は、必要な減少量を求め、残りを重複組合せで数えられる。

```python
A = [3,4,3,4]
_, decrease = variationComponents(A)
M = A[0] - decrease
print(starsAndBars(M, len(A)+1))  # 15
```

variationComponents はイテレータ対応、空列でも (0,0)、時間 O(N)、追加 O(1)。

## テスト

```sh
python -m unittest discover -s tests -p test_awc0229_0230_utilities.py
```

小規模全探索と比較する（包含、接円と同一円、左右選択、非対称費用、交互部分列、剰余、動的区間加算）。
