# Counterexamples to Eremenko's conjecture

This Palomar candidate selects three results from David Martí-Pete, Lasse Rempe and James Waterman, *Eremenko's conjecture, wandering Lakes of Wada, and maverick points*, Journal of the American Mathematical Society **38** (2025), 877–918:

- [Author-accepted manuscript (arXiv v5, PDF)](https://arxiv.org/pdf/2108.10256v5)
- [Published article](https://doi.org/10.1090/jams/1049)

## Selected results

The file [`Challenge.lean`](Challenge.lean) states two numbered theorems from the paper. Theorem 1.2 states that every nonempty full compact continuum in the plane occurs as an escaping component of a transcendental entire function. Theorem 7.1 describes the counterexample in more detail when the component is a single point. The nonnegative real axis lies in the Julia set and is a connected component of the **union of the Julia, escaping and bungee sets**. Its endpoint escapes and forms a one-point escaping component; every other point of the ray belongs to the bungee set. An immediate corollary is that Eremenko's conjecture is false. There exists a transcendental entire function with a bounded connected component of its escaping set. The Challenge states this corollary separately.

The Challenge uses the following definitions.

- `escapingSet` consists of points whose orbit norms tend to infinity.
- `boundedOrbitSet` consists of points for which one number bounds the modulus of every point on the orbit.
- `bungeeSet` consists of points with unbounded, non-escaping orbits. It is the complement of the union of `escapingSet` and `boundedOrbitSet`.
- `IsTranscendentalEntire` means that a self-map of the plane is complex differentiable everywhere and agrees with no complex polynomial.
- `fatouSet` consists of points with an open neighbourhood on which the sphere-valued iterates form an equicontinuous family. The uniformity is that of the one-point compactification of the complex plane. `juliaSet` is the complement of `fatouSet`.

The proofs are in [Solution.lean](Solution.lean) and its imported modules. The [proof guide](docs/PROOF_ROUTE.md) explains the construction and how it yields the counterexample.

## Building and checking

With the pinned toolchain, run `lake exe cache get` and `lake build Challenge Solution`. The three intentional `sorry` placeholders are in `Challenge.lean`. To compare the statements with their proofs, run `lake comparator --config comparator.json` in an environment with the required sandbox. See the [verification record](docs/VERIFICATION_2026-11-29.md) for the checks completed.

Lean code is released under Apache-2.0; see `LICENSE` and `THIRD_PARTY_NOTICES.md`. The three named article authors are credited for the mathematical paper. AI assisted substantially in Lean proof development and packaging under Lasse Rempe's direction; no independent endorsement by the paper's other authors is claimed.
