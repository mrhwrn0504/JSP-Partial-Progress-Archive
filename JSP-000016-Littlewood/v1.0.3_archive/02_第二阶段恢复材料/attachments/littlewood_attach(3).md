# littlewood_attach.md：④ Littlewood 第21轮附件（本机数据、勿重复清单原文）

## §1 本机数据
- [run86][Littlewood r19] littlewood19_additive_cert.py --self-test --max-k 20 exit 0、--negative-control exit 2 ✔；本机独立 my_lw19.py（mpmath 600 位 + Z[√2,√3] 整数运算）：N(γ)=N(η)=1、η=γ²(1+√2)² 精确、对数嵌入 2×2 子式 −4.643≠0；k=4..40 自然分子 x=2B、y=3C 为最近整数，P_k>(√6/64)800^k；P_k/((√6/16)·803.59437844319^k) 在 k=40 为 1.000002；定理19.2：60 个随机 2–3 单位加法族 log P/log n 最小 0.629（≥1/3），界不紧。
- [run86][Littlewood r18] littlewood18_collision_cert.py --self-test 133 碰撞 exit 0、负对照 exit 2 ✔。
- [run87][Littlewood r20] littlewood20_kill_cert.py：ChatGPT 端 "Couldn't load"，未取得、未复跑（U）。r20 的 γ 共轭区间、28·0.49·0.349>4、P(2A_k)=8P(A_k) 待复跑。
- 评分：r17 50、r18 43、r19 55、r20 42（进展 ≤6/30，均为排除族）。

## §2 以下路线已证走不通，勿重复
<!--CONTEXT-->
- Littlewood：旧对话 Theorem 19 + 80 位 q——已知记录再发现。
- Littlewood：单单位族 ε₂^{2j+1}，D_j→∞。
- Littlewood：Pell 单位 1+√2 归约到 liminf‖ξ r^k‖=0——Chowla–DeLeon 1968 充分条件（已知，未证）。
- Littlewood：Peck/BdM/DFH 两坐标凸体压到 C/log n——体积低于 Minkowski 阈值。
- Littlewood：固定 K 个有理共振孔覆盖 / 有限状态外包图——避开集含开区间。
- Littlewood：Q(√2)、Q(√3)、Q(√6) 单位乘积 U^rV^sW^t——乘积 ≥ n^{1/3}/(log n)^C。
- Littlewood：对 1/N 宽矩形 / 双曲十字做单频 Fourier（Erdős–Turán）截断——H≳N^{1/3} 后不优于平凡。
- Littlewood：沿单一线性递推分母族压 liminf‖q_jα‖ 的固定阈值（3/14 类）——推不到 0。
- Littlewood：固定单位轨道加法和 Σθ_iρ_i^k（L1,L2,L3<0）——乘积 ≥ c n^{1/3}（r19）；共同 Pisot 锥内跨嵌入共振不可能（r20 定理20.6）；四共轭整数权重共振只得原族整数倍（r20 引理20.7）；有界分母修正无效（r20 引理20.9）。
- Littlewood：用 Chen–Ye–Zheng Thm 1.3 的直径/limsup 判据"杀路线"——不蕴含正间距（r20 引理20.2）。
- （frontier 死胡同）bigger-n-records、peck-convex-body、lower-fixed-threshold、lw-fixedK-hole-cover、lw-multiplicative-unit-orbits、lw-single-freq-fourier-rect、lw-fixed-unit-additive-sums。
<!--/CONTEXT-->
