/-
Copyright (c) 2026 Lasse Rempe. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
-/
module

public import EremenkosConjecture.ContinuumCounterexample
public import EremenkosConjecture.Theorem71Equicont
public import EremenkosConjecture.PalomarDefinitions

/-!
# Counterexamples to Eremenko's conjecture

David Martí-Pete, Lasse Rempe and James Waterman,
*Eremenko's conjecture, wandering Lakes of Wada, and maverick points*,
J. Amer. Math. Soc. 38 (2025), 877–918, DOI 10.1090/jams/1049.

Eremenko's conjecture, a major problem in the dynamics of transcendental entire functions,
asked whether every connected component of the escaping set of an entire function is unbounded.
This was disproved in the above paper (among other results):
Theorem 1.2 shows that any nonempty full compact continuum can be realised as a connected
component of an escaping set of a transcendental entire function.
Theorem 7.1 gives a more detailed description
of the example in the case of a one-point connected component of the escaping
set. The escaping point in question is the endpoint of a ray whose other points have unbounded,
non-escaping orbits, and the ray is separated from all other points with
unbounded orbits (and also all other points in the Julia set). See the README for the
precise scope and source links.

Both of these theorems are formalised here, as well as the corollary that Eremenko's
conjecture is false.
-/

@[expose] public section

open Set Function Filter

namespace EremenkosConjecture.Palomar

/-- Eremenko's conjecture is false: an escaping set can have a bounded
connected component. -/
theorem eremenko_conjecture_false :
    ∃ f : ℂ → ℂ, IsTranscendentalEntire f ∧
      ∃ z ∈ escapingSet f, ∃ R > (0 : ℝ),
        ∀ w ∈ connectedComponentIn (escapingSet f) z, ‖w‖ ≤ R := by
  obtain ⟨f, hf, _, hz, _, _, hc⟩ := EremenkosConjecture.theorem7_1_equicont
  refine ⟨f, hf, (0 : ℂ), hz, 1, by norm_num, ?_⟩
  intro w hw
  change w ∈ connectedComponentIn (ComplexDynamics.escapingSet f) 0 at hw
  rw [hc] at hw
  have he : w = 0 := Set.mem_singleton_iff.mp hw
  subst w
  norm_num

/-- Theorem 1.2: every nonempty full compact continuum is a connected
component of the escaping set of a transcendental entire function. -/
theorem theorem_1_2 (K : Set ℂ) (hK : IsCompact K)
    (hconn : IsConnected K) (hfull : IsConnected Kᶜ) :
    ∃ f : ℂ → ℂ, IsTranscendentalEntire f ∧
      ∃ z ∈ escapingSet f, connectedComponentIn (escapingSet f) z = K := by
  exact EremenkosConjecture.theorem1_2 K hK hconn hfull

/-- Theorem 7.1: There exists a transcendental entire function where:
the closed positive real ray lies in its Julia set, its endpoint escapes,
and every other point of the ray has an unbounded, non-escaping orbit.
The ray is separated from all other points with unbounded orbits and all other points of the
Julia set, and its endpoint is a one-point connected component of the escaping set. -/
theorem theorem_7_1 :
    let ray : Set ℂ := {z | 0 ≤ z.re ∧ z.im = 0}
    ∃ f : ℂ → ℂ, IsTranscendentalEntire f ∧
      ray ⊆ juliaSet f ∧
      (0 : ℂ) ∈ escapingSet f ∧
      ray \ {0} ⊆ bungeeSet f ∧
      connectedComponentIn (juliaSet f ∪ escapingSet f ∪ bungeeSet f) 0 = ray ∧
      connectedComponentIn (escapingSet f) 0 = {0} := by
  exact EremenkosConjecture.theorem7_1_equicont

end EremenkosConjecture.Palomar
