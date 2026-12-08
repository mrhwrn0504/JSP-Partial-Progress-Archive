# littlewood_attach.md：④ Littlewood 第19轮附件（本机数据、勿重复清单原文、定理17.3 补写要点）

## §1 本机最新数据（run84，北京 11-19 ~20:40；analysis/run84/）
### 1.1 第18轮断言的本机独立核（my_lw18.py，mpmath 60 位 + 整数；你的 littlewood18_collision_cert.py 未能下载、未复跑）
```
PASS C1 0.0099567822478280142986
PASS C2 max n|ratio-1|=0.319126
PASS C3 max err 0.0
PASS C4 diffs 0.42396283, 0.41579248, 0.41536258, 0.41535252, 0.41535247, 0.41535247
PASS C5 min dist*(8H)^3=46.6533
PASS C6 hits=5 bad=0 (N=2^8..2^18, eps=1)
PASS C7 117 seeds checked
ALL OK
exit=0
```
C1 n=41 例；C2 |ab|/n 与 4√6·n|st| 之比；C3 双曲十字面积；C4 dyadic 面积和减主项（收敛到 0.41535）；C5 ‖h√2+k√3‖·(8H)^3 的最小值（H≤150）；C6 引理18.3（N=2^8..2^18，ε=1，命中 5 次全部满足 |ab|<εn）；C7 引理18.2 的种子界。篡改（4√6→4√5、面积公式去掉 1/4）→ exit 2。

### 1.2 Bohr 集 + 抽屉原理自检（my_lw_bohr_pigeon.py，mpmath 50 位）
```
K=6 r=6 strings=238 lambda^r=198 best m=20586 m||m√2||||m√3||=0.016876
K=6 r=8 strings=1392 lambda^r=1154 best m=16477 m||m√2||||m√3||=0.059687
K=6 r=10 strings=8118 lambda^r=6726 best m=326491 m||m√2||||m√3||=0.013466
K=6 r=12 strings=47320 lambda^r=39202 best m=4628523 m||m√2||||m√3||=0.0018488
K=10 r=6 strings=238 lambda^r=198 best m=326491 m||m√2||||m√3||=0.013466
K=10 r=8 strings=1392 lambda^r=1154 best m=326491 m||m√2||||m√3||=0.013466
K=10 r=10 strings=8118 lambda^r=6726 best m=326491 m||m√2||||m√3||=0.013466
K=10 r=12 strings=47320 lambda^r=39202 best m=51448791 m||m√2||||m√3||=0.039631
min over runs 0.0018488
```

## §2 以下路线已证走不通，勿重复（dead_ends.md 与 frontier.json 中与 Littlewood 相关的原文）
- Littlewood：旧对话 Theorem 19 + 80 位 q —— 已知记录再发现。式 (13) 路线 GPT 自己建议放弃（littlewood_20261118-1525.md）。
- Littlewood：单单位族 ε₂^{2j+1}，D_j=(u^{2j+1}−u^{−3(2j+1)})/(4√6)→∞（replies/littlewood_20261118-1845.md；本机 ✔）。
- Littlewood：Pell 单位 1+√2 归约到 liminf‖ξ r^k‖=0 —— 即 Chowla–DeLeon 1968 充分条件（已知，未证）（replies/littlewood_20261118-1448.md）。
- Littlewood：Peck/BdM/DFH 两坐标凸体 —— 只得 n‖n√2‖‖n√3‖ ≤ C²n^{1/3}/log n（DFH Thm 3 已有），压到 C/log n 体积低于 Minkowski 阈值，不可行（replies/littlewood_20261118-1505.md）。按规则24 暂停 Littlewood。
- Littlewood：固定 K 个有理共振孔覆盖 / 有限状态外包图——避开集含开区间（引理16.3）；子空间定理只给"过好逼近有限"的下界（Schmidt 专门化，K）。
- Littlewood：用 Q(√2)、Q(√3)、Q(√6) 单位的乘积 U^rV^sW^t（单个乘法轨道、任意平衡指数）取系数作 (n,x,y)——定理17.3：乘积 ≥ n^{1/3}/(log n)^C，发散（replies/littlewood_20261119-1850.md，恒等式本机 800 位核）。须换加法抵消或非单位范数层机制。
- Littlewood：对 1/N 宽矩形 / 双曲十字直接做单频 Fourier（Erdős–Turán）截断，只用代数下界 ‖h√2+k√3‖≥(8H)^{-3}——H≳N^{1/3} 后单频估计不优于平凡 N，得不到 o(log N) 的累计 discrepancy；随机相位/参数平均模型的期望 ε log N 不能转移到固定 (√2,√3)（replies/littlewood_20261119-2035.md §3–4，本机 mpmath 核）。
- （frontier 死胡同 bigger-n-records）只刷更大 n 的数值记录，或反复改写 H(T) 等价形式，不是新机制。
- （frontier 死胡同 peck-convex-body）Peck/BdM/DFH 两坐标凸体压到 C/log n 体积低于 Minkowski 阈值，不可行。
- （frontier 死胡同 lower-fixed-threshold）沿 Pell 分母继续压固定阈值（1/4→3/14→…）：原理上推不到 0，且属 Dubickas 已研究的 sup liminf 常数问题。
- （frontier 死胡同 lw-fixedK-hole-cover）用固定 K 个有理共振孔覆盖 {q_j√3} 或有限状态外包图证明 Littlewood：引理16.3 显示避开集含开区间；外包图 SCC 不是真实轨道。
- （frontier 死胡同 lw-multiplicative-unit-orbits）用 Q(√2),Q(√3),Q(√6) 单位的乘积 U^rV^sW^t（任意有限个乘法单位方向、单个乘法轨道）取系数作 (n,x,y)：定理17.3 乘积 ≥ n^{1/3}/polylog（r17，本机核）。须换加法抵消/非单位范数层机制。
- （frontier 死胡同 lw-single-freq-fourier-rect）对 1/N 宽矩形/双曲十字直接做单频 Fourier（Erdős–Turán）截断，只用代数下界 ‖h√2+k√3‖≥(8H)^{-3}：H≳N^{1/3} 后单频估计不优于平凡 N，给不出 o(logN) 的累计 discrepancy（r18 §4，本机核下界）。随机相位/参数平均模型的期望 εlogN 也不能转移到固定 (√2,√3)。

## §3 定理17.3 初审意见与我方判断（DeepSeek 初审 run82；原文 prompts/queue/deepseek_run82_fixes.md）
1. Baker–Wüstholz 用法——**异议不成立**。X−Z=r·logU−t·logW 是整系数两对数线性形式，Baker–Wüstholz（或 Laurent 两对数界）给 |Λ| ≥ exp(−C·log B)=B^{−C}，B=max(r,t)≤H，即 ≫H^{−C0}；DeepSeek 写的 "(log max)^{−C}" 是错的形式。
   → 请补：(i) Λ≠0 的理由（U=1+√2、V=2+√3、W=5+2√6 分属三个不同二次子域且非单位根 ⇒ U^r≠W^t、V^s≠W^t）；(ii) 引用的具体定理编号与 B 的定义，C0 只依赖 U,V,W。
2. n≍e^{X+Y+Z} 缺常数——**小修**：报告第 119 行已给 n=EBD+FAC 全正项、各因子与 e^X,e^Y,e^Z 比例有界；请把两侧显式常数写出（主项系数 1/(4√6) 量级）。
3. "最近整数 ⇒ Littlewood 乘积 →∞"方向错误——**异议不成立（DeepSeek 混淆了子族下界与 liminf）**：定理17.3 是该三参数子族上的下界，结论"子族上 n‖n√2‖‖n√3‖→∞"正确，意思是这个子族对证明 Littlewood 无用；它不蕴含 (√2,√3) 的 liminf>0。请在陈述里加一句"仅限该子族，不涉及整体 liminf"。

