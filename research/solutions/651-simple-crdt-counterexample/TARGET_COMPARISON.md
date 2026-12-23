# AIM 651 · Comparison with the full target

[Problem statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/651-simple-crdt-convergence.md) at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b` · [Paper](main.pdf) · [LaTeX](main.tex) · [Reproduction instructions](certificate/README.md)

**Solution claimed.** The answer to the universal question is negative. Theorem 1 supplies a single admissible input for which the iterates exist for all time and the even and odd subsequences have distinct limits. The computation forms part of the proof.

| Target requirement | Evidence in the paper |
| --- | --- |
| Bounded simple polygon with nonzero angles | Section 2, equation (2.1) and its reflection. The square has a narrow slit with a widened end and twelve original vertices. |
| Mandatory preprocessing | Lemma 2 gives the internal distance argument. No angle requires protection. The six simultaneous trisection passes insert twelve points on each lip. All 24 straight-angle vertices are retained. |
| Fixed constrained Delaunay triangulation | Section 2.2 lists 34 triangles on the 36 vertices. The integer tests in [geom.py](certificate/geom.py) include all 33 diagonals. The one cocircular choice is resolved by the diagonal joining indices 17 and 35, numbered from zero. |
| Ordered prevertices, angles and target cross-ratios | Section 3 uses the same cross-ratio sign and absolute value. Its real chart fixes the prevertices at indices 0, 17 and 35. The change of variables in the differential proves equality of the log-cross-ratios with the disk definition, including at intermediate configurations. |
| Start at the physical vector and apply the simple update | The paper writes the catalogue data vector as `c_*` and the image vector as `H`. Thus the catalogue residual is `H − c_*`. Equation (3.3) and the first block start at the prescribed vector. The dyadic points enclose the path by local error bounds. They do not replace the initial vector or update. |
| Exact arithmetic and infinite orbit | Lemmas 3 and 4 use enclosed integrals, derivatives and products. Section 5 proves existence on the full orbit, entry into an invariant ball for the 24th iterate, contraction there, and the shorter return giving a genuine two-cycle. Its points have maximum-norm separation greater than 3. |

## Earlier results and scope

[Driscoll and Vavasis](https://doi.org/10.1137/S1064827596298580), equation (7), describe the simple iteration and its observed behavior. [Bishop](https://doi.org/10.1007/BF03321771) bounds the initial quasiconformal distance. His thickened-slit construction in Section 6 motivates the geometry and addresses a different proposed bound on cross-ratios. [Colbrook's four-prevertex theorem](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/research/solutions/651-crdt-quadrilaterals-partial/main.pdf) applies to a one-dimensional iteration. The example here is 33-dimensional.

The particular 12-corner polygon suffices to disprove a statement quantified over every polygon and every admissible triangulation. The separate question restricted to originally four-sided inputs that acquire extra vertices is not classified here. There is no claim of failure for every choice of triangulation, or for Newton, Broyden, or other accelerated updates.

## Authorship and review

OpenAI Codex developed the example, analytic proof and verification program, searched the literature and wrote the paper. Additional AI contexts explored parts of the argument. The authoring context ran the supplied 240-bit calculation and repeated the same method with 320-bit precision and 50 quadrature nodes. Both runs passed.

Two further AI reviewers examined the same frozen draft in separate contexts on the same host. One read the source in order for clarity. The other compared the theorem with the supplied problem and sources, checked the derivations and code, replayed the supplied verifier, and tested the triangulation using exact angle and intersection predicates. The replay reproduced the sample output. The mathematical reviewer identified no major objection and could not confirm some bibliographic details from the furnished texts alone. The authoring context checked the pinned file identities and journal metadata and clarified the editions cited. One combined revision clarified the exposition and reported the reviews. The theorem and verification code are unchanged. The reviewers did not examine the revision again.

The checks rely on the stated arithmetic implementation. No human assessment, separately implemented rigorous verifier, formal verification or priority determination is claimed.
