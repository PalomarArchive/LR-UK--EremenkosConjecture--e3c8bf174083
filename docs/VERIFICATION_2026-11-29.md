# Verification record, 29 November 2026

| Check | Result |
| --- | --- |
| Lean build | `Challenge` and `Solution` compile with Lean 4.35.0-rc2. The three theorem statements in `Challenge` have intentional placeholders. |
| Mathlib linters | `Solution.lean` and `EremenkosConjecture/PalomarDefinitions.lean` pass the standard Mathlib linter set with warnings treated as errors. |
| Axioms | `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for the three Solution theorems and seven public definitions. |
| Written interface | `python scripts/compare_interface.py` checks the three theorem signatures and the bodies of the seven public definitions. |
| Local Comparator | Passed for all three theorems, their fixed definitions and permitted axioms. The exported proofs were accepted by Lean, NanoDa and con-ron. The local run used proof exports without sandbox isolation. |
| Extended local kernel replay | The pinned toolchain’s `--paranoid` run also passed, including lean4lean and con-leche. |
| Protected Palomar replay | Has not been run. |
