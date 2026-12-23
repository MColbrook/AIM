# AIM 045 · Three commuting contractions

**Solution claimed.** Independent review is pending.

[Problem at commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/045-is-there-a-uniform-polynomial-bound-for-three-commuting-contractions.md) · [Proof (PDF)](main.pdf) · [LaTeX source](main.tex)

## Coverage

The question on this revision is whether one finite constant bounds the scalar polynomial calculus on all commuting contraction triples, independently of the complex Hilbert space. The norm on polynomials is the maximum on the closed unit tridisc.

Theorem 1.1 gives a negative answer. For every positive real $`M`$ the proof gives a finite-dimensional complex Hilbert space, three pairwise commuting nilpotent contractions and a scalar polynomial $`p`$ with

```math
 \max_{|z_1|,|z_2|,|z_3|\le 1}|p(z_1,z_2,z_3)|\le 1,
 \qquad \|p(T_1,T_2,T_3)\|> M.
```

A proposed universal constant would apply to these spaces too. Both the matrix size and the polynomial degree may grow. All coefficients of $`p`$ are scalars.

## Comparison with earlier results

[Paulsen, Chapter 5, p. 64](https://doi.org/10.1017/CBO9780511546631.006) asks for a bound depending only on the number of variables. His Example 5.7 records failure with constant one. [Hartz, Theorems 1.1 and 3.4](https://doi.org/10.1007/s00208-024-03040-2) gives uniform bounds on homogeneous polynomials in three variables and on fixed-ratio bands of total degrees. The polynomials here use widely separated degrees.

The proof uses the cyclic representation in [Hartz and Wang, Constructions 3.1 and 3.2](https://arxiv.org/abs/2602.14047v1). Proposition 3.1 of the attached paper constructs a bounded scalar polynomial with a large sum of coefficients at a set of exponents indexed by a binary tree. Proposition 4.1 uses the same exponents to construct a finite Gram matrix and control all three shift inequalities. The combination gives an operator norm lower bound $`c\,2^s/\sqrt{s}`$ for every positive integer $`s`$, with an absolute $`c>0`$. The parameter $`s`$ indexes a family of examples. The bound does not quantify growth in the polynomial degree.

## Review

OpenAI Codex developed the proof, conducted the literature search and wrote the paper. Additional Codex sessions contributed to the scalar construction and checked the Gram estimates. Two further AI sessions examined one frozen draft. One read the full text for comprehension. The other tested the proof, compared it with the question and checked the cited sources. The latter requested a more precise reference to the cyclic construction. Codex corrected that reference, clarified the exposition and rechecked the final argument.

These checks were performed by AI systems from the same provider. The revised proof awaits independent human review. No formal verification is claimed.
