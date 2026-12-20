# AIM 255 — Small-time null controllability of the no-slip Navier–Stokes equations

Kaiwen Jin · [Paper](paper.pdf) · [LaTeX](main.tex) · [Lean proof](Solution.lean) · [Theorem check](Check.lean) · [Checksums](SHA256SUMS)

The natural-language proof was obtained on **December 3, 2026**. The complete, unconditional Lean proof was obtained on **December 9, 2026**. Both dates are in Beijing time (UTC+8).

## Result

Theorem 1 answers [AIM 255](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/255-localized-navier-stokes-global-null-control.md) at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b` in the affirmative. For every bounded connected smooth domain in three dimensions, every nonempty open control set compactly contained in the domain, every positive time and every solenoidal initial velocity of finite energy, there is a square-integrable interior force and a Leray–Hopf solution that reaches zero at the prescribed time. The velocity satisfies the no-slip condition on the entire boundary.

| Requirement | Where to look in the paper |
| --- | --- |
| Arbitrary bounded connected smooth domain in three dimensions, with unit viscosity | Theorem 1 and the tubular calculation in Section 3. The construction works with possibly disconnected boundary. |
| Every nonempty open control set compactly contained in the domain | Theorem 1 and Sections 2, 5, and 6. The pressure sources and the two fast force terms are supported in an interior box. The slow force and final local control use the same prescribed open set. |
| Every solenoidal energy datum and every prescribed positive time | Theorem 1 and Proposition 4. The exact datum starts the actual weak trajectory. The auxiliary smooth datum enters only the comparison. |
| A physical square-integrable force and a Leray–Hopf solution with homogeneous Dirichlet trace, weak energy-space continuity, and the forced energy inequality | Theorem 1, equation (1), and Sections 6–8. Proposition 3 constructs the force–trajectory pair at finite frequency. The energy inequalities pass to the actual Galerkin limit and add at the restarts. |
| Exact terminal zero | Section 8. The local control starts at an actual good energy restart of small L⁴ norm. The final state is zero in H and the trajectory stays at zero through the prescribed terminal time. |

The proof asserts existence of a force and an associated trajectory. The force norm may depend on the vessel, actuator, horizon, and datum.

## Formal proof

The complete source is [Solution.lean](Solution.lean). The final theorem is `YuiClosed.P` at line 247938. Use the raw file or a checkout to read the full source. It takes the domain, the control set, the time, the initial datum and the hypotheses of Theorem 1. All auxiliary mathematical inputs are discharged within Lean. In particular, the formal proof derives the small-data control step internally.

- `nsDomain`, `nsControl` and `nsH` specify the geometry, the actuator and the solenoidal energy space.
- `nsForceOn` requires square integrability and extension by zero outside the control region.
- `nsLH` combines the velocity and trace conditions in `nsKinetic`, the initial value, the forced energy inequality in `nsEnergyRule` and the equation with distributional pressure in `nsPressure`.
- The conclusion `a T = 0` uses the weakly continuous representative in the energy space.

[Check.lean](Check.lean) displays the final theorem and its axiom dependencies, then applies it to the stated hypotheses. The permitted foundations are `propext`, `Classical.choice` and `Quot.sound`.

## Reproduction

The original proof uses Lean 4.35.0 and [Mathlib at `56a005855ea1`](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). The pinned Mathlib checkout supplies the toolchain and dependency manifest. With Git and elan installed, run the following commands from the directory containing this file. The source has about 248,000 lines, so allow time and memory for elaboration.

```sh
set -eu
proof=$(pwd -P)
out=$(mktemp -d)
git clone --depth 1 --branch v4.35.0 https://github.com/leanprover-community/mathlib4.git "$out/mathlib4"
cd "$out/mathlib4"
test "$(git rev-parse HEAD)" = "56a005855ea17e0b0958f73ec801ae140b0a1679"
lake exe cache get
lake env lean -j4 -s65536 -DmaxHeartbeats=20000000 -R "$proof" -o "$out/Solution.olean" "$proof/Solution.lean"
LEAN_PATH="$out" lake env lean -R "$proof" "$proof/Check.lean"
```

The manuscript builds with `latexmk -pdf main.tex` under TeX Live 2025.

## Review

**Solution claimed.** OpenAI Codex assisted with the mathematical argument, manuscript, formalization and checks. AI reviewers examined the exposition, mathematical reasoning and correspondence between the statement and the Lean theorem. Independent human review is pending. This submission includes the original standalone Lean source for reproduction. AIM’s separate [verification procedure](../../../docs/lean/README.md) and the catalogue status are unchanged.
