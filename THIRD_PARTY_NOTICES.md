# Source attribution

The mathematical source is *Eremenko's conjecture, wandering Lakes of Wada,
and maverick points*, by David Martí-Pete, Lasse Rempe and James Waterman,
*Journal of the American Mathematical Society* **38** (2025), 877–918.
[Published article](https://doi.org/10.1090/jams/1049) ·
[Author-accepted manuscript (arXiv v5)](https://arxiv.org/abs/2108.10256v5) ·
[University of Liverpool repository](https://livrepository.liverpool.ac.uk/3192755/)

The Lean proofs of Runge's approximation theorem in `Runge/` were developed
for this project over Mathlib. They cover rational approximation, approximation
with prescribed poles, and polynomial approximation for compact sets with
connected complement. The rational-approximation statement follows the
[lean-eval Runge benchmark](https://lean-lang.org/eval/problems/runge_theorem/).
The proofs use Mathlib's rectangular Green theorem, integration theory and
polynomial algebra. Tau Ceti also has a separate `RungeRational` development.
[Tau Ceti module index](https://taucetiproject.github.io/TauCeti/docs/navbar.html)

The normality and spherical foundations in `ComplexDynamics/` adapt material
from [LR-UK/exp-chaotic](https://github.com/LR-UK/exp-chaotic), licensed under
Apache 2.0.

The 129 modules in `TauCeti/` come from the Tau Ceti contributors, with
compatibility changes for the pinned toolchain. Their source headers retain
the upstream credits and Apache 2.0 licence.
[Upstream revision](https://github.com/TauCetiProject/TauCeti/tree/f441315d5d3c9ccc377a691d7a7da00613010718)

`Schoenflies/` contains modules from Álvaro Begué's Jordan–Schoenflies
formalisation, adapted for the pinned Lean toolchain.
[Upstream source and revision](third_party/Schoenflies/PROVENANCE.md) ·
[Upstream licence](third_party/Schoenflies/LICENSE)
