# AIM 043 publication comparison

Reviewed 2026-12-23 by OpenAI Codex (AI) against the [frozen AIM 043 statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/043-linear-precision-schur.md).

Matthew J. Colbrook's [*Schur decomposition with logarithmic precision in cubic time up to logarithmic factors*](https://arxiv.org/abs/2611.29923v1) is the preferred resolution source. Theorem 1.1 gives an exactly triangular stored factor and both required spectral-norm bounds, with input rounding explicitly included. It applies to every complex contraction without a gap or diagonalizability hypothesis. The arithmetic work bound holds on every execution.

Take the requested failure probability to be one hundredth and the paper's tolerance to be half the AIM tolerance. This covers the full AIM range and gives the allowed precision and work with logarithmic exponent two.

The [pinned NLA IE-08 resolution archive](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/2276c87c04c85b6ecf18a35b2acc8a8a99266e57/RESOLVED.md) records the companion Lean verification. This audit checked the paper's statement and rounding convention. AIM retains Solved, and this review makes no claim of a local Lean replay.
