# JSP-000009 · Twin Prime / Bounded Gaps (`H1`)

- **Justin Sun Prize 题号**：`JSP-000009`
- **当前状态**：未证明（已作为条件化 Lean 4 基线归档，**非官方正式提交**）

## 已取得局部成果
1. **Lean 4 条件化四层形式化（均本地编译通过，EXIT=0）**：
   - `lean/TwinPrimeLaplace_Layer1_R129_candidate.lean`（Layer-1 条件标准核命题）
   - `lean/TwinPrimeLaplace_Layer2_R133_candidate.lean`（Layer-2 `S_separatesPoints` + `laplaceTransform_ext`）
   - `lean/TwinPrimeLaplace_Layer2_R139_candidate.lean`（Layer-3 10 条推前接口引理）
   - `lean/TwinPrimeLaplace_Layer2_R142_candidate.lean`（Layer-4 `fragmentBandMasses` 实例化）
   - 对应编译日志见 `logs/`。
2. **筛法数值基准冻结**：`V9 (0.95391–0.95393)` → `V12 (0.95463–0.95465)` → `P4 15维 (0.9547221–0.9547335)`（`Q* ≈ 0.9547`），并证实 RH / GRH 均无法把分布水平 `θ` 推过 `1/2`。

## 核心未决缺口
- `hLaplace` 的实质性数论证明；
- `Theorem B` 准确陈述（原始文本已丢失，仅存 `fragmentBandMasses_support` 名称）；
- `P = Q` 到孪生素数 / `H1` 的支撑桥；
- 筛法线 `Q*` 距 `1` 仍差 `0.046`，`LocalFourierHypothesis` 与 P38 独立重建未闭合。

## 目录说明
- `docs/`：交接文档、补篇、Lean 编译报告与核查清单
- `lean/`：四个里程碑 Lean 文件、辅助文件及 `PrimeGaps186.lean` 关键行摘录
- `logs/`：对应轮次的本地 Lean 编译日志
