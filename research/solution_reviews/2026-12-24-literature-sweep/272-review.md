# AIM 272 — Positive recurrence of every weakly reversible stochastic reaction network

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

Two preprints claim nonexplosion and positive recurrence for every finite weakly reversible mass-action network and every positive choice of rate constants.

Daniele Cappelletti and Giulio Cuniberti, *Positive recurrence of weakly reversible stochastic reaction networks with mass-action kinetics*. [Source](https://arxiv.org/abs/2611.32819) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/272-reaction-network-positive-recurrence.md#problem-statement)

## Statement comparison and outstanding proof checks

Cappelletti and Cuniberti use the same falling-factorial transition rates and allow variable rates bounded above and away from zero, including AIM's fixed positive rates. Their Theorem 3.1 treats each communicating class. Their construction produces a proper Lyapunov function and a negative drift bound in Proposition 7.1. The general continuous-time Foster criterion then gives both nonexplosion and finite expected returns. Absorbing classes are immediate.

[Peng, Deng and Zou, Theorem 1.2](https://arxiv.org/abs/2611.36789v1) independently states the same conclusion, using estimates on occupation during an excursion of the embedded jump chain. Their [Lean companion](https://zenodo.org/records/24503870) is described as formalizing the occupation bound and finite return result. The full drift construction, or a complete check of the companion against every model hypothesis, remains outstanding.
