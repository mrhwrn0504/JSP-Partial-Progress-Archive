# littlewood_attach.md：④ Littlewood 第20轮附件（本机数据、勿重复清单原文）

## §1 本机数据（北京 11-19 ~21:50，analysis/run86/logs/）
- littlewood19_additive_cert.py --self-test --max-k 20 → exit 0（k=4..8 分母与乘积打印，如 k=4 n=120307596856290、P≈1.0963e11）；--negative-control → "EXPECTED FAILURE: corrupted gamma=(7, 5, 4, 2) has N=-239, not N=1" exit 2。
- littlewood18_collision_cert.py（第18轮补交，SHA-256 971bb7d9…）--self-test → 4 个正对照 PASS、"Finite collisions verified: 133" exit 0；--negative-control → "wrong quadratic norm x^2 + 2 n^2 gives 3 instead of -1" exit 2。
- 评分：r14 54、r15 59、r16 52、r17 50、r18 43、r19 55（进展长期 5–8/30）。

## §2 以下路线已证走不通，勿重复（dead_ends.md 与 frontier.json 中与 Littlewood 相关的原文）
<!--CONTEXT-->
- Littlewood：旧对话 Theorem 19 + 80 位 q —— 已知记录再发现。式 (13) 路线 GPT 自己建议放弃（littlewood_20261118-1525.md）。
- Littlewood：单单位族 ε₂^{2j+1}，D_j=(u^{2j+1}−u^{−3(2j+1)})/(4√6)→∞（replies/littlewood_20261118-1845.md；本机 ✔）。
- Littlewood：Pell 单位 1+√2 归约到 liminf‖ξ r^k‖=0 —— 即 Chowla–DeLeon 1968 充分条件（已知，未证）（replies/littlewood_20261118-1448.md）。
- Littlewood：Peck/BdM/DFH 两坐标凸体 —— 只得 n‖n√2‖‖n√3‖ ≤ C²n^{1/3}/log n（DFH Thm 3 已有），压到 C/log n 体积低于 Minkowski 阈值，不可行（replies/littlewood_20261118-1505.md）。按规则24 暂停 Littlewood。
- Littlewood：固定 K 个有理共振孔覆盖 / 有限状态外包图——避开集含开区间（引理16.3）；子空间定理只给"过好逼近有限"的下界（Schmidt 专门化，K）。
- Littlewood：用 Q(√2)、Q(√3)、Q(√6) 单位的乘积 U^rV^sW^t（单个乘法轨道、任意平衡指数）取系数作 (n,x,y)——定理17.3：乘积 ≥ n^{1/3}/(log n)^C，发散（replies/littlewood_20261119-1850.md，恒等式本机 800 位核）。须换加法抵消或非单位范数层机制。
- Littlewood：对 1/N 宽矩形 / 双曲十字直接做单频 Fourier（Erdős–Turán）截断，只用代数下界 ‖h√2+k√3‖≥(8H)^{-3}——H≳N^{1/3} 后单频估计不优于平凡 N，得不到 o(log N) 的累计 discrepancy；随机相位/参数平均模型的期望 ε log N 不能转移到固定 (√2,√3)（replies/littlewood_20261119-2035.md §3–4，本机 mpmath 核）。
- Littlewood：沿单一线性递推分母族（如 √2 的 Pell 分母 q_j）压 liminf‖q_jα‖ 的固定阈值（r15 的 3/14 类）——Dubickas 2014（Carpathian J. Math. 30:79–86）对 a≥b 二阶递推给出最佳常数，Chen–Ye–Zheng arXiv:2604.14036 给极限值间距下界；这类阈值推不到 0，对 (√2,√3) 的 Littlewood 无贡献。依据：replies/littlewood_20261119-1700.md，mathematicians_notes 第 20–21 条。
- （frontier 死胡同 bigger-n-records）只刷更大 n 的数值记录，或反复改写 H(T) 等价形式，不是新机制。
- （frontier 死胡同 peck-convex-body）Peck/BdM/DFH 两坐标凸体压到 C/log n 体积低于 Minkowski 阈值，不可行。
- （frontier 死胡同 lower-fixed-threshold）沿 Pell 分母继续压固定阈值（1/4→3/14→…）：原理上推不到 0，且属 Dubickas 已研究的 sup liminf 常数问题。
- （frontier 死胡同 lw-fixedK-hole-cover）用固定 K 个有理共振孔覆盖 {q_j√3} 或有限状态外包图证明 Littlewood：引理16.3 显示避开集含开区间；外包图 SCC 不是真实轨道。
- （frontier 死胡同 lw-multiplicative-unit-orbits）用 Q(√2),Q(√3),Q(√6) 单位的乘积 U^rV^sW^t（任意有限个乘法单位方向、单个乘法轨道）取系数作 (n,x,y)：定理17.3 乘积 ≥ n^{1/3}/polylog（r17，本机核）。须换加法抵消/非单位范数层机制。
- （frontier 死胡同 lw-single-freq-fourier-rect）对 1/N 宽矩形/双曲十字直接做单频 Fourier（Erdős–Turán）截断，只用代数下界 ‖h√2+k√3‖≥(8H)^{-3}：H≳N^{1/3} 后单频估计不优于平凡 N，给不出 o(logN) 的累计 discrepancy（r18 §4，本机核下界）。随机相位/参数平均模型的期望 εlogN 也不能转移到固定 (√2,√3)。
<!--/CONTEXT-->
