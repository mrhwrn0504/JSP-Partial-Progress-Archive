# Littlewood \((\sqrt2,\sqrt3)\) 第17轮：三个二次子域混合单位与动力学短向量

**审查状态**：本文没有证明 Littlewood 猜想。新的主要结论是：一个真正具有三个独立整数指数的四次域单位乘积族，其**指定整数逼近误差**的乘积满足有效的、趋于无穷的下界；它有时产生有限的小数值，但不能产生 \(o(1)\) 的无穷序列。这是对一个具体构造机制的排除，**不是**对所有四次域单位、所有非单位整数、或一般 Littlewood 分母的排除。

## 不超过五条断言

1. 【严格·已知】在三维 unimodular 格空间中，Littlewood \((\sqrt2,\sqrt3)\) 等价于正对角半群轨道非相对紧；依据 Mahler 判据及 Einsiedler, *Applications of Measure Rigidity*, Proposition 5.2。
2. 【严格】对 \(r\ge2\) 偶数、\(s,t\ge1\)，\(\gamma=(1+\sqrt2)^r(2+\sqrt3)^s(5+2\sqrt6)^t\) 的 \(\sqrt6,\sqrt3,\sqrt2\) 系数 \((n,x,y)\) 可明确计算，且 \(x-\sqrt2n, y-\sqrt3n\) 有精确双曲正弦表示。
3. 【严格·依赖 Baker--Wüstholz】沿此三参数单位族、任意 \(\max(r,s,t)\to\infty\)，指定误差满足 \(n|x-\sqrt2n|\,|y-\sqrt3n|\gg n^{1/3}/(\log n)^C\to\infty\)。若 \(x,y\) 最终分别为最近整数，同样是实际 Littlewood 乘积的下界。
4. 【严格】可以选取随 \(t\to\infty\) 变化的平衡指数 \(r(t),s(t)\)，使两个指定误差**分别**趋于零，但乘上分母后的乘积仍趋于无穷。
5. 【严格／计算】一个全实三次域的两个独立单位方向提供无穷多个 trace 分母，乘积有界（不是趋零）；附标准库整数／180位 Decimal 正对照及退出码2的错误范数负对照。

## 1. 动力学严格对应（已知）

\[
\Lambda_{\alpha,\beta}=\{(n,n\alpha-p,n\beta-q):n,p,q\in\mathbb Z\},\quad
A^+=\{\operatorname{diag}(e^{-s-t},e^s,e^t):s,t\ge0\}.
\]

对 \(\alpha=\sqrt2,\beta=\sqrt3\)，有
\[
\liminf_{n\to\infty}n\|n\alpha\|\|n\beta\|=0
\iff A^+\Lambda_{\alpha,\beta}\text{非相对紧}.
\]

**证明（不超过10行）**：
1. \(\Lambda\) 的行列式为1；Mahler 判据把非相对紧与格的最短非零向量趋零等价。
2. 取最近整数，记 \(u=n\alpha-p,v=n\beta-q,P=n|uv|\)。
3. 两个固定二次无理数均 badly approximable：\(n|u|,n|v|\ge c>0\)。
4. 若 \(P\to0\)，则 \(u,v\to0\)。置 \(R=P^{1/3}\)，选 \(e^s=R/|u|,e^t=R/|v|\)，由第3、4步有 \(s,t\ge0\)。
5. 此时变换的非零格向量三个坐标绝对值均为 \(R\to0\)。
6. 反过来，若正半群下非零格向量趋零，原格向量的三个坐标乘积不变并趋零。
7. 其 \(n=0\) 不可能产生短向量，\(n\) 有界也不可能（无理性）；所以 \(|n|\to\infty\)。
8. 与最近整数误差比较，得到 Littlewood 乘积趋零。证毕。

**文献**：Manfred Einsiedler, *Applications of Measure Rigidity*, Proposition 5.2（本稿采用列向量版本，是文献行向量版本的置换／转置）。https://people.math.ethz.ch/~einsiedl/E-ICM2010.pdf 。

**三次域关键差异**：对全实三次域 \(L\)，\(\xi\in\mathcal O_L\) 的三条嵌入线性型完整构成 \(N_{L/\mathbb Q}(\xi)=\sigma_1(\xi)\sigma_2(\xi)\sigma_3(\xi)\)，单位作用闭合在三维整数格；这种三因子恰好组成范数，是相关三次域论证的结构性输入。四次域 \(K=\mathbb Q(\sqrt2,\sqrt3)\) 的范数是**四**因子、单位作用在四维整数格上。虽然
\[
N_K\big((x-n\sqrt2)(y-n\sqrt3)\big)
=\big((x^2-2n^2)(y^2-3n^2)\big)^2,
\]
该元素的系数矩阵为秩一，乘以一般四次域单位不会保持这个受约束的三维秩一子簇。此恒等式不是三维范数单位机制。CSD 原始定理及其三次域推广可参见 Uri Shapira, Annals of Mathematics 173 (2011), pp.543–557: https://annals.math.princeton.edu/2011/173-1/p11 。这里不宣称重证 CSD 全部过程。

## 2. 三个独立二次子域单位：精确三参数系数

记
\[
U=1+\sqrt2,\quad V=2+\sqrt3,\quad W=5+2\sqrt6=(\sqrt2+\sqrt3)^2.
\]
三个对数嵌入向量线性独立（分别对应三个二次子域）；这给出一个单位秩3子群。取偶数 \(r\ge2\)，以及 \(s,t\ge1\)。写
\[
U^r=A+B\sqrt2,\quad V^s=C+D\sqrt3,\quad W^t=E+F\sqrt6.
\]
它们均为整数系数，且
\[A^2-2B^2=C^2-3D^2=E^2-6F^2=1.\]
把三者相乘：
\[
\gamma=U^r V^s W^t=m_0+y\sqrt2+x\sqrt3+n\sqrt6,
\]
其中
\[
\boxed{\begin{aligned}
n&=EBD+FAC,\\
x&=EAD+2FBC,\\
y&=EBC+3FAD,\\
m_0&=EAC+6FBD.
\end{aligned}}
\tag{17.2}
\]
**证明（3行）**：先展开 \((A+B\sqrt2)(C+D\sqrt3)\)，再乘 \(E+F\sqrt6\)，按 \(1,\sqrt2,\sqrt3,\sqrt6\) 合并整数系数。\(n>0\)。

这个分母一般**不是**匹配的 \(q_{r-1}=B\) 的倍数：\((r,s,t)=(4,2,1)\) 时 \(B=12,n=478\)，\(12\nmid478\)。这里不能进一步断言 \(n\) 不属于所有 \(kq_j\)（因为 \(q_0=1\) 使该说法本身空洞）。

## 3. 两个误差的精确双对数公式

记 \(\Delta_2=x-\sqrt2n\)，\(\Delta_3=y-\sqrt3n\)，以及
\[X=r\log U,\quad Y=s\log V,\quad Z=t\log W.\]

**引理17.2【严格】**：
\[
\boxed{
\Delta_2=\frac{U^{-r}}{\sqrt3}\sinh(Y-Z),\qquad
\Delta_3=\frac{V^{-s}}{\sqrt2}\sinh(X-Z).
}
\tag{17.3}
\]
**证明（7行）**：
1. 从式(17.2)因式分解：\(\Delta_2=(A-\sqrt2B)(ED-\sqrt2FC)\)。
2. 同理：\(\Delta_3=(C-\sqrt3D)(EB-\sqrt3FA)\)。
3. 因 \(r\) 为偶数，\(A-\sqrt2B=U^{-r}\)；其他范数给出 \(C-\sqrt3D=V^{-s},\ E-\sqrt6F=W^{-t}\)。
4. 故 \(ED-\sqrt2FC=D W^{-t}-\sqrt2F V^{-s}\)。
5. 代入 \(D=(V^s-V^{-s})/(2\sqrt3), F=(W^t-W^{-t})/(2\sqrt6)\)。
6. 合并得 \((V^sW^{-t}-V^{-s}W^t)/(2\sqrt3)=\sinh(Y-Z)/\sqrt3\)。
7. 第二式同理，用 \(B=(U^r-U^{-r})/(2\sqrt2)\)。证毕。

因此**精确地**（指定 \(x,y\) 未必是最近整数）：
\[
\boxed{
 n|\Delta_2\Delta_3|
=\frac{n}{\sqrt6 U^rV^s}
\big|\sinh(Y-Z)\sinh(X-Z)\big|.
}\tag{17.4}
\]
如果 \(|\Delta_2|,|\Delta_3|<1/2\)，则它就是 \(n\|n\sqrt2\|\|n\sqrt3\|\)。

## 4. 三参数族的严格障碍：至少 \(n^{1/3}\) 除以对数幂

**定理17.3【严格，依赖 Baker–Wüstholz】**：存在仅取决于固定的 \(U,V,W\) 的有效常数 \(c,C>0\)，对所有 \(r\ge2\) 偶数及 \(s,t\ge1\)，当 \(n\) 足够大时，
\[
\boxed{
 n|\Delta_2\Delta_3|
\ge c\frac{n^{1/3}}{(\log n)^C}\longrightarrow\infty.
}\tag{17.5}
\]
若指定 \(x,y\) 为最近整数，则同样是实际 Littlewood 乘积的下界。

**证明及依赖（9行）**：
1. \(n=EBD+FAC\) 全部正项，且 \(E,B,D,F,A,C\) 各自与对应的 \(e^X,e^Y,e^Z\) 有固定比例上下界；故 \(n\asymp e^{X+Y+Z}\) 且 \(H:=\max(r,s,t)\asymp\log n\)。
2. \(Y-Z=s\log V-t\log W\ne0\)，\(X-Z=r\log U-t\log W\ne0\)：不同二次子域交为 \(\mathbb Q\)，而正单位的非零幂不能成为 \(>1\) 的有理单位。
3. Baker–Wüstholz 对固定代数数的非零对数线性形式给出 \(|X-Z|,|Y-Z|\ge c_0H^{-C_0}\)，这里 \(C_0\) 固定且有效。
4. 对任意实数 \(z\)，\(|\sinh z|\ge e^{-1}\min(1,|z|)e^{|z|}\)。
5. 因而 \(|\sinh(Y-Z)\sinh(X-Z)|\gg H^{-2C_0}e^{|Y-Z|+|X-Z|}\)。
6. 将其代入式(17.4)，并用 \(n\gg e^{X+Y+Z}\)：\(n|\Delta_2\Delta_3|\gg H^{-2C_0}e^{Z+|Y-Z|+|X-Z|}\)。
7. 因 \(X,Y,Z\ge0\)，有 \(Z+|Y-Z|+|X-Z|\ge\max(X,Y,Z)\ge(X+Y+Z)/3\)。
8. \(e^{(X+Y+Z)/3}\asymp n^{1/3}\)，\(H\asymp\log n\)。
9. 合并得式(17.5)。证毕。

本定理的 **有效指数 \(C\)** 来自经典 Baker–Wüstholz 定理；本文没有声称计算其数值最优值。参考示例：https://people.brandeis.edu/~kleinboc/Pub/handbook.pdf ，以及 https://openmaths.org/courses/TR-BAKER/TR-BAKER-05.html 。它是一个已知工具的特殊化，不声称是新的超越数论方法。

**更具体的平衡族**：令
\[
r(t)=2\operatorname{nint}\left(\frac{t\log W}{2\log U}\right),\qquad
s(t)=\operatorname{nint}\left(\frac{t\log W}{\log V}\right).
\]
当 \(t\to\infty\) 时，\(|X-Z|\le\log U\)，\(|Y-Z|\le\frac12\log V\)，因此由(17.3)两个误差都按指数趋零，指定 \(x,y\) 最终就是最近整数。但是 \(n\asymp W^{3t}\)，由定理17.3可得实际 \(n\|n\sqrt2\|\|n\sqrt3\|\to\infty\)。这是**双小误差仍失败**的明确三参数路径。

**小数值并非全无**：\((r,s,t)=(2,1,1)\) 产生 \((n,x,y)=(22,31,38)\)、\((a,b)=(-7,-8)\)，实际 Littlewood 乘积约 \(0.2606252\)；\((4,2,1)\) 产生 \((478,676,828)\)、\((a,b)=(8,132)\)，乘积约 \(0.2254642\)。这些有限小值不能推导无限趋零。

## 5. 三条候选路线的比较（聚焦产生机制）

| 路线 | 可构造对象与严格结果 | 真正所需的新输入 |
|---|---|---|
| (i) 四次域嵌入/范数 | 单位三方向给出(17.3)，并在该乘法族上被(17.5)排除；四次范数的四因子不闭合于受约束三维格 | 构造加法混合或变动范数层，使两误差同时抵消且 \(n|\Delta_2\Delta_3|\to0\)；须超越固定单位乘积的对数线性形式障碍 |
| (ii) 三子域混合分母 | \(n=EBD+FAC\)，并非以前的单一 Pell 倍数参数化；平衡指数使两个误差都指数趋零但乘积发散 | 能控制**两组整数线性组合**的符号与大小的近消，而非只选三个指数做乘法 |
| (iii) \(SL_3\) 格短向量 | 若找到 \(n|\Delta_2\Delta_3|\to0\) 且两误差为最近整数，则取两个对角参数使三坐标同时缩到 \(P^{1/3}\) | 缺少实际趋零向量：对(17.2)的平衡族不可能产生该短向量；不能从这推断整个 \(A^+\) 轨道有界 |

**一个可核验的加法型充分条件【条件，非定理】**：若两条随参数变化的整数四次域轨道 \(\gamma_i\) 产生整数三元组 \((n_i,x_i,y_i)\)，找到整数 \(c_1,c_2\) 使 \(n=c_1n_1+c_2n_2\to\infty\)，并令 \(e_2=\sum c_i(x_i-\sqrt2n_i)\)、\(e_3=\sum c_i(y_i-\sqrt3n_i)\)，若 \(|e_2|,|e_3|<1/2\) 且 \(n|e_2e_3|\to0\)，则得到 Littlewood。这个充分条件很直接，尚未提供产生所需整数系数的任何非平凡定理。把固定有限组轨道的系数自由度当作新维度会退回原问题，因此必须让轨道和系数共同变化且有独立算术控制。

## 6. 三次域正对照：单位格确实能给有界乘积（不是 CSD 全证明）

取全实三次域 \(L=\mathbb Q(\theta)\)，\(\theta\) 为 \(f(X)=X^3-3X+1\) 的最大实根，三个实根近似为 \(\theta_1=1.532088886\)、\(\theta_2=0.347296355\)、\(\theta_3=-1.879385242\)。元素 \(\theta\) 和 \(\theta-1\) 均为单位，且乘法独立：在实嵌入 \(\theta_1>1\) 处，\(\log|\theta_1|>0\) 而 \(\log|\theta_1-1|<0\)；在 \(0<\theta_2<1\) 处，两对数都为负。非平凡整数关系无法在两个嵌入下同时成立。

设
\[
\kappa=\frac{\log|\theta_3|-\log|\theta_2|}{\log|\theta_3-1|-\log|\theta_2-1|}\approx1.13765759956,
\quad k_m=\operatorname{nint}(\kappa m),
\quad \xi_m=\theta^m(\theta-1)^{-k_m}.
\]

因 \(k_m=\kappa m+O(1)\)，\(|\sigma_2(\xi_m)|/|\sigma_3(\xi_m)|\) 被上下固定常数夹住。三个嵌入的对数斜率可用根的有理区间 \(\theta_1\in(1.532,1.533),\theta_2\in(0.347,0.348),\theta_3\in(-1.880,-1.879)\) 和对数单调性核验：\(1.13<\kappa<1.15\)；主嵌入斜率正，第二嵌入小于 \(-0.5\)，第三嵌入小于 \(-0.5\)。因此 \(|\sigma_1(\xi_m)|\to\infty\)，其余两个趋零。\(|N_L(\xi_m)|=1\) 给出 \(|\sigma_1\xi_m|\max(|\sigma_2\xi_m|,|\sigma_3\xi_m|)^2=O(1)\)。

令三个整数迹为
\[
q_m=\operatorname{Tr}(\xi_m),\quad p_m=\operatorname{Tr}(\theta\xi_m),\quad z_m=\operatorname{Tr}(\theta^2\xi_m).
\]
那么 \(q_m\sim\sigma_1(\xi_m)>0\)，且
\[
q_m\theta-p_m=\sum_{i=2,3}(\theta-\theta_i)\sigma_i(\xi_m),\quad
q_m\theta^2-z_m=\sum_{i=2,3}(\theta^2-\theta_i^2)\sigma_i(\xi_m).
\]
故
\[
\boxed{q_m\|q_m\theta\|\|q_m\theta^2\|=O(1).}
\]
**该正对照只证明有界，不证明趋零，也不声称重证 Cassels–Swinnerton-Dyer 的更深结论。** 它说明完整三次范数与两个单位对数方向确实能提供平衡小误差。

完整整数系数及迹计算使用 \(\theta^3=3\theta-1\)、\((\theta-1)^{-1}=\theta^2+\theta-2\)。迹公式为 \(\mathrm{Tr}(a_0+a_1\theta+a_2\theta^2)=3a_0+6a_2\)、\(\mathrm{Tr}(\theta\cdot)=6a_1-3a_2\)、\(\mathrm{Tr}(\theta^2\cdot)=6a_0-3a_1+18a_2\)。

## 7. 自我反驳、边界及复现

1. **最弱一步**：从两个指数型误差已经各自很小，推测它们乘积可比 \(1/n\) 更小。式(17.5)严格否定了这一推测在本轮指定三参数乘法族上的成立；这是本轮的实质性审稿修正。
2. **不能扩大结论**：当指定 \(x,y\) 不再是最近整数时，\(n|\Delta_2\Delta_3|\to\infty\) 不能推出真正的 \(n\|n\sqrt2\|\|n\sqrt3\|\to\infty\)。此外，任意非单位元素或单位的加法线性组合不在定理范围内。
3. **非重复性**：该族的 \(n\) 是 \(\sqrt6\) 坐标 \(EBD+FAC\)，不是预置的 \(kq_j\)。例如 \(n=478\) 不被匹配的 Pell 分母12整除；不过这不排除该整数偶然是另一 Pell 分母的倍数。
4. **文献定位**：三次域结论与 CSD 是已知方向；Mahler/Dani 对应见 Einsiedler Proposition 5.2；Baker 对数下界是已知工具；本文只是对这个具体三子域三参数族作显式计算与排除，**未检索到也不宣称其为新的发表级定理**。Peck、EKL、Dubickas 的先行结果不能被本稿重新命名为原创。
5. **真实缺口**：需构造不受三指数乘法范数刚性支配的、整数系数可控的加法抵消序列；这一步目前没有证明，不能报告为已解决 Littlewood。

### 单文件脚本

文件：`littlewood17_units_cert.py`（Python标准库，无额外依赖）。

```bash
python littlewood17_units_cert.py --self-test
python littlewood17_units_cert.py --cubic-control
python littlewood17_units_cert.py --negative-control
```

最后一个命令**必须**打印 `EXPECTED FAILURE` 并以退出码 **2** 结束。它故意提出错误断言 \(N_K(\gamma)=(x^2-2n^2)(y^2-3n^2)\)。对于 \((r,s,t)=(2,1,1)\)，真实范数为1，错误右边为56；纯整数比较将该错误拒绝。

四次域系数／范数完全使用整数。三次域迹完全使用整数；仅在有限正对照里使用 Python `decimal` **180位有效十进制精度** 近似实根及误差，所算指数 \(m\le50\)，不使用 80 位精度外推，也不以有限计算替代无限证明。

## 参考材料

- Manfred Einsiedler, *Applications of Measure Rigidity*, Proposition 5.2, https://people.math.ethz.ch/~einsiedl/E-ICM2010.pdf
- Uri Shapira, *A solution to a problem of Cassels and Diophantine properties of cubic numbers*, Annals 173 (2011), https://annals.math.princeton.edu/2011/173-1/p11
- Baker–Wüstholz 非零对数线性形式下界（综述）：https://openmaths.org/courses/TR-BAKER/TR-BAKER-05.html
- 用户附件 `littlewood(1).md` 提供本轮任务定义及已关闭的研究分支；本文遵守不以数值扫描代替渐近证明的要求。
