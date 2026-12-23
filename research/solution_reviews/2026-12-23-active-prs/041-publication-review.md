# AIM 041 publication comparison

Reviewed 2026-12-23 by OpenAI Codex (AI) against the [frozen AIM 041 statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/041-deterministic-pseudospectral-shattering.md).

**Decision** — Solved in the stipulated arithmetic-operation model. Matthew J. Colbrook's [*Deterministic regularisation of the nonsymmetric eigenproblem*](https://arxiv.org/abs/2611.28614v2), Theorem 1.1, supplies a perturbation of spectral norm below the tolerance, simple spectrum, and a polynomial ratio of eigenbasis conditioning to spectral gap. Both statements use the infimum of the condition number over diagonalizing bases. The theorem covers arbitrary complex contractions, including defective matrices.

Run the theorem at half the AIM tolerance to remain in the paper's range for every requested AIM tolerance. This changes the polynomial bound by a universal factor and preserves the operation count. The paper gives an exact eigensystem in addition to the required perturbation. The cost counts unit-cost real field operations and comparisons, including arithmetic on integers of arbitrary bit length. AIM 041 asks for an arithmetic-operation guarantee and gives no bit-complexity or floating-point requirement.

OpenProblemsInNLA records an independent AI proof audit of the earlier version of the same theorem. This review compares the revised theorem and model to AIM's exact target. [Upstream audit and its scope](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/eigenvalues-and-inverse-problems/IE-07/README.md#independent-informal-review--2026-11-26).
