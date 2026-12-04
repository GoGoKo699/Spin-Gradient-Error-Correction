# Verify the spin-gradient memory

From the repository root, run the verifier with Python 3 and NumPy.

```sh
python3 verification/verify_spin_gradient.py
```

The exact calculations use Python's rational arithmetic. They form the kernel of total spin raising in the zero-magnetization sector, restrict the squared gradient to that singlet space, and compute its characteristic polynomial from traces. For profiles $`(0,\ldots,n-1)`$, the checks recover a nonscalar two-dimensional susceptibility at four spins and a double eigenvalue of $`35/12`$ at six spins.

The finite recovery tests use NumPy. They combine the two $`35/12`$ eigendirections with a vector that mixes the lowest and highest eigendirections. The verifier checks that this qutrit and its three normalized gradient syndrome copies form four mutually orthogonal isometries. The recovery decodes all four copies and outputs a fixed logical state on the complementary subspace. Every physical output is included in the entanglement fidelity.

Two unitary simulations exercise the same qutrit recovery. A static $`z`$ gradient gives about $`2.92 \times 10^{-4}`$ passive entanglement infidelity and $`3.55 \times 10^{-8}`$ recovered infidelity at angle $`0.01`$. A second simulation uses two noncommuting collective and gradient couplings to a shared qubit bath and a qutrit input entangled with a reference. The checks compare recovered infidelity with the uniform analytic upper bound and test its quartic scaling in both cases.

A separate rank-four static test uses a tilted gradient axis and an input entangled with a reference on the two extremal susceptibility directions. At angle $`0.0025`$, the recovered infidelity divided by the squared angle is $`0.28407492`$, close to the leading coefficient $`0.28406115`$ from the [static frontier](../science/static-frontier.md).

The [two-profile extension](../science/two-profile-recovery.md) adds exact checks of the six-spin qubit's Gram matrix, the rank-three determinant obstruction, the two inertia tests used in its quadratic error floor, and the finite-field certificate for the generic dimension. The same command checks a six-syndrome decoder against a three-interval history with ramp and local fields coupled to noncommuting operators on one qubit bath. The fidelity includes every output, including the decoder's failure branch. At strength $`0.01`$ the recovered infidelity is about $`2.62\times10^{-9}`$, within the proved bound and consistent with quartic scaling under further strength reduction.

The dimension and worst-case error bounds follow from the [single-profile theorem](../science/theorem.md) and the [two-profile proof](../science/two-profile-recovery.md).
