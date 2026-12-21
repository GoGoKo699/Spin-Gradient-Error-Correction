# Spin Gradient Error Correction

**How much quantum information can a spin singlet retain when a magnetic gradient drives it out of the singlet sector?** On six equally spaced spins, a fixed endpoint decoder protects a qutrit from a calibrated ramp. If an independent field can also fluctuate at one site, exactly two logical levels can be protected. When the spatial field is instead completely unknown, **eight spins are necessary and sufficient** for a protected singlet qubit. One parity constraint across four-spin singlet blocks realizes a scalable code. All these results allow bounded vector and shared-bath histories and count every recovery attempt.

## No spatial calibration

For independently varying local vector fields at all sites, one fixed endpoint recovery can protect a logical singlet qubit to first order if and only if the register has at least eight spin-half particles (among even register sizes). The [eight-spin theorem](science/arbitrary-local-fields.md) gives the converse and an explicit encoder: use two four-spin singlet blocks with real singlet bases, and encode the logical basis in the two products of equal logical Y eigenstates. The same construction on $`m`$ blocks protects $`2^{m-1}`$ levels in $`4m`$ spins, the exact optimum within this block architecture. The global singlet optimum for larger registers remains open.

| Available spatial information | Protected singlet register |
|---|---|
| One calibrated ramp on six equally spaced spins | Three logical levels |
| Ramp and independent field at one site on those six spins | Two logical levels |
| Arbitrary independent fields on all six spins | No logical qubit |
| Arbitrary independent fields on all eight spins | At least two logical levels, attained explicitly |

In the all-site model the worst-case reference-entangled infidelity is at most $`(e^h-1-h)^2`$, with $`h`$ the integrated interaction norm and ideal fixed endpoint operations. No control during storage is needed.

## One calibrated spatial profile

For $`n`$ even, let $`D`$ be the dimension of the total-spin-zero sector and let $`\lambda_1\le \cdots\le\lambda_D`$ be the eigenvalues of the gradient susceptibility $`M=P_0G_z^2P_0`$ on that sector. A $`k`$-dimensional code can remove quadratic worst-case entanglement infidelity exactly when

```math
\lambda_k \le \lambda_{D-k+1}.
```

For generic profiles the spectrum is simple, and the largest dimension is $`\lceil D/2\rceil`$. The recovery is deterministic and uses one endpoint operation, with no control during storage. If $`h`$ is the integrated operator norm of the gradient interaction, the worst-case infidelity with an arbitrary reference is at most $`(\exp(h)-1-h)^2`$.

| Register | Result for singlet encodings |
|---|---|
| Four spins at four distinct positions | The two-dimensional singlet sector cannot encode a correctable qubit for this gradient model. |
| Six spins at equally spaced positions | An explicit logical qutrit has scalar susceptibility $`35/12`$ in the stated spin normalization. |

## Ramp with a fluctuating local field

The recovery must compress the two susceptibilities and their cross term together. The [two-profile result](science/two-profile-recovery.md) gives an exact six-spin qubit and a quantitative obstruction to any qutrit decoder under two static test fields. The qubit retains the same quartic bound in the integrated strength of the full interaction. Its two spin-one syndromes can be carried by four discarded spins in an exchange-only endpoint with one fresh singlet pair.

## Read the science

- [Arbitrary local fields and minimal register](science/arbitrary-local-fields.md) gives the eight-spin threshold, the optimal block parity code, and the decoder resources.
- [Exact coding frontier and proof](science/theorem.md) defines the bath model, constructs the recovery, proves optimality, and works out the four- and six-spin cases.
- [Joint recovery and the local-field threshold](science/two-profile-recovery.md) gives the Gram condition, exact encoder, qutrit error floor, and exchange-only output construction.
- [Static gradient frontier](science/static-frontier.md) gives the exact residual quadratic coefficient when the logical dimension exceeds the quartic-correction threshold.
- [Recovery, calibration and resource costs](science/operation-and-resources.md) compares passive storage, filtering, gap protection and echo, and accounts for ideal endpoint gates and imperfect profiles.
- [Related work](references/RELATED_WORK.md) traces the inherited error-correction and numerical-range results and compares the physical mechanisms.

## Learn the project

The [Preskill bridge](learning/PRESKILL_BRIDGE.md) connects Chapter 7 of John Preskill's Caltech quantum computation notes to the model and derivations. The [30-milestone map](learning/MILESTONES.md) leads from collective spin and quantum error correction to the calibrated dimension frontier, the eight-spin threshold without calibration, and their operational consequences. The [reading guide](llms.txt) maps scientific questions to their source files.

## Reproduce the finite checks

```bash
python3 verification/verify_spin_gradient.py
python3 verification/verify_arbitrary_fields.py
```

The [verification guide](verification/README.md) specifies NumPy and the expected checks. The suites reproduce the exact small-register certificates, check the eight-spin and twelve-spin parity codes, and exercise fixed recoveries against static gradients and noncommuting shared-bath histories.

The results assume bounded Hamiltonian perturbations, singlet encodings, background evolution preserving spin multiplicities, and ideal endpoint operations. The calibrated results use supplied profiles; the all-site result removes spatial calibration, not the weak-interaction condition. The block-architecture dimension does not determine the unrestricted global eight-spin optimum. Exchange pulse counts and Markovian white-noise limits remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
