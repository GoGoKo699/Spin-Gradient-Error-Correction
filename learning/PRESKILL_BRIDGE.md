# From quantum error correction to spin-gradient memory

The educational anchor is John Preskill's Caltech [Quantum Computation lecture notes, Chapter 7, *Quantum Error Correction*](https://www.preskill.caltech.edu/ph229/notes/chap7.pdf). The section and equation numbers below refer to the author's posted PDF. The [30 milestones](MILESTONES.md) connect these readings to the project's arguments.

| Read in Preskill | Carry into this project | Use in the map |
| --- | --- | --- |
| §7.1, *A Quantum Error-Correcting Code* | An encoder hides logical amplitudes in a physical subspace. Syndrome extraction acquires information about the error while preserving those amplitudes. | M01–M03 |
| §7.2, *Criteria for Quantum Error Correction*, through Eq. (7.19) | The product of two error operators, compressed to the code, must be a scalar on the logical register. The environment may retain syndrome information. | M03–M05, M13–M15, M26–M28 |
| §7.2, recovery around Eqs. (7.31)–(7.33) | Diagonalizing the scalar error Gram matrix gives orthogonal syndromes. An isometry then separates the recovered logical state from the discarded syndrome. | M15–M17, M25–M29 |
| §7.3.3, *Error detection* | A projection can report leakage by recognizing the complement of the code. A recovery additionally returns a logical state on the leaked branch. | M02, M27 |
| §7.4.1, *Fidelity bound*, through Eq. (7.58) | Project the joint output off the ideal logical state and square the residual norm. The same argument includes an untouched logical reference. | M10, M18–M20 |

## Translate the objects

Preskill writes the code using physical basis vectors $`|\bar i\rangle`$, which are the columns of the encoding isometry $`C`$ here. His correctable errors $`E_a`$ correspond to the identity and the three components of the spatially weighted spin, $`G_x,G_y,G_z`$. For this family the error products restricted to the singlet are a diagonal matrix of operators, with each vector entry equal to $`M=P_0G_z^2P_0`$. Requiring the gradient syndromes to preserve the logical state reduces to $`C^\dagger M C=\lambda I`$.

The discarded ancilla in Preskill's coherent recovery becomes the syndrome register here. The recovery transfers the spin-one representation to this register, while using the spin-one multiplicity to decode the logical state. The bath and the syndrome may remain correlated after recovery.

For two spatial profiles, index the errors by both profile and Cartesian component. Spin symmetry still makes the Cartesian components orthogonal. The remaining profile Gram matrix includes a cross term. Diagonalize its scalar compression in the logical code to pick the corrected profile syndromes, following Preskill around Eq. (7.32). For the [ramp and local field](../science/two-profile-recovery.md), the local-field square is scalar throughout the singlet. The ramp square and cross term then decide whether one decoder protects the whole code.

When calibration is not supplied, use the single-site vector operators as the spanning error set. Each site's spin-one multiplicity map supplies one entry of the scalar Gram matrix. Preskill's syndrome orthogonalization still applies, but now the number of positive Gram eigenvalues determines how many independent spin-one copies the receiver must distinguish. The all-site theorem exploits a possible null mode of this Gram matrix: instead of treating degeneracy as free space, it shows that the code must be a singlet on each equal-weight cluster. For the attaining block encoder, the logical Y eigenbasis makes the two sign-label expectations equal for every real-symmetric pair susceptibility; parity sends its nonscalar part entirely outside the encoded space.

## What the project supplies

The [proof](../science/theorem.md) supplies the angular-momentum decomposition, the vector selection rule, and the shared reduced multiplicity map. Those steps explain why one calibrated profile determines a common recovery for three unknown gradient components, even when the bath applies strong collective evolution during storage. Read the scalar compression proof for the exact dimension formula and the finite examples for its implications at four and six spins.

To connect the fidelity argument with the dynamics, write the joint output as a zeroth-order term, a first-order term, and a remainder. Recovery puts the first two along the ideal logical–reference ray. The integrated operator norm bounds the remaining amplitude at second order. Squaring that norm bounds entanglement infidelity at fourth order. The [numerical verification](../verification/README.md) exercises this reasoning with a static gradient and a shared bath with noncommuting terms.

## Study independently

Read §7.2 first if the error-product condition is unfamiliar. Work through M06–M14 to see how total spin makes the condition easier to evaluate. Compare the recovery and its converse in M15–M20, then use M21–M25 to reconstruct both six-spin encoders and the rank-three obstruction. In M26–M28 derive the all-site Gram criterion, the six-spin impossibility, and the eight-spin parity construction. The last two milestones compare endpoint costs, the different calibration contracts, and finite verification.
