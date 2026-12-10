# Dahan 2026 两篇 Erdős--Straus 论文与项目交叉核对

**检索基准：2026-12-02**\
**文献：**

-   Benjamin Dahan, *Sieve dimension and search depth for the
    Erdős--Straus conjecture, n≡1 (mod 24)*, arXiv:2608.24035v2,
    2026-11-05：<https://arxiv.org/abs/2608.24035>
-   Benjamin Dahan, *Composite witness sieves, Kneser--Plancherel
    containers, and the exponent 5/7 for the Erdős--Straus conjecture*,
    arXiv:2611.08717v1, 2026-11-05：<https://arxiv.org/abs/2611.08717>

## 1. R156 Type II 正规形不是新颖的首发结果

Dahan Theorem 3.9 对素数 `n≡1 (mod 4)` 给出：

$$
4/n\text{ 有 Type II 分解}\iff \exists u,a\ge1,\ \gcd(u,a)=1,\ \exists s\mid an+u:\ s\equiv-1\pmod{4ua}.
$$

这与项目 R156 的

$$
s\mid ap+u,\qquad s\equiv-1\pmod{4ua},\qquad \gcd(a,u)=1
$$

完全一致（变量名不同）。项目应把 R156 标注为"独立重推/重发现；Dahan 2026
Theorem 3.9
已公开同一正规形"，并保留项目自己对参数上界、回归例子和整数恒等式的审计成果。

Dahan Theorem 3.14 还给出 Type I 对偶：

$$
4/n\text{ 有 Type I 分解}\iff \exists u,a\ge1,\ \gcd(u,a)=1,\ u<n,\ \exists s\mid an+u:\ s\equiv-n\pmod{4ua}.
$$

这给出统一的两通道表示。不能把 Type I/II 两个余数条件混为一个。

## 2. 14个 hyperbolic-blind primes 的外部证书

Dahan Proposition 3.8 列出 `n≤5×10^9` 的14个素数，它们全部不在 `a=1` 的
hyperbolic family 中；Proposition 3.13 证明它们全部在自由 modulator
`a≤5` 的 Type II 家族中。

          n   u   a      s   v=(an+u)/s   c=(u+v)/a
  --------- --- --- ------ ------------ -----------
        409   1   2      7          117          59
        577   1   2      7          165          83
       5569   1   2     47          237         119
       9601   1   2    111          173          87
      23929   1   2      7         6837        3419
      83449   3   2    791          211         107
     102001   5   3   1319          232          79
     329617   1   2     15        43949       21975
     712321   1   2     23        61941       30971
    1134241   1   2      7       324069      162035
    1724209   1   2     39        88421       44211
    1726201   1   2   1983         1741         871
    5212561   1   2     87       119829       59915
    8813281   1   5   2099        20994        4199

本包脚本对14行逐一检查：

1.  `n` 是素数且 `n≡1 (mod 24)`；
2.  `gcd(u,a)=1`；
3.  `s | an+u` 且 `s≡−1 (mod 4ua)`；
4.  `uv | K`, 其中 `K=(n+c)/4`；
5.  按 Dahan Theorem 2.3 构造
    `σ=(K/u)a`，`x=K`，`y=σn`，`z=nσK/(cσ−K)`，得到正整数分母；
6.  以整数恒等式 `4xyz=n(xy+xz+yz)` 精确核验。

执行记录：`dahan14_audit_runlog.txt` 与
`verify_dahan14_exact_typeII_witnesses_independent.py` 的独立 replay
日志。CSV/JSON 含全部三元组和中间参数。

## 3. Dahan Proposition 3.13 的表格排印错误

Proposition 3.8 的正确素数清单中有 `1724209`。但 Proposition 3.13
的表格第4列写成 `1742409`，并给 `(u,a,s)=(1,2,39)`。

精确核对：

-   `1742409 = 3² × 193601`，因此不是素数；
-   `2×1742409+1` 不被39整除；
-   `1724209` 是素数，且 `2×1724209+1` 被39整除，满足表格参数。

所以这是表格中的数字笔误，应更正为 `1724209`。这不推翻 Theorem
3.9，也不推翻其余13个证书。

## 4. Dahan 2608.24035 的筛法结果及量词边界

-   固定深度 `J`：Theorem 4.3 给出
    `|E₂(N;J)| ≪_J N/(log N)^{1+A(J)/2}`。
-   固定 shift `c=7`：Theorem 4.15 给出两分支同时失败的素数有
    `asymp N/(log N)^{3/2}` 量级。因此不能把某个固定 shift
    当成全体素数的统一解。
-   Growing depth：Theorem 4.18 取 `J=(log N)^λ`，证明比例1的素数有
    `u,a≤J` 的 Type II 证书，并给出 `N exp(−(κ₁*λ²+o(1))(loglog N)^3)`
    型异常集界，`κ₁*=9/(2π²)`。这是 density-one 结果，不是全称命中。
-   Theorem 3.21 给出区间 `[N,2N]` 上的 factorization-free batch
    decision procedure，复杂度
    `o(N²)`。这是批量算法复杂度，不是每个输入的封口证明。
-   Proposition 4.34 说明限制为单素因子 witness 的 sieve 有 `2/3`
    指数天花板；需要 composite divisor witnesses 才能突破。

## 5. Dahan 2611.08717：异常集指数 5/7

Theorem 7.12 声称对完整异常集 `E(N)`：

$$
|E(N)|\ll N\exp\left(-c'\frac{(\log N)^{5/7}}{(\log\log N)^{2/7}}\right).
$$

这超过 Vaughan 的 `2/3` 指数；其方法包含 growing-depth composite
witnesses、Kneser stabilizer/character containers、semi-composite `s=pq`
congruence sieve 和 Bombieri--Vinogradov
输入。论文另对特定结构化小片层给出 `1-o(1)` 指数。

**不能过度解读：** `N exp(-c(log N)^{5/7}/(loglog N)^{2/7})`
仍可能大于0，不能推出 `E(N)=∅`。作者在摘要和正文明确说 Transversal
Hypothesis T、C17、C76 仍开放；条件有限性依赖未知阈值
`N_*`。该文是预印本，尚非同行评审结论。

### 对项目 R133 的相关性

Theorem 9.7(a) 用 Linnik--Xylouris 构造无穷素数序列，证明 Type II
witness 参数沿该序列必须变大：

$$
\min(uv,s)\ge(1/5-o(1))\log n_Y.
$$

在 GRH 下常数可改为 `1/2`。这与项目"没有统一有界 Type II
深度"的结论方向一致，但量词对象是 Dahan 的 `(u,v,s)` witness
size，不能未经变量转换就与项目中任意 `t` 参数的上界/下界等同。

## 6. 与 Xu Wild 14例审计的关系

V1.2.0 已对 Xu Wild
论文14条展示公式做精确有理数审计：12条按印刷文本通过，p=5569 与
p=8813281 两条失败。Dahan 的自由 modulator Type II 证书对14个
hyperbolic-blind primes
全部提供了另一路精确分解，包括5569与8813281。因此：

-   Xu 的具体排印/参数错误仍应记录；
-   不能把这些公式错误说成 Erdős--Straus 猜想反例；
-   项目可以将 Dahan 14证书作为外部回归测试和替代构造；
-   14个有限样本成功不等于所有困难素数成功。

## 7. 后续最值得做的事

1.  把 R156 Type II 证明逐行与 Dahan Theorem 3.9
    对照，确认变量、范围、`gcd(u,a)=1` 的约化没有漏条件。
2.  把 Dahan Theorem 3.14 的 Type I
    双参数形式纳入项目统一定义，避免只用旧固定 A 判据。
3.  对 Dahan 2611.08717 的 Theorem 7.12 单独做依赖图审查；优先检查
    semi-composite sieve 的 CRT 独立性、Bonferroni 转移和
    Bombieri--Vinogradov 模数范围。
4.  把 Dahan 14证书加入项目 `p<10^7`
    的证书回归集，明确这是一套外部来源的 Type II 证书。
