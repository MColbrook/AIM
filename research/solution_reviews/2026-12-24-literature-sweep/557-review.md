# AIM 557 — Unbounded chromatic number of associahedron graphs

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

Every associahedron in the problem has a proper colouring with at most 12 colours.

Jane Tan, *Associahedra are 12-colourable*, Theorem 2. [Source](https://arxiv.org/abs/2611.05323v1) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/557-associahedron-chromatic.md#problem-statement)

## Proof audit

The plane binary trees with $`n-1`$ leaves encode the triangulations of a convex $`n`$-gon, with a single rotation corresponding to the specified flip. I checked the three components of Tan's colouring: the root label modulo three, the parity of the number of highlighted left edges, and the parity of those whose upper vertex has even depth on its highlighted path. An edge is highlighted when its endpoint labels agree.

If the root label survives a rotation, the labels of the three subtrees have equal outer entries, and the rotated subtree has the same label at its root. The family sum of one modulo three forces exactly one equal pair among the three remaining local labels. In two cases, the highlighted left-edge count changes parity. In the third, the two-edge highlighted path keeps its endpoints and length while the unique left edge changes its parity of depth. The labels and contributions outside this path stay fixed. At least one of the colour components therefore changes on every edge, yielding $`3\cdot2\cdot2=12`$ colours.
