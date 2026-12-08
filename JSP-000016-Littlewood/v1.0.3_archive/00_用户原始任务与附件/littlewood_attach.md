# littlewood_attach.md：④ Littlewood 第18轮附件（本机数据、勿重复清单原文）

## §1 本机最新数据（run82，北京 11-19 ~19:10）
```
t=5 r=14 s=9 digits=15 nearest=True n||n√2||||n√3||=1576.36  /n^(1/3)=0.0232587
t=13 r=34 s=23 digits=39 nearest=True n||n√2||||n√3||=3.07668e+10  /n^(1/3)=0.00604199
t=21 r=54 s=37 digits=62 nearest=True n||n√2||||n√3||=1.20036e+19  /n^(1/3)=0.0313744
t=29 r=76 s=50 digits=86 nearest=True n||n√2||||n√3||=1.10203e+27  /n^(1/3)=0.0330437
t=37 r=96 s=64 digits=110 nearest=True n||n√2||||n√3||=3.36228e+34  /n^(1/3)=0.0134182
t=45 r=118 s=78 digits=134 nearest=True n||n√2||||n√3||=1.125e+43  /n^(1/3)=0.0332043
t=53 r=138 s=92 digits=158 nearest=True n||n√2||||n√3||=1.1007e+50  /n^(1/3)=0.00432393
t=61 r=158 s=106 digits=181 nearest=True n||n√2||||n√3||=3.35146e+58  /n^(1/3)=0.017523
t=69 r=180 s=120 digits=206 nearest=True n||n√2||||n√3||=1.44305e+66  /n^(1/3)=0.00558005
t=77 r=200 s=134 digits=229 nearest=True n||n√2||||n√3||=2.09629e+73  /n^(1/3)=0.00107888
identity cases 880 mismatch 0
PASS
exit=0
篡改负对照（sinh(Y−Z)→sinh(Y+Z)）：
identity cases 880 mismatch 880
FAIL
exit=2
littlewood17_units_cert.py --self-test 头部：
POSITIVE CONTROL PASS: 36 exact quartic unit/norm and sinh identities
NON-Pell-multiple check: r=4,s=2,t=1 gives n=478, B_r=12, 12 does not divide 478
```
说明：平衡族 r=2·nint(tlogW/(2logU))、s=nint(tlogW/logV)；第 5 列为 n‖n√2‖‖n√3‖，第 6 列除以 n^{1/3}。

## §2 以下路线已证走不通，勿重复（dead_ends.md 与 frontier.json 中与 Littlewood 相关的原文）
- Littlewood：旧对话 Theorem 19 + 80 位 q —— 已知记录再发现。式 (13) 路线 GPT 自己建议放弃（littlewood_20261118-1525.md）。
- Littlewood：单单位族 ε₂^{2j+1}，D_j=(u^{2j+1}−u^{−3(2j+1)})/(4√6)→∞（replies/littlewood_20261118-1845.md；本机 ✔）。
- Littlewood：Pell 单位 1+√2 归约到 liminf‖ξ r^k‖=0 —— 即 Chowla–DeLeon 1968 充分条件（已知，未证）（replies/littlewood_20261118-1448.md）。
- Littlewood：Peck/BdM/DFH 两坐标凸体 —— 只得 n‖n√2‖‖n√3‖ ≤ C²n^{1/3}/log n（DFH Thm 3 已有），压到 C/log n 体积低于 Minkowski 阈值，不可行（replies/littlewood_20261118-1505.md）。按规则24 暂停 Littlewood。
- Littlewood：固定 K 个有理共振孔覆盖 / 有限状态外包图——避开集含开区间（引理16.3）；子空间定理只给"过好逼近有限"的下界（Schmidt 专门化，K）。
- Littlewood：用 Q(√2)、Q(√3)、Q(√6) 单位的乘积 U^rV^sW^t（单个乘法轨道、任意平衡指数）取系数作 (n,x,y)——定理17.3：乘积 ≥ n^{1/3}/(log n)^C，发散（replies/littlewood_20261119-1850.md，恒等式本机 800 位核）。须换加法抵消或非单位范数层机制。
- （frontier 死胡同 bigger-n-records）只刷更大 n 的数值记录，或反复改写 H(T) 等价形式，不是新机制。
- （frontier 死胡同 peck-convex-body）Peck/BdM/DFH 两坐标凸体压到 C/log n 体积低于 Minkowski 阈值，不可行。
- （frontier 死胡同 lower-fixed-threshold）沿 Pell 分母继续压固定阈值（1/4→3/14→…）：原理上推不到 0，且属 Dubickas 已研究的 sup liminf 常数问题。
- （frontier 死胡同 lw-fixedK-hole-cover）用固定 K 个有理共振孔覆盖 {q_j√3} 或有限状态外包图证明 Littlewood：引理16.3 显示避开集含开区间；外包图 SCC 不是真实轨道。
- （frontier 死胡同 lw-multiplicative-unit-orbits）用 Q(√2),Q(√3),Q(√6) 单位的乘积 U^rV^sW^t（任意有限个乘法单位方向、单个乘法轨道）取系数作 (n,x,y)：定理17.3 乘积 ≥ n^{1/3}/polylog（r17，本机核）。须换加法抵消/非单位范数层机制。
