# AIM 327 — Aaronson–Ambainis influential-variable conjecture

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

Theorem 1.1 claims a polynomial lower bound on the largest influence of a bounded Boolean-cube polynomial.

David Turturean, *A proof of the Aaronson–Ambainis conjecture*, Theorem 1.1. [Source](https://arxiv.org/abs/2611.09773v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/327-aaronson-ambainis-influence.md#problem-statement)

## Statement comparison and outstanding proof checks

The theorem is for scalar functions taking values in $`[-1,1]`$ of degree at most $`d`$, with the same Fourier influence. Its claimed lower bound proportional to $`\operatorname{Var}(f)^{5/2}/d^6`$ implies the required polynomial with common exponent six, since the variance is at most one. The structural estimates linking block sensitivity and the Fourier data in the long argument require a complete audit.
