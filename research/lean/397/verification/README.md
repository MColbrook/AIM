# Verification records

**The pinned AIM Comparator accepted this package on 27 December 2026.** That is one of the requirements for "Lean verified", not all of them. The result remains NOT CERTIFIED: AIM's own CI has not run it and no human has checked it. See [../reviews/README.md](../reviews/README.md).

## Comparator run: `linux-2026-12-27/`

| Item | Value |
|---|---|
| Checked revision | our private commit `740da58`; `result.json` lists the hash of every input |
| Harness | `tools/lean` from MColbrook/AIM `29860350…`, files unmodified; checker sources from Forsythe `8d1b0c05…`, hashes verified by the harness |
| Toolchain | Lean 4.33.1, Mathlib `0df444a3…` (prebuilt cache, trusted, not rebuilt), Go 1.27.1 |
| Machine | Ubuntu, Linux 7.0, x86-64, not root, no system setting changed |
| Controls first | sandbox probe, 3 kernel cases, 5 Comparator cases, `sorry` and `native_decide` rejection: all passed |
| Result | all 19 statements match; only the three standard axioms; "Lean default kernel accepts the solution"; "Your solution is okay!"; exit 0 |
| Cost | 20.5 minutes; largest process seen 6.4 GiB; about 8 GiB of disk; at least 126 GiB stayed free (sampled every 10 s) |

**Local differences from AIM's own workflow.** The machine is small and shared, so `run_serial.py.txt` calls the harness with one Lean worker thread, a 10 GB memory cap and low priority. `serial_landrun.py.txt` passes the thread setting into the sandbox and then calls the unmodified sandbox script. The C compiler the harness asks for was Lean's bundled `clang`. None of this changes the statements, axiom policy, sandbox rules or kernel check. AIM's own CI has not run this package, and the maintainers may want that run instead.

In the saved logs the home folder is replaced by `$HOME`. Later commits change only documents and logs. The Lean files, pins and `comparator.json` still match the hashes in `result.json`. `docs/PROOF.md` does not: it was rewritten afterwards to follow the Lean proof. The Comparator does not check it.

To repeat: from an AIM checkout holding this folder as `research/lean/397/`, committed, run `tools/lean/bootstrap.sh TOOLS` and then `tools/lean/verify.sh research/lean/397 TOOLS`.

## Earlier records

| Record | What it shows | What it does not show |
|---|---|---|
| `joint-CHECK.out` | At commit `0f86293`, all modules compiled one by one from an empty folder with the same pins. The 19 proved statements equal the frozen ones. It lists the axioms of each | Our own script, no sandbox. It used the old folders and did not include `Solution.lean` |
| `joint-check.sh.txt`, `joint-Match.lean.txt` | The script and comparison behind that log. For reading only | – |
| `boundary-FREEZE.sha256` | Hashes of the frozen boundary, with the old paths | – |
