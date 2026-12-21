# Related work

## Exact and perturbative quantum error correction

[Knill and Laflamme](https://doi.org/10.1103/PhysRevA.55.900) characterize exact correction by scalar compressions of pairwise error products. [Bény](https://doi.org/10.1103/PhysRevLett.107.080501) applies that principle to leading perturbative terms. Those results supply the correction framework used here. The [model-specific proof](../science/theorem.md) shows why arbitrary collective evolution around the gradient insertion leaves the same single spin-one multiplicity map and proves the operational converse for one fixed recovery.

[Choi, Kribs and Życzkowski](https://arxiv.org/abs/math/0511278) determine the rank-dependent numerical range of a Hermitian matrix. The compression interval follows from their result. The spin problem supplies the susceptibility matrix, its generic simplicity, and the connection between its ordered eigenvalues and a deterministic endpoint-memory optimum.

[Li and Poon](https://arxiv.org/abs/0812.4772) give the joint compression formulation for quantum codes. [Li, Poon and Sze](https://arxiv.org/abs/0706.1540) show that the rank-two numerical range of a complex matrix is nonempty from dimension four. Applied to the calibrated ramp square plus the imaginary unit times the local-field cross term, this gives existence of a joint qubit in the five-dimensional singlet. The [two-profile result](../science/two-profile-recovery.md) computes the exact encoder and the rank-three obstruction for the physical spin profiles.

## Passive and active spin protection

[Weinstein et al.](https://doi.org/10.1038/s41586-023-05777-3) demonstrate exchange-only encoded spin logic in silicon and identify magnetic gradients among the dominant device error sources. Their device motivates the profile model. Several independent gradients can be relevant experimentally.

[Foulk et al.](https://doi.org/10.1103/j1hn-k5m8) use a four-spin singlet and always-on exchange to energetically suppress magnetic-gradient leakage. Their singlet selection rule also removes direct first-order in-code action. This project lets the leakage occur and uses a calibrated spatial profile to reverse its first-order syndrome. The [operational comparison](../science/operation-and-resources.md) specifies the cost of the endpoint recovery and the time and bandwidth regimes in which gap and echo protocols are relevant.

[The SAGE follow-up](https://arxiv.org/abs/2604.15419) studies charge noise, ramps, and refocusing in an always-on exchange device. In the two-profile storage result, exchange is needed only at the endpoint of the exchange-only construction and the two spin-one labels carry the first-order gradient syndrome. This construction uses the independent spin-multiplicity control theorem of [Kempe, Bacon, Lidar and Whaley](https://arxiv.org/abs/quant-ph/0004064).

[Lidar, Bacon and Whaley](https://doi.org/10.1103/PhysRevLett.82.4556) concatenate a decoherence-free subspace with a quantum error-correcting code to handle independent perturbations. [Bacon, Lidar and Whaley](https://doi.org/10.1103/PhysRevA.60.1944) analyze passive robustness to symmetry-breaking perturbations. Here the known spatial mode lets a single active recovery operate on the spin-zero and spin-one multiplicities. Its leading improvement concerns infidelity as a function of weak gradient strength for a fixed interval and retains all trials.

## Independent local fields

The [all-site theorem](../science/arbitrary-local-fields.md) uses the full single-site Pauli error space and the same Knill–Laflamme and perturbative fidelity framework. The older [Lidar–Bacon–Whaley construction, PRL 82, 4556 (1999)](https://arxiv.org/abs/quant-ph/9809081) concatenates a four-spin decoherence-free qubit with the perfect five-qubit error-correcting code; the resulting 20-spin encoder corrects arbitrary errors acting within, or leaking out of, a four-spin block at the specified order. The narrower single-site physical error family here lets the code compress the real-symmetric pair products of the four-spin singlet directly using logical-Y parity. The eight-spin minimum is for the singlet and fixed-decoder contract, not a replacement for that broader block-error correction or a lower bound on unrestricted quantum codes.

Foulk and coauthors' SAGE model uses always-on exchange to energetically suppress leakage from a four-spin singlet. The endpoint result allows that leakage to occur under arbitrary bounded local fields and corrects to first order without control during the hold. [Hwang, Lee, Ahn and Hwang, *Efficient schemes for reducing imperfect collective decoherences*](https://arxiv.org/abs/quant-ph/0008050) combine a two-spin phase-noise DFS with Zeno interventions and phase-error codes. Their restricted phase-noise model with storage-time operations is not the independent-vector-field endpoint problem. The single-site error-product reduction and real singlet basis are inherited ingredients; the new conclusions are the degenerate-syndrome converse for six spins, the explicit eight-spin encoder, and the sharp dimension of the four-spin product-block architecture.

## Related memory models

[Inhomogeneous-Collective-Memory](https://github.com/GoGoKo699/Inhomogeneous-Collective-Memory/tree/2d0f3062e792e3fc883711672672a4a1ade3b77f) obtains a size–rate–time law for two specified Markovian weighted collective jumps using coefficient binning, singlet blocks, keyed Pauli randomization and outer correction. The present problem is finite register storage with bounded vector and shared-bath histories, sharp deterministic dimensions for calibrated profiles, and an eight-spin minimum when there is no spatial calibration. Its bound is stated in integrated Hamiltonian strength. [Reference-Free-Erasure-Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/tree/8319f38cc0e6a18e9b390dd3fec11fff932e5013) also uses singlets but studies flagged loss locations and erasure recovery.

The [bibliography](references.bib) collects the central sources. The [Preskill bridge](../learning/PRESKILL_BRIDGE.md) gives the educational route.
