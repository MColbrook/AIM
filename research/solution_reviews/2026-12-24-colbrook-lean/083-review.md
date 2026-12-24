# AIM 083 · Lean verification record

Reviewed on 24 December 2026 by OpenAI Codex (AI). Matthew J. Colbrook's formalization proves the unrestricted planar Lennard–Jones bulk energy equality in [AIM 083](../../../problems/083-lennard-jones-planar-crystallization.md). The verification evidence comes from the proof project's accepted run of 16 December 2026. The AIM review compared the pinned statement and reviewed the recorded checks. [Paper](https://doi.org/10.5281/zenodo.23835694) · [Pinned proof](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/Solution.lean#L25) · [Author’s statement review](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/AUTHOR_DECLARATION.md)

## Match to the AIM statement

| AIM expression | Lean definition or theorem | Comparison |
| --- | --- | --- |
| Distinct points in the Euclidean plane | `LJ.Plane` and injective maps `Fin N → LJ.Plane` | The space is `EuclideanSpace ℝ (Fin 2)`. Every finite configuration of distinct points is admissible. |
| The energy over unordered pairs | `LJ.potential` and `LJ.pairEnergy` | The potential is exactly the inverse twelfth power of distance minus twice its inverse sixth power. The sum is over indices with `i < j`, and injectivity excludes zero distances. |
| The unrestricted infimum at each size | `LJ.groundEnergy`, `LJSubmission.admissible_energies_nonempty` and `LJSubmission.admissible_energies_bddBelow` | The infimum runs over the energies of all injective configurations. The two supporting declarations justify the finite real infimum. |
| The triangular-lattice energy infimum | `LJ.triangularPoint`, `LJ.latticeZ` and `LJSubmission.optimal_dilation_infimum` | The basis is the one in AIM. The power sums run over its nonzero vectors. At positive scale `a`, absolute convergence permits grouping the pair energy into half the twelfth-power sum times `a⁻¹²` minus the sixth-power sum times `a⁻⁶`. The theorem minimizes this expression over all positive scales. |
| Equality of bulk energies | `LJSubmission.thermodynamic_limit` | The unrestricted ground energy divided by size actually converges to the triangular infimum. Its limit is also its limit inferior, which is the AIM quantity. |

The [independently specified Challenge](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/Challenge.lean#L32) and [Solution](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/Solution.lean#L25) use the same definitions. The proof also gives a finite lower bound for every positive configuration size. The formal result concerns energy. The AIM statement asks for this equality.

## Pinned proof and successful run

The proof revision is `e42c1d737e9e3074784570fc4bcca81b04350da5`. Lean is `leanprover/lean4:v4.35.0` and Mathlib is `56a005855ea17e0b0958f73ec801ae140b0a1679`. The dependency manifest specifies all nine revisions. [Toolchain](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/lean-toolchain) · [Dependency manifest](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/lake-manifest.json)

The release binding and source audit record 979 unchanged proof and configuration files, covering a closure of 975 modules. They bind the released proof files to the accepted inputs. The repository's later packaging did not entail a fresh full proof run. [Release binding](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/RELEASE_SOURCE_BINDING.json) · [Release source audit](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/RELEASE_AUDIT.json)

| Accepted input | SHA-256 |
| --- | --- |
| `Challenge.lean` | `e978c1b8090ad07e57b65a99c9b9529a5ccfbe54206f943901785b6760d10a76` |
| `Solution.lean` | `9dfe2a4c8e78f9f58d464cfe9b138ed6628e71d002e02266f3f2ffbe5b481aee` |
| `comparator.json` | `9b67a2f17815dd593bb27ad1a3aa0a6e26d4d7604d48db7bc5a3ebfb2c0b64bd` |

On 16 December 2026 the complete local verification returned exit 0 in about 12 hours 18 minutes. The mechanical report records `pass` at stage `complete`. A fresh build and export passed. Stock Lean Comparator accepted all 22 configured targets, and independent con-leche verification accepted 204,739 exported declarations. The run also passed all 8,151 ordered axiom queries. [Mechanical report](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/mechanical-report.json) · [Comparator command and result](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/commands/command-000251.json) · [Independent checker command and result](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/commands/command-000253.json) · [Terminal record](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/cli-os-receipt.json)

Con-ron reached its capacity timeout, and the advisory NanoDa process reported a stack overflow. The run used the configured con-leche fallback and the stock Lean check for acceptance. The local run used an extended time budget on 16 logical CPUs with a 32 GiB memory limit. This record relies on that documented run and does not claim a new replay by AIM or a hosted Palomar acceptance. [Verification scope and checker outcomes](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/VERIFICATION.md)

## Transitive axioms

The dated [main axiom output](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/commands/command-000256.stdout) records these lines for the declarations used to match the target.

```text
'LJSubmission.main_result' depends on axioms: [propext, Classical.choice, Quot.sound]
'LJSubmission.finite_energy_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'LJSubmission.thermodynamic_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'LJSubmission.optimal_dilation_infimum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The [complete axiom result](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/verification/accepted-run/axiom-result.json) records checks against the same allowlist. The separate Challenge specifications have intentional placeholders. The Solution imports its own proof modules and the recorded transitive axiom sets contain neither `sorryAx` nor a custom axiom.

## Reproduction

Use Linux and the pinned proof checkout, Lean and Lake, Python 3.10 or later, authenticated dependency sources or approved library caches, and Comparator with its sandbox prerequisites. The axiom output directory must be new.

```sh
git clone https://github.com/MColbrook/planar-lennard-jones-lean.git
cd planar-lennard-jones-lean
git checkout e42c1d737e9e3074784570fc4bcca81b04350da5
lean --version
lake --version
python3 scripts/check_sources.py
lake build Solution
python3 scripts/run_axiom_reports.py --output .verification/axioms-1
lake comparator --config comparator.json
```

The project's checking guide describes the additional source authentication, fresh export, fallback kernel and final integrity stages for reproducing the complete run. Its reported runtime exceeds the standard hosted budget. The retained-result audit can be checked separately with `python3 scripts/audit_recorded_results.py`. [Checking guide](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/CHECKING.md) · [Pinned Comparator settings](https://github.com/MColbrook/planar-lennard-jones-lean/blob/e42c1d737e9e3074784570fc4bcca81b04350da5/comparator.json)
