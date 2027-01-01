# AIM 405 — The continuity equation for vector fields of bounded deformation

**Solution claimed**, pending independent verification.

[Problem 405 at the stated revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/405-uniqueness-of-divergence-free-transport-with-bounded-deformation-velocity.md) · [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/divergence-free-transport-bounded-deformation/)

This revision extends the divergence-free result to compressible velocities. It addresses Ambrosio's bounded-deformation question in the setting of Section 2 of his survey. For bounded Borel velocities with time-integrable variation of the symmetric spatial gradient on every ball, absolute continuity of the spatial divergence suffices for renormalization and uniqueness of bounded signed solutions of the continuity equation. With a lower bound $D(t,x)\ge-\xi(t)$ on the divergence density, where $0\le\xi\in L^1(0,T)$, the paper also gives forward well-posedness for bounded integrable data and existence, uniqueness and stability of the regular Lagrangian flow. The stability assertion assumes local $L^1$ convergence of the velocities and common speed and compression bounds for the flows.

Corollary 3 covers all of AIM 405 by taking zero divergence and zero source. For every $d\ge2$, $0<T<\infty$ and real $u_0\in L^1\cap L^\infty$, two real distributional solutions in $L^\infty((0,T);L^1\cap L^\infty)$ with the prescribed weak initial datum agree almost everywhere in space-time. The Cantor part of the strain is unrestricted. No time derivative of the velocity, sign condition, renormalization hypothesis or flow representation is required.

The extension does not cover singular divergence or the separate question of nearly incompressible fields with a reference density.

**Independent work.** After posting this work, I learned from Jingpeng Wu that he had independently obtained a renormalization theorem for BD vector fields with locally integrable divergence in early December 2026. One proof in his December manuscript also uses the overlap of two densities. Wu subsequently extended the result to vector fields of bounded complex-elliptic variation (Hexagon 2701.00348v1, Theorem 1.3).

OpenAI Codex developed the mathematical argument, drafted the manuscript and checked the proofs.

**Keywords**

Continuity equation, linear transport, bounded deformation, symmetric gradient, divergence-free velocity, Cantor part, renormalization, regular Lagrangian flow.

The AI4MResearch release is at commit `7fcf213e2770ddb47d78fa5815351feb370e0242`.
