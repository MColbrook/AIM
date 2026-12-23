# AIM 605 and pull request 244

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/244/commits/fd4cc853d47e15f6f34de85496bf24f9a3bce1f0) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/605-intermediate-time-recovery-of-the-physical-measure-under-deterministic-rounding.md). [Submitted proof](../../solutions/605-intermediate-time-rounding/main.pdf).

**Decision** — Solved. For every stated degree, a residual family in a nonempty open set fails the proposed recovery at the admissible time ⌈(log N)²⌉ on infinitely many meshes. The same discrepancy persists at every later time on those meshes.

The local flattening at a zero of the second derivative gives a rational affine patch through an arbitrarily small C² change. Integer cell translations, disjoint target corrections and the final tie choices have vanishing C² cost. Selecting an edge that decreases the shortest graph distance realizes the reachability choices simultaneously.

The fresh-shift chain is bounded above and below by averaged compositions of expanding translated maps with bounded distortion. This gives uniform arrival densities. The endpoint and recurrence exclusions cost less than the required arrival probability, while the designated time blocks have enough visits to the affine residue class.

In the two-path argument, the revealed translations are independent of the cells not used by the first good path. The other good path may therefore be evaluated with fresh shifts off the revealed cells. Expansion separates nonconsecutive contact runs, and long contact runs require many independent matching bits at ties. A contact-free block gives the needed density bound with constants uniform in the size of the affine patch. The periodic target coding places the trapped fraction in a fixed low-measure set, and strict rounding gives the open dense sets used in the Baire argument.

The source distinguishes the fixed-time estimates and the intermediate-time conjecture. [Guihéneuf’s manuscript](https://arxiv.org/abs/1603.06480).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
