# AIM 137 — Exact capacity of the binary deletion channel

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The manuscript claims the capacity as a convergent dyadic series for every deletion probability, with explicit truncation errors.

Yutong Zhang and Yaoran Yang, *A dyadic series for the capacity of the binary deletion channel*. [Source](https://hexagonmath.org/2612.02064v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/137-binary-deletion-channel-capacity.md#problem-statement)

## Statement comparison and outstanding proof checks

The survival probability is one minus the deletion rate in AIM. The average-error channel deletes bits independently and outputs only the ordered retained bits. The proposed series uses coefficients computed from finite subsequence counts and would give a numerical value to any prescribed accuracy. Verification of the achievability argument, including the loss of block-boundary information in the concatenated trace, remains outstanding.
