# Recovery, calibration, and resources

This page accounts for the single-profile decoder and its mismatched calibration. The [two-profile recovery](two-profile-recovery.md) includes an exchange-only implementation with a four-spin singlet output when the second profile is a local field. The [all-site decoder](arbitrary-local-fields.md#endpoint-resources-and-interpretation) removes that calibration requirement and accounts for six independent spin-one multiplicity flags in the eight-spin construction.

## A deterministic endpoint operation

Use spin operators $`S_i^a=\sigma_i^a/2`$ and the calibrated gradient $`G_a=\sum_i x_i S_i^a`$, for $`a\in\{x,y,z\}`$. Let $`C`$ be the logical isometry into total spin zero. Its columns are orthonormal and it obeys $`C^\dagger G_aG_b C=\lambda\delta_{ab}I`$. For $`\lambda>0`$, define the four isometries

```math
V_0=C,\qquad V_a=G_aC/\sqrt{\lambda}\quad (a=x,y,z).
```

The four ranges are orthogonal. A recovery to the logical register has Kraus operators $`V_0^\dagger,V_x^\dagger,V_y^\dagger,V_z^\dagger`$, with the orthogonal complement $`Q=I-\sum_{\alpha=0,x,y,z}V_\alpha V_\alpha^\dagger`$ mapped to a fixed logical state $`\lvert 0\rangle`$. In full,

```math
\mathcal R(\rho)=\sum_{\alpha=0,x,y,z}V_\alpha^\dagger\rho V_\alpha
 +\mathrm{Tr}(Q\rho)\,\lvert0\rangle\langle0\rvert .
```

At $`\lambda=0`$ use just $`V_0`$ and its complement, since each $`G_aC`$ vanishes. The sum is trace preserving and all attempts produce an output. Keeping the four labels coherently in an environment is one realization. The three gradient labels transform together as the spin-one representation under a common rotation, their sum is invariant, and the complement is invariant. The channel is consequently independent of the physical spin axis even though it uses the spatial profile. This covariance concerns the channel. A hardware compiler restricted to exchange interactions has additional control constraints.

## Calibration mismatch

Suppose the actual spatial profile is $`x+\delta`$. During the hold, use the actual collective evolution for the interaction picture. Any common shift of $`\delta`$ can be absorbed into that collective evolution. Write $`H_{\rm g}(t)`$ for the remaining actual gradient Hamiltonian and $`\Delta H(t)`$ for the difference from the calibrated gradient term in that same decomposition. Include the amplitudes of all three bath coefficients in these terms. Define

```math
h=\int_0^T\|H_{\rm g}(t)\|\,dt,\qquad
d=\int_0^T\|\Delta H(t)\|\,dt,\qquad
r(h)=e^h-1-h .
```

At zero gradient, the collective evolution and recovery leave the logical state unchanged. The first Dyson term for the calibrated part has this same logical factor because every first-order syndrome is corrected. The unmatched first-order term has operator norm at most $`d`$. The actual Dyson terms of order two and above have aggregate norm at most $`r(h)`$. For every logical input entangled with a reference, the norm of the output dilation orthogonal to the original logical/reference ray is at most $`d+r(h)`$. The infidelity therefore obeys

```math
1-F\le\min\{1,[d+r(h)]^2\}.
```

For $`H_{\rm g}(t)=\sum_a G_a(x+\delta)\otimes B_a(t)`$ before recentering, the error action after absorbing a constant $`c`$ into the collective term satisfies

```math
d\le \frac12\sum_i|\delta_i-c|\,
             \sum_{a=x,y,z}\int_0^T\|B_a(t)\|\,dt .
```

Any $`c`$ is allowed. A median of the $`\delta_i`$ minimizes the displayed coefficient. Quartic infidelity in $`h`$ persists when the unmatched action is $`O(h^2)`$. The bound keeps its meaning at a fixed small calibration error and explicitly quantifies the contribution of that error.

### An exact mismatch example for the six-spin qutrit

Take the nominal ramp $`x_i=i`$ for $`i=0,\ldots,5`$ and the qutrit code containing the two-dimensional eigenspace at $`\lambda=35/12`$. Perturb only site zero by $`\delta`$ and apply a static field along $`z`$. Write $`\theta`$ for the strength times the hold duration. In the nominal $`z`$ syndrome, the first-order logical amplitude from the mismatch is $`\theta\delta A`$ up to a phase, where

```math
A=\lambda^{-1/2}C^\dagger G_z(x)S_0^z C .
```

On the two-dimensional eigenspace, the generalized eigenvalue gap squared of $`C^\dagger G_z(x)S_0^zC`$ is $`841/1980`$. One exact check starts with any rational basis matrix $`Q_0`$ for the kernel of total raising in the three-down-spin basis. Use the lexicographic subsets and the free-column nullspace convention for both nullspaces. With $`D_{SS}=15/2-\sum_{i\in S}i`$, let $`Z`$ span the kernel of $`Q_0^{\mathsf T}(D^2-(35/12)I)Q_0`$ and set $`U=Q_0Z`$. A resulting pair of matrices is

```math
U^{\mathsf T}U=
\begin{pmatrix}12&-60\\-60&960\end{pmatrix},
\qquad
U^{\mathsf T}DS_0^z U=
\begin{pmatrix}-5&-4\\-4&-110\end{pmatrix}.
```

The eigenvalues of the second matrix relative to the first have trace $`-5/6`$ and determinant $`89/1320`$, which give the gap. The reference-entangled qutrit has orthogonal-ray weight in this syndrome equal to $`\theta^2\delta^2\left(\mathrm{Tr}(A^2)/3-(\mathrm{Tr}A/3)^2\right)`$ to leading order. For any scalar $`\xi`$, the squared Hilbert–Schmidt norm of $`A-\xi I`$ bounds the squared norm of its restriction to the two-dimensional block. Minimization over $`\xi`$ bounds the variance below by the block's squared gap divided by six. Including $`\lambda^{-1/2}`$ gives

```math
\liminf_{\theta\to0}\frac{1-F}{\theta^2}
\ \ge\ \frac{841}{34650}\,\delta^2 .
```

This example concerns the decoder compiled for the nominal ramp. It gives a quadratic contribution for any fixed nonzero mismatch at that site, including when each attempt is retained and the remaining syndrome contributions to the infidelity are included.

## Passive and controlled comparisons

For a static field $`\theta G_z`$ with no other dynamics, let $`\rho_L`$ be the logical marginal of a pure logical/reference input. Rotation by $`\pi`$ around a perpendicular axis gives $`P_0G_z^{2j+1}P_0=0`$ for nonnegative integers $`j`$. Accordingly, $`P_0e^{-i\theta G_z}P_0=P_0-\theta^2 M/2+O(\theta^4)`$, with $`M=P_0G_z^2P_0`$ acting on the singlet. To leading order, both leakage out of $`J=0`$ and the entanglement infidelity relative to the unrecovered encoded target are

```math
\theta^2\mathrm{Tr}(\rho_L C^\dagger MC)+O(\theta^4).
```

Among rank-$`k`$ encoders, the smallest worst-case coefficient is the $`k`$th eigenvalue of $`M`$ in increasing order by the min–max principle. Any allowed rank $`k`$ can make its active scalar compression at this same eigenvalue. Thus the active construction can use the best passive leading susceptibility at the matched logical dimension. Postselecting the passive output on $`J=0`$ instead has success probability $`1-\theta^2\mathrm{Tr}(\rho_LC^\dagger MC)+O(\theta^4)`$. With $`\rho=C\rho_LC^\dagger`$, its accepted conditional infidelity is $`\theta^4[\mathrm{Tr}(\rho M^2)-\mathrm{Tr}(\rho M)^2]/4+O(\theta^6)`$. The deterministic guarantee counts those otherwise discarded attempts.

An ideal gap Hamiltonian $`\Delta(I-P_0)`$ under a static gradient $`\epsilon G_z`$ gives leading leakage $`4\epsilon^2\sin^2(\Delta T/2)\mathrm{Tr}(\rho M)/\Delta^2`$. A time-dependent amplitude $`f(t)`$ replaces that coefficient by $`\epsilon^2|\int_0^T e^{i\Delta t}f(t)\,dt|^2\mathrm{Tr}(\rho M)`$. A bounded resonant modulation $`f(t)=\cos(\Delta t)`$ makes the integral grow as $`T/2+O(1/\Delta)`$. Static and bandwidth-restricted gradients can therefore admit favorable gap protection. The SAGE spin qubit physically realizes singlet encoding with always-on exchange and energetic suppression of magnetic-gradient leakage. Its gate error and coherence are evaluated in a device model. The ideal endpoint recovery here addresses arbitrary bounded time histories with one known profile. [Foulk et al., Physical Review Letters 135, 106202 (2025)](https://doi.org/10.1103/j1hn-k5m8)

If $`x_i+x_{n-1-i}`$ is constant for sites indexed from zero, an instantaneous site-reversal pulse halfway through a static fixed-axis hold reverses the sign of the centered gradient. Undoing the pulse at the endpoint gives exact echo cancellation because the two toggled generators commute. The echo benchmark uses a mid-hold addressed operation and a static field. Magnetic-gradient fluctuations have been identified as an important source of error in exchange-only silicon logic, and a single calibrated mode is an idealization of such fluctuations. [Weinstein et al., Nature 615, 817–822 (2023)](https://doi.org/10.1038/s41586-023-05777-3)

## Several complete recovery intervals

The calibration bound composes even when the same bath is retained. Consider $`m`$ hold intervals separated by ideal recovery and, except after the last hold, re-encoding. After each completed recovery, keep all discarded syndromes in a dilation as spectators. Let $`P`$ project onto the original logical/reference ray tensored with the entire then-available environment. For interval $`j`$, its logical-to-logical isometry $`W_j`$ obeys

```math
\|(I-P)W_jP\|\le d_j+r(h_j)
```

because the one-interval amplitude estimate holds for every input bath vector, including bath entanglement with those spectators. The projection $`P`$ uses the corresponding input or output environment at each end of $`W_j`$. If $`a_j`$ is the norm of the component outside the ray after interval $`j`$, isometry and the triangle inequality give $`a_j\le a_{j-1}+d_j+r(h_j)`$. Starting from $`a_0=0`$ yields

```math
1-F_{\text{final}}\le
\min\!\left\{1,\left[\sum_{j=1}^m(d_j+r(h_j))\right]^2\right\}.
```

For equal holds totaling $`T`$ and exact calibration with $`\|H_{\rm g}(t)\|\le g`$, this is at most $`[\tfrac12 g^2T^2 e^{gT/m}/m]^2`$. The estimate assumes ideal endpoint operations with fresh workspace or syndrome discard. Finite gate durations and continued noise during those operations require separate accounting. The bath may carry correlations between all holds. For a fixed mismatch, the leading unmatched action in this bound can accumulate across all intervals.

## Resource accounting

The logical inputs and outputs are $`k`$-level systems. A direct implementation needs $`n`$ spin qubits and $`\lceil\log_2 k\rceil`$ logical qubit slots, which can be reused within the physical register. First compute a basis of the singlet and the eigensystem of $`M`$ from the supplied profile. Select the scalar-compression columns, and construct $`V_\alpha`$ as above. With $`\lambda>0`$, orthogonality gives $`4k\le 2^n`$. Complete the prescribed basis transformation

```math
V_\alpha\lvert j\rangle\ \longmapsto\
\lvert j\rangle_L \lvert \alpha\rangle_{\mathrm{label}}
\lvert 0\cdots 0\rangle_{\mathrm{work}}
```

to an $`n`$-qubit unitary. A projector onto the union of these joint label states can be recorded in one extra qubit and measured. On its support, keep the logical slots and discard the two syndrome qubits and remaining workspace. Off the support, reset the logical slots and prepare the fixed output. Encoding a supplied logical input with clean workspace can use the inverse basis transformation with the zero syndrome. The support bit is a local operation and every measurement outcome yields a decoded state.

This is a gate-model realization with arbitrary pair connectivity and continuous one-qubit rotations. Generic unitary synthesis supplies an $`O(4^n)`$ gate upper bound for each compiled endpoint, and reversible checking of the labelled support uses only a polynomial additional cost. The synthesis bound counts endpoint gates. The implementation also requires profile calibration, classical eigensystem computation, workspace, and syndrome discard. The experimental cost of obtaining the profile depends on the device and is outside the gate bound. No rate or depth advantage under exchange-only geometry follows from this generic cost. For one operation implemented within half-diamond error $`\eta`$ on the relevant full channel, the infidelity bound incurs at most an additional $`\eta`$. Applying such a gate-error bound through many intervals with a retained bath requires the bound to cover the joint register–bath map during the endpoint, or an explicit spectator-bath implementation premise. [Shende, Bullock, and Markov, IEEE Transactions on Computer-Aided Design 25, 1000–1010 (2006)](https://arxiv.org/abs/quant-ph/0406176)

If the mismatch is known to lie in one supplied local-field mode, [compile both profile syndromes](two-profile-recovery.md#joint-susceptibility-and-fixed-recovery) to recover quartic behavior at the smaller logical dimension. Markovian limits of unbounded noise, faulty reset, and native exchange pulse counts require separate resource and error analysis.

## Resources for growing registers

The [action-density bound](action-rate.md) counts storage spins and the integrated norm of the total local perturbation. It assumes no interventions during storage, no extra protected logical carrier, no shared random key and no access to the bath. The bath dimension and the strength of collective background dynamics are unrestricted under the specified multiplicity condition. This permits the [path construction](sharp.md#a-shared-bath-can-carry-a-pauli-word), whose bath has $`w+8\lceil\sqrt n\rceil+1`$ levels for a weight-$`w`$ word. The operator norm of the full hopping perturbation is at most one even though the sum of individual edge norms grows like $`w/2`$. Changing the cost to the latter sum would invalidate that converse.

To use the [approximate decoder](sharp.md#a-single-decoder-for-coherent-errors), precompute a singlet basis, a basis of the restricted error span and a normalized encoder passing the Gram test. The random matrix proves that such a choice exists at each sufficiently large size. Once chosen, the same encoder and decoder serve every admissible history. The polar inverse has $`kL`$ orthonormal input directions with $`L`$ syndrome labels, so $`kL\le 2^n`$. A projective split between that range and its complement, an inverse isometry on the range and a fixed replacement state on the complement realize the channel. Discarding the syndrome and the branch flag retains every trial. The range test and basis changes can be large joint operations. The six- and eight-spin exchange-only workspace counts do not extend to this realization.

For a perturbed implementation, suppose the encoding and decoding each differ from their ideals by at most $`\eta_n`$ in half-diamond distance, including any bath they can affect. By contraction and a triangle inequality, add at most $`2\eta_n`$ to the memory infidelity. Vanishing endpoint errors preserve reliability. To retain exponential accuracy by this estimate one needs exponentially small endpoint errors as well.
