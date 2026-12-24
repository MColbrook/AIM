# AIM 605 · Intermediate-time recovery under deterministic rounding

[Problem at the checked revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/605-intermediate-time-recovery-of-the-physical-measure-under-deterministic-rounding.md) · [Proof](main.pdf) · [LaTeX source](main.tex)

The checked AIM revision is `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The active entry is identified by the expanding circle map statement and the key `FURTHER-ff1b16e1a12a2943`. This comparison concerns that entry alone.

**Claimed answer — No, in every degree at least two.** Theorem 1.1 gives one open set of maps with a residual set of failures. In that set a fixed continuous observable separates the grid law from the physical law along infinitely many meshes for each map, simultaneously at all integer times at least the ceiling of the squared natural logarithm of the mesh size parameter.

| Requirement | Coverage in the paper |
| --- | --- |
| Maps and topology | Section 1 uses the space of degree-d circle maps with two continuous derivatives and derivative greater than one, with its ordinary C² topology. Restricting the obstruction to one nonempty open ball is sufficient. Any residual set in the whole space restricts to a residual set there and must meet the set of failures by Baire. |
| Discretization | The initial probability is uniform on all N sites. Section 2 realizes one map with all roundings strict on the chosen mesh. The same conclusion works with any fixed convention for ties. |
| Single iterate, every time sequence | The choice m(N) = ⌈(log N)²⌉ gives log N / m(N) → 0 and m(N) / √N → 0. Theorem 1.1 gives failure for this common sequence. No time average or stochastic rounding enters the claimed counterexample. |
| Weak convergence to the absolutely continuous invariant probability | The test function is fixed on the open ball. Its integral is below δ/2 for the physical law and at least δ on infinitely many grids for the discrete law. The bad grids may depend on the map. |
| Uniform size of the effect | Proposition 2.1 bounds the reachable fraction below independently of the size of an affine interval introduced inside an arbitrary subball. Sections 3–4 use a second moment for paths in a common environment. Section 5 fixes finitely many small intervals after this bound and uses strict roundings to pass to a residual set. |

## Prior results and scope

[Lanford, §3](https://doi.org/10.1080/10586458.1998.10504377) discusses the scales for time averages. [Guihéneuf, Conjecture 12.13 and Theorem 12.15](https://arxiv.org/pdf/1603.06480#page=260) gives the single-iterate formulation and a result for a shorter time range. [Guihéneuf and Monge I, Theorem A and Corollaries 1.1–1.2](https://arxiv.org/html/2206.07991v3) give fixed-time estimates with time-dependent grid thresholds. [Their simulations paper, §§4–5](https://arxiv.org/html/2206.08000v4) discusses intermediate times and asks about the Cesàro limit on each grid. The same lower bound for all later iterates also obstructs this latter convergence in the ordinary C² topology. The theorem makes no density claim about the bad grids and no assertion for a stronger smoothness topology.

## Review record

**Solution claimed.** OpenAI Codex developed the argument, carried out the source checks and wrote the manuscript, with additional AI input during the exploration. Two fresh-context Codex sessions reviewed the same earlier draft in a shared computing environment. One examined the proof, in particular dependence of the two paths and the uniformity of the captured fraction. It reported no major objection and requested that the full periodic-orbit hypothesis be restated in Proposition 2.1. The other assessed comprehension in source order and asked for clarifications including the case of a contact run crossing the end of a time interval. The authoring system revised those passages and checked the final proof against the stated question. The reviewers did not review the revision. These are AI checks. Independent human review is pending.

The source is self-contained. Run `pdflatex main.tex` twice from its directory for references and cross-links. The paper contains original exposition, with bibliographic links to the external statements and no third-party figures or code.
