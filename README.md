# Spin Gradient Error Correction

**How much quantum information can a spin singlet retain when an unknown magnetic gradient drives it out of the singlet sector?** When the gradient has one known spatial profile, a fixed endpoint recovery corrects its entire first-order error space. The uniform field and the vector and bath history of the gradient may vary throughout storage.

For $`n`$ even, let $`D`$ be the dimension of the total-spin-zero sector and let $`\lambda_1\le \cdots\le\lambda_D`$ be the eigenvalues of the gradient susceptibility $`M=P_0G_z^2P_0`$ on that sector. A $`k`$-dimensional code can remove quadratic worst-case entanglement infidelity exactly when

```math
\lambda_k \le \lambda_{D-k+1}.
```

For generic profiles the spectrum is simple, and the largest dimension is $`\lceil D/2\rceil`$. The recovery is deterministic and uses one endpoint operation, with no control during storage. If $`h`$ is the integrated operator norm of the gradient interaction, the worst-case infidelity with an arbitrary reference is at most $`(\exp(h)-1-h)^2`$.

| Register | Result for singlet encodings |
|---|---|
| Four spins at four distinct positions | The two-dimensional singlet sector cannot encode a correctable qubit for this gradient model. |
| Six spins at equally spaced positions | An explicit logical qutrit has scalar susceptibility $`35/12`$ in the stated spin normalization. |

## Read the science

- [Exact coding frontier and proof](science/theorem.md) defines the bath model, constructs the recovery, proves optimality, and works out the four- and six-spin cases.
- [Static gradient frontier](science/static-frontier.md) gives the exact residual quadratic coefficient when the logical dimension exceeds the quartic-correction threshold.
- [Recovery, calibration and resource costs](science/operation-and-resources.md) compares passive storage, filtering, gap protection and echo, and accounts for ideal endpoint gates and imperfect profiles.
- [Related work](references/RELATED_WORK.md) traces the inherited error-correction and numerical-range results and compares the physical mechanisms.

## Learn the project

The [Preskill bridge](learning/PRESKILL_BRIDGE.md) connects Chapter 7 of John Preskill's Caltech quantum computation notes to the model and derivations. The [30-milestone map](learning/MILESTONES.md) leads from collective spin and quantum error correction to the dimension frontier and its operational consequences. The [reading guide](llms.txt) maps scientific questions to their source files.

## Reproduce the finite checks

```bash
python3 verification/verify_spin_gradient.py
```

The [verification guide](verification/README.md) specifies NumPy and the expected checks. The suite reproduces the exact small-register spectra and checks a fixed recovery against a static gradient and a time-dependent shared qubit bath.

The theorem assumes one calibrated spatial mode, a bounded Hamiltonian gradient, singlet encodings and ideal endpoint operations. The resource analysis gives a general compilation route. Exchange-only depth, white-noise models and protection against several independent spatial modes require additional arguments.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
