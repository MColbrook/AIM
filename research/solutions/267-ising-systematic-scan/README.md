# AIM 267 — Systematic updates vs. random updates in the ferromagnetic Ising model

[AIM 267](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/267-ising-systematic-scan.md) · [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/ising-systematic-scan/)

**Solution claimed** pending independent verification.

The paper gives a negative answer to Levin and Peres, Question 3(i), on systematic updates vs. random updates in the ferromagnetic Ising model. Take the complete bipartite graph $K_{m,m}$ for odd $m$, with $n=2m$, zero field and the same finite coupling $\log 2$ on every edge. The fixed scan visits all vertices of one side and then all vertices of the other. With worst-case total variation threshold $1/4$, the paper proves

$$
\frac{n}{7440}\le \frac{n\,t_{\rm mix}(P_\alpha)}{t_{\rm mix}(P)}\le 160n.
$$

One step of $P_\alpha$ costs a full sweep of $n$ single-site updates. One step of $P$ updates a single uniformly chosen site. The ratio is unbounded, which rules out the proposed absolute constant. The degree grows with $m$. The example addresses this scan order and leaves the reverse comparison in Question 3(ii) separate.

OpenAI models developed the proof, ran numerical checks, drafted the paper and reviewed the argument and exposition.

## Keywords

Ferromagnetic Ising model, systematic scan, random scan, Glauber dynamics, Gibbs sampling, mixing time, complete bipartite graph.

The AI4MResearch release is at commit `75ec1aef3a304f94f361c18249983d214e1fcb2c`.
