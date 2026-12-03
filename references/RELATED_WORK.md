# Related work

## Exact and perturbative quantum error correction

[Knill and Laflamme](https://doi.org/10.1103/PhysRevA.55.900) characterize exact correction by scalar compressions of pairwise error products. [Bény](https://doi.org/10.1103/PhysRevLett.107.080501) applies that principle to leading perturbative terms. Those results supply the correction framework used here. The [model-specific proof](../science/theorem.md) shows why arbitrary collective evolution around the gradient insertion leaves the same single spin-one multiplicity map and proves the operational converse for one fixed recovery.

[Choi, Kribs and Życzkowski](https://arxiv.org/abs/math/0511278) determine the rank-dependent numerical range of a Hermitian matrix. The compression interval follows from their result. The spin problem supplies the susceptibility matrix, its generic simplicity, and the connection between its ordered eigenvalues and a deterministic endpoint-memory optimum.

## Passive and active spin protection

[Weinstein et al.](https://doi.org/10.1038/s41586-023-05777-3) demonstrate exchange-only encoded spin logic in silicon and identify magnetic gradients among the dominant device error sources. Their device motivates the profile model. Several independent gradients can be relevant experimentally.

[Foulk et al.](https://doi.org/10.1103/j1hn-k5m8) use a four-spin singlet and always-on exchange to energetically suppress magnetic-gradient leakage. Their singlet selection rule also removes direct first-order in-code action. This project lets the leakage occur and uses a calibrated spatial profile to reverse its first-order syndrome. The [operational comparison](../science/operation-and-resources.md) specifies the cost of the endpoint recovery and the time and bandwidth regimes in which gap and echo protocols are relevant.

[Lidar, Bacon and Whaley](https://doi.org/10.1103/PhysRevLett.82.4556) concatenate a decoherence-free subspace with a quantum error-correcting code to handle independent perturbations. [Bacon, Lidar and Whaley](https://doi.org/10.1103/PhysRevA.60.1944) analyze passive robustness to symmetry-breaking perturbations. Here the known spatial mode lets a single active recovery operate on the spin-zero and spin-one multiplicities. Its leading improvement concerns infidelity as a function of weak gradient strength for a fixed interval and retains all trials.

## Related memory models

[Inhomogeneous-Collective-Memory](https://github.com/GoGoKo699/Inhomogeneous-Collective-Memory/tree/2d0f3062e792e3fc883711672672a4a1ade3b77f) obtains a size–rate–time law for two specified Markovian weighted collective jumps using coefficient binning, singlet blocks, keyed Pauli randomization and outer correction. The present problem is finite register storage with a single known spatial profile, arbitrary bounded vector and shared bath history, and a sharp deterministic dimension for canceling the leading gradient error. Its bound is stated in integrated Hamiltonian strength. [Reference-Free-Erasure-Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/tree/8319f38cc0e6a18e9b390dd3fec11fff932e5013) also uses singlets but studies flagged loss locations and erasure recovery.

The [bibliography](references.bib) collects the central sources. The [Preskill bridge](../learning/PRESKILL_BRIDGE.md) gives the educational route.
