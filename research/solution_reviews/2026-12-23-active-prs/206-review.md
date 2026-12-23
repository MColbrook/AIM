# AIM 271 and pull request 206

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/206/commits/b3377811af4f8474c265f5b0d35d4079b1398097) against the [canonical target](../../../problems/271-transitive-mixing-diameter.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. The [submitted proof](../../solutions/271-transitive-mixing-diameter/paper/slow-mixing.pdf) is preserved with the original attribution. The mathematical audit was performed by AI. It provides no human peer review or local Lean verification.

**Decision** — Solved. Counterexample to the diameter mixing-time bound.

The graph has one clique of size d per first word and one reversal edge per vertex. Independent letter permutations act transitively. The intervening word differing from both endpoint words gives the path of at most five edges. This checks degree, simplicity, diameter and connectedness for the same graph.

The refresh/swap/hold mixture gives the required lazy walk, including the self-loop mass contributed by refresh. Conditioning on update types is valid because the types are sampled independently of the state. Each odd swap run after a refresh applies the independent ternary transition once. The initial run is deterministic and the number of stochastic applications is bounded by the total swaps.

The signed bias can vary across type sequences, so the paper uses a two-sided frequency event. Its conditional mean is separated from stationarity by at least one third times two to the negative number of swaps. At time of order d log r, Markov's inequality bounds the probability of too many swaps by one eighth. The conditional and stationary Chebyshev errors vanish because r times the squared bias tends to infinity. Total variation then exceeds one quarter, and the bounded diameter gives the claimed divergence. The moderate-growth comparison does not apply uniformly to this family.

The local package formats inline mathematics in the two Markdown notes and refreshes their integrity bindings. The manuscript PDF and TeX source retain the submitted bytes.
