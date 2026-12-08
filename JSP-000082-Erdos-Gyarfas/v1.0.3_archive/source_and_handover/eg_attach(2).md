# eg_attach.md：③b EG 第43轮附件（本机数据、勿重复清单原文）

## §1 本机数据（run87 阶段 A，analysis/run87/logs/）
- EG_round42_certificate.py 默认运行 exit 0：
  PASS G=F5^2⋊D8, |G|=200, O2=1, 商像 (reflection, reflection, central half-turn)；简单 8 字 abababab
  PASS theorem 42.1 m=4 FULL odd abelian R-branch: 3 exact two-word cases; 圈长至多十六
  PASS independent m=4 finite Cayley quotient sample paths: 144 cases p=3/5/7/11
  PASS theorem 42.2 exponent-3 full quotient: 12 stable subspaces, ranks 1/4/2/4/1, every case 圈长至多三十二; 4 top-kernel types extend to arbitrary exponent
  ALL ROUND42 POSITIVE CERTIFICATES PASS; cases m4=3 and exponent3=12; old r39=19 m5=6 m6=9.
- 负对照 --negative bad-kernel / mutate-letter / mutate-action / mutate-voltage / depth：全部 exit 2 ✔。
- --output-dir 重新生成的 EG_round42_m3_exponent3_lattices.csv、EG_round42_m4_certificate.csv 与附件逐字节相同 ✔。
- 12 个 D6 稳定子空间 L₁（模 3，r42 原始余树边基）中，r42 给出整数零电流 32 字（任意深度适用）的 4 类：() 、span(1,0,1,0)、span(1,2,1,2)、span(0,1,0,1)。**无**通用 32 字的 8 类：span(1,1,1,1)；⟨(1,0,1,0),(0,1,0,1)⟩；⟨(1,0,2,1),(0,1,2,0)⟩；⟨(1,0,0,0),(0,1,0,2),(0,0,1,2)⟩；⟨(1,0,0,1),(0,1,0,0),(0,0,1,0)⟩；⟨(1,0,0,2),(0,1,0,1),(0,0,1,1)⟩；⟨(1,0,2,0),(0,1,2,0),(0,0,0,1)⟩；全空间（V=0，商图自身 4 圈）。
- 真实深度障碍：C9⋊D6（阶 54，旋转平凡作用、反射取负），a=(0,t)、b=(1,rt)、c=(0,r²t)；8 字 abcacbcb 模 3 简单闭合，在 G 中终点为 6∈C9。
- 送审：eg_r40_41_appendix.tex/pdf（40.1/41.1/41.2/42.x 送审版）、eg_thm27 (1).tex 已补参考文献节，已收到，另行处理。

## §2 以下路线已证走不通，勿重复
<!--CONTEXT-->
- EG：只用两两弦约束——反例 (0,2),(1,6)。
- EG：继续抬 Hamilton 有限阈值或穷举 ≤48 点三次图 / ≤40 点全部图——文献已覆盖。
- EG：只用恒零整数电流的通用二幂词 + 简单不可约商推 31.B——m=3,p=5 的 30 阶符号商反例；31.B 商像分类必须含 H 类。
- EG：把 31.B 约化为"每个简单商上各有短二幂圈"，或把模 p 闭合词逐层提升到 p^k——G5（阶 3750）反例、16 字模 25 电压 −5。
- EG：p|m 主核用单一固定 W32、全序 (1−ζ)-adic 核格链（≥p+1 个互不包含的核格）、长 34 的 ε-扭转加倍——r41 Jordan 半直积反例。
- [run87] EG：两段闭途径 + 单一桥长 b 使 L+b=2^k——r42 只有算术可行表，无普适无碰撞桥；"模 3 证书 ⇒ 模 9 闭合"错误（C9⋊D6，abcacbcb 残留 6）。
<!--/CONTEXT-->
