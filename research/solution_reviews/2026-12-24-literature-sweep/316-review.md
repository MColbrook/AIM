# AIM 316 — Decidability of zeros in integer linear recurrences

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The paper claims a terminating algorithm that computes every zero index of an arbitrary integer linear recurrence as a finite set and finitely many progressions.

Wenjie Jian and Kun He, *Decidability of the Skolem Problem for Integer Linear Recurrence Sequences*, Theorem 1.1 and Corollary 1.2. [Source](https://arxiv.org/abs/2612.20482v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/316-discrete-skolem-decidability.md#problem-statement)

## Statement comparison and outstanding proof checks

The theorem accepts arbitrary order, integer coefficients and initial values, including repeated characteristic roots. Testing its output for emptiness would give the AIM decision algorithm, including index zero. The termination argument depends on the existence of suitable upper-bound certificates for all nondegenerate residual recurrences. That existence argument needs a complete audit.
