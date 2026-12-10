# 外部文献、Lean 仓库与 2026 年最新相关进展

> 本节用于定位外部材料。第三方成果必须按原作者署名，不得归入本对话原创成果。

## 1. Li–Liu：条件性二元哥德巴赫证明

**Jiamin Li, Jianya Liu, “A Conditional Proof of the Goldbach Conjecture”**，山东大学数学研究中心页面，发布日期 2026-11-13。

链接：<https://mrc.sdu.edu.cn/english/info/1018/1514.htm>

摘要所列条件：Dirichlet L 函数 GRH，加上两个额外谱假设中的至少一个。作者称在这些条件下可得充分大偶数的素数对表示，且两素数均在偶数的三分之一到三分之二范围。

**状态：** 条件性路线，不是无条件证明。第三方 Lean 研究项目报告 Hypothesis R 被反驳，Hypothesis S 仍开放。

## 2. Leiming Fu：Li–Liu spectral hypotheses in Lean

仓库：<https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean>  
本次读取的 `main` commit：`56090686f4dcc16147ea74548d52184b2cfa89cb`（2026-11-26）。

仓库 README 明确写明：

- Hypothesis R：Lean 形式化反驳；最终 `¬ HypothesisR` 不带 GRH 前提；
- Hypothesis S：开放；
- Binary Goldbach：仍开放；
- 仓库署名作者为 Leiming Fu，README 声明 OpenAI Codex 辅助证明构造、Lean 形式化、验证脚本和稿件整理。

### 重要文件与本次读取的 Git blob SHA

| 文件 | 作用 | SHA |
|---|---|---|
| `README.md` | 项目总览、R/S 状态、归属说明 | `b89e559cb018e0eadd5ce73e0d320d368019cf9d` |
| `docs/hypothesis-S.md` | S 的等价条件、必要条件、第一 Goldbach 线结果 | `c625d74ec41126f04c12df2341d0d4f5b13bf65f` |
| `verification/hypothesis-R.md` | R 反驳的陈述、证明路线与验证记录 | `f71a36dc9f5f85aa6dbcac2be96b0f8cb9376a92` |
| `verification/README.md` | 复核命令、各项验证状态 | `8000a25bb77018e34046ee0c75fa6f1b5c0d051e` |
| `Analytic435/SharpPrimeTwist.lean` | GRH 下尖锐非主特征扭曲界 | `2bc88d8b5af412e0fe741a61050a4df06a0c3f40` |
| `Analytic435/PrimeClassVariance.lean` | Parseval 类方差恒等式及旧界 | `70e7a6bb4396b315bbaec7776e992fd0f6c51a8a` |
| `Analytic435/PrimePairDispersion.lean` | 模类素数对色散估计 | `c0363922f9064888e691773141d4ef582c011a1c` |
| `Analytic435/GoldbachPrimeCounts.lean` | 第一尺度与真实素数对计数联系 | `69ed9d74783414bd52a0463601b47cf3b6daace9` |
| `Analytic435/GoldbachLineTail.lean` | 第一 Goldbach 线与有符号频率尾等价 | `507330d377bdcc84fbe30ea350201162bb91c613` |

### S 项目文档中的重要结果

`docs/hypothesis-S.md` 报告了：

1. 残差算子可用有限 prime-power Gram 和近似，误差 \(O((\log N)^{-16})\)。
2. 取 \(Y=\lceil(\log N)^{100}\rceil\)，可以在相同误差下截断一部分 prime-power 项。
3. 可去掉 \(\sqrt{nj}\le N/(\log N)^{24}\) 的小乘积项；剩余部分仍包括两素数均与 \(N\) 同量级的 Goldbach 线。
4. 给出奇 Dirichlet 特征对数导数均方的必要第二项。
5. 左边界移动时有 \(\|T_{N,a}\|/\mathfrak S(N)\le D(\log N)^2e^{-a\log N}\)，但在原边界 \(a=1/\log N\) 仍不衰减到零。
6. 给出第一 Goldbach 线的精确反射公式；小物理截断满足 \(Y+Z\le N\) 时有精确抵消。
7. 第一尺度谱判据等价于真实有序素数对计数的均匀 sharp asymptotic。
8. 给出无条件短区间上界 \(\sum_{A\le n<A+Y}\Lambda(n)\Lambda(N-n)\le C(Y\mathfrak S(N)+\sqrt N(\log N)^2)\)。这是上界，不是所需的正下界。
9. 第一 Goldbach 线 sharp asymptotic 等价于有符号 Fourier 尾衰减；有理弧主系数为 \(\mu(q)/\varphi(q)\)，但 signed prime-pair discrepancy 仍开放。

这些是第三方项目报告的 Lean 形式化结果；本次没有在本环境重跑 Lean 构建。

## 3. Huang–Li：EH 与 Möbius 扭曲 EH 推出 Goldbach

**Jing-Jing Huang, Huixi Li**, “On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture”.

- arXiv: <https://arxiv.org/abs/2005.03811>
- DOI: <https://doi.org/10.1007/978-3-030-67996-5_17>

论文定理 1：若普通 EH 在水平 \(N^\theta(\log N)^{2A+8}\) 成立，且 EH\(_\mu\) 在水平 \(N^{1-\theta}\) 成立，则得到相应加权 Goldbach 渐近式。推论 2：结合 Bombieri–Vinogradov，EH\(_\mu\) 水平严格大于 1/2 足以推出充分大偶数的二元哥德巴赫。

论文也明确指出，Chen 定理到 Goldbach 的障碍是 parity problem；困难集中在双重截断的高因子部分。

## 4. Banks–Shparlinski：Möbius 多重和

**William D. Banks, Igor E. Shparlinski**, “Multiple sums with the Möbius function”, *Quarterly Journal of Mathematics* 77(1) (2026), 109–127.

- arXiv: <https://arxiv.org/abs/2506.08787>
- DOI: <https://doi.org/10.1093/qmath/haaf049>

摘要指出：他们对广泛方程解上的 Möbius 双线性和建立非平凡估计；部分结果可视为三元 Goldbach 型 Möbius 类比；二元版本仍然无法解决，并通过限制第三变量范围取得部分进展。

**与本研究的关系：** 支持“增加一个平均变量有帮助，二元固定相关困难得多”的判断；不能直接给出 \(\mu(N-mk)\) 矩阵的谱范数界。

## 5. RH / Dirichlet GRH 的 Lean 核验

### Lean 社区联合声明

<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>

2026-11-21 的 Lean FRO 与 Mathlib Initiative 联合声明称，Levent Alpöge 的 Lean RH 证明的命题与 Mathlib RH 定义一致，代码可编译，且经 Lean 内核和多个独立检查器核验。

### MIT 核验记录

<https://math.mit.edu/~drew/grh/>

页面列出 RH、所有 Dirichlet L 函数的相关零点命题以及 primitive-character Dirichlet GRH 的核验状态。范围是 Dirichlet L 函数，不应误说成所有 Dedekind、Hecke 或 automorphic L 函数的广义 RH。

**与本研究的关系：** 这使 GRH 输入更可靠，但并未提供固定偶数的两个素数相关性，因此不等于证明强哥德巴赫。

## 6. 2026-11-26 的 1+3 条件提交稿

研究地图页面：<https://www.movan.tech/goldbach/?lang=zh>  
PR #3289：<https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/3289>  
提交稿：<https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/checkpoint/2026-11-27-one-plus-three/proof.md>

提交稿声称：在 Dirichlet GRH 下，对每个偶数 \(N\ge4\)，存在素数 \(p\) 与正整数 \(m\)，满足 \(N=p+m\)、\(\Omega(m)\le3\)（按重数计）。但 Lean 顶层命题还显式依赖 `CertifiedConstants` 和 `External.ClassicalBasicLemmas` 中的经典输入。PR 于 2026-11-27 合并到社区仓库，但页面显示没有 reviewer，只有一项 check 通过；提交者请求维护者和同行独立复核。

**结论：** 这是重要的中间命题提交，不是 1+1 强哥德巴赫证明；不能写成“GRH 下强哥德巴赫已证”。

## 7. 强哥德巴赫仍开放与有限核验

- MathWorld：<https://mathworld.wolfram.com/GoldbachConjecture.html>
- Goldbach 研究地图：<https://www.goldbach.tech/>

强哥德巴赫仍是开放问题。经典计算核验覆盖偶数至 \(4\times10^{18}\)，但有限验证不能代替全称证明。

## 8. 其他相关但不同的命题

- 陈氏 1+2：充分大偶数的经典几乎素数结果，不等于 1+1。
- 2026 年 1+1.9 结果：仍是一个素数加上带素数因子的另一个项，不等于强哥德巴赫。
- Helfgott 三元哥德巴赫：奇数大于5是三个素数之和，目标不同。
