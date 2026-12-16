# Partial Progress & Obstruction Archive (Seven Open Conjectures)

> **重要声明 / Important Notice**  
> 本仓库仅公开整理以下七个数学猜想在探索过程中取得的**阶段性、局部性研究进展、无条件新上界证明、条件化 Lean 形式化基线、有限计算验证与障碍分析（Partial Progress, Unconditional Bounds, Conditional Formalizations & Obstruction Notes）**。  
> **本项目不构成对原猜想的完整最终结题证明，也不向 Justin Sun Prize（孙宇晨奖）官方提交正式解题或申领奖项**；开源目的仅在于为数学界与研究者提供可复现的局部数据、已验证定理以及“已排除路线/死胡同”的参考，避免重复踩坑。

---

## 收录猜想与官方题号 / Included Problems & JSP IDs

| 猜想 / Conjecture | Justin Sun Prize 题号 | 当前状态 / Status | 核心局部成果与障碍摘要 / Summary of Partial Results & Obstructions | 目录 / Directory |
|---|---|---|---|---|
| **Strong Goldbach conjecture** | **`JSP-000008`** | 未证明（部分研究归档） | 归档收录完整 00–18 研究文档、矩阵实验脚本和两个独立编译的 Lean 辅助引理；另链接 297 模块形式化项目。中心缺口仍是固定偶数目标的点态有符号相关估计；不声称已证明猜想。 | [`JSP-000008-Strong-Goldbach/`](./JSP-000008-Strong-Goldbach/) |
| **Twin Prime / Bounded Gaps (`H1`)** | **`JSP-000009`** | 未证明（已归档） | Lean 4 四层条件命题（Layer-1~4，R129/R133/R139/R142）全部本地编译通过；筛法线冻结至 `Q* ≈ 0.9547`。核心缺口：`hLaplace` 数论证明、`Theorem B`（原文丢失）、`P=Q` 桥及突破 `θ = 1/2` 壁垒。 | [`JSP-000009-Twin-Prime-H1/`](./JSP-000009-Twin-Prime-H1/) |
| **Littlewood 猜想 `(√2, √3)`** | **`JSP-000016`** *(Erdős #495)* | 未证明（已归档） | 完成 Pell 参数化、乘积公式与例外集测度衰减等辅助结果；确认纯动力学路线受阻于零维单点刚性壁垒，直接丢番图路线亦受限于误差项。 | [`JSP-000016-Littlewood/`](./JSP-000016-Littlewood/) |
| **Sunflower 猜想 `f(4,3)`** | **`JSP-000057`** | 未证明（已归档） | 完成 R1–R7 有限验证脚本与 Spread 反例，并完成第三方预印本 `arXiv:2609.06175`（上界 83）的全文文本核查收口；核心 CNF/`nauty` 代码复现与 §5–§8 Lean 形式化未执行。 | [`JSP-000057-Sunflower/`](./JSP-000057-Sunflower/) |
| **Erdős–Gyárfás 猜想** *(cycles of length $2^k$)* | **`JSP-000082`** | 未证明（已归档） | 完成 $k=6$ 有限搜索（1337 搜索基线与 C++ 源码）、局部三反射群论定理及 $D_6$ 商图分析；全局提升 Theorem 43.1（及 $p \to p^2$）尚未闭合。 | [`JSP-000082-Erdos-Gyarfas/`](./JSP-000082-Erdos-Gyarfas/) |
| **Erdős–Straus 猜想** *($4/n = 1/x + 1/y + 1/z$)* | **`JSP-000213`** | 未证明（已归档） | 整理 Type I/II 判据、Dahan14 Type II 精确见证脚本与 9,732 条有限素数证书核验；确认二阶矩与大筛法路线受阻，仍缺覆盖无穷多困难素数的全称参数引理。 | [`JSP-000213-Erdos-Straus/`](./JSP-000213-Erdos-Straus/) |
| **Ramsey `f(171)` = $R(C_4, K_{1,171})$** | **`JSP-000443`** *(Erdős #552)* | 区间压缩至 $\{184, 185\}$ | **无条件证明 $f(m^2+2) \le m^2+m+3$（含 $f(171)\le 185$ 等 9 组新上界）**；理论排除全部 184 阶单轨道群构造，并用 60 核原生 `kissat` 100% 排除 6 组核心 2-轨道/4-部构造。 | [`JSP-000443-Ramsey-f171/`](./JSP-000443-Ramsey-f171/) |

---

## 目录结构 / Repository Structure

仓库现收录以上七个猜想目录，采用统一的 `README.md` + `docs/` + 对应源码/脚本/核心数据结构（`lean/`、`scripts/`、`src/`、`data/`）。
