# Partial Progress & Obstruction Archive for Three Open Conjectures (JSP-000016, JSP-000082, JSP-000213)

> **重要声明 / Important Notice**  
> 本仓库仅公开整理针对以下三个数学猜想在探索过程中取得的**阶段性、局部性研究进展、数值/脚本验证与障碍分析（Partial Progress & Obstruction Notes）**。  
> **本项目不构成对原猜想的完整证明，也不向 Justin Sun Prize（孙宇晨奖）官方提交正式解题或申领奖项**；开源目的仅在于为其他数学家与研究者提供可复现的局部数据、已验证的辅助结论以及“已排除路线/死胡同”的参考，避免重复踩坑。

---

## 收录猜想与官方题号 / Included Problems & JSP IDs

| 猜想 / Conjecture | Justin Sun Prize 题号 | 当前状态 / Status | 核心局部成果与障碍摘要 / Summary of Partial Results & Obstructions | 目录 / Directory |
|---|---|---|---|---|
| **Littlewood 猜想 `(√2, √3)`** | **`JSP-000016`** *(Erdős #495)* | 未证明（已暂停） | 完成 Pell 参数化、乘积公式与例外集测度衰减等辅助结果；确认纯动力学路线受阻于零维单点刚性壁垒，直接丢番图路线亦受限于误差项。 | [`JSP-000016-Littlewood/`](./JSP-000016-Littlewood/) |
| **Erdős–Gyárfás 猜想** *(cycles of length $2^k$)* | **`JSP-000082`** | 未证明（已暂停） | 完成 $k=6$ 有限搜索（1337 搜索基线与 C++ 源码）、局部三反射群论定理及 $D_6$ 商图分析；全局提升 Theorem 43.1（及 $p \to p^2$）尚未闭合。 | [`JSP-000082-Erdos-Gyarfas/`](./JSP-000082-Erdos-Gyarfas/) |
| **Erdős–Straus 猜想** *($4/n = 1/x + 1/y + 1/z$)* | **`JSP-000213`** | 未证明（已暂停） | 整理 Type I/II 判据、9,732 条有限素数精确证书核验及 Bradford/锚点判据；确认二阶矩与大筛法路线受阻，且仍缺覆盖无穷多困难素数的全称参数引理。 | [`JSP-000213-Erdos-Straus/`](./JSP-000213-Erdos-Straus/) |

---

## 仓库结构 / Repository Structure

- [`JSP-000016-Littlewood/`](./JSP-000016-Littlewood/) — Littlewood 猜想思考记录、Pell 参数化与障碍分析档案
- [`JSP-000082-Erdos-Gyarfas/`](./JSP-000082-Erdos-Gyarfas/) — EG 猜想 $k=6$ C++ 搜索源码、日志、交接文档与局部定理报告
- [`JSP-000213-Erdos-Straus/`](./JSP-000213-Erdos-Straus/) — ES 猜想交接记录、9,732 条有限素数证书与 Type I/II 判据资料
- [`OVERVIEW_SUCCESS_AND_FAILURE.md`](./OVERVIEW_SUCCESS_AND_FAILURE.md) — 成功与失败路线总览
- [`PAUSED_LINES_SUMMARY/`](./PAUSED_LINES_SUMMARY/) — 暂停原因与核心卡点总结

---

## 使用说明 / Disclaimer

1. 本仓库中的所有结论均按“**局部成果 / 条件命题 / 障碍记录**”如实标注，未证的承重引理均已明确标出。
2. 欢迎数学研究者自由引用、复现其中的有限计算脚本、反例或障碍分析，以推进后续研究。
