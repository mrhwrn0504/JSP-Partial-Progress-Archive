# 强哥德巴赫续研补记：二阶矩的独立核对与奇位移勘误（2026-12-06）

本补记独立核对第11号研究稿 §111.3 的二阶矩估计，并修复其精确展开中的奇位移遗漏。注意第12号研究稿 §181.1 已证明更一般的 $V_e$ 统一均方界，取 $e=1$ 即包含下述 $S_\mu$ 结论；所以本补记不是新均方定理。这里另给逐右端变量的有限 Fourier–Parseval 推导，以便直接核验 §111.1 的卷积结构。

## 结论

对每个固定 $B>0$，
\[
\boxed{\displaystyle
\sum_{\substack{N\le X\\N\ \mathrm{even}}}|S_\mu(N)|^2
\ll_B \frac{X^3}{(\log X)^B},\qquad
S_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n).}
\]
这里隐常数依赖 $B$；该结论是对 $S_\mu$ 的二阶矩，不是对 Goldbach 反例负峰 $\mathcal C_N(K)$ 的估计。

## 移位相关的 Fourier 二阶矩

固定整数 $3\le s<X$，令 $Y=X-s$，并对偶数 $h$ 定义
\[
C_h(Y;s)=
\sum_{\substack{m\le Y\\m+s\ \mathrm{even}}}
\mu(m)\mu(m+h).
\]
当 $h\le s$ 时，$m+h\le Y+s=X$。若 $Y\ge X^{1/2}$，取整数 $Q>2X$，在循环群 $\mathbb Z/Q\mathbb Z$ 上定义零延拓
\[
f(m)=\mu(m)\mathbf1_{1\le m\le Y}\mathbf1_{m+s\ \mathrm{even}},
\qquad
g(m)=\mu(m)\mathbf1_{1\le m\le X}.
\]
则对偶数 $h\le s$，不发生循环回绕且
\[
C_h(Y;s)=\sum_{m\bmod Q}f(m)g(m+h).
\]

记 $e(t)=e^{2\pi it}$。奇偶指示函数给出
\[
\widehat f(r)
=\frac12\sum_{m\le Y}\mu(m)e(rm/Q)
+\frac{(-1)^s}{2}\sum_{m\le Y}\mu(m)e((r/Q+1/2)m).
\]
Davenport 估计对任意固定 $A>0$ 一致于频率 $\alpha$ 给出
\[
\sup_{\alpha\in\mathbb R}
\left|\sum_{m\le Y}\mu(m)e(\alpha m)\right|
\ll_A \frac{Y}{(\log Y)^A};
\]
故 $\|\widehat f\|_\infty\ll_A Y/(\log Y)^A$。有限 Fourier Parseval 恒等式于是给出
\[
\begin{aligned}
\sum_{h\bmod Q}|C_h(Y;s)|^2
&=\frac1Q\sum_{r\bmod Q}|\widehat f(r)|^2|\widehat g(r)|^2\\
&\le \|\widehat f\|_\infty^2\sum_{m\bmod Q}|g(m)|^2\\
&\ll_A \frac{XY^2}{(\log Y)^{2A}}.
\end{aligned}
\tag{17.1}
\]
这一步控制的是所有位移的平方和；它不需要把固定位移的 Chowla 定理均匀化。

## 代回固定偶数二阶展开

使用第11号研究稿 (111.1) 的精确展开。其奇位移部分单独满足 $O(X^2\log X)$：若 $h$ 为奇数且 $\Lambda(n)\Lambda(n+h)\ne0$，则其中一个端点为 $2^j$；求和 $j$ 的 $O(\log X)$ 个可能值、另一端 Mangoldt 权总和 $O(X)$，并用内层绝对值界 $X$ 即得。以下控制偶位移部分；变量替换 $s=n+h$ 后，其绝对值至多
\[
2\sum_{3\le s<X}\Lambda(s)
\sum_{\substack{1\le h<s\\2\mid h}}
\Lambda(s-h)|C_h(X-s;s)|.
\]
先处理 $Y=X-s\ge X^{1/2}$。由 (17.1)、Cauchy–Schwarz 和
\[
\sum_{n\le s}\Lambda(n)^2
\le (\log X)\sum_{n\le s}\Lambda(n)
\ll s\log X,
\]
对任意固定 $A>0$ 有
\[
\sum_{\substack{h<s\\2\mid h}}
\Lambda(s-h)|C_h(Y;s)|
\ll_A
\frac{Y\sqrt{sX\log X}}{(\log Y)^A}
\ll_A
\frac{XY}{(\log X)^{A-1/2}},
\]
因为 $s\le X$、$Y\ge X^{1/2}$。再用
\[
\sum_{s\le X}\Lambda(s)(X-s)\ll X^2,
\]
这一区间总贡献为 $O_A(X^3/(\log X)^{A-1/2})$。

若 $Y<X^{1/2}$，直接用 $|C_h(Y;s)|\le Y$ 及 $\sum_{n\le s}\Lambda(n)\ll s$，每个 $s$ 的内和至多 $O(sY)$. 因 $\Lambda(s)\le\log X$，这段总贡献至多
\[
\ll X\log X\sum_{j\le X^{1/2}}j
\ll X^2\log X.
\]
因此对任意固定 $B>0$，取 $A>B+1$，非对角项绝对值为 $O_B(X^3/(\log X)^B)$。对角项由
\[
X\sum_{n\le X}\Lambda(n)^2\ll X^2\log X
\]
控制，也可吸收到同一上界。结论成立。

## 推论与边界

对每个固定 $A>0$，
\[
\#\left\{X/2\le N\le X:2\mid N,|S_\mu(N)|>\frac{N}{\log N}\right\}
\ll_A \frac{X}{(\log X)^A}.
\]
这是一个强的密度一结论，但仍不能排除孤立目标。第11号研究稿 §111 已指出：Goldbach 反例所需控制的是端点负峰 $\mathcal C_N(K)$；没有无条件桥梁把该峰逐点上界为 $S_\mu(N)$。因此此二阶矩结论不是新结果；本补记提供的是独立推导与精确展开勘误，仍没有证明强哥德巴赫猜想。

## 输入来源

Davenport 的一致指数和界可参见 Tao–Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, JEMS 27 (2025), Appendix B（文中明确引用 Davenport 并写出对所有频率的一致 $\log^{-A}$ 界）：[期刊全文 PDF](https://content.ems.press/assets/public/full-texts/serials/jems/27/4/13625437/online/10.4171-jems-1404.pdf)。
