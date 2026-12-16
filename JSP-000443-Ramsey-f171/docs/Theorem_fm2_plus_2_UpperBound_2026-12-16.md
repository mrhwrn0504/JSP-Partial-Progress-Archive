# A Spectral Galois Norm Upper Bound for $R(C_4, K_{1, m^2 + 2})$

**Date**: 2026-12-16  
**Target**: Erdős Problem #552 / Justin Sun Prize `JSP-000443` ($f(n) = R(C_4, K_{1,n})$)

## Abstract

Let $f(n) = R(C_4, K_{1,n})$ denote the Ramsey number of a 4-cycle versus a star with $n$ edges. The classical upper bound of Parsons (1975) gives $f(m^2 + 2) \le m^2 + m + 4$ for all integers $m \ge 2$. In this note, we show via a self-contained spectral and algebraic-number-theoretic argument that any $C_4$-free graph on $N = m^2 + m + 3$ vertices with minimum degree $\delta(G) \ge m + 1$ ($m \ge 3$) must be $(m+1)$-regular with a $2$-regular defect graph $B = mI + J - A^2$. Whenever the cyclotomic field norm $N_{\mathbb{Q}(\cos(2\pi/d))/\mathbb{Q}}(m - 2\cos(2\pi/d))$ is not a perfect square for any $1 \le d \le m^2 + m + 3$, every eigenvalue of $A$ on $\mathbf{1}^\perp$ has an even minimal polynomial over $\mathbb{Q}$, yielding the trace contradiction $\operatorname{tr}(A) = m + 1 \ne 0$.

Exact arbitrary-precision verification over $3 \le m \le 30$ unconditionally establishes
$$f(m^2 + 2) \le m^2 + m + 3$$
for all nine values $m \in \{12, 13, 19, 20, 21, 22, 28, 29, 30\}$, i.e.:

| $m$ | $n = m^2 + 2$ | Parsons Upper Bound | **New Unconditional Upper Bound** | Combined with Parsons Lower Bound (prime powers) |
|---:|---:|---:|---:|---|
| 12 | 146 | 160 | **$f(146) \le 159$** | — |
| **13** | **171** | **186** | **$f(171) \le 185$** | **$f(171) \in \{184, 185\}$** |
| **19** | **363** | **384** | **$f(363) \le 383$** | **$f(363) \in \{382, 383\}$** |
| 20 | 402 | 424 | **$f(402) \le 423$** | — |
| 21 | 443 | 466 | **$f(443) \le 465$** | — |
| 22 | 486 | 510 | **$f(486) \le 509$** | — |
| 28 | 786 | 816 | **$f(786) \le 815$** | — |
| **29** | **843** | **874** | **$f(843) \le 873$** | **$f(843) \in \{872, 873\}$** |
| 30 | 902 | 934 | **$f(902) \le 933$** | — |

---

## Proof of the Main Theorem

**Theorem.** *Let $m \ge 3$ be an integer. If for every integer $1 \le d \le m^2 + m + 3$ the rational integer norm*
$$N_d(m) := N_{\mathbb{Q}(\cos(2\pi/d))/\mathbb{Q}}\!\left(m - 2\cos\frac{2\pi}{d}\right)$$
*is not a perfect square, then $R(C_4, K_{1, m^2 + 2}) \le m^2 + m + 3$.*

*Proof.* Suppose for contradiction that $R(C_4, K_{1, m^2+2}) > m^2 + m + 3$. Then there exists a simple $C_4$-free graph $G$ on $N = m^2 + m + 3$ vertices with $\Delta(\overline{G}) \le m^2 + 1$, hence minimum degree $\delta(G) \ge (N - 1) - (m^2 + 1) = m + 1$.

1. **$(m+1)$-regularity**: Suppose some vertex $v \in V(G)$ has degree $d = d_G(v) \ge m + 2$. Because $G$ is $C_4$-free, the induced subgraph $G[N(v)]$ has maximum degree at most $1$ (a matching of size $e(N(v)) \le \lfloor d/2 \rfloor$), and all edges from $N(v)$ to $N_2(v)$ land on distinct vertices. Hence
   $$N \ge 1 + d + \sum_{u \in N(v)} (d_G(u) - 1) - 2e(N(v)) \ge 1 + d + dm - 2\lfloor d/2 \rfloor \ge 1 + d + dm - d = 1 + dm.$$
   For $d \ge m + 2$ and $m \ge 3$, $1 + dm \ge m^2 + 2m + 1 > m^2 + m + 3 = N$, a contradiction. Thus $G$ is strictly $(m+1)$-regular.

2. **$2$-regular defect graph**: Let $A$ be the $N \times N$ adjacency matrix of $G$. Since $G$ is $C_4$-free and $(m+1)$-regular, $(A^2)_{vv} = m + 1$ and $(A^2)_{uv} \in \{0, 1\}$ for all $u \ne v$. Define
   $$B := mI + J - A^2.$$
   Then $B$ is a symmetric $\{0, 1\}$-matrix with zero diagonal, and every row sum of $B$ equals
   $$m + (m^2 + m + 3) - (m+1)^2 = 2.$$
   Therefore $B$ is the adjacency matrix of a $2$-regular simple graph $H$ on $N$ vertices, i.e., a disjoint union of cycles $C_{l_1} \cup \dots \cup C_{l_r}$ with $3 \le l_i \le N$.

3. **Eigenvalues and Galois norm obstruction**: Since $A J = J A = (m+1) J$, the matrices $A$ and $B$ commute, with $A\mathbf{1} = (m+1)\mathbf{1}$ and $B\mathbf{1} = 2\mathbf{1}$. On $\mathbf{1}^\perp$, $A^2 = mI - B$. Every eigenvalue $\mu$ of $B$ on $\mathbf{1}^\perp$ has the form $\mu = 2\cos(2\pi k/d)$ for some $1 \le d \le N$ and $\gcd(k, d) = 1$. Hence every eigenvalue $\lambda$ of $A$ on $\mathbf{1}^\perp$ satisfies
   $$\lambda^2 = m - \mu \in [m - 2, m + 2].$$
   Since $m + 2 < (m+1)^2$ for $m \ge 3$, $m+1$ is a simple eigenvalue of $A$. Let $K = \mathbb{Q}(\mu) = \mathbb{Q}(\cos(2\pi/d))$. Because $\mu = m - \lambda^2 \in \mathbb{Q}(\lambda)$, we have $K \subseteq \mathbb{Q}(\lambda)$ and $[\mathbb{Q}(\lambda):K] \in \{1, 2\}$. If $[\mathbb{Q}(\lambda):K] = 1$, then $m - \mu = \lambda^2$ in $K$, so $N_{K/\mathbb{Q}}(m - \mu) = (N_{K/\mathbb{Q}}(\lambda))^2$ would be a perfect square in $\mathbb{Z}$, contradicting our hypothesis.

4. **Trace contradiction**: Consequently $[\mathbb{Q}(\lambda):K] = 2$ for every eigenvalue $\lambda$ of $A$ on $\mathbf{1}^\perp$. Its minimal polynomial over $\mathbb{Q}$ is $m_\lambda(T) = N_{K/\mathbb{Q}}(T^2 - (m - \mu))$, which is an even polynomial in $T$ and thus has root sum $0$. Because $A \in \mathbb{Z}^{N \times N}$, the characteristic polynomial of $A$ factors in $\mathbb{Q}[T]$ as $(T - (m+1)) q(T)$, where $q(T)$ is a product of such even irreducible polynomials $m_\lambda(T)$. Hence the sum of all roots of $q(T)$ is $0$, giving
   $$\operatorname{tr}(A) = (m + 1) + 0 = m + 1 \ne 0,$$
   contradicting $\operatorname{tr}(A) = 0$. $\blacksquare$

## Verification

Exact verification uses the Lucas recurrence $a_0 = 2, a_1 = m, a_{n+1} = m a_n - a_{n-1}$, for which $\prod_{k=0}^{l-1}(m - 2\cos(2\pi k/l)) = a_l - 2$, followed by multiplicative Möbius inversion to isolate $R_l = \prod_{\gcd(k,l)=1}(m - 2\cos(2\pi k/l))$ and $N_l(m) = \sqrt{R_l}$ ($l \ge 3$). See [`ramsey_f171_verify_proofs.py`](./ramsey_f171_verify_proofs.py).
