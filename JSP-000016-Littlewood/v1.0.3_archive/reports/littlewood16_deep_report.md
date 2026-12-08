# Littlewood \((\sqrt2,\sqrt3)\) 第16轮深度报告

日期：2026-11-19。研究焦点：把 Pell 分母 \(q_j\) 的单参数充分条件拓展到 \(N=kq_j\) 的双参数问题，并审查 Dubickas、子空间定理、有限状态图及齐次动力学的逻辑适用性。

## 0. 核心断言与可靠性

1. 【严格】对 \(q_j\) 的倍数 \(N=kq_j\)，如果 \(k|q_j\sqrt2-p_j|<1/2\)，有准确 Littlewood 乘积公式 (16.2)。并且任何使 \(k^2\|kq_j\sqrt3\|\to0\) 的二维序列都自动满足 \(k/q_j\to0\)，所以无折返条件最终成立。依赖：Pell 范数、\(\sqrt3\) 的二次范数。
2. 【严格】对于任意 \(\delta>0\)，只有有限个二元参数对 \((j,k)\) 满足 \(k^2\|kq_j\sqrt3\|<(kq_j)^{-\delta}\)。依赖：Schmidt 子空间定理及 \(1,\sqrt2,\sqrt3\) 有理线性独立。这是限制**过好逼近**的下界，不是产生好逼近的存在性定理。
3. 【严格】对任何固定 \(K\) 和 \(0<\varepsilon<1/(K+1)\)，二维避开集 \(\{t:\forall 1\le k\le K,\ k^2\|kt\|\ge\varepsilon\}\) 含有非空开区间；对几乎所有 \(\alpha\)，\(t_j=\{q_j\alpha\}\) 无穷次落入该集合。依赖：一个显式有理开区间、Weyl 的度量等分布定理。因此不能以“固定 \(K\) 的避开最终不出现”作为一般代数动力学原则。
4. 【计算】相同的 \(480\times480\) 外包近似图，在阈值 \(3/14\) 时有6个有环SCC（大小 1、3、4、12、18、24），在阈值 \(1/5\) 时有一个大小1380的有环SCC，其中1039个网格状态在分量内部有两个或以上出边。**这不构成真实非周期轨道存在的证明。**
5. 【文献核查】Dubickas 2014 研究的二阶递推最优常数问题确实先于本研究。原文具体定理号及域外 \(\xi\notin\mathbb Q(\sqrt2)\) 最优常数未能核对。不限制 \(\xi\) 的 Pell 最优常数可以独立严格证明为 \(1/2\)，由 \(\xi=\sqrt2/2\) 实现；它与域外的 \(3/14\) 是不同命题。

## 1. Dubickas、Chowla–DeLeon 的先行性与精确文献状态

- Artūras Dubickas, *Distribution of some quadratic linear recurrence sequences modulo 1*, Carpathian J. Math. 30(1), 79–86 (2014), DOI 10.37193/CJM.2014.01.11。可访问的出版方 PDF 为摘要及参考文献页，明确谈到 \(x_n=ax_{n-1}+bx_{n-2}\) 的最优 liminf 问题；没有提供正文含定理编号的版本。因此“Dubickas 2014 定理X明确给出 Pell 的域外最佳常数为Y”**未能核对，不能杜撰定理号**。官方摘要：https://www.carpathian.cunbm.utcluj.ro/wp-content/uploads/2014-vol-30-1/carpathian_2014_30_1_079_086_abstract.pdf
- 不限制 \(\xi\) 的最佳值可以不用2014正文推导：由于 \(p_j\) 永远为奇数，\(\|q_j\sqrt2/2\|=(1-(\sqrt2-1)^{j+1})/2\to1/2\)，故 \(\sup_{\xi\in\mathbb R}\liminf_j\|\xi q_j\|=1/2\)。**这不证明**2014论文给出的域外最优常数是什么。
- Dubickas, *An approximation property of lacunary sequences*, Israel J. Math. 170 (2009), Theorem 3: 是 \(\mathbb Q(\sqrt5)\) 中 Fibonacci 型递推的单侧模1结论，不能冒充 Pell 2014 原文定理号。https://www.academia.edu/121540483/An_approximation_property_of_lacunary_sequences
- Chowla–DeLeon 的 \((\sqrt2,\sqrt3)\) 充分条件早已在 Bugeaud, *Approximation by Algebraic Numbers* 的历史综述中提及。这里不把 \(\liminf_j\|q_j\sqrt3\|=0\) 或变体宣称为新发现。相关书籍检索：https://ndl.ethernet.edu.et/bitstream/123456789/39912/1/1.pdf.pdf
- 本轮**新颖性结论**：\(3/14\) 作为一条可计算辅助复核的定理可以保留工作标签，但其是否超越 Dubickas 关于“域外”参数的定理，无法在获得原始定理全文前断言。

## 2. Pell 倍数的准确换算：无需预先假定无折返

令 \(\lambda=1+\sqrt2\)，\(p_j+q_j\sqrt2=\lambda^{j+1}\)，\(\eta_j=|p_j-q_j\sqrt2|=\lambda^{-(j+1)}\)，\(N=kq_j\)。

**引理16.1【严格】（5行及依赖）**：
1. \(p_j^2-2q_j^2=(-1)^{j+1}\)，所以 \(\eta_j=1/(p_j+\sqrt2q_j)\)。
2. 若 \(k\eta_j<1/2\)，\(kp_j\) 是 \(N\sqrt2\) 的最近整数，故 \(\|N\sqrt2\|=k\eta_j\)。
3. 因此
   \[N\|N\sqrt2\|\|N\sqrt3\|=\frac{k^2q_j}{p_j+\sqrt2q_j}\|kq_j\sqrt3\|.\tag{16.2}\]
4. \(q_j/(p_j+\sqrt2q_j)\to1/(2\sqrt2)\)。
5. 依赖：Pell 单位恒等式、最近整数判定。

**引理16.2【严格】（关键的新逻辑修正；5行及依赖）**：
1. 对任意 \(N\ge1\)，令 \(m=\operatorname{nint}(N\sqrt3)\)，则非零整数 \(|m^2-3N^2|\ge1\)。
2. 且 \(m+N\sqrt3\le2N\sqrt3+1/2<4N\)，故 \(\|N\sqrt3\|>1/(4N)\)。
3. 因而 \(W_{j,k}:=k^2\|kq_j\sqrt3\|>k/(4q_j)\)。
4. 若某列 \(W_{j_m,k_m}\to0\)，必有 \(k_m/q_{j_m}\to0\)，并且 \(j_m\to\infty\)；否则 \(q_j\) 固定时 \(W\) 不可能趋零。
5. 于是 \(k_m\eta_{j_m}\sim k_m/(2\sqrt2q_{j_m})\to0\)，引理16.1的无折返条件自动成立。

因此无需预先限制 \(k=o(q_j)\)：**若存在 \(j_m,k_m\) 使 \(W_{j_m,k_m}\to0\)，便自动满足它**。这仍只是 Littlewood 的一个充分族；成功的非 Pell 型 \(N\) 未包含在内。

**有理共振的精确图像**：令 \(t_j=\{q_j\sqrt3\}\)，取整数 \(a\) 最近于 \(kt_j\)。则
\[W_{j,k}=k^2\|kt_j\|=k^3\left|t_j-\frac ak\right|.\tag{16.3}\]
所以二维成功意味着 \(t_j\) 无穷次进入围绕分母 \(k\) 有理数、半径 \(o(k^{-3})\) 的收缩区间。此处不是“第二独立时间方向”的真二维动力系统：\(k\) 改变的是同一圆周点的有理共振网格。

令 \(y=\operatorname{nint}(kq_j\sqrt3)\)，\(D_3=y^2-3(kq_j)^2\)，第一缺陷在无折返区恰为 \(\pm k^2\)。所以
\[\frac{|D_2D_3|}{N}=\frac{k|D_3|}{q_j}=\left(\frac{y}{N}+\sqrt3\right)W_{j,k}\sim2\sqrt3W_{j,k}.\tag{16.4}\]
这是整数范数语言下的完全精确对照。

**未覆盖的分母**：任意 \(N\) 可以平凡写作 \(N=Nq_0\)，但此时 \(j=0,k=N\)，通常不满足无折返，不能用于 (16.2)。若要求 \(j\to\infty\)，这种表示本身不覆盖所有整数。许多非 Pell 型分母可能是完整 Littlewood 的成功来源，无法排除。

## 3. 路线(i)：固定 \(K\) 避开集与 Schmidt 子空间定理

### 3.1 首先否定错误的“避开最终有限”策略

定义
\[A_K(\varepsilon)=\{t\in\mathbb R/\mathbb Z:\forall1\le k\le K,\ k^2\|kt\|\ge\varepsilon\}.\]

**引理16.3【严格】（6行及依赖）**：
1. 若 \(0<\varepsilon<1/(K+1)\)，取 \(t_0=1/(K+1)\)。
2. 对每个 \(1\le k\le K\)，\(\|kt_0\|\ge1/(K+1)\)，故 \(k^2\|kt_0\|\ge1/(K+1)>\varepsilon\)。
3. \(t\mapsto k^2\|kt\|\) 是 \(k^3\)-Lipschitz 的；令 \(\rho=[1/(K+1)-\varepsilon]/(2K^3)\)。
4. 则开区间 \((t_0-\rho,t_0+\rho)\) 全部包含于 \(A_K(\varepsilon)\)。
5. 由 Weyl 的度量等分布定理，\(\{q_j\alpha\}\) 对几乎所有实 \(\alpha\) 等分布，故无穷次命中这个开区间。
6. 结论：一般地无法证明固定 \(K\) 的避开指标最终有限。依赖：连续性、Weyl 定理。

另外由测度上界 \(m\{t:\|kt\|<\varepsilon/k^2\}\le2\varepsilon/k^2\)，得
\[m(A_K(\varepsilon))\ge1-2\varepsilon\sum_{k\le K}k^{-2}.\tag{16.5}\]
例如 \(K=8,\varepsilon=1/100\)，精确下界为 \(34202251/35280000\approx0.96945\)。所以避开区不是小型稀疏异常，而占据圆周的大部分测度。**这个度量反例不直接适用于固定代数数 \(\alpha=\sqrt3\)**，它只阻止把“避开必有限”当成普适原理。

### 3.2 真正可用的子空间定理：它排除过快命中

设整数向量
\[X=(x,y,z)=(kp_j,kq_j,m),\quad m=\operatorname{nint}(kq_j\sqrt3).\]
取三个代数线性型
\[L_1=x-\sqrt2y,\quad L_2=x+\sqrt2y,\quad L_3=z-\sqrt3y.\]
它们线性独立，且
\[|L_1(X)L_2(X)L_3(X)|=k^2\|kq_j\sqrt3\|=W_{j,k}.\tag{16.6}\]

**定理16.4【严格，应用已知定理；8行及依赖】**：对任意 \(\delta>0\)，只有有限个正整数对 \((j,k)\) 满足
\[W_{j,k}<(kq_j)^{-\delta}.\tag{16.7}\]
1. 反设有无穷多；因为右端不超过1，\(W<1\)，引理16.2排除固定 \(j\) 而 \(k\to\infty\) 的情形，所以可以取 \(j\to\infty\)。
2. 对 \(X=(kp_j,kq_j,m)\)，高度 \(H(X)\asymp kq_j\)。
3. 式 (16.6)、(16.7) 及常数吸收表明对稍小的正指数 \(\delta/2\)，满足 Schmidt 子空间定理的乘积小值假设。
4. 因此无限多个这些向量落在固定的一条真有理子空间 \(T\subsetneq\mathbb Q^3\)。
5. 存在非零 \((A,B,C)\in\mathbb Q^3\)，使 \(A(kp_j)+B(kq_j)+Cm=0\)。
6. 除以 \(kq_j\)，利用 \(p_j/q_j\to\sqrt2\) 及 \(m/(kq_j)\to\sqrt3\)，得 \(A\sqrt2+B+C\sqrt3=0\)。
7. 但 \(1,\sqrt2,\sqrt3\) 在 \(\mathbb Q\) 上线性独立，矛盾。
8. 依赖：Evertse 讲义 Theorem 10.1.2（Schmidt 子空间定理，https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf ）、域线性独立。

因此对于任意 \(\delta>0\)，所有充分大的 \(j,k\) 都满足 \(W_{j,k}\ge(kq_j)^{-\delta}\)（参数阈值可能不可有效求出）。这只是**幂次级过好逼近的排除**，不排除 \(W\to0\) 但 \(W\gg1/\log(kq_j)\) 这样的缓慢趋零。

反过来，子空间定理的原始输入要求 \(W<H^{-\delta}\)；真正需要的仅是 \(W\to0\)。不能把常数小于 \(\varepsilon\) 写成幂次小于 \(H^{-\delta}\)。另外，即使得到“落在有限真子空间”，也不能自动推出“只有有限解”：必须逐个处理子空间上的无限点，上述6–7步恰是必要的补证。

进一步的结构缺陷：\(\lambda^{j+1}\) 是固定数域的单位，但 \(k\) 可以引入无限变化的素理想支持，因此 \(k\lambda^{j+1}\) 不属于任意一个事先固定的有限生成 S-单位群。若按 \(k\) 逐个固定、分别应用 S-单位定理，结论也不能对随 \(j\) 变化的 \(k\) 保持统一。

**明确卡点不等式**：若想推进存在性，必须证明：对任意 \(m\ge1\)，存在足够大的 \(j\) 和 \(k\) 满足
\[1\le k\ll q_j,\qquad 0<W_{j,k}<1/m.\tag{16.8}\]
这比“\(W<H^{-\delta}\) 有无穷多解”弱得多，却不由子空间定理提供。

## 4. 路线(ii)：有限图 + 范数的递归为何失去周期性

第15轮图证书使用网格 \(M=480\) 和安全区域 \(\|x\|\ge c\)，对 \((x,y)\mapsto(y,x+2y)\) 做故意宽松的整数外包。

本轮完整复算相同算法，但只比较两个**预先给定**阈值，不做新常数优化：

| 阈值 | 安全图状态数 | 有环 SCC 数 | 有环 SCC 大小 | 分量内部存在两个及以上出边的状态数 |
|---|---:|---:|---|---:|
| 3/14 | 76,176 | 6 | 1,3,4,12,18,24 | 39 |
| 1/5 | 84,100 | 1 | 1380 | 1039 |

这一结果是**有限外包图的计算**，尤其 1/5 大强连通分量中的路径不一定能由任何真实连续环面轨道实现。不能从“大 SCC”直接断言存在非周期真实避孔轨道。

但是原来 3/14 的证书逐个识别小 SCC 对应有理周期点，且有一致小半径和相位；在1/5图里出现大型连通分支，原证书的周期局部形式不再成立。若继续推进，必须给出新的性质，证明外包图的所有无限路径都不可真实化，或者对可能真实化的非周期不变集施加全局限制。对有理周期点使用非零范数阻止长期停留，并不能自动阻止沿复杂非周期集合穿行；每一个周期中心对应一个可由整数范数直接控制的代数差值，而非周期中心通常不具备固定有限度数与有界高度。新的障碍是**整个 survivor set 的刚性／有效熵控制**，不是把之前周期估计的常数继续压小。

另外，若固定 \(K\) 的乘数被纳入图，需追踪 \(\{kq_j\sqrt3\}\) 等价于在同一 \(t_j\) 上设置更多有理谐振孔，未必使无孔 survivor set 消失；引理16.3已显示即使所有 \(1\le k\le K\) 的孔加在一个圆周切片上，其补集仍含开区间。

## 5. 路线(iii)：齐次动力学的精确归约及缺口

设 \(\alpha=\sqrt2,\ \beta=\sqrt3\)，定义
\[u_{\alpha,\beta}=\begin{pmatrix}1&0&0\\\alpha&-1&0\\\beta&0&-1\end{pmatrix}\in\mathrm{SL}_3(\mathbb R),\quad \Lambda=u_{\alpha,\beta}\mathbb Z^3.\]
其向量可写为 \((n,n\alpha-m,n\beta-p)\)。令
\[a(s,t)=\operatorname{diag}(e^{-(s+t)},e^s,e^t),\qquad s,t\ge0.\]
若存在小向量 \(a(s,t)(n,n\alpha-m,n\beta-p)\) 长度 \(r\to0\)，则
\[n\|n\alpha\|\|n\beta\|\le r^3\to0.\]
反过来，对于这里的两个二次无理数，单坐标坏逼近下界保证乘积趋零时两误差都趋零，可以令 \(r=[n\|n\alpha\|\|n\beta\|]^{1/3}\)、\(s=\log(r/\|n\alpha\|)\)、\(t=\log(r/\|n\beta\|)\)，两参数最终非负，得到趋零短向量。因此这对数的 Littlewood 与上述正锥对角轨道不预紧等价（Mahler 紧性判别）。

EKL 2006 分类别的正熵 \(A\)-不变测度并推出例外集 Hausdorff 维数为零，但一个特定代数格的轨道闭包可能完全没有已知正熵测度，零维例外集也未排除这个点。因此不提供 \(\Lambda_{\sqrt2,\sqrt3}\) 的非预紧证明。

来源：Einsiedler–Katok–Lindenstrauss, *Invariant measures and the set of exceptions to Littlewood’s conjecture*, Annals Math. 164 (2006), https://annals.math.princeton.edu/2006/164-2/p04 。

## 6. 三条方法的严格边界与自我反驳

- 不能宣称“三条方法逻辑上只能证明固定阈值”：Schmidt 明确给出随高度变化的**下界**，齐次动力学给出例外集维数零，有限图可以在特定安全集合下证明结构定理。真正缺少的是针对\(\sqrt3\)的**小乘积命中存在性**。
- 可检验的方法上限 A：若一个论证唯一输入为固定 \(K\) 的离散孔集合覆盖，则引理16.3证明其避开集包含开区间，不可能单靠单层覆盖把所有参数一举排空。
- 可检验的方法上限 B：若仅能排除 \(W<H^{-\delta}\) 的解，则结论与 \(W\) 沿某列按 \(1/\log H\) 趋零相容。因而不能推出存在性或否证 Littlewood。
- 可检验的方法上限 C：若只处理周期陷阱，需明确证明所有无限避孔轨道最终位于这些陷阱附近；否则在复杂 SCC 中没有逻辑覆盖。
- **自我反驳**：本轮的子空间下界是 Schmidt 定理的专门化，不是新的丢番图定理；\(q=kq_j\) 只是构造一个足够大的分母子族，未覆盖非 Pell 型整数；Dubickas 2014 的全文定理号未能核对，不能宣称 \(3/14\) 文献创新；计算外包图的非周期分支不能直接升级为实际动力系统中的非周期幸存轨道。

## 7. 可执行的独立验证

单文件（只用 Python 标准库）：`littlewood16_two_parameter_cert.py`。

```
python littlewood16_two_parameter_cert.py --self-test --jmax 100 --kmax 32 --eps-num 1 --eps-den 10
python littlewood16_two_parameter_cert.py --graph-check --jmax 20 --kmax 8
python littlewood16_two_parameter_cert.py --negative-control
```

第一命令实际运行结果：3,232组 \((j,k)\) 中，\(k^2\|kq_j\sqrt3\|<0.1\) 的有限实例38组，不能由此推断无限结论。图证书给出上表。第三命令**明确打印 `EXPECTED FAILURE` 并以退出码2结束**。它故意把无折返公式误用于 \(j=0,k=2\)：实际上 \(\operatorname{nint}(2\sqrt2)=3\neq2=kp_0\)。这一失败可检查变量假设是否被错误省略。

所有最近整数、阈值、范数与有理开区间检查均只用整数运算或 `fractions.Fraction`。图的强连通分量由单文件迭代 DFS 计算，无图论外部依赖。

## 8. 下一步的精确输入

对于 \(t_j=\{q_j\sqrt3\}\)，需要某种以\(\sqrt3\)为特例的算术条件，保证
\[\forall m\ge1,\ \exists\text{无限多 }j:\quad t_j\in\bigcup_{k\ge1}\bigcup_{a\in\mathbb Z}\left(\frac ak-\frac1{mk^3},\frac ak+\frac1{mk^3}\right),\]
其整数 \(k\) 与 \(q_j\) 的大小关系需满足以上无折返论证（事实上在成功条件下自动满足）。

还没有证明这种联合算术命中，因而不能声称完成 Littlewood。若仅沿 Pell 分母及其乘数的方案失败，也不构成原猜想的反例，因为非 Pell 型整数仍可能提供小值。
