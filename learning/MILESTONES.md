# Spin-gradient memory through 30 milestones

This map follows singlet memories from the smallest protected register to their asymptotic storage rate. M01–M11 establish the prerequisites. M12–M30 develop the construction, converse, and comparisons. The [Preskill bridge](PRESKILL_BRIDGE.md) identifies the relevant sections of the single educational anchor. The [single-profile theorem](../science/theorem.md), [two-profile recovery](../science/two-profile-recovery.md), [arbitrary-local-field theorem](../science/arbitrary-local-fields.md), [operational account](../science/operation-and-resources.md), [propagation bound](../science/action-rate.md) and [rate theorem](../science/sharp.md) give the full scientific statements.

## Background and preliminaries

### M01 An encoded logical state

**Question.** What does the memory receive and return?  
**Target.** Interpret an encoding isometry as the image of a full logical Hilbert space and include the possibility of entanglement with an untouched reference.  
**Prerequisites.** None. **Connection.** Protecting a basis alone can lose coherences. [Preskill bridge](PRESKILL_BRIDGE.md)

### M02 Detecting leakage

**Question.** What does a projection onto the code tell us?  
**Target.** Distinguish detecting a state outside the code from returning a correct logical state when leakage occurs.  
**Prerequisites.** M01. **Connection.** A detected failure counts in a deterministic memory. [Preskill bridge](PRESKILL_BRIDGE.md)

### M03 Environment and recovery

**Question.** How can a recovery work without interacting with the noise bath?  
**Target.** Follow a purified system–bath state through an isometry that transfers syndrome information away from the logical output.  
**Prerequisites.** M01–M02. **Connection.** The new syndrome register can carry information correlated with the original bath. [Preskill bridge](PRESKILL_BRIDGE.md)

### M04 Error operators as a linear space

**Question.** When can a single recovery handle unknown linear combinations of errors?  
**Target.** Use linearity to reduce correction of arbitrary combinations to correction of a spanning list with the same logical decoder.  
**Prerequisites.** M03. **Connection.** The three Cartesian components and the identity will supply the list. [Preskill bridge](PRESKILL_BRIDGE.md)

### M05 Error products and logical information

**Question.** How can inner products show whether the syndrome exposes information about the input?  
**Target.** Read the error-product condition as an inner-product identity that must hold on the whole logical space.  
**Prerequisites.** M01, M04. **Connection.** A scalar compression preserves all logical overlaps within an error copy. [Preskill bridge](PRESKILL_BRIDGE.md)

### M06 Collective spin

**Question.** Which rotations are common to all physical spins?  
**Target.** Build the collective generators by summing individual spins and recognize the singlet as the subspace on which all three generators vanish.  
**Prerequisites.** M01. **Connection.** Uniform fields therefore leave the stored singlet untouched. [Model](../science/theorem.md#model-and-criterion)

### M07 Representation and multiplicity

**Question.** What can collective dynamics distinguish within a total-spin sector?  
**Target.** Separate the spin representation factor from the multiplicity factor that labels repeated copies.  
**Prerequisites.** M06. **Connection.** A collective bath can modify the representation and bath together while leaving the multiplicity alone. [Model](../science/theorem.md#model-and-criterion)

### M08 A profiled vector perturbation

**Question.** What changes when the field is weighted by position?  
**Target.** Identify the fixed spatial coefficients and the unknown time-dependent bath operators. Show that adding a constant to all coefficients contributes a collective term.  
**Prerequisites.** M06–M07. **Connection.** The calibrated nonuniform part controls the leakage problem. [Model](../science/theorem.md#model-and-criterion)

### M09 Weak integrated interaction

**Question.** Which quantity stays small when the background is strong?  
**Target.** Bound the gradient in the interaction picture by its integrated norm and recover the exponential-series bound on higher orders.  
**Prerequisites.** M03, M07–M08. **Connection.** Unitary conjugation preserves this norm even for a strong collective bath. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M10 Fidelity as an orthogonal projection

**Question.** How does a bound on the unwanted amplitude become an infidelity bound?  
**Target.** Compute the overlap of the reduced state with the ideal pure logical–reference state as a projection of the purified output.  
**Prerequisites.** M01, M03. **Connection.** The squared residual norm explains the fourth-order scale. [Preskill bridge](PRESKILL_BRIDGE.md)

### M11 Compression and inertia

**Question.** When can several orthogonal vectors all have the same expectation and zero cross terms?  
**Target.** Separate the eigenspaces above, below, and at a target scalar. Form one normalized vector from a pair of eigenvectors on opposite sides.  
**Prerequisites.** M05. **Connection.** Pairing gives a logical basis even when the susceptibility eigenvalues are distinct. [Scalar compression](../science/theorem.md#scalar-compression-and-the-dimension-formula)

## Construction, bounds, and interpretation

### M12 Where the gradient sends a singlet

**Question.** Which total-spin sectors occur after one component of the gradient acts?  
**Target.** Use the vector transformation rule and the trivial input representation to identify the spin-one sector.  
**Prerequisites.** M06–M08. **Connection.** The one-gradient output is orthogonal to the stored singlet. [Spin reduction](../science/theorem.md#spin-reduction)

### M13 One reduced multiplicity map

**Question.** Why do three unknown gradient components share the same multiplicity action?  
**Target.** Factor each gradient image into a common reduced multiplicity vector and a component-dependent spin-one vector.  
**Prerequisites.** M07, M12. **Connection.** The direction can change during storage without changing which multiplicity image to decode. [Spin reduction](../science/theorem.md#spin-reduction)

### M14 One susceptibility operator

**Question.** How do we turn the full error-product test into a single matrix problem?  
**Target.** Use orthogonality of the Cartesian spin-one basis to compute every pairwise compressed gradient product from the same positive operator.  
**Prerequisites.** M05, M12–M13. **Connection.** Checking one axis becomes sufficient because the operator identity follows from symmetry. [Spin reduction](../science/theorem.md#spin-reduction)

### M15 Flat susceptibility codes

**Question.** What does scalar susceptibility buy the logical state?  
**Target.** Normalize the common reduced gradient map to an isometry on the code when its squared norm is positive. Identify what happens at zero scalar susceptibility.  
**Prerequisites.** M05, M11, M14. **Connection.** The first-order error carries the full logical register to an invertible multiplicity image. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M16 Deterministic decoder

**Question.** What does the receiver do with the original code, the spin-one copy, and the remaining space?  
**Target.** Construct a trace-preserving decoder by assigning an output to each orthogonal subspace.  
**Prerequisites.** M02–M04, M15. **Connection.** The decoder processes every attempt, including residual errors. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M17 Keeping the syndrome separate

**Question.** Why can the decoder discard the spin representation without losing the logical state?  
**Target.** Follow the logical register through the common inverse multiplicity map and identify the discarded representation and syndrome.  
**Prerequisites.** M03, M07, M13, M16. **Connection.** The noisy orientation of the spin-one component ceases to affect the logical output. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M18 One error at an arbitrary time

**Question.** What happens when strong collective dynamics occur before and after the gradient insertion?  
**Target.** Trace the action of both background propagators in a first-order Dyson term and show why the common multiplicity image survives.  
**Prerequisites.** M07, M09, M13, M17. **Connection.** The first-order factorization permits a shared bath and does not require a weak background. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M19 From residual amplitude to quartic infidelity

**Question.** Where does the fourth power enter?  
**Target.** Project the recovered joint state off the ideal logical–reference ray. Use the Dyson norm remainder to bound the projected amplitude.  
**Prerequisites.** M09–M10, M18. **Connection.** Both the zeroth- and first-order terms vanish under this projection. [Recovery proof](../science/theorem.md#sufficiency-and-recovery)

### M20 A static test for impossibility

**Question.** Can a different fixed decoder do better on a nonflat code?  
**Target.** Differentiate the complement of the ideal reference-entangled output under a static axis perturbation. Recover the necessary scalar error products from isometry preservation.  
**Prerequisites.** M05, M10, M14, M19. **Connection.** A requirement over all histories implies a strong constraint from this small static subfamily. [Converse](../science/theorem.md#necessity-for-one-fixed-recovery)

### M21 The exact dimension for any profile

**Question.** What is the largest code a given susceptibility spectrum allows?  
**Target.** Match the eigenspace dimension obstruction to the pairing construction and derive the allowable scalar interval at each rank.  
**Prerequisites.** M11, M15, M20. **Connection.** This characterizes the maximum at degenerate and simple spectra alike. [Scalar compression](../science/theorem.md#scalar-compression-and-the-dimension-formula)

### M22 Why the generic threshold is half the singlet

**Question.** What changes when all susceptibility eigenvalues are distinct?  
**Target.** Evaluate the scalar interval for even and odd singlet dimensions and express the overhead as a difference in logical qubit counts.  
**Prerequisites.** M21. **Connection.** Removing the quadratic term costs at most one logical qubit relative to the full singlet. [Scalar compression](../science/theorem.md#scalar-compression-and-the-dimension-formula)

### M23 Proving generic simplicity

**Question.** Why does a simple spectrum occur beyond the numerical examples?  
**Target.** Follow the induction on the number of spins, including the shift of old weights, the split between the two new spin sectors, and the final discriminant argument.  
**Prerequisites.** M07, M14, M21–M22. **Connection.** A single simple witness for every even register size establishes the generic claim. [Simple spectra](../science/theorem.md#why-simple-spectra-are-generic)

### M24 Why four distinct sites fall short

**Question.** Can the two-dimensional four-spin singlet protect a qubit?  
**Target.** Reduce the susceptibility to the three complementary exchange pairs and test when its traceless part can vanish.  
**Prerequisites.** M14, M20–M21. **Connection.** Distinct coefficients obstruct the full singlet encoding. [Finite examples](../science/theorem.md#four-and-six-spins)

### M25 The six-spin dimension tradeoff

**Question.** How many logical levels survive when a local site field accompanies the ramp?\
**Target.** Construct the ramp qutrit by pairing eigenvalues across its double eigenspace. Then check the two-profile qubit and apply interlacing to the ramp, cross term, and their sum.\
**Prerequisites.** M11, M15–M17, M21, M24. **Connection.** The same six-spin register supports three levels for the ramp and two when both histories must share a decoder. Compare the calibrated result with [profile mismatch and its action bound](../science/operation-and-resources.md#calibration-mismatch). [Ramp qutrit](../science/theorem.md#four-and-six-spins) · [Local-field qubit](../science/two-profile-recovery.md#an-exact-six-spin-qubit)

### M26 Independent fields and the six-spin obstruction

**Question.** Can a single decoder correct all site fields by using fewer syndromes than sites?\
**Target.** Apply the static converse to each site. Reduce the pair products to a scalar Gram matrix. Count its positive modes against the spin-one multiplicity. For a nonconstant null mode, use commutators and Vandermonde inversion to force singlet clusters. Exclude a qubit on each nontrivial even partition of six.\
**Prerequisites.** M05–M07, M12–M20, M24–M25. **Connection.** A smaller syndrome rank also constrains the encoding space. [All-site criterion](../science/arbitrary-local-fields.md#model-and-exact-recovery-criterion) · [Converse](../science/arbitrary-local-fields.md#why-fewer-than-eight-spins-cannot-work)

### M27 Eight spins and a parity constraint

**Question.** How can two four-spin singlet blocks store a qubit while hiding their logical Y labels from all pair products?\
**Target.** Evaluate real-symmetric pair susceptibilities in the logical Y basis. Use even parity to eliminate cross terms and a pair exchange to prove optimality in this architecture. Count six spin-one flags and compare the required discard space with passive and postselected storage.\
**Prerequisites.** M02, M11, M16–M19, M21, M26. **Connection.** The eight-spin minimum is global. The many-block dimension bound is specific to a product of singlet blocks. [Parity code](../science/arbitrary-local-fields.md#an-exact-encoder-at-eight-spins) · [Operations](../science/operation-and-resources.md)

### M28 Extensive action and Pauli weight

**Question.** What replaces the quartic fidelity estimate when total action grows linearly with register size?\
**Target.** Construct the nested Pauli spans of a reference-entangled singlet, check that a collective background preserves them, and derive the exponentially weighted tail bound. Combine the exact code from simultaneous compression with the static Pauli average to recover the order of the rate loss.\
**Prerequisites.** M04–M10, M18–M19, M26–M27. **Connection.** A decoder correcting many insertions needs only the error span. The actual history remains unknown. [Action per spin](../science/action-rate.md) · [Propagation checks](../verification/README.md#extensive-action)

### M29 Packing the restricted errors

**Question.** Why would the full list of Pauli words fail as an independent set of syndrome labels for a singlet?\
**Target.** Exhibit the collective null direction. Orthonormalize maps restricted to the singlet, bound their total output in each spin sector, then compare the two block arrangements in the Gaussian norm estimate. Derive a fixed polar decoder and bound its worst-case failure amplitude.\
**Prerequisites.** M05, M07, M10, M15–M17, M28. **Connection.** Approximate orthogonality for arbitrary superpositions controls histories with a common bath. [Restricted span](../science/sharp.md#a-single-decoder-for-coherent-errors) · [Matrix estimate](../science/sharp.md#gaussian-encoding-and-the-two-block-orders)

### M30 A bath that writes errors

**Question.** How can a memory for coherent Hamiltonian histories also transmit through an independent depolarizing channel?\
**Target.** Remove the path edge labels by prefix products, compute the norm of the charged subpath, and bound packet dispersion. Truncate a random Pauli word below the budget with slack. Separate the two-term rate loss from the interval equality that assumes Mao and Fang’s preprint.\
**Prerequisites.** M09–M10, M20, M28–M29. **Connection.** The same decoder must work for every light word. The available bath and the cost assigned to the full interaction determine the converse. [Path construction](../science/sharp.md#a-shared-bath-can-carry-a-pauli-word) · [Resource accounting](../science/operation-and-resources.md#resources-for-growing-registers) · [Finite verification](../verification/README.md)
