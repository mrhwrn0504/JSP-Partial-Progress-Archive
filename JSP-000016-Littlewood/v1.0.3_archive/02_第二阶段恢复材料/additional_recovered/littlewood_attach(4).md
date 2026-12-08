# littlewood_attach.md：④ Littlewood 第22轮附件（本机数据、勿重复清单原文）

## §1 本机数据（北京 11-19 ~23:45，analysis/run88A/）
- [run88][Littlewood r21] littlewood21_cert.py --self-test --limit 200000 exit 0；--negative-control --limit 2000 exit 2（EXPECTED FAILURE）✔。
- [run88][Littlewood r20 重交] littlewood20_kill_cert.py --self-test exit 0、--negative-control exit 2、--reverse-gap-control exit 2 ✔（r20 证书此前 "Couldn't load"，现补齐）。
- [run87][Littlewood r20] 本机独立 my_lw20.py（mpmath 900 位）：γ 四共轭区间、28·0.49·0.349>4、P(2A_k)=8P(A_k)、引理20.3 n‖n√3‖≥1/(2√3+1/2)（n≤2e5）✔。
- [run86][Littlewood r19] littlewood19_additive_cert.py --self-test --max-k 20 exit 0、负对照 exit 2 ✔。
- 正对照 n=41：j=4、q_4=29、q_5=70、(a,b)=(−1,1)、Q=−2、(m,y)=(58,71)、P(41)=0.0099567822478…。
- 观察：q_j=(λ^{j+1}−μ^{j+1})/(2√2) ⇒ θ_j ≡ (√6/4)(λ^{j+1}−μ^{j+1}) mod 1。
- 评分：r17 50、r18 43、r19 55、r20 45、r21≈48（暂估；进展 ≤6/30）。

## §2 以下路线已证走不通，勿重复
<!--CONTEXT-->
- Littlewood：刷更大 n 的记录（已知记录的再发现）。
- Littlewood：Peck/BdM/DFH 两坐标凸体压到 C/log n。
- Littlewood：沿 Pell 分母压固定阈值（1/4→3/14→…），推不到 0。
- Littlewood：固定 K 个有理孔覆盖 / 有限状态外包图。
- Littlewood：单位乘法轨道 U^rV^sW^t（乘积 ≥ n^{1/3}/polylog）。
- Littlewood：对 1/N 宽矩形做单频 Fourier 截断。
- Littlewood：固定单位轨道加法和（≥ c n^{1/3}）。
- Littlewood：共同 Pisot 锥内跨嵌入共振、同一单位四共轭固定整数权重组合、有界分母修正（r20）；用 CYZ Thm1.3 的直径/limsup 当"杀路线"正间距（r20 引理20.2 指出逻辑不成立）。
- Littlewood：有界 |Q| 的相邻 Pell 基坐标与有限直线核闭包（r21，等价改写，勿再重写）。
<!--/CONTEXT-->
