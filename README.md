# Spin Gradient Error Correction

**How much quantum information can a spin singlet retain when magnetic fields drive it out of the singlet sector?** At an integrated perturbation of $`0.01`$ per spin, a large register can store **0.90 logical qubits per spin** with exponentially small worst-case infidelity. One fixed recovery runs after storage. Local fields can fluctuate independently and interact through a shared bath. The decoder needs no spatial calibration or error locations.

## How much memory survives as the register grows?

Let $`h`$ be the time integral of the operator norm of the full perturbation. For $`n`$ spins, allow every history with $`h\le\alpha n`$, including strong collective dynamics acting trivially on spin multiplicities. The rate $`R(\alpha)`$ is the supremum of the reliable logical qubits per storage spin as even $`n`$ grows. With $`H_2`$ the binary entropy, the [rate theorem](science/sharp.md) gives

```math
\begin{aligned}
R(\alpha)&=1-H_2(\alpha)-\alpha\log_2 3\\
&\quad+O(\alpha^2\log(1/\alpha))
\end{aligned}
```

as $`\alpha`$ tends to zero. For $`0\lt \alpha\lt 0.1`$, every rate strictly below $`1-H_2(\alpha)-\alpha\log_2 3`$ is achievable with exponentially small error. **Conditional on [Mao and Fang, v2, Corollary 1.3](https://arxiv.org/pdf/2612.20522v2#page=3)**, that lower bound is the exact supremum up to their threshold $`0.04317166\ldots`$. The expansion and the achievable rates hold independently of that preprint.

The encoder selects a subspace of the singlet where different logical states remain distinguishable after low-weight Pauli errors. The decoder separates the logical state from the syndrome, even for coherent error superpositions. An [interaction bound](science/action-rate.md#how-far-the-perturbation-can-move-the-state) controls the remaining amplitude. For the converse a [shared bath](science/sharp.md#a-shared-bath-can-carry-a-pauli-word) can implement long Pauli strings, forcing the memory to handle a depolarizing channel. The construction assumes ideal endpoints and gives no efficient gate count.

## How small can an uncalibrated register be?

For independently varying local vector fields at all sites, one fixed endpoint recovery can protect a logical singlet qubit to first order if and only if the register has at least eight spin-half particles (among even register sizes). The [eight-spin theorem](science/arbitrary-local-fields.md) gives the converse and an explicit encoder. Use two four-spin singlet blocks with real singlet bases, and encode the logical basis in the two products of equal logical Y eigenstates. The same construction on $`m`$ blocks protects $`2^{m-1}`$ levels in $`4m`$ spins, the exact optimum within this block architecture. The largest logical dimension for exact first-order correction in the full singlet remains open from eight spins onward.

| Available spatial information | Protected singlet register |
|---|---|
| One calibrated ramp on six equally spaced spins | Three logical levels |
| Ramp and independent field at one site on those six spins | Two logical levels |
| Arbitrary independent fields on all six spins | No logical qubit |
| Arbitrary independent fields on all eight spins | At least two logical levels, attained explicitly |

For this parity code the worst-case reference-entangled infidelity is at most $`(e^h-1-h)^2`$, with $`h`$ the integrated interaction norm and ideal fixed endpoint operations. No control during storage is needed.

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

- [Action per spin](science/action-rate.md) defines the asymptotic memory, bounds propagation across Pauli weights and proves the rate-loss order.
- [Sharp rate bounds](science/sharp.md) gives the singlet encoder, polar decoder, bath construction and conditional exact interval.
- [Arbitrary local fields and minimal register](science/arbitrary-local-fields.md) gives the eight-spin threshold, the optimal block parity code, and the decoder resources.
- [Exact coding frontier and proof](science/theorem.md) defines the bath model, constructs the recovery, proves optimality, and works out the four- and six-spin cases.
- [Joint recovery and the local-field threshold](science/two-profile-recovery.md) gives the Gram condition, exact encoder, qutrit error floor, and exchange-only output construction.
- [Static gradient frontier](science/static-frontier.md) gives the exact residual quadratic coefficient when the logical dimension exceeds the quartic-correction threshold.
- [Recovery, calibration and resource costs](science/operation-and-resources.md) compares passive storage, filtering, gap protection and echo, and accounts for ideal endpoint gates and imperfect profiles.
- [Related work](references/RELATED_WORK.md) traces the inherited error-correction and numerical-range results and compares the physical mechanisms.

## Learn the project

The [Preskill bridge](learning/PRESKILL_BRIDGE.md) connects Chapter 7 of John Preskill's Caltech quantum computation notes to the model and derivations. The [30-milestone map](learning/MILESTONES.md) leads from collective spin and quantum error correction to the calibrated dimension frontier, the eight-spin threshold without calibration, and the storage rate under extensive perturbations. The [reading guide](llms.txt) maps scientific questions to their source files.

## Reproduce the finite checks

```bash
python3 verification/verify_spin_gradient.py
python3 verification/verify_arbitrary_fields.py
python3 verification/verify_action_rate.py
python3 verification/verify_sharp.py
```

The [verification guide](verification/README.md) specifies NumPy and the expected checks. The suites reproduce the exact small-register certificates, check the eight-spin and twelve-spin parity codes, and exercise fixed recoveries against static gradients and noncommuting shared-bath histories. The rate checks test the propagation bound, both matrix block orders, the restricted error span and the traveling bath packet.

The results assume bounded Hamiltonian perturbations, singlet encodings, background evolution preserving spin multiplicities, and ideal endpoint operations. The calibrated results use supplied profiles. The finite-register quartic guarantee concerns small total action. The rate theorem instead fixes a budget per spin and permits approximate recovery. Exchange pulse counts and Markovian white-noise limits remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
