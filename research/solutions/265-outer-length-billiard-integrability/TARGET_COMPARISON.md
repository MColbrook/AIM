# AIM 265: target comparison

The [original problem at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/265-outer-length-billiard-integrability.md) asks whether a smooth positively curved compact convex body is an ellipse if the entire exterior is foliated by continuous invariant simple closed curves for the specified circle-based outer-length billiard. Theorem 1 of [Totally integrable outer-length billiards are ellipses](manuscript.pdf) proves the affirmative implication.

| Original requirement | Where it is established in the manuscript |
| --- | --- |
| A compact planar convex body with smooth boundary of positive curvature | Theorem 1 states the same class. Section 2.1 uses the support function parametrized by outward normal angle and its positive curvature radius. Section 3 treats the geometric inequality for every table of this class, including nonsymmetric ones. |
| Order the two supports so that motion from the first contact to the exterior point keeps the body on the left | The opening paragraph gives this order. Section 2.1 relates it to the positively oriented normal gap \(0<b-a<\pi\). |
| The exterior circle touches both supporting lines and touches the second line at its contact with the body. The image is the intersection of the second and the third common support | The opening paragraph defines exactly this map. Section 2.1 uses its radius and the generating function for the same ordered circle construction, citing Bialy and Tabachnikov. |
| Continuous invariant simple closed curves surrounding the body | Theorem 1 uses this hypothesis. Section 2.2 obtains Lipschitz graphs and variational minimality from the essential continuous leaves. |
| A foliation of the entire exterior | Sections 2.1 and 2.3 cover the full exterior in radius coordinates and exhaust it by compact invariant annuli, which gives the global sign of the integral. |
| The boundary is an ellipse | Sections 3.1–3.3 give the opposite sign for the same integral. Section 3.4 identifies the equality case by reconstructing the two boundary graphs in a common projection. |

The proof uses analysis and convex geometry. The submitted theorem covers the full statement at the linked revision.
