# 344. The sharp degree bound for strong edge-colouring

**Area:** Communication networks, interference scheduling and graph colouring

**Status:** 🔵 OPEN

**Last checked:** 2026-12-27

## Problem statement

Let $`G=(V,E)`$ be a finite undirected multigraph with no loops and at least one edge. Parallel edges are distinct elements of $`E`$. Let $`\Delta`$ be the maximum vertex degree, counting edge multiplicity.

A strong edge-colouring with $`k`$ colours is a map $`c:E\to\{1,\ldots,k\}`$ such that distinct edges receive different colours whenever they share an endpoint or there is a third edge sharing an endpoint with each of them. Write $`\chi'_s(G)`$ for the smallest possible $`k`$.

Prove or disprove the **Erdős–Nešetřil strong edge-colouring conjecture**:

```math
\chi'_s(G)\le
\begin{cases}
\dfrac{5\Delta^2}{4}, & \Delta\ \text{even},\\[4pt]
\dfrac{5\Delta^2-2\Delta+1}{4}, & \Delta\ \text{odd},
\end{cases}
\qquad\text{for every such }G.
```

The colours come from one common palette, and the colouring is integral. There is no restriction on graph size, degree, planarity, cycle lengths or bipartiteness, and no running-time requirement. Parallel edges are included explicitly in the conventions of [1, §1] and [2, §1].

Equivalently, $`\chi'_s(G)=\chi(L(G)^2)`$: the line graph $`L(G)`$ has one vertex for each edge of $`G`$, with adjacency when the original edges share an endpoint, and its square additionally joins vertices at distance two. The degree in the conjectured bound is that of the original multigraph $`G`$.

The proposed values are attained already by simple graphs. For even $`\Delta`$, replace each vertex of a five-cycle by an independent set of size $`\Delta/2`$ and each cycle edge by all edges between its two sets. For odd $`\Delta\ge3`$, use sets of size $`(\Delta+1)/2`$ at two consecutive cycle vertices and $`(\Delta-1)/2`$ at the other three. Every two edges conflict, and their number equals the proposed bound. A single edge handles $`\Delta=1`$. [1, p. 206; 3, §4.1]

## Application

In a graph model of a communication network, edges represent transmissions and colours represent slots or frequencies. Suppose two transmissions conflict when they share a device or an endpoint of one is directly linked to an endpoint of the other. A strong edge-colouring is then exactly a schedule satisfying these interference rules. Source [6, §1] discusses the connection to radio-frequency assignment.

The conjecture asks for the sharp worst-case number of slots as a function of the maximum number of links incident to one device. The conclusion concerns existence of a schedule in this graph model; it does not specify an efficient scheduling algorithm or a physical signal-propagation law.

## References

1. R. J. Faudree, R. H. Schelp, A. Gyárfás and Zs. Tuza, *The strong chromatic index of graphs*, Ars Combinatoria 29(B) (1990), 205–211. [Author-hosted published scan](https://www.renyi.hu/~gyarfas/Cikkek/52_FaudreeSchelpGyarfasTuza_TheStrongChromaticIindexOfGraphs.pdf), §1, conventions p. 205 and Conjecture 1 p. 206.
2. Mingfang Huang, Michael Santana and Gexin Yu, *Strong chromatic index of graphs with maximum degree four*, Electronic Journal of Combinatorics 25(3) (2018), P3.31, published August 24. [Full paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p31/pdf/), §1, multigraph conventions p. 1, Conjecture 1 and Theorem 2 p. 2.
3. Daniel W. Cranston, *Coloring, List Coloring, and Painting Squares of Graphs (and other related problems)*, Electronic Journal of Combinatorics, Dynamic Survey DS25, version 3, July 3, 2026. [Full survey](https://www.combinatorics.org/ojs/index.php/eljc/article/download/ds25/pdf/), §4.1, Conjecture 28 and sharp examples p. 20; small-degree and clique-number discussion pp. 20–22.
4. Eoin Hurley, Rémi de Joannis de Verclos and Ross J. Kang, *An Improved Procedure for Colouring Graphs of Bounded Local Density*, Advances in Combinatorics 2022:7, 33 pp. [Published-version PDF, arXiv:2007.07874v3](https://arxiv.org/pdf/2007.07874v3), September 10, 2022; §1.1, Conjecture 1.4 and Theorem 1.6; §3.1.
5. Eoin Davey, Eoin Hurley, Rémi de Joannis de Verclos, Ross J. Kang and Jan Volec, *Strong edge-colouring via local flag algebras*, [arXiv:2607.17421v1](https://arxiv.org/html/2607.17421v1), submitted July 19, 2026, preprint. §1, Theorems 1.1–1.4 and the note on formal verification; §3, reductions. The displayed HTML typesetting date is August 24; the arXiv submission history supplies the version date.
6. Ilkyoo Choi, Jaehoon Kim, Alexandr V. Kostochka and André Raspaud, *Strong edge-colorings of sparse graphs with large maximum degree*, European Journal of Combinatorics 67 (2018), 21–39. [Full paper](https://kostochk.web.illinois.edu/docs/submit/ejc18ckr.pdf), §1, definition, conjecture and radio-network application, pp. 21–22.
7. Daniel W. Cranston, *Strong Edge-Coloring of Cubic Bipartite Graphs: A Counterexample*, [arXiv:2112.01443v1](https://arxiv.org/pdf/2112.01443v1), December 2, 2021. §1, six-part conjecture; §2, Main Theorem and Lemmas 1–2. Published subsequently in Discrete Applied Mathematics 321 (2022), 258–260; locators here refer to the three-page arXiv manuscript.
8. Qiankun Liu, Shaohui Wang and Zehui Shao, *The Erdős–Nešetřil conjecture for graphs of maximum degree four*, [arXiv:2612.33441v1](https://arxiv.org/pdf/2612.33441v1#page=2), December 20, 2026, preprint. Theorem 3.
9. Jiawei Cheng and Runze Wang, *The Erdős–Nešetřil conjecture for graphs of large maximum degree*, [arXiv:2612.29989v1](https://arxiv.org/pdf/2612.29989v1#page=1), December 18, 2026, preprint. §1, graph conventions and Theorem 1.2.

## Status review

**Literature check (2026-12-27).** Two December preprints report the conjectured bounds for simple graphs in separate degree ranges. Liu, Wang and Shao [8, Theorem 3] give 20 colours for maximum degree at most four. Cheng and Wang [9, Theorem 1.2] give the stated even and odd bounds for $`\Delta\ge1275`$. Both results are for simple graphs. The following reduction explains what they give for the multigraph formulation here.

**Restoring parallel edges.** Write $`F(\Delta)`$ for the proposed palette size. Keep one edge from each parallel class and strongly colour the resulting simple graph with $`F(\Delta)`$ colours. In the large-degree case the maximum degree may have dropped below the threshold in [9]. Adjoin a disjoint star of degree $`\Delta`$ before applying that theorem and then discard the star.

Consider a class of $`m\ge2`$ edges joining $`u`$ and $`v`$ in the original graph. Put $`S=(N(u)\cup N(v))\setminus\{u,v\}`$. A restored edge conflicts with its $`m-1`$ parallel copies and otherwise only with edges incident to $`S`$. Thus the total number of its conflicts, including edges yet to be restored, is at most

```math
m-1+\sum_{w\in S}d(w)\le m-1+2(\Delta-m)\Delta .
```

No pair of previously coloured edges becomes conflicting, since the retained copy already witnesses any conflict created by the restored edge. Hence we may restore the copies greedily whenever $`m+\sum_{w\in S}d(w)\le F(\Delta)`$ for each repeated pair. Compare the parallel-edge reduction in [2, Lemma 14].

For $`\Delta=4`$ the displayed upper bound is $`31-7m\le17`$. Thus [8] implies the 20-colour bound for **all loopless multigraphs of maximum degree four**. For $`\Delta\ge1275`$, [9] gives the conjectured bound, for example, if every repeated pair has multiplicity at least

```math
\left\lceil\frac{2\Delta^2-F(\Delta)}{2\Delta-1}\right\rceil .
```

This sufficient condition imposes no restriction on edges of multiplicity one. The local degree condition can also handle some smaller multiplicities, but it does not cover them all. Neither paper settles the intervening degrees in general.

**Review scope.** This update checks the statements of the two preprints and the reduction above. The proofs of the cited preprints have not been independently verified here. The full problem remains open in the sources checked.

**Earlier evidence (2026-09-19).** Sources [1–3] explicitly pose the parity-sensitive bound. For simple graphs, [4, Theorem 1.6] gives $`1.772\Delta^2`$ at sufficiently large degree, and the July 2026 preprint [5, Theorem 1.1] reports $`1.73\Delta^2`$. At degree four, [2, Theorem 2] gives 21 colours for multigraphs.

The bipartite and random-bipartite theorems in [5] impose additional hypotheses. Its random result holds with probability tending to one for fixed edge density and bounded part-size ratio; that does not cover every finite input. The accompanying [formalization record](https://github.com/rossjkang/localflagalgebras/blob/main/RESULTS.md), §§1 and 4, lists certificate calculations and an external colouring theorem among its remaining assumptions. The code and certificates were not rerun in this review.

The counterexample in [7] refutes a different proposed bound of five colours for cubic bipartite graphs of large girth. Its conclusion is $`\chi'_s(G)>5`$, whereas the present bound at degree three is $`10`$. Likewise, bounding the largest clique of $`L(G)^2`$ or treating graphs whose every pair of edges conflicts does not by itself bound the chromatic number for arbitrary $`G`$.

The [evidence record](../research/expansion-2026-09/candidates/strong-edge-colouring.json) records the full scope comparisons, source access limits and finite-order computational claims. This differs from [entry 334](333-list-edge-colouring.md), which uses edge-specific colour lists and only shared-endpoint conflicts, and [entry 338](337-reed-colouring.md), whose bound depends on the degree and clique number of the graph being vertex-coloured. Parity, fixed-degree cases and the equivalent line-graph formulation are one problem family.

A separated adversarial self-pass checked the statement, recent theorem scopes, duplicates and applied interpretation on September 19, 2026. That check did not include an independent agent or human review.
