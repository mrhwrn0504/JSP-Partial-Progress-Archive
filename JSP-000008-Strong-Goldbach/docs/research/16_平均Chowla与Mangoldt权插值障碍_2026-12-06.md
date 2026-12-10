# 研究补记：平均 Chowla 界与 Mangoldt 稀疏权的 Hölder 插值障碍（2026-12-06）

本补记细化第11号研究稿 §113 的权重损失。结论是一个范数层面的障碍：若只知道移位相关的无权 $L^1$ 界、平凡 $L^\infty$ 界和 Mangoldt 的标准矩界，则 Hölder 插值无法得到点态二阶矩路线所需的对数节省。这不否定可能存在额外算术相关性。

## 插值计算

固定 bulk 区间 $s\asymp X$、$Y=X-s\asymp X$，令
\[
C_h(Y)=\sum_{\substack{m\le Y\\2\mid m+s}}\mu(m)\mu(m+h),
\qquad 1\le h\le s,\quad 2\mid h.
\]
先假设已有
\[
\sum_{\substack{h\le s\\2\mid h}}|C_h(Y)|\ll sY\Delta_X,
\qquad |C_h(Y)|\le Y,
\]
并使用标准 Mangoldt 矩界，对每个固定 $p>1$，
\[
\sum_{\substack{h\le s\\2\mid h}}\Lambda(s-h)^p\ll_p s(\log X)^{p-1}.
\]
令 $q=p/(p-1)$。由 $|C_h|^q\le Y^{q-1}|C_h|$ 和 Hölder，
\[
\begin{aligned}
\sum_{\substack{h\le s\\2\mid h}}\Lambda(s-h)|C_h(Y)|
&\le
\left(\sum_{\substack{h\le s\\2\mid h}}\Lambda(s-h)^p\right)^{1/p}
\left(\sum_{\substack{h\le s\\2\mid h}}|C_h(Y)|^q\right)^{1/q}\\
&\ll_p sY\,(\log X)^{1-1/p}\Delta_X^{1-1/p}\\
&=sY\,(\log X\,\Delta_X)^{1-1/p}.
\end{aligned}
\]
与平凡界 $\sum_h\Lambda(s-h)|C_h|\ll sY$ 合并，整个 Hölder 界族的最佳对数量级因子至多趋向 $\min\{1,\log X\,\Delta_X\}$。当 $\log X\,\Delta_X\to\infty$ 时，取 $p\downarrow1$ 只能回到无节省的平凡量级，其他固定 $p$ 给出更大的上界。

§113 使用的平均 Chowla 节省在 bulk 范围只有
\[
\Delta_X\ll\frac{\log\log X}{\log X}
+(\log X)^{-1/3000}.
\]
故 $\log X\,\Delta_X\asymp (\log X)^{1-1/3000}\to\infty$。单靠上述三个范数输入，无法推出一个足以关闭二阶矩路线的加权估计，例如
\[
\sum_{\substack{h\le s\\2\mid h}}\Lambda(s-h)|C_h(Y)|
=o\!\left(\frac{sY}{(\log X)^2}\right).
\]
这样的逐个 bulk-$s$ 界足以在 (111.1) 中得到 $o(X^3/\log^2X)$ 的总误差，但它不是唯一可能的充分条件；也可能只在外层 $s$ 上平均后达到同一总量。

若仍只用 $\Lambda\le\log X$ 乘无权 $L^1$ 界，则要达到 $sY/\log^2X$，需 $\Delta_X=o((\log X)^{-3})$；标准平均 Chowla 界远弱于此。有限 $p$ 的 Hölder 不改善该门槛：它给出 $sY(\log X\Delta_X)^{1-1/p}$，在得到负对数幂前，$\Delta_X$ 至少要比 $\log^{-1}X$ 强，而达到该目标的最佳极限仍要求约 $\log^{-3}X$ 级别。

## 结论与最小新输入

此处失败的是“先对全部移位取无权绝对值，再用稀疏性筛 Mangoldt 权”的范数路线，不是对实际算术和的反例。要继续 §111–113 的二阶矩路线，一个可检验的充分新目标是直接证明 Mangoldt 采样相关，例如 bulk 区间上的
\[
\sum_{\substack{h\le s\\2\mid h}}\Lambda(s-h)
\left|\sum_{\substack{m\le Y\\2\mid m+s}}
\mu(m)\mu(m+h)\right|
=o\!\left(\frac{sY}{(\log X)^2}\right),
\]
或在外层 $s$ 上平均后达到同一总量 $o(X^3/\log^2X)$。这是一条可行但并非必要的充分输入。第12号研究稿 §181.1 已用 Davenport 一致 Fourier 界和 Parseval 建立更一般的 $V_e$ 二阶矩；第17号补记给出 $e=1$ 情形的独立推导。因此本补记只排除了“由无权 $L^1$、平凡 $L^\infty$ 与 Mangoldt 矩界经 Hölder 插值”这一特定推导，不能当作该二阶矩仍缺失的证据。
