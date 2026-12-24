# The rate of a singlet memory at fixed action per spin

What changes when the register grows and the integrated perturbation grows with it? Even when the perturbation can act through one shared bath, the number of logical qubits lost per spin is of order $`\alpha\log(1/\alpha)`$ for small fixed action density $`\alpha`$. At every rate strictly below the lower bound, one can make the worst-case infidelity exponentially small in the number of spins.

## Task and bounds

Use the [all-site model](arbitrary-local-fields.md#model-and-exact-recovery-criterion) with even register size $`n`$, no operations during storage, an initially independent bath and a background acting trivially on each spin multiplicity at every intermediate time. Allow all time-dependent vector fields, including noncommuting shared-bath coefficients, with action $`h=\int\|H_{\mathrm g}(u)\|du\le\alpha n`$. The budget charges the operator norm of the **full sum** of the single-site spin–bath terms. It excludes the [multiplicity-preserving background](theorem.md#model-and-criterion), which can be strong. Keep the norm-integrability assumption and spin normalization $`S_i^a=\sigma_i^a/2`$ throughout. Endpoint encoding and recovery are ideal. No spatial profile is given.

Let $`R(\alpha)`$ be the supremum of the lower limits of $`n^{-1}\log_2 k_n`$ for isometric codes into the singlet and one fixed deterministic recovery for each $`n,\alpha`$, with worst-case reference-entangled infidelity tending to zero uniformly over admissible perturbations, backgrounds, bath states and inputs. No auxiliary memory bypasses the hold. Every trial is counted. We take even $`n`$ to infinity before taking $`\alpha`$ small. Write $`f(x)=H_2(x)+x\log_2 3`$, with $`H_2`$ binary entropy. For $`0\lt \alpha\lt 1/10`$ the elementary bounds are

```math
1-2f(2\alpha)\le R(\alpha)\le 1-\frac12 f(2\alpha/\pi).
```

Thus $`1-R(\alpha)=\Theta(\alpha\log(1/\alpha))`$. The [sharper rate theorem](sharp.md) determines the first two loss terms and gives a conditional exact interval. It reuses the propagation estimate below, with approximate correction of coherent error superpositions in place of exact correction.

The rate counts logical qubits per physical storage spin. For example, at $`\alpha=0.01`$ the bounds here give an achievable rate above $`0.6537`$ and a ceiling below $`0.9672`$. The sharper theorem raises the achievable supremum to at least $`0.90335`$. The [block parity code](arbitrary-local-fields.md#an-exact-block-architecture-dimension-law) corrects one insertion and has rate tending to one quarter. Its quartic small-action bound alone gives no vanishing-error guarantee when $`h`$ grows linearly with $`n`$. The new rate criterion permits approximate recovery even at small action. It leaves the optimal finite-register dimension for exact first-order correction open.

## Exact correction inside the singlet

Let $`V(w)=\sum_{j=0}^w\binom{n}{j}3^j`$ count unphased Pauli words acting nontrivially on at most $`w`$ sites. Choose an integer $`0\le t\le n/2`$. Let $`D=\binom{n}{n/2}/(1+n/2)`$ be the singlet dimension. Compress the Hermitian Pauli words of weight at most $`2t`$ to this sector. Their real span including identity has dimension $`d\le V(2t)`$.

The following argument is the general-noise coding construction of [Knill, Laflamme and Viola](https://arxiv.org/abs/quant-ph/9908066). Select singlet unit vectors one at a time, orthogonal to every earlier vector acted on by the compressed span. Each step costs at most $`d`$ dimensions. At least $`m=\lceil D/d\rceil`$ vectors can be selected. Each carries a list of $`d-1`$ expectation values, dropping identity. Tverberg’s theorem gives $`k=1+\lfloor(m-1)/d\rfloor`$ disjoint groups whose convex hulls meet at one point. In each group take the superposition with square roots of the convex weights. The selection ensures that all matrix elements of these observables between distinct selected vectors vanish. Every compressed word therefore acts as a scalar after restriction to these $`k\ge D/d^2`$ logical levels.

Products of two Pauli errors of weight at most $`t`$ are among these words up to phase. The Knill–Laflamme criterion gives a single recovery correcting their entire span. In its isometric dilation each such error takes the logical input to itself tensored with a syndrome vector, which need not be orthogonal to the vectors for other errors. Diagonalizing the error Gram matrix proves this factorization also in the degenerate case. This uses the same [syndrome construction](arbitrary-local-fields.md#model-and-exact-recovery-criterion) with the longer error list. The recovery can be chosen once before the history is known.

## How far the perturbation can move the state

Fix a pure encoded input with arbitrary reference. Purify the bath. For each $`0\le j\le n`$ let $`\mathcal F_j`$ be the span of the images of this encoded input under Pauli words of weight at most $`j`$, tensored with the entire bath and its purifying space. The reference is never acted on. The background preserves each such nested subspace and its orthogonal complement. Indeed, the linear span of collective rotations is the full matrix algebra on each spin representation, independently across inequivalent spin sectors, tensored with identity on multiplicity. This follows from matrix-element orthogonality for $`SU(2)`$. Bath coefficients can multiply these rotations. Moving a rotation past a word rotates its local Pauli factors without enlarging support, and the rotation then fixes the singlet input.

Multiplication by each perturbation term introduces at most one new site, so the perturbation maps each space into the next and preserves the final space. In the interaction picture the same statement holds since background evolution preserves the spaces. By self-adjointness the interaction-picture generator $`K`$ is block tridiagonal in their successive orthogonal differences. The last space is invariant and contains the initial state. Call $`\mathcal F_j\ominus\mathcal F_{j-1}`$ shell $`j`$, taking $`\mathcal F_{-1}=0`$. The observable $`W`$ has eigenvalue $`j`$ on shell $`j`$. Split $`K=K_0+K_++K_-`$ into diagonal, raising and lowering parts. The off-diagonal part has norm at most $`\|K\|`$ since it is half the difference between $`K`$ and its conjugate by $`(-1)^W`$. Conjugating that part by $`i^W`$ shows $`\|K_+-K_-\|\le\|K\|`$.

For $`0\lt s`$, the Hermitian part of $`-i e^{sW}K e^{-sW}`$ equals $`-i\sinh(s)(K_+-K_-)`$. For the interaction-picture state let $`y(u)=e^{sW}\psi(u)`$. Thus

```math
\frac{d}{du}\|y(u)\|^2\le 2\|K(u)\|\sinh(s)\|y(u)\|^2.
```

The initial state lies in shell zero. Integration gives $`\|e^{sW}\psi(T)\|\le\exp(h\sinh s)`$. The final background leaves the same norm unchanged. On every shell above $`t`$, the weight is at least $`e^{s(t+1)}`$. With $`\Pi_t`$ the projection onto $`\mathcal F_t`$ this gives

```math
\|(I-\Pi_t)\psi(T)\|\le \exp[h\sinh s-s(t+1)].
```

For the exact code, the projected state through shell $`t`$ decodes exactly onto the desired logical–reference ray with some bath and syndrome. Only the tail can contribute failure. Squaring its bound gives

```math
1-F_{\mathrm e}\le\min\{1,\exp[2h\sinh s-2s(t+1)]\}.
```

This argument bounds failure for every input with the same decoder. The shells used in the proof can depend on the input. Take $`t=\lceil\beta n\rceil`$ with $`\alpha\lt \beta`$ and $`2\beta\lt 3/4`$. Since $`\sinh(s)/s\to1`$ as $`s\downarrow0`$, some fixed small $`0\lt s`$ makes the exponent negative and linear in $`n`$. By Stirling’s formula, $`\log_2 D=n-O(\log n)`$ and $`\log_2 V(2t)=nf(2\beta)+o(n)`$. Taking $`\beta`$ down to $`\alpha`$ proves the lower bound.

## A converse allowing approximate and degenerate codes

A static field acting on each occupied site for a local rotation by angle $`\pi`$ realizes any Pauli word of weight $`w`$ up to phase. The terms at different sites commute with simultaneous extremizers, so this costs $`w\pi/2`$. Set $`w=\lfloor 2\alpha n/\pi\rfloor`$. Requiring success on every history implies success on the maximally entangled logical input averaged uniformly over these $`V(w)`$ words.

For encoding $`C`$ into the physical spins and recovery Kraus operators $`D_r`$, this average fidelity obeys

```math
\begin{aligned}
k^2 V(w)\,\overline F
&=\sum_{r,P:\,|P|\le w}|\mathrm{Tr}(C D_r P)|^2\\
&\le 2^n\sum_r\|C D_r\|_{\mathrm F}^2=4^n.
\end{aligned}
```

The equality uses the maximally entangled overlap formula, with $`|P|`$ denoting weight. The inequality extends the sum to the complete unphased Pauli basis and uses Parseval. The final equality uses isometric encoding and trace-preserving recovery. Above the upper rate bound the average fidelity tends exponentially to zero, so some allowed static field defeats the memory. There is no assumption that distinct Pauli histories have orthogonal syndromes.

## Scope and comparisons

The compressed-space construction and the error grading are inherited from [Knill, Laflamme and Viola](https://arxiv.org/abs/quant-ph/9908066). [Lidar, Bacon and Whaley](https://arxiv.org/abs/quant-ph/9809081) concatenate decoherence-free and active codes for local perturbations. Here the grading by physical support survives even when a strong collective background is freely interspersed with perturbations. The shell bound and the approximate-code converse address extensive action under a single fixed recovery. [Leditzky, Leung and Smith](https://arxiv.org/abs/1705.04335) study low noise in memoryless channels. Here the action density is a worst-case Hamiltonian budget. The [shared-bath construction](sharp.md#a-shared-bath-can-carry-a-pauli-word) shows exactly how to use a stochastic channel as a converse under that budget.

[Endpoint resources](operation-and-resources.md#resources-for-growing-registers) · [Independent checks](../verification/README.md#extensive-action) · [Learning route](../learning/MILESTONES.md)
