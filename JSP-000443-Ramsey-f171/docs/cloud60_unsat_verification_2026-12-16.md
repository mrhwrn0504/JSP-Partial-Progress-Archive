# 60-Core Native Kissat UNSAT Verification Record (N=184, δ≥13, C4-free)

**Date**: 2026-12-16  
**Environment**: 60-vCPU AMD EPYC cloud instance, native C++ `kissat` (`-O3 --compact`), zero-overlap Cube-and-Conquer with exact group automorphism symmetry breaking.

## Summary Table (All 6 Pigeonhole-Feasible Models Exhausted 100% UNSAT)

| Model CNF | Group / Structure | Vars / Clauses | Method & Symmetry Reduction | Cubes Proved | Wall Time | Result |
|---|---|---:|---|---:|---:|---|
| `target_loopfree_Z92_494.cnf` | Loop-free 2-orbit $\mathbb{Z}_{92}$ (`4-9-4`) | 32,723 / 66,878 | 60-core portfolio (`kissat`) | — | 4.8 min | **UNSAT** |
| `target_loopfree_Z92_585.cnf` | Loop-free 2-orbit $\mathbb{Z}_{92}$ (`5-8-5`) | 32,797 / 67,026 | Reflection-reduced CnC | `168 / 168` | 4.39 min | **UNSAT** |
| `target_Z2xZ46_N184_D13_494.cnf` | 2-orbit $\mathbb{Z}_2\times\mathbb{Z}_{46}$ (`4-9-4`) | 48,074 / 102,368 | 60-core portfolio (`kissat`) | — | 22.1 min | **UNSAT** |
| `target_Z2xZ46_N184_D13_585.cnf` | 2-orbit $\mathbb{Z}_2\times\mathbb{Z}_{46}$ (`5-8-5`) | 48,120 / 102,549 | **506× exact group-automorphism CnC** | `176 / 176` | 17.6 min | **UNSAT** |
| `target_Z2xZ46_N184_D13_676.cnf` | 2-orbit $\mathbb{Z}_2\times\mathbb{Z}_{46}$ (`6-7-6`) | 48,166 / 102,730 | **506× exact group-automorphism CnC** | `176 / 176` | 10.2 min | **UNSAT** |
| `target_4partite_Z46_fixed544.cnf` | 4-partite $\mathbb{Z}_{46}$ (`[0,5,4,4]`) | 77,148 / 153,295 | **22× multiplicative-scaling CnC** | `285 / 285` | 0.59 min | **UNSAT** |

## Exact Symmetry Reduction Notes
1. **506× reduction on $\mathbb{Z}_2 \times \mathbb{Z}_{46}$** (preserving `0 ∈ S_{01}`):
   - Opposite orbit translation $(x, y) \mapsto (x+g, y-g)$ shifts $S_{00}$ by any element of $2G$ (order 23) while fixing $S_{01}$;
   - Automorphism $(b, x) \mapsto (b \oplus (x \bmod 2), x)$ fixes $C_1$ pointwise and swaps $C_2 \leftrightarrow C_3$;
   - Scaling $(b, x) \mapsto (b, u \cdot x)$ ($u \in \mathbb{Z}_{46}^*$, order 22) fixes $(0,0) \in S_{01}$ and $(1,0) \in C_1$, acting transitively on $C_1 \setminus \{(1,0)\}$ and $C_2 \setminus \{(0,23)\}$.
2. **22× reduction on 4-partite $\mathbb{Z}_{46}$** (preserving `0 ∈ S_{0,1}, S_{0,2}, S_{0,3}`):
   - Scaling $x \mapsto u \cdot x \pmod{46}$ ($u \in \mathbb{Z}_{46}^*$, order 22) splits $\mathbb{Z}_{46} \setminus \{0, 23\}$ into just two orbits (units with rep `1`, and nonzero evens with rep `2`).
