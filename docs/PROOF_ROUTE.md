# Proof route for the three selected results

## Theorem 7.1

`EremenkosConjecture.RayCounterexample` constructs the entire map and provides
`RayConstructionData` at an initial endpoint. The proof in
`EremenkosConjecture.RayEquicontinuity` uses shrinking closed half-strips and their frontiers.

1. The frontiers eventually enter a fixed bounded invariant region. The
   Schwarz estimate used in `ComplexDynamics.EquicontinuousBounded` gives a
   common local continuity bound for the entire iterates. Their sphere-valued
   versions are equicontinuous on a smaller disc. Finite early iterates are
   continuous, so `EquicontinuousIterates` supplies a Fatou neighbourhood at
   each frontier point.
2. Every point of the ray has an escaping subsequence, but is accumulated by
   points eventually trapped in a fixed compact disc. `EquicontinuousJulia`
   shows directly that the iterates cannot be equicontinuous there. The proof
   uses a single nearby trapped point for all sufficiently large times.
3. These frontiers separate the ray from
   other points in the union of the Julia, escaping and bungee sets. They also
   isolate the endpoint as an escaping component.

`ComplexDynamics.EquicontinuousConjugacy` carries neighbourhood equicontinuity
through a plane homeomorphism. `EremenkosConjecture.Theorem71Equicont` applies
a translation to put the endpoint at zero. The Challenge's ray is
the closed nonnegative real ray, including zero.

## Theorem 1.2 and the counterexample

For Theorem 1.2, `EremenkosConjecture.theorem1_2` realises the given
continuum as a connected component of the escaping set. The hypotheses
`IsCompact K`, `IsConnected K` and `IsConnected Kᶜ` express compactness,
connectedness (including nonemptiness), and fullness.

The counterexample to Eremenko's conjecture follows from Theorem 7.1.
The component of zero in the escaping set is the singleton `{0}`, so radius
one gives the required bound.
