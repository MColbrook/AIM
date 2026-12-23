# AIM 012 — The sharp planar Pleijel constant

**Solution claimed.** Independent mathematical review is pending.

The target is the [full problem statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/012-sharp-pleijel-constant.md) at AIM commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The proposed solution is [Theorem 1.1 and its proof](main.pdf) by Kaiwen Jin. The [source](main.tex) contains the references. Run `pdflatex main.tex` until cross-references stabilize and `python3 check.py` for the [rational verification in Appendix A](check.py), which uses only the Python standard library.

## Target and coverage

Let $`\Omega`$ be any bounded connected planar domain with piecewise smooth Lipschitz boundary. For any real orthonormal Dirichlet eigenbasis $`(u_k)`$ in nondecreasing eigenvalue order, counting multiplicity, let $`\nu(u_k)`$ count the connected components of $`\{u_k\ne0\}`$ in $`\Omega`$. The claim is

```math
\limsup_{k\to\infty}\frac{\nu(u_k)}{k}\le\frac2\pi .
```
- Section 2 counts all relatively compact nodal domains by a weighted positive Jacobian. Lemma 2.1 is proved in Section 3 and Appendix A. The flux in Proposition 2.2 includes the contribution of singular zeros of every order.
- Section 4 works on each fixed domain in the question. The interior spectral estimate applies at smooth boundary points and corners. Interior cutoffs, counts across auxiliary squares and an area estimate for the omitted region account for all domains. No restriction on eigenspace dimension, separation of variables or regularity of the nodal graph is imposed.
- Weyl's law gives the stated ratio with multiplicities. The same constant applies to each domain and basis. Section 1 gives sharpness in a single separated basis on the square. No uniform remainder over varying domains is claimed.

## Relation to prior results

[Polterovich, Remark 2.5](https://arxiv.org/pdf/0805.1553#page=3) suggested the bound for Dirichlet and Neumann conditions. Only the Dirichlet problem is addressed here. [Bobkov, p. 800](https://ems.press/content/serial-article-files/26416#page=2) gives the classical estimate and discusses rectangles. [Bourgain](https://arxiv.org/abs/1308.4422) and [Steinerberger](https://arxiv.org/abs/1306.3103) obtained strict improvements over the disk estimate. [Jung, Theorem 1.1](https://arxiv.org/pdf/1712.09457v3#page=2) imposes a square and absence of interior singular points. The [spectral inequality of Apraiz, Escauriaza, Wang and Zhang](https://arxiv.org/pdf/1202.4876v5) supplies an interior lower bound. The proposed new step combines the positive Jacobian count with an explicit differential inequality attaining equality on the square grid.

## Review record

OpenAI Codex developed and wrote the argument and verification code, searched the literature and checked the mathematics. Additional AI assistants explored special cases and checked intermediate steps. Two fresh-context AI assessments examined the same pre-revision manuscript in a shared workspace. One assessed sequential readability. The other challenged the mathematics and scope, checked references, recoded the coefficient cancellations and ran the rational verification. The latter recommended minor revisions. The revised paper specifies the limit superior in the abstract, adds intermediate formulas and uses the verified statement in Bobkov for Pleijel's estimate. Codex checked the revised text, compilation and exact arithmetic. No independent human review, proof certification or formal verification is claimed.
