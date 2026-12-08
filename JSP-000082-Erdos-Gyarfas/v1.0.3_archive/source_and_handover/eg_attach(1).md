# eg_attach.md：③b EG 第42轮附件（本机数据、勿重复清单原文、定理40.1 改写要点、规则53 核对结果）

## §1 本机最新数据（run84，北京 11-19 ~20:40；analysis/run84/）
### 1.1 你的证书主运行尾部（EG_round41_certificate.py --output-dir eg_out，exit 0）
```
  Six geometry classes; each integral projection has maximal-minor gcd 5.
PASS G=F5^2 rtimes D8, |G|=200, O2=1, quotient images (reflection,reflection,central half-turn); simple 8-word abababab
PASS modular simple-quotient heads m=3,p=3: 1 generating triples, sign multiplicity 2
PASS modular simple-quotient heads m=5,p=5: 6 generating triples, sign multiplicity 2
PASS modular simple-quotient heads m=6,p=3: 9 generating triples, sign multiplicity 2, plus one parity character
PASS m=3 coprime infinite theorem: 16 pure-tau or 32 mixed, exact integer content {1,2,3}; real Cayley samples 5/7/11/13
PASS 34 pure cyclotomic branches: m3=1, m4=6, m6=27; exact integer projection, no allowed-prime collisions
PASS m=6 exact integral W32 and Phi3 separation: all 9 reflection geometries; all primes >=5
PASS exceptional prime indecomposable quotients p|m: (3,3), (5,5), (6,3), genuine collisions in universal 32 word
PASS p-adic negative data: mod5 closed != mod25; W-g-W-g closed but length34 and collides
ALL ROUND41 ASSERTIONS PASS. m3 unconditional coprime R, m6 tau3 head, pure factors; ramified exceptions explicit.
exit=0
```
负对照：mutate-letter / ramified-lattice / mutate-voltage / twist-bridge 全部 EXPECTED FAIL，exit 2。

### 1.2 本机独立检验：定理41.1（my_eg41_m3.py，自建 V⋊D6，节选）
```
n=  5 tau      t0 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  5 tau      t1 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  5 tau      t2 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  5 e+tau    t0 short=16 U16=False U32=[True, False] [mixed -> some U32^(i)] pred_ok=True OK
n=  5 e+tau    t1 short=16 U16=False U32=[True, False] [mixed -> some U32^(i)] pred_ok=True OK
n=  5 e+tau    t2 short=16 U16=True U32=[False, True] [mixed -> some U32^(i)] pred_ok=True OK
n=  5 e+e+tau  t0 short=None U16=False U32=[True, True] [mixed -> some U32^(i)] pred_ok=True OK
n=  5 e+e+tau  t2 short=None U16=False U32=[True, True] [mixed -> some U32^(i)] pred_ok=True OK
n=  7 tau      t0 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  7 tau      t1 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  7 tau      t2 short=16 U16=True U32=[False, False] [V^R=0 -> U16] pred_ok=True OK
n=  7 e+tau    t0 short=16 U16=False U32=[True, False] [mixed -> some U32^(i)] pred_ok=True OK
n=  7 e+tau    t1 short=None U16=False U32=[True, True] [mixed -> some U32^(i)] pred_ok=True OK
n=  7 e+tau    t2 short=16 U16=False U32=[True, True] [mixed -> some U32^(i)] pred_ok=True OK
instances 61
ALL OK
exit=0
```
说明：short=None 表示 DFS 证实不存在长 4/8/16 的简单圈（此时只能靠 U32）。篡改（U16、U32 各改一字母）→ FAIL，exit 2。

### 1.3 本机独立检验：定理41.2（my_eg41_m6.py，自建 V⋊D12）
```
(s,t)=(1,2) word=acbacbcbabca.. tested=12 simple_closed=12 OK
(s,t)=(1,3) word=cbacbabacabc.. tested=9 simple_closed=9 OK
(s,t)=(1,4) word=cbacbabacabc.. tested=18 simple_closed=18 OK
(s,t)=(1,5) word=bcabcacabacb.. tested=15 simple_closed=15 OK
(s,t)=(2,3) word=acbacbcbabca.. tested=16 simple_closed=16 OK
(s,t)=(2,5) word=bcabcacabacb.. tested=16 simple_closed=16 OK
(s,t)=(3,4) word=acbacbcbabca.. tested=11 simple_closed=11 OK
(s,t)=(3,5) word=bcabcacabacb.. tested=19 simple_closed=19 OK
(s,t)=(4,5) word=acbacbcbabca.. tested=15 simple_closed=15 OK
instances 131
ALL OK
exit=0
```
额外块包括 ε、χ±、τ6、τ3（模 3）、ε（模 9）等；46 个实例带 3-主分量。篡改一字母 → exit 2。

## §2 以下路线已证走不通，勿重复（dead_ends.md 与 frontier.json 中与 EG 相关的原文）
- EG：只用两两弦约束 —— GPT 自给反例 (0,2),(1,6) 圈长 {3,6,7,9,10}，不够（replies/eg_20261118-1448.md）。
- EG：继续抬 Hamilton 有限阈值（已到 n≥130，本机 DFS 复现）—— 不触及一般证明（规则 24）。
- EG：只用恒零整数电流的通用二幂词 + 简单不可约商推 31.B——m=3,p=5 的 30 阶符号商反例（r39 脚本本机复跑）。另：31.B 商像分类必须含"两反射+中心半转"H 类（200 阶群，本机核）。
- EG：把 31.B 约化为"每个不可约/简单商上各有短二幂圈"，或把模 p 闭合词逐层提升到 p^k——G5（阶 3750，m=3 完整模 5 同调覆盖）所有简单商都有 4/8/16 圈而自身最短二幂圈为 32；m=3 符号模 16 字 ababacabacacacbc 模 5 简单闭合、模 25 电压 −5（replies/eg_20261119-1850.md 附件，本机复跑）。须用整数电流恒零或依赖核 L 的统一闭字。
- EG：p|m 主核（m=3,p=3；m=5,p=5；m=6,p=3）用单一固定通用 W32、单层 (1−ζ)-adic 赋值链（dim Hom_D(M,F_p^ε)=2 ⇒ ≥p+1 个互不包含的指数 p 核格，不能全序），或 ε-扭转加倍 W·a·W·a（长 2L+2=34、自交）——r41 真实 Jordan 半直积（O₂=1）反例，本机复跑（replies/eg_20261119-2035.md §6）。须按核格分类选词，或用长 b 的桥使 L+b=2^k 并另证非碰撞。
- （frontier 死胡同 finite-hamilton-threshold）继续抬三次 Hamilton 图的有限阈值，或穷举 ≤48 点三次图 / ≤40 点全部图：文献已覆盖，价值低。
- （frontier 死胡同 eg-universal-zero-current-only）只用恒零整数电流（[N,N] 中）的通用二幂词 + 简单不可约商推 31.B：30 阶符号商反例（r39，本机复跑）。须改用依赖核关系 L=ker(H1→V) 的词。
- （frontier 死胡同 eg-simple-quotient-reduction）把 31.B 约化为'每个不可约/简单商上各有短二幂圈'或'模 p 闭合词逐层提升到 p^k'：G5（阶 3750）反例与 16 字模 25 失败（r40，本机复跑）。须用整数电流恒零或依赖核 L 的统一闭字。
- （frontier 死胡同 eg-pm-fixed-word-or-chain）p|m 主核（m=3,p=3；m=5,p=5；m=6,p=3）用单一固定通用 W32、单层 (1−ζ)-adic 赋值链（核格不全序，≥p+1 个互不包含）或 ε-扭转加倍 WaWa（长 2L+2=34、自交）：r41 真实 Jordan 半直积反例（本机复跑）。须按核格分类选词，或带桥长 b 使 L+b=2^k 并证非碰撞。

## §3 定理40.1 送审版须改写的四处（DeepSeek 初审 run82 + 我方判断；原文 prompts/queue/deepseek_run82_fixes.md）
1. 第(2)步"H 交换性与第(3)步不衔接"——**异议不成立（误读）**。第(2)步只在"r 对每个 V_p/pV_p 平凡"分支里断言 H=⟨V,g⟩ 交换：g 的共轭作用阶整除 5（g⁵∈V 作用平凡），Aut(V_p)→Aut(V_p/pV_p) 的核是 p-群且 p≠5，故作用平凡 ⇒ g 中心化 V ⇒ ⟨V,g⟩ 交换、指数 2，用 27.1。r 非平凡的情形正是第(3)步的"否则"分支，不需要 H 交换。DeepSeek 引的 Schur–Zassenhaus/对角化与此无关。
   → 请在定稿中把第(2)(3)步写成显式的二分："情形 A：r 在全部 V_p/pV_p 上平凡（⇒ 在 V 上平凡）；情形 B：存在 p 使其非平凡"，并写出"g⁵∈V ⇒ 作用阶 | 5"这一行。
2. 第(8)步"重数1⇒核唯一 推不出 d_ij∉L"——**异议不成立，但原文少写一行**。完整链：设 π:V→S 为第(3)步的 τ/U5 型单商，则 L=ker(N_ab→V) ⊆ K_S:=ker(N_ab→V→S)。因 τ（或 U5）在 H1⊗F_p 中重数 1（U5 时 End=F_{p²}），任何非零等变 N_ab→S 的核都等于 K_S=ker(F_{s,t} mod p 再投到该因子)。第(6)(7)步证明每个同底差在 F_p[ζ5] 中是单位（范数 ∈{5,25,55,125}，p≠5,11）或 p=11 时在两个 τ 因子上均非零，故 d_ij∉K_S ⊇ L。
   → 请在第(8)步补写"L⊆K_S 且 d_ij 在 S 上的像非零（由(6)(7)）⇒ d_ij∉L"，并注明 Norm 与 p 互素 ⇔ 在 F_p[x]/Φ5 每个因子上非零。
3. "多主分量需逐因子"——**不成立**：只需选一个 p 和一个单商 S；N_ab→V→V_p→V_p/pV_p→S 是满射，其余主分量（含 5-主核）只使 L 更小，不影响 L⊆K_S。混合核推论同理成立。请在推论处写一句。
4. 仍待补（非 DeepSeek 指出，我方自查）：明写"三个互异反射生成 D10"（5 为素数）、(s,t) 六种规范化所用的自同构/交换 b,c 的理由。


## §4 规则 53：eg_thm27.tex 六处修改本机核对结果（全部 ✔）
(1) 引理24.1 碰撞表用循环间距 min(j−i,16−(j−i))，14 行间距本机逐个复算 ✔；(2) gap-6 四情形 3v、u−2v、u+3v、2u−v 并入 24.1 正文 ✔；(3) 定理25.1 列出 R8 字 ababcbac/abcbcbac/abcbacac/ababacbc 及闭合关系 3u、3u−v、2u+v、u+2v（本机在广义二面体模型手算端点一致）并解释 R4 字简单性 ✔；(4) C1 归约 H=<ba,ca>、a 共轭取逆 ✔；(5) 1∉S、C2 中 t∉H ✔；(6) 删去'4q=0 给 16 圈'，改为 ord(s)=4 或 8 ✔。本轮只需补参考文献节，正文不动。
