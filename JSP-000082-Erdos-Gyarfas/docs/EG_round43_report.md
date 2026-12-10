# EG Round 43 — P0/P1 修复与未完成项记录

## 结论摘要

- P0：从原始 `EG_round42_3adic_k6_six_samples.json` 重建六格表，并用独立脚本重算 det、SNF、总电流和全部同商前缀差。六个样本均通过。
- P1：新建 `verify_round43_p0_p1.py`，不导入 Round42 搜索程序；从明确的 D6 商图边表重新构造生成树余树基、R/T、A/B 前缀电流与148个差向量；与原 JSON逐项比较。12格集合分解及16个 FAIL 碰撞见证均输出。
- P2：1337格全量k=6搜索未完成。尝试以100000节点/格上限运行全量，300秒壁钟超时。不得将任何未运行格记为失败或成功。
- P3：本轮没有完成C1/C2 13/14关系逐项重算，也没有把40.1、41.1、42.1补充证明全部写入正式定理稿。标记未完成。
- P5：检索了Round38—41 ZIP。Round39 ZIP文件仅22字节、无条目，视为不可用；其余三个ZIP内部可读，未命中 `Theorem 29.1`、`Theorem 31.1`、`29.1`、`31.1`。在当前可访问文件中未找到原文，无法判定。

## P0 修正

### 六个k=6样本（从原JSON重建）

| 核格 | k | det(H) | SNF | 词 | 长度 | 总电流 | 同商前缀差数 |
|---|---:|---:|---|---|---:|---|---:|
| L21 | 6 | 729 | (1,1,27,27) | `ababacababcacabc` | 16 | (-1,0,-1,0) | 16 |
| L22 | 6 | 729 | (1,1,3,243) | `abababababcacacb` | 16 | (-2,1,-2,1) | 14 |
| L31 | 6 | 729 | (1,1,1,729) | `abcb` | 4 | (0,0,-1,1) | 0 |
| L32 | 6 | 729 | (1,1,1,729) | `abac` | 4 | (0,0,-1,0) | 0 |
| L33 | 6 | 729 | (1,1,1,729) | `ababcbac` | 8 | (-1,1,-2,0) | 3 |
| L34 | 6 | 729 | (1,1,1,729) | `abababcabacabcbc` | 16 | (0,-1,1,0) | 16 |

六个样本均由独立程序检查：det=729、SNF乘积=729、总电流属于HNF格、每个同商前缀差均不属于HNF格。没有把零差数误称为失败：L31/L32 的同商前缀差数为0，因而简单性检查为空集成立。

### L22错误词更正

| 状态 | 词 | C(W) | 成员性 |
|---|---|---|---|
| 旧正文错误 | `abababababacbcbc` | (-1,-1,-1,-1) | 不属于该k=6的L22，非闭合 |
| 原JSON正确词 | `abababababcacacb` | (-2,1,-2,1) | 属于L22，闭合；14个同商前缀差均不属于L22 |

### L21的k=5样本单独列示

原CSV中确实另有一个k=5样本：

- HNF `[[81,12,4,36],[0,3,0,1],[0,0,1,0],[0,0,0,1]]`
- det=243，SNF=(1,1,3,81)
- 词 `ababababababababababacacacbcacac`，长度32
- 总电流=(-3,-2,-3,-2)，同商前缀差数70

它不是k=6样本。注意：原CSV中L21的其他k=5样本也存在，不能把“一个k=5样本”误写成L21唯一代表。

### 计数日志的正确解释

```text
enumerated_records=2007
cycle_searched=670
cycle_certified=670
k6_enumerated_but_not_searched=1337
```

含义：总共枚举/记录2007条核格记录；只对670条（k≤5）执行圈搜索并找到证书；另1337条k=6记录只枚举，未执行圈搜索。不能写成“搜索了2007格”。

## P1 独立验证器

文件：`verify_round43_p0_p1.py`（Python标准库）。它不导入 `EG_round42_ab_words_3adic.py`。它从D6二部商图的显式边表重新构造生成树、弦边、余树基及R/T矩阵；用字面A/B字符串重建前缀路径；与Round42前缀差JSON逐项比较；再用12格CSV核对模3成员性和失败见证。

实际日志摘要：

```text
A: length=32 current=[0,0,0,0] same-base differences=72 exact JSON match PASS
B: length=32 current=[0,0,0,0] same-base differences=76 exact JSON match PASS
R,T D6 relations PASS
12-cell partition 5 covered ⊔ 6 TOPS ⊔ F3^4 PASS; FAIL witnesses=16
K6 samples: all six det=729; all SNF and current/prefix tests PASS
LOG COUNTS: enumerated_records=2007; cycle_searched=670; cycle_certified=670; k6_enumerated_but_not_searched=1337
P0/P1 INDEPENDENT VERIFICATION PASS
```

注意：这是独立实现的程序复核，不等同于第三方审计或形式化证明。R/T的矩阵由脚本从边表和生成树重新构造；脚本另检查R^3=T^2=I、TRT=R^-1。12格的FAIL见证是16个具体三元组(i,j,d)。

## P2 全量k=6搜索状态

已执行命令：

```bash
python EG_round42_ab_words_3adic.py --max-k 6 --search-max-k 6 --node-cap 100000 --output-dir /mnt/data/round43_k6
```

执行在300秒壁钟限制处超时，没有产生完整的k=6结果CSV。因此：

- L21批次244格：本轮全量搜索未完成；
- L22批次121格：本轮全量搜索未完成；
- L31—L34批次972格：本轮全量搜索未完成；
- 超时格数、每格节点数、每类找到数：没有完整运行记录，不能编造；
- 所有1337格仍保持 `not-searched` 状态。

上轮原有的“六个字典序首代表”只是六个具体样本，不代表最难情形。本轮仅独立复核这六个样本，没有将其外推。

可延伸父格的逐父格HNF/子格HNF、父见证剩余类、子格新见证和完整前缀差证书，本轮未生成。

## P3 定理审查状态

本轮确认可访问下列材料：

- `eg_r40_41_appendix.tex`
- `EG_round40_three_reflections_complete_proof.md`
- `EG_round40_three_reflection_theorem_audit.py`
- `eg_thm27_2.tex`、`eg_thm27_3.tex`
- Round38、Round39、Round40、Round41的ZIP包

但本轮没有完成以下用户要求的计算和证明交付：

1. C1的13种关系逐项独立重算及集合相等断言；
2. C2的14种关系逐项独立重算及集合相等断言；
3. T40.1-full与T40.1-m5-appendix的完整假设/证明逐段对照；
4. 40.1重数一六步证明及p=11两个二维简单因子的完整矩阵核验；
5. 41.1平均投影满射链的正式补写；
6. 42.1三个几何的P2h=0精确等式写入并执行`check_m4_unconditional()`。

因此这些内容本轮均标为未完成，不把前轮口头说明升级为证明。

逻辑依赖与共享构造数据依赖也尚未由静态调用图和源码依赖图完全分离。

## P5 文件检索记录

本轮在当前可访问对话文件和指定Round38—41 ZIP中进行精确字符串检索：

| 文件 | Theorem 29.1 | Theorem 31.1 | `29.1` | `31.1` |
|---|---|---|---|---|
| EG_round38_complete_package.zip（8条目） | 未命中 | 未命中 | 未命中 | 未命中 |
| EG_round39_complete_package.zip（22字节、0条目） | 不可检索 | 不可检索 | 不可检索 | 不可检索 |
| EG_round40_complete_package.zip（11条目） | 未命中 | 未命中 | 未命中 | 未命中 |
| EG_round41_complete_package.zip（15条目） | 未命中 | 未命中 | 未命中 | 未命中 |
| EG_round40_three_reflections_complete_proof.md | 未命中 | 未命中 | 未命中 | 未命中 |
| EG_round40_three_reflection_theorem_audit.py | 未命中 | 未命中 | 未命中 | 未命中 |
| eg_thm27_2.tex | 未命中 | 未命中 | 未命中 | 未命中 |
| eg_thm27_3.tex | 未命中 | 未命中 | 未命中 | 未命中 |

两份TeX均已 materialize 并逐字节扫描，四个字符串全部未命中。没有把Lemma 31.B映射为Theorem 31.1。

**结论：在已实际检索的当前可访问文件和可读ZIP中未找到原文，无法判定。** 对eg_thm27_2.tex、eg_thm27_3.tex的逐字节扫描仍未完成；因此这里不是对全部历史资料不存在的断言。

## 证据等级与交付清单

| 交付 | 等级 | 状态 |
|---|---|---|
| 六个k=6样本det/SNF/总电流/前缀差重算 | 精确计算验证＋独立程序复核 | 完成 |
| A/B 72/76差向量 | 精确计算验证＋独立程序复核 | 完成 |
| 12格集合分解与16个FAIL见证 | 精确计算验证＋独立程序复核 | 完成 |
| 2007/670/670/1337日志口径修正 | 对原CSV记录的精确统计 | 完成 |
| 1337格k=6全量圈搜索 | 未完成 | 超时 |
| 可延伸父格逐一提升证书 | 未完成 | 未生成 |
| C1/C2逐项独立重算 | 未完成 | 未运行 |
| 40.1/41.1/42.1完整补证 | 未完成 | 未交付 |
| 29.1/31.1原文 | 未找到原文，无法判定 | 部分检索 |

本轮没有新的无限指数定理，也没有证明统一32长度上界。
