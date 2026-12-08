【④ Littlewood 第 16 轮】请充分思考，不必追求速度。

(a) 上一轮（第 15 轮）的结论与问题：
- 本机已复跑 littlewood15_cert.py：--self-test PASS；--verify littlewood15_certificate.json 重算 60,001 项 PASS；--negative-control 以 exit 2 结束 ✔。
- 我们接受为"计算辅助、正确性已核"：对一切 α∉Q(√2)，沿 Pell 分母有 liminf‖q_jα‖≤3/14；以及 √3 的显式窗口 [J,4096(J+80000)]（常数链待逐步复核）。
- **新颖性存疑**：固定阈值、对所有 α∉某二次域的这类结论，属于 Dubickas 系统研究过的问题：二阶递推 x_n=ax_{n−1}+bx_{n−2} 的 sup_ξ liminf‖ξx_n‖ 已有最佳常数（A. Dubickas, *Distribution of some quadratic linear recurrence sequences modulo 1*, Carpathian J. Math. 30 (2014) 79–86），Fibonacci 型 ξ∉K 的版本见 Dubickas, Israel J. Math.（*An approximation property of lacunary sequences*）。请在本轮第 1 步核对：3/14 是否被这些已知常数覆盖或可直接推出。
- 原理障碍（你第 15 轮自己指出）：固定阈值推不到 0（de Mathan–Pollington 型 lacunary 反例），所以本轮**不再追求更小的固定常数**（例如 3/14→1/5）。

(b) 文献前沿：
- (√2,√3) 开放；例外集 Hausdorff 维数 0（Einsiedler–Katok–Lindenstrauss, Annals 2006，arXiv:math/0612721）；Cassels–Swinnerton-Dyer 只覆盖同一三次域；Peck 加细（Bugeaud–de Mathan 2609.29360，Dhanda–Flynn–Haynes 2609.29469）不覆盖四次域；Matala-aho 2608.20028 不含 (√2,√3)。
- 以下路线已证走不通，勿重复：更大 n 的数值记录、H(T) 等价式的再改写；Peck/BdM/DFH 两坐标凸体压到 C/log n（低于 Minkowski 阈值）；单单位族 ε₂^{2j+1}；Pell 单位归约到 liminf‖ξr^k‖=0（这就是 Chowla–DeLeon 1968 型已知充分条件，本身未证）；继续压固定阈值。

(c) 本机数据：认证到 j=60000，最小 ‖q_j√3‖≈5.85×10⁻⁶（j=36539），记录本身不是证据。

(d) 核心难点（本轮唯一主题）：把"只沿 Pell 分母、k=1"的一维问题放宽为二维。Littlewood 对 (√2,√3) 只需要无穷多 (j,k) 满足 k²‖kq_j√3‖ 任意小（因为 q=kq_j 时 q‖q√2‖≍k²/(2√2)），以及非 Pell 型 q 的贡献。
请：
1. 新颖性核对：给出 Dubickas 2014 中 Pell 情形（a=2,b=1）的最佳常数，与 3/14 比较；结论写成"已知/可推出/新"之一，并说明依据（引用要具体到定理号；拿不到原文就明确写"未能核对"，不要编造）。
2. 比较至少三条路线，写清各自需要的新输入：
   (i) 二维格点命中：把"对一切 k≤K，k²‖kq_j√3‖≥ε"的避开集写成 Q(√2,√3) 中的 S-单位/线性型问题，用 Schmidt 子空间定理（Corvaja–Zannier 型论证）证明避开集只能落在有限个真子空间上，从而有限；
   (ii) 第 15 轮的有限图 + 范数机制做"多层递归"：分析阈值 <3/14 时首次出现的非周期循环结构，判断范数下界能否对它们一致地起作用（如果不能，请给出原理性理由）；
   (iii) 齐次动力学：(√2,√3) 对应格的对角轨道，列出现有轨道闭包工具为何不适用于这个具体代数点。
3. 选最有希望的一条推进到"可核验的引理链"（每条 十行以内陈述 + 依赖清单，标【严格】/【需计算】/【猜测】），并指出具体卡在哪个不等式或哪个有效性问题（例如子空间定理不有效）。
4. 如果结论是"三条路线都只能得固定阈值"，请把这一点写成可检验的命题（例如某类论证的上限），这本身就是有价值的结论。
5. 最后自我反驳一次：逐条检查关键论断是否已在上述文献（含 Dubickas、Chowla–DeLeon）中出现；检查二维改写里 q 与 ‖q√2‖ 的换算是否漏了非 Pell 型 q。

(e) 交付：若有计算，附只用标准库的脚本（正对照 + 负对照应 exit 2）；完整报告写成可下载的 .md 文件，避免页面截断。
