# Verify the spin-gradient memory

From the repository root, run the verifier with Python 3 and NumPy.

```sh
python3 verification/verify_spin_gradient.py
```

The exact calculations use Python's rational arithmetic. They form the kernel of total spin raising in the zero-magnetization sector, restrict the squared gradient to that singlet space, and compute its characteristic polynomial from traces. For profiles $`(0,\ldots,n-1)`$, the checks recover a nonscalar two-dimensional susceptibility at four spins and a double eigenvalue of $`35/12`$ at six spins.

The finite recovery tests use NumPy. They combine the two $`35/12`$ eigendirections with a vector that mixes the lowest and highest eigendirections. The verifier checks that this qutrit and its three normalized gradient syndrome copies form four mutually orthogonal isometries. The recovery decodes all four copies and outputs a fixed logical state on the complementary subspace. Every physical output is included in the entanglement fidelity.

Two unitary simulations exercise the same qutrit recovery. A static $`z`$ gradient gives about $`2.92 \times 10^{-4}`$ passive entanglement infidelity and $`3.55 \times 10^{-8}`$ recovered infidelity at angle $`0.01`$. A second simulation uses two noncommuting collective and gradient couplings to a shared qubit bath and a qutrit input entangled with a reference. The checks compare recovered infidelity with the uniform analytic upper bound and test its quartic scaling in both cases.

A separate rank-four static test uses a tilted gradient axis and an input entangled with a reference on the two extremal susceptibility directions. At angle $`0.0025`$, the recovered infidelity divided by the squared angle is $`0.28407492`$, close to the leading coefficient $`0.28406115`$ from the [static frontier](../science/static-frontier.md).

The scripts check these finite examples. The dimension and worst-case error bounds follow from the [theorem and proof](../science/theorem.md).
