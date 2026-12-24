# Target comparison for AIM 638

[Problem 638 at the fixed revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/638-random-clique-maximal-persistence-law.md), commit b2ec0fac559f532fc0ed04fce81deea0ce07c68b. The submitted result is Theorem 1 of [The limit of maximal persistence in random clique complexes](paper/main.pdf).

| Original requirement | Where it is established |
|---|---|
| Each edge of the complete graph on $`n`$ vertices has its own independent uniform time, and the complex at every cut is the clique complex of the edges already present. | Section 1 defines the process for all cuts using the same sampled edge times. The conditional estimates in Sections 6–7 work with that process. |
| Each integer $`k\ge1`$ is fixed while $`n`$ tends to infinity, and persistent homology is over $`\mathbb Q`$. | Theorem 1 and Section 2 specify the field and the quantifier. The last part of Section 5 supplies the dimension-one early bound. |
| For positive bars $`[b,d)`$, $`M_k(n)=\max d/b`$, with value zero if there is no positive bar. | Sections 1–2 define the statistic and the barcode endpoint convention. Section 8 uses the same convention in both ratio bounds. |
| Divide by $`n^{1/[k(k+1)]}(\log n)^{1/(k+1)}`$. | Theorem 1 uses exactly this normalization. Section 2 gives the relation between this factor and the two cut scales. |
| Convergence in distribution along the full sequence, to a law supported on some $`[\lambda_k,\infty)`$ with $`\lambda_k>0`$. | Section 8 combines the probability bounds from Sections 5–7 to prove convergence in probability to $`L_k=((k+1)/2)^{1/(k+1)}/C_k^{1/k}>0`$. Take $`\mu_k=\delta_{L_k}`$ and $`\lambda_k=L_k`$. |

Kanazawa's Betti law provides the early critical coefficient and the supercritical rank in Section 6. The argument for subcritical generator supports is given in Sections 3–5. Newman's local collapse lemma is used there on bounded induced flag complexes. Section 7 uses the centered adjacency-matrix norm estimate of Bandeira and van Handel, the Garland–Ballmann–Świątkowski criterion in Kahle's formulation, and Roy and Yogeshwaran's all-later-times vanishing result. Each cited result is used with the hypotheses and the parameter scales specified in the manuscript.
