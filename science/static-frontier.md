# Sharp quadratic error frontier for a static gradient

The [dimension theorem](theorem.md) determines when a singlet encoding can cancel the quadratic term in entanglement infidelity. A static field also gives an exact value for that term when the encoding uses a larger part of the singlet space.

Let $`C:\mathbb C^k\to P_0\mathcal H_S`$ be a singlet encoding, $`M=P_0 G_z^2P_0|_{P_0\mathcal H_S}`$ the susceptibility operator, and $`K=C^\dagger MC`$ its compression. The storage unitary is $`\exp(-i\theta G_{\mathbf a})`$, where $`G_{\mathbf a}=\sum_a \mathbf a_aG_a`$ for an unknown unit axis $`\mathbf a`$. The profile defining the $`G_a`$ is supplied. One fixed deterministic recovery must decode exactly at $`\theta=0`$ and be used for all axes and amplitudes. Entanglement fidelity $`F_{\rm e}`$ is the overlap with the original pure logical–reference input. We optimize the coefficient of $`\theta^2`$ in the worst-case infidelity, with the supremum over all logical–reference inputs and axes.

## Optimal recovery for a given code

Write $`a_-= \lambda_{\min}(K)`$ and $`a_+= \lambda_{\max}(K)`$. The least possible worst-case quadratic coefficient for this code is

```math
q(C)=\frac14\bigl(\sqrt{a_+}-\sqrt{a_-}\bigr)^2.
```

To see the converse, let $`W`$ be the isometry of any fixed recovery that is exact at zero strength. Write $`|\psi\rangle_{LR}`$ for a purified input with marginal $`\rho`$. The quadratic coefficient for an axis $`\mathbf a`$ is the squared norm of the component of $`(WG_{\mathbf a}C\otimes I_R)|\psi\rangle`$ orthogonal to $`|\psi\rangle_{LR}`$ on the logical and reference registers. This follows by expanding the unitary and using the zero-noise decoder identity. The expansion is uniform in the unit axis and the purified input because the register is finite and the gradient generators have bounded norm. The full squared norm of this derivative vector is $`\mathrm{tr}(\rho K)`$ by the spin reduction.

For $`a_- \lt a_+`$, choose distinct extremal eigenvectors $`|-\rangle,|+\rangle`$ of $`K`$ and let $`\rho`$ be their equal mixture. The projection onto the input ray has environment amplitude

```math
\frac12\sum_{s\in\{-,+\}}
(\langle s|_L\otimes I)\,WG_{\mathbf a}C|s\rangle .
```

The two terms have norms at most $`\sqrt{a_-}`$ and $`\sqrt{a_+}`$ before the factor of $`1/2`$, since $`W`$ is an isometry. Subtracting the squared triangle-inequality bound from $`(a_-+a_+)/2`$ gives $`q(C)`$. If $`a_-=a_+`$, including rank one, the lower bound is zero.

A polar recovery achieves this bound with one decoder for all axes. Let $`A`$ be the common reduced map from singlet to spin-one multiplicity in the [spin reduction](theorem.md#spin-reduction). Write $`AC=V\sqrt K`$, with $`V`$ an isometry on $`\mathrm{supp}K`$. The recovery decodes the original singlet code to the logical register and a singlet flag. On the spin-one range it applies $`V^\dagger`$ on multiplicity and transfers the spin-one factor into the environment. The range of $`V^\dagger`$ embeds in the logical register as $`\mathrm{supp}K`$. The recovery sends the orthogonal complement to a fixed logical state and uses a separate environment flag. At $`K=0`$ the spin-one branch is absent. Composing this channel after any collective rotation gives the same channel. Collective rotations affect only the discarded spin-one factor on the gradient branch and preserve the three decoding sectors.

For this decoder the recovered first-order derivative vector is $`(\sqrt K\otimes I_R)|\psi\rangle`$ times the unit spin-one syndrome vector for the chosen axis. Its squared orthogonal component is

```math
\mathrm{tr}(\rho K)-\bigl(\mathrm{tr}(\rho\sqrt K)\bigr)^2
=\mathrm{Var}_\rho(\sqrt K).
```

The variance is at most $`(\sqrt{a_+}-\sqrt{a_-})^2/4`$ for any state. Indeed, the observable's spectrum is in $`[\sqrt{a_-},\sqrt{a_+}]`$, and the expected squared deviation from the midpoint is at most one quarter of the squared interval width. The equal mixture of the extremes reaches equality. A collective half turn about a perpendicular axis reverses $`G_{\mathbf a}`$. The encoding is invariant under that turn, and the recovery discards it. The recovered channel is therefore even in $`\theta`$, and the remainder after the quadratic term is $`O(\theta^4)`$ for this decoder, uniformly in axis and input.

## Optimal code of each dimension

Let $`\lambda_1\le\cdots\le\lambda_D`$ be the susceptibility spectrum on the full singlet space. The best achievable worst-case quadratic coefficient with a rank-$`k`$ encoding is

```math
q_k=\frac14\left[\max\{0,\sqrt{\lambda_k}-\sqrt{\lambda_{D-k+1}}\}\right]^2.
```

By eigenvalue interlacing for compressions, $`\lambda_{\min}(K)\le\lambda_{D-k+1}`$ and $`\lambda_{\max}(K)\ge\lambda_k`$. These inequalities prove the lower bound. When $`\lambda_k\le\lambda_{D-k+1}`$, a [scalar compression](theorem.md#scalar-compression-and-the-dimension-formula) attains zero, including degenerate profiles and rank one. When the inequality is strict in the other direction, put $`p=D-k`$ and retain the eigenvectors indexed by $`p+1,\ldots,k`$. Their eigenvalues include both limiting endpoints. Pair the remaining $`p`$ lower eigenvectors with the $`p`$ upper ones. In each pair choose a normalized linear combination with expectation in $`[\lambda_{p+1},\lambda_k]`$. The compression is diagonal on the retained vectors and the disjoint pairs, and its two extreme eigenvalues are exactly $`\lambda_{p+1}`$ and $`\lambda_k`$. Polar recovery for this compression attains the lower bound.

This coefficient is for the static-gradient family. Vanishing of $`q_k`$ recovers the rank threshold of the theorem, which also supplies a quartic guarantee under time-dependent noncommuting common-bath evolution.

## Passive comparison

With no recovery, compare the final physical–reference state with the original encoded state and count leakage as error. The overlap amplitude is $`\mathrm{tr}(\rho C^\dagger e^{-i\theta G_{\mathbf a}}C)`$. Its linear term vanishes since the gradient maps the singlet to spin one, and the quadratic infidelity coefficient is $`\mathrm{tr}(\rho K)`$. The optimal passive worst-case coefficient at rank $`k`$ is therefore $`\lambda_k`$ by the min–max principle. Active polar recovery replaces this full susceptibility cost by the smaller spread of the square roots of the compressions' eigenvalues. Both comparisons keep all outputs and use the same gradient parameter $`\theta`$.
