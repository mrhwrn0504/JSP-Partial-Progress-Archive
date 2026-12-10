# 向日葵 Lean 定理与 Erdős #535 应用

## 1. OpenAI 固定花瓣数指数定理

OpenAI 2026-11-24 预印本 *An exponential bound for sunflowers*
声称：对每个固定 `r≥3`，存在常数 `C_r`，使足够大的 `k`
元集合族若大小超过 `C_r^k`，则含有 r-sunflower。Lean 文件
`OAI/Combinatorics/Sunflower/FixedBase.lean` 形式化固定 `r`、恰好 k
元集合的定性存在性结论。

第三方报告称从固定 commit 重建7315个 Lean 模块，并对完整导入闭包做
`leanchecker --fresh`；目标定理只依赖
`propext`、`Classical.choice`、`Quot.sound`。该报告没有进行人类论文同行审稿；论文给出的显式
`B_r` 定量增长界也没有全部形式化。

## 2. Erdős #535：gcd 与集合交集

KitaKen1
的公开仓库：<https://github.com/KitaKen1/erdos535-equal-pairwise-gcds>

对正整数 `a` 定义素数幂层集合

$$
S(a)=\{(p,j):p\text{ 为素数},\ 1\le j\le v_p(a)\}.
$$

则

$$
S(a)\cap S(b)=S(\gcd(a,b)).
$$

因此一族整数的 pairwise gcd
相同，可转成编码集合的两两交集相同；固定小素数赋值后，对大素数幂层应用向日葵定理。

仓库给出三项 Lean 声明：

1.  一般 `r≥3` 的 Erdős #535 上界；
2.  `r=3` 特例；
3.  强整数向日葵版本：除了 pairwise gcd 相等，还要求每个商与公共 gcd
    互素。

前两项是已有数论归约的形式化；第三项用第二份带完整素数赋值标签的层集，借
`2k` 元集合向日葵强制商与 gcd
互素。作者明确说这一强整数归约的优先权仍未核实。

## 3. 外部形式化审查状态

-   LynnAnalytics/math 的 `erdos535.lean` 提供一般 `erdos_535`
    证明；Erdős Problem a Day 的第三方报告称从源码重建、fresh Lean
    kernel replay 通过，且声明类型与 Formal Conjectures
    目标相同。报告没有数学家同行审稿。
-   KitaKen1 仓库自己的 GitHub Actions
    成功构建并检查三项声明的精确类型和标准公理依赖；PR #8707
    把三项结论提交到 Formal Conjectures，但目前仍
    Open，且有审查修改要求。
-   OpenAI sunflower 的 Formal Conjectures PR #8482 也仍
    Open；外部仓库中的 exact-type bridge 尚未并入 Formal Conjectures。
-   不能把"Lean 仓库有成功 CI"写成"Formal Conjectures
    已合并"，也不能把第三方只审查 LynnAnalytics
    一般定理的报告说成已独立审查 KitaKen1 的全部三项。

## 4. 对向日葵项目的意义

向日葵主猜想的固定花瓣数定性指数界有很强的 Lean
证据，三瓣情形包含其中。项目旧有的 spread-family
有限研究仍可作为历史障碍记录，但不应再把有限 spread
采样当作最优先路线。新的重要工作转向：

-   核对 OpenAI 论文中未形式化的显式 `B_r` 定量界；
-   逐行审查固定花瓣数 Lean 声明的范围、定义和导入版本；
-   对 Erdős #535 的 prime-power-layer reduction 作人类数学审查；
-   单独审查强整数向日葵的 tag argument 和优先权。
