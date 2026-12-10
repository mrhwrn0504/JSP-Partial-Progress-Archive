# EG 第40轮：二面体商群中三个不同反射的完整子定理

**版本：2026-11-20；范围：有限群、奇素数初等交换极小正规核、连通三元逆闭生成集。**

## Theorem 40.1

Let \(G\) be a finite group with a nontrivial minimal normal subgroup \(M\cong(C_p)^d\), \(p\) odd, and \(G/M\cong D_{2m}\), \(m\ge2\). Let \(S=\{a,b,c\}\) be three distinct involutions generating \(G\), whose images in \(D_{2m}\) are three **distinct reflections**. Then

\[
\operatorname{Cay}(G,S)\ \text{contains a simple cycle of length}\ 4,8,16,\text{ or }32.
\]

This closes only the “three distinct reflection images” branch. It does *not* establish the full EG conjecture, nor all three-generator Cayley graphs with dihedral quotient.

## I. Universal metabelian structure

Let \(K\) be the subgroup of even-length words in \(a,b,c\). Since the images of these involutions are reflections, \([G:K]=2\), \(M\le K\), and \(K/M\le C_m\) is cyclic. Consequently \(K'\le M\) is abelian.

Put \(x=ba\) and \(y=ca\). Then \(K=\langle x,y\rangle\), \(axa=x^{-1}\), \(aya=y^{-1}\), and

\[
(abc)^2=x^{-1}yxy^{-1}\in K',\qquad
(bac)^2=xyx^{-1}y^{-1}\in K'.
\]

Six eight-letter words obtained by conjugating six three-letter squares belong to \(K'\):

```
abacbaca  acabcaba  babcabcb  bcbacbab  cacbacbc  cbcabcac
```

All six elements commute. Form their 32-letter commutators. After free reduction, there are 24 freely and cyclically reduced identity words, yielding exactly **three** distinct cyclic/reversal classes:

```
W0 = abababcabcbabacbacabcbacbabacabc
W1 = abacacbacbcabacbacacbcabcacacabc
W2 = abcabcbcacbacbcbcbacbabcbcabcacb
```

Each is an identity in every such group; each is cyclically nonbacktracking. This follows from commutativity of the corresponding two elements of \(K'\). Cyclic rotations and inverses of identity words remain identity words.

If \((abc)^2=1\), then \(x^{-1}yxy^{-1}=1\), so \(K\) is abelian. It is a normal subgroup of index two, and the already accepted Theorem 27.1 yields a simple 4-, 8-, or 16-cycle. Hence below we may assume \((abc)^2\ne1\).

## II. Rotation order \(m\ge8\): a finite projection-determinant certificate

Assume there is **no** simple 4-, 8-, 16-, or 32-cycle. Each \(W_i\) is then a closed, cyclically reduced, nonsimple walk of length32. Choose a repeated pair of vertices with **minimum circular separation** \(\ell\le16\). The intervening cyclic subwalk is a simple cycle: any internal repetition would contradict minimality, and immediate backtracking is impossible. Since all three generators map to reflections, the graph is bipartite and \(\ell\) is even. The assumed lack of dyadic cycles forces

\[\ell\in\{6,10,12,14\}.\]

Enumerate all cyclic substrings of these four lengths inside each \(W_i\), and require that the first and last letters differ (as they must for a simple cycle). Identifying cyclic rotations and inverses, there are **27** substrings for each of the three \(W_i\).

Write the three reflection positions in \(D_{2m}\) as \(0,i,j\in\mathbb Z_m\), with \(i,j\ne0\), \(i\ne j\), and \(\gcd(i,j,m)=1\). The projection of a reduced even word \(w\) is the rotation \(r^{\alpha i+\beta j}\), where \(\alpha,\beta\) are the alternating signed counts of the letters \(b,c\). Thus any closed subword must satisfy

\[\alpha i+\beta j\equiv0\pmod m.\]

Delete the seven coefficient vectors \((0,0),(\pm1,0),(0,\pm1),(1,-1),(-1,1)\): the zero vector occurs only for `abcabc`, which forces \(K\) abelian, and the other six contradict distinct reflection positions. The three remaining exact coefficient sets are

\[
\begin{aligned}
F_0={}&\{(-3,0),(-3,1),(-2,-1),(-2,0),(-2,1),(-1,-1)\},\\
F_1={}&\{(-1,-2),(-1,-1),(-1,2),(0,-3),(0,-2),(1,-3),(1,-2),(1,1)\},\\
F_2={}&\{(-3,2),(-2,1),(-2,2),(-1,2),(1,-2),(2,-3),(2,-2),(2,-1),(3,-3)\}.
\end{aligned}
\]

An exact integer check establishes

1. No nonzero rational line contains one vector from each of \(F_0,F_1,F_2\).
2. For vectors belonging to different sets, every determinant has \(|\det|\le9\).

If \(v_r\in F_r\) gave a closed subword of each \(W_r\), at least two of these vectors would be independent. The congruences \(v_s\cdot(i,j)=v_t\cdot(i,j)=0\pmod m\), together with \(\gcd(i,j,m)=1\), imply \(m\mid\det(v_s,v_t)\). This is impossible when \(m\ge10\). For \(m=8,9\), a direct exact enumeration of every \((i,j)\) with \(i,j\ne0\), \(i\ne j\) and \(\gcd(i,j,m)=1\) shows there is no simultaneous choice of vectors from all three \(F_r\). Contradiction.

Hence for \(m\ge8\), one of the three universal32 words is a simple32-cycle, **or** a smaller dyadic cycle was already present. This part of the theorem needs only an **abelian normal kernel**, without minimal-normality or odd-order assumptions.

## III. Rotation orders \(m=5,7\): cyclotomic resultant certificate

Choose two projected reflections whose product generates the cyclic rotation subgroup (every two distinct reflections suffice for prime \(m\)); rename them \(a,b\). Let \(R\) be the action on \(M\) of their product. The \(R\)-fixed space is invariant under all of \(D_{2m}\); minimal normality makes it either \(M\) or \(0\).

If \(R=I\), the inverse image of the rotation subgroup is abelian and normal of index two, so apply Theorem 27.1. If \(R-I\) is invertible, the product of these two involutions has order exactly \(m\): its \(m\)-th power lies in \(M\) and is \(R\)-fixed. Thus \(a,b\) generate a dihedral complement, giving affine coordinates

\[
a=(0,A),\quad b=(0,RA),\quad c=(z,R^jA),\quad 2\le j\le m-1.
\]

Here \(z\ne0\), and \(c^2=1\) implies \(Az=-R^{-j}z\). Its rotation orbit spans all of \(M\), by minimal normality. For prime \(m\) we have \((R-I)\Phi_m(R)=R^m-I=0\), so \(\Phi_m(R)=0\), with \(\Phi_m(T)=1+T+\cdots+T^{m-1}\).

For the **single fixed 32-word**

```
W0 = abababcabcbabacbacabcbacbabacabc
```

the translation coordinate of each prefix is exactly a Laurent polynomial \(P_i(R)z\), with coefficients in \(\mathbb Z\). The quotient coordinate is the normal form \((k,\epsilon)\) in \(D_{2m}\). For every pair of prefixes with identical quotient coordinate, form the nonzero integer polynomial \(f(T)=P_i(T)-P_j(T)\) reduced modulo \(T^m-1\).

The exact Sylvester-resultant computation gives:

| \(m\) | Number of same-quotient prefix pairs over all \(j\) | All odd primes dividing the nonzero resultants \(\operatorname{Res}(f,\Phi_m)\) |
|---|---:|---|
| 5 | 140 | 5, 11 |
| 7 | 196 | 7, 29 |

Therefore at every odd prime \(p\notin\{m,11\}\) when \(m=5\), or \(p\notin\{m,29\}\) when \(m=7\), **no prefix collision is possible**.

For \(p=m\), \((R-I)^p=0\), and its nonzero fixed space is normal-invariant, so irreducibility implies \(R=I\), already handled.

For the sole remaining primes \((m,p)=(5,11)\) or \((7,29)\), \(\Phi_m\) splits into distinct linear factors in \(\mathbb F_p\). In any nontrivial irreducible dihedral module, eigenvalues of \(R\) occur in one inverse pair \(\lambda,\lambda^{-1}\) and both components of \(z\) are nonzero (because \(Az=-R^{-j}z\)). Thus \(f(R)z=0\) would force \(f(\lambda)=f(\lambda^{-1})=0\). Exhaustively testing all primitive \(m\)-th roots and all positions \(j\) yields **zero** such pairs. Hence \(W_0\) is a simple32-cycle for every permitted odd characteristic.

## IV. Rotation orders \(m=3,6\): exact 4/8/16-word table

As above, after choosing a generating pair of projected reflections, the action \(R\) has invariant fixed space, so either \(R=I\) (apply Theorem 27.1) or \(R-I\) is invertible. In the latter case the two involutions generate a dihedral complement and we use \(a=(0,A), b=(0,RA), c=(z,R^jA)\), with \(z\ne0\), \(Az=-R^{-j}z\), and \(\langle R^kz\rangle=M\).

For \(m=3\), if \(p=3\), then \((R-I)^3=0\), forcing \(R=I\) by irreducibility. Otherwise \(\Phi_3(R)=R^2+R+I=0\); the basis \((z,Rz)\) identifies \(M\) with a two-dimensional module.

For \(m=6\), a pair of the three distinct projected reflections has rotation difference coprime with6 (direct finite check), so the same normalization is possible. If \(p=3\), the normal 3-part of the rotation acts trivially, forcing \(R^2=I\) and then \(R=-I\) in the fixed-point-free case. For \(p\ne3\), the central operator \(R^3\) has eigenvalues \(\pm1\) on the irreducible module. Thus the only nontrivial possibilities are:

- \(R^3=I\), giving \(\Phi_3(R)=0\);
- \(R^3=-I\), and either \(R=-I\) or \(\Phi_6(R)=R^2-R+I=0\).

The words below are exact identity words. In each entry, all same-quotient nonzero prefix differences have coordinate gcd equal to1 (or there are no same-quotient pairs), so all are simple in every relevant odd characteristic.

| \(m\) | Rotation action | \(j\) | Word | Length |
|---|---|---:|---|---:|
|3|\(\Phi_3(R)=0\)|2|`ababacababcacabc`|16|
|6|\(\Phi_3(R)=0\)|2,4|`abababababcacacb`|16|
|6|\(\Phi_3(R)=0\)|3,5|`abababababacbcbc`|16|
|6|\(\Phi_6(R)=0\)|2|`abacabac`|8|
|6|\(\Phi_6(R)=0\)|3|`acac`|4|
|6|\(\Phi_6(R)=0\)|4|`bcbc`|4|
|6|\(\Phi_6(R)=0\)|5|`abcbabcb`|8|
|6|\(R=-I\)|2|`ababcbcb`|8|
|6|\(R=-I\)|3|`acac`|4|
|6|\(R=-I\)|4|`bcbc`|4|
|6|\(R=-I\)|5|`ababacac`|8|

The source audit checks every prefix **over integers in the bases** \((z,Rz)\) or \(z\), not merely after substituting a few primes. The characteristic-independent nonzero gcd condition is the proof of simplicity.

## V. Rotation orders \(m=2,4,8\)

For a power-of-two \(m\), since the positions \(0,i,j\) generate \(\mathbb Z_m\), at least one of \(i,j\) is odd. Hence some pair of projected reflections has product generating \(C_m\). Let \(g\) be the product of the corresponding lifted involutions, acting on \(M\) by \(R\).

If \(R=I\), the preimage of the rotation subgroup is abelian index two; apply Theorem 27.1. Otherwise its fixed space is zero, so \(g^m\in M\) and \(R(g^m)=g^m\) imply \(g^m=1\). Since \(\bar g\) has order \(m\), the product \(g\) has order exactly \(m\). Alternating those two distinct involutions \(m\) times gives a simple cycle of length \(2m\in\{4,8,16\}\).

This completes the proof of Theorem 40.1. \(\square\)

## VI. Independent stress test / nontriviality of the 32 bound

The additional script `EG_round39_three_reflections_audit.py` constructs a connected cubic Cayley graph on

\[G=\mathbb F_{19}^{2}\rtimes D_{18},\qquad |G|=6498,\]

with \(R=\operatorname{diag}(4,5)\), \(A\) swapping coordinates, and the three distinct reflection involutions

\[a=(0,A),\quad b=(0,RA),\quad c=((1,13),R^{2}A).\]

The odd kernel \(\mathbb F_{19}^{2}\) is irreducible, and \(O_2(G)=1\). Exhausting every cyclically reduced word of lengths4,8,16 shows there are **no** cycles of those lengths, while the displayed universal32-word gives a simple32-cycle. Therefore the “4/8/16” bound genuinely cannot be retained in this group family, and the inclusion of32 is mathematically necessary.

## VII. Audit scope and remaining problem

`EG_round40_three_reflection_theorem_audit.py` is pure Python and checks all finite symbolic tables, actual integer Sylvester resultants, exceptional characteristics, and negative controls. It does **not** take a finite prime cutoff and extrapolate. The parameter-free group-theoretic implications are given in Sections I, III–V.

This theorem eliminates the branch **three distinct involutions mapping to three distinct reflections in an odd elementary-abelian minimal-normal extension of a dihedral group**. Other unresolved parts of cubic Cayley EG include three involutions with a projected central half-turn, non-dihedral even quotient groups, and extensions with nonabelian minimal normal subgroups. The full Erdős–Gyárfás conjecture remains open.
