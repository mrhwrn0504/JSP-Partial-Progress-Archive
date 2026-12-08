# eg_attach.md：③b EG 第41轮附件（本机数据、勿重复清单原文、规则53六处修改）

## §1 本机最新数据（run82，北京 11-19 ~19:10）
```
(1, 2) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
(1, 3) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
(1, 4) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
(2, 3) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
(2, 4) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
(3, 4) closed True H1-current0 True index 5 norms [5, 25, 55, 125] extra primes [11] factor-fail [] OK
ALL OK
exit=0

篡改负对照（改 W32 第 11 字母）：
FAIL
exit=2

EG_round40_certificate.py 主运行尾部：
PASS G=F5^2 rtimes D8, |G|=200, O2=1, quotient images (reflection,reflection,central half-turn); simple 8-word abababab
R SIMPLE-QUOTIENT GRID: 1017 fully checked quotient projections; by m {3: 48, 4: 162, 5: 294, 6: 513}
CYCLE LENGTHS: {4: 189, 8: 358, 16: 470} (all exact 4/8/16 witnesses)
OBSTRUCTION: order30 Cayley sign model: 16-word simple mod5; lift mod25 has voltage -5 (mod25).
H HALF-TURN GRID: 6 O2-free true Cayley groups; all witnessed 8/16 cycles.
FAMILY 6p^4: no 4/8/16 for p=5,7,11; 32 integral certificate; rooted DFS {5: 97602, 7: 97602, 11: 97602}
p>=11 reduction: any edge signed current in a nonbacktracking <=16 walk has |c_e|<=8<p.
NEW INFINITE THEOREM: m=5, every p!=5 tau-simple quotient: universal 32 word is simple.
  Exact integer cyclotomic norm set {5,25,55,125}; p=11 individually checked in both 2D heads.
  Six geometry classes; each integral projection has maximal-minor gcd 5.
ALL ROUND-40 POSITIVE CERTIFICATES PASSED in 1.146 seconds
exit=0
```
- 自建模型：G_Z=Z[ζ5]⋊D10，r 作用为乘 ζ，t 作用为复共轭；a=(0,t)、b=(1−ζ^s, r^s t)、c=(μ(1−ζ^t), r^t t)，μ∈{2, ζ+ζ⁻¹, 1+ζ+ζ⁻¹, 3+ζ+ζ⁻¹, 2+ζ+ζ⁻¹} 结果相同。
- 注意：若 b、c 的电压是同一个 y 的上边缘（例如 μ=1），模型退化（像为 0）。
- 手算：m=5 时 H1⊗Q ≅ 2ε⊕τ⊕τ'（3·Ind_{C2}(sgn) − 正则 + 平凡）。

## §2 以下路线已证走不通，勿重复（dead_ends.md 中与 EG 相关的原文）
- EG：只用两两弦约束 —— GPT 自给反例 (0,2),(1,6) 圈长 {3,6,7,9,10}，不够（replies/eg_20261118-1448.md）。
- EG：继续抬 Hamilton 有限阈值（已到 n≥130，本机 DFS 复现）—— 不触及一般证明（规则 24）。
- EG：只用恒零整数电流的通用二幂词 + 简单不可约商推 31.B——m=3,p=5 的 30 阶符号商反例（r39 脚本本机复跑）。另：31.B 商像分类必须含"两反射+中心半转"H 类（200 阶群，本机核）。
- EG：把 31.B 约化为"每个不可约/简单商上各有短二幂圈"，或把模 p 闭合词逐层提升到 p^k——G5（阶 3750，m=3 完整模 5 同调覆盖）所有简单商都有 4/8/16 圈而自身最短二幂圈为 32；m=3 符号模 16 字 ababacabacacacbc 模 5 简单闭合、模 25 电压 −5（replies/eg_20261119-1850.md 附件，本机复跑）。须用整数电流恒零或依赖核 L 的统一闭字。
- （frontier.json 死胡同 finite-hamilton-threshold）继续抬三次 Hamilton 图的有限阈值，或穷举 ≤48 点三次图 / ≤40 点全部图：文献已覆盖，价值低。
- （frontier.json 死胡同 eg-universal-zero-current-only）只用恒零整数电流（[N,N] 中）的通用二幂词 + 简单不可约商推 31.B：30 阶符号商反例（r39，本机复跑）。须改用依赖核关系 L=ker(H1→V) 的词。
- （frontier.json 死胡同 eg-simple-quotient-reduction）把 31.B 约化为'每个不可约/简单商上各有短二幂圈'或'模 p 闭合词逐层提升到 p^k'：G5（阶 3750）反例与 16 字模 25 失败（r40）。

## §3 规则 53：eg_thm27.tex 定稿须修正的六处（审稿人报告）
请输出一份完整定稿（LaTeX，论文格式，所有引理全文），并修正审稿人列出的 6 处：(1) r28 间距表改用循环间距；(2) d6 补丁并入引理24.1正文；(3) 定理25.1正文列出 R8 字（可用 ababcbac、abcbcbac、abcbacac、ababacbc），说明 R4 字为什么是简单圈；(4) 补 C1 归约一行（对合两两之差生成 H、共轭作用为取逆）；(5) 写明 1∉S、t∉H；(6) 删去“4q=0 给 16 圈”。文件名 eg_thm27.tex，请做成可下载附件。
