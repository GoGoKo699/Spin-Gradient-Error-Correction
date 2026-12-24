# When the action density gives the hashing rate

Can a shared bath defeat a memory faster than its integrated interaction strength suggests? Let $`R(\alpha)`$ count logical qubits per physical spin under the [extensive-action model](action-rate.md#task-and-bounds). Write $`f(p)=H_2(p)+p\log_2 3`$. Use the qubit depolarizing channel in the convention

```math
\mathcal D_p(\rho)=(1-p)\rho+\frac p3(X\rho X+Y\rho Y+Z\rho Z).
```

Here $`p`$ is the total nonidentity probability and $`Q`$ denotes unassisted quantum capacity in qubits per channel use. For $`0\lt \alpha\lt 1/10`$ we obtain

```math
1-f(\alpha)\le R(\alpha)\le\inf_{0\lt p\lt \alpha}Q(\mathcal D_p).
```

This links a worst-case, coherent, continuous-time memory to an independent Pauli channel. The two sides require different arguments. In one direction the memory has to handle coherent superpositions of errors with one decoder. In the other a common bath can execute a Pauli word at asymptotic cost one per occupied site.

**Small-action expansion.** Take $`p`$ up to $`\alpha`$ in the upper estimate of [Leditzky, Leung and Smith, Theorem 14](https://arxiv.org/pdf/1705.04335#page=15). The remainder there is bounded by a constant times $`p^2\log(1/p)`$ for all sufficiently small positive $`p`$. We obtain

```math
R(\alpha)=1-f(\alpha)+O(\alpha^2\log(1/\alpha)).
```

Thus the first two terms of the rate loss are $`\alpha\log_2(1/\alpha)`$ and $`\alpha\log_2(3e)`$ as $`\alpha\downarrow0`$.

**Conditional exact interval.** Assuming [Mao and Fang, v2, Corollary 1.3](https://arxiv.org/pdf/2612.20522v2#page=3), the qubit channel capacity equals $`1-f(p)`$ up to their threshold $`p_{\mathrm H}(2)=0.04317166\ldots`$ in this probability convention. Sending $`p`$ up to $`\alpha`$ then gives

```math
R(\alpha)=1-f(\alpha),\qquad 0\lt \alpha\le p_{\mathrm H}(2).
```

The interval equality depends on that preprint. The two bounds above and the small-action expansion are independent of it. The argument uses only continuity of the explicit estimates as $`p`$ increases to $`\alpha`$. It does not require the bath to attain the endpoint $`p=\alpha`$ at finite length.

## A single decoder for coherent errors

Take $`t=\lceil\beta n\rceil`$, $`\alpha\lt \beta\lt 1/10`$, and let $`D`$ denote singlet dimension. Restrict every Pauli word of weight at most $`t`$ to a map from the singlet into the $`2^n`$-dimensional spin space. Choose a basis $`E_1,\ldots,E_L`$ of their complex span with $`\mathrm{Tr}(E_i^\dagger E_j)=D\delta_{ij}`$ and $`E_1`$ the singlet inclusion. Here $`E_i`$ has $`D`$ columns and $`2^n`$ rows. Work with this restricted span because the physical errors can be linearly dependent on singlets. We have $`L\le V(t)`$.

Use a $`D\times k`$ encoding isometry $`C`$ in a singlet basis. Form the map

```math
M(C)|x,i\rangle=E_i C|x\rangle.
```

Suppose its Gram matrix differs from identity by $`\epsilon\lt 1/2`$ in operator norm. The polar isometry is then within $`O(\epsilon)`$ of $`M(C)`$. Indeed, every singular value of $`M(C)`$ lies between $`\sqrt{1-\epsilon}`$ and $`\sqrt{1+\epsilon}`$. For its polar isometry $`U`$ this gives $`\|M(C)-U\|\le\epsilon`$. Decode with $`U^\dagger`$ on the range, discard the syndrome, and output a fixed logical state on the complement.

For each fixed logical-reference input, the [projection onto the correctable shells](action-rate.md#how-far-the-perturbation-can-move-the-state) is of the form $`M(C)(|\psi\rangle\otimes v)`$, with identities on reference and bath and a syndrome-bath vector $`v`$. The vector may depend on the input but has norm at most $`(1-\epsilon)^{-1/2}`$. This is true because the shell is defined as a span for that input, while $`M(C)`$ is bounded below on the entire logical-syndrome tensor product. Replacing $`M(C)`$ by $`U`$ would recover this component exactly. An isometric dilation of the decoder bounds the actual failure amplitude by the norm difference plus the shell tail. For every $`0\lt s`$,

```math
\sqrt{1-F_{\mathrm e}}\le
\frac{\epsilon}{\sqrt{1-\epsilon}}+e^{h\sinh s-s(t+1)}.
```

The same estimate holds for every input. The decoder is fixed independently of the input, history, bath and reference.

## Why the singlet restriction permits packing

Set $`N=2^n`$ and $`S=\sum_i E_iE_i^\dagger/D`$. We will use

```math
\sum_i E_i^\dagger E_i=L I_D,\qquad
\|S\|\le (n+1)^2 V(t)/N.
```

Site permutations act irreducibly on the singlet by Schur–Weyl duality, and preserve the error span by simultaneous conjugation. This proves the first identity by taking the trace. The output operator $`S`$ commutes with all site permutations and all collective rotations, so is scalar on each total-spin sector. For rotations the action on an error is just left multiplication, as the input is a singlet.

Write $`L_j`$ for the dimension of the spin-$`j`$ part of the error span under collective rotations. The sum defining $`S`$ is basis independent. For its evaluation, choose a basis adapted to these spin sectors. The spin-$`j`$ maps have range in the physical spin-$`j`$ sector, since rotations act by left multiplication. Each such basis element contributes one unit of trace to that sector. The output sector dimension is

```math
d_j=\frac{(2j+1)^2}{n/2+j+1}\binom{n}{n/2-j}.
```

Thus $`\|S\|=\max_j L_j/d_j`$. Counting only the smallest $`d_j`$ would lose rate. On a fixed support, the three traceless Pauli operators at each site transform as a spin-one vector. A support of size $`w`$ therefore carries the tensor product of $`w`$ spin-one representations before restriction. The multiplicity of spin $`j`$ is at most the dimension of its magnetic-weight-$`j`$ space. For $`w\ge1`$ this is at most $`3^w\exp(-j^2/(2w))`$ by Hoeffding's inequality on independent uniform labels in $`\{-1,0,1\}`$. Restriction is equivariant and cannot add multiplicity. Including the empty support gives

```math
L_j\le (2j+1)V(t)\exp[-j^2/(2t)].
```

For $`j\gt t`$ the multiplicity vanishes. For large $`n`$, $`t\le n/9`$. For $`j\le t`$ use $`\binom{n}{r}\ge 2^{nH_2(r/n)}/(n+1)`$ at $`r=n/2-j`$ to get

```math
d_j\ge \frac{(2j+1)^2 N}{(n+1)^2}\exp(-3j^2/n).
```

Indeed the natural-log divergence of $`1/2-x`$ from $`1/2`$ has zero value and slope at zero and second derivative $`1/(1/4-x^2)\le6`$ on this interval. In the ratio $`L_j/d_j`$ the exponential penalty in the numerator dominates the one in the denominator because $`1/(2t)\ge 3/n`$. This proves the norm bound for $`S`$.

## Gaussian encoding and the two block orders

Take a real Gaussian matrix $`G`$ of size $`D\times k`$ with independent entries of variance $`1/D`$. Write $`M(G)=\sum_u g_u A_u`$ with independent standard real Gaussians, $`u=(a,x)`$ and

```math
A_{ax}|y,i\rangle=\delta_{xy}E_i|a\rangle/\sqrt D.
```

Then $`\sum_u A_u^\dagger A_u=I`$ and $`\sum_u A_u A_u^\dagger=k S`$. Write $`\lambda=k\|S\|`$. We give the moment estimate explicitly because a bound on separate matrix entries would not suffice for coherent errors.

The expected Gram matrix equals identity by the first sum over the coefficient matrices. Jensen’s inequality bounds the mean deviation by the mean norm of the difference from the Gram matrix of an independent copy of $`G`$. The difference of the two Gram matrices becomes the sum of a cross term and its adjoint after an orthogonal sum-and-difference change of the independent Gaussian families. Consequently the expected deviation from identity is bounded by twice the expected norm of $`\sum_{u,v} g_u g'_v B_{uv}`$, where $`B_{uv}=A_u^\dagger A_v`$.

Apply [Tropp's rectangular matrix Gaussian series bound, Theorem 4.1.1](https://arxiv.org/pdf/1501.01571#page=48) twice. For matrices $`T_i`$ of size $`a\times b`$ it bounds the expected norm of $`\sum_i g_iT_i`$ by $`\sqrt{2\ln(a+b)}`$ times the larger norm of the horizontal and vertical stacks of the $`T_i`$. For fixed primed variables this gives a factor $`O(\sqrt n)`$ times the larger norm of the row and column stacks of $`\sum_v g'_v B_{uv}`$ indexed by $`u`$. Bound the maximum by the sum. Applying the same inequality to each stack gives another $`O(\sqrt n)`$ factor, since all matrix dimensions are at most exponential in $`n`$. This leaves four ordinary matrices containing the blocks $`B_{uv}`$.

**All blocks in one row or column.** Each norm is at most $`\sqrt\lambda`$. Indeed,

```math
\sum_{u,v} B_{uv} B_{uv}^\dagger
=\sum_u A_u^\dagger (kS) A_u\le \lambda I.
```

Interchanging $`u,v`$ yields the same bound for the adjoint products.

**Block row $`u`$, column $`v`$.** This matrix has norm $`\lambda`$ since it is the Gram matrix of the horizontal stack of the $`A_u`$.

**Block row $`v`$, column $`u`$.** Here is the index check for this less direct case. Write $`u=(a,x),v=(b,y)`$. The only nonzero entries of $`B_{uv}`$ occur with row logical index $`x`$ and column logical index $`y`$. They satisfy

```math
D[B_{uv}]_{xi,yj}=\langle E_i a,E_j b\rangle,
```

where $`E_i a`$ denotes $`E_i|a\rangle`$. Thus the reversed arrangement maps inputs indexed by $`((a,x),(y,j))`$ to outputs indexed by $`((b,y),(x,i))`$. After permutations it is a direct sum over $`x,y`$. For one summand let $`u_j'`$ be the column of input coefficients indexed by $`a`$ and $`z_i`$ the test vector indexed by $`b`$. Its scalar pairing, multiplied by $`D`$, equals

```math
\begin{aligned}
&\sum_{i,j,a,b}\bar z_{bi}\langle E_i a,E_j b\rangle u'_{aj}\\
&=\sum_{i,j}\langle E_i\overline{u'_j},E_j\bar z_i\rangle .
\end{aligned}
```

Cauchy–Schwarz and $`\sum_i E_i^\dagger E_i=L I_D`$ bound its magnitude by $`L\|u'\|\|z\|`$. Hence the reversed arrangement has norm at most $`L/D`$. This estimate avoids assuming that interchanging block indices preserves the norm.

Combining the bounds gives, for an absolute constant $`c`$,

```math
\mathbb E\|M(G)^\dagger M(G)-I\|
\le c n(\sqrt\lambda+\lambda+L/D).
```

For $`\log_2 k/n`$ bounded strictly below $`1-f(\beta)`$, the right side is exponentially small. Indeed $`\lambda\le k(n+1)^2 V(t)/N`$ and $`L/D\le V(t)/D`$, with $`\log_2 V(t)=n f(\beta)+o(n)`$. Select one such realization. The inclusion block gives the same Gram bound for $`G`$. Normalizing $`C=G(G^\dagger G)^{-1/2}`$ multiplies the logical input side of $`M`$ by an operator exponentially close to identity. The resulting encoder and decoder are deterministic, without a shared key. For every fixed $`\alpha\lt \beta`$ the shell tail is exponentially small as well. Taking $`\beta`$ down to $`\alpha`$ proves the lower bound. It does not guarantee efficient compilation.

## A shared bath can carry a Pauli word

Take $`0\lt p\lt q\lt \alpha`$ and a word $`P=P_w\cdots P_1`$ on $`w\le qn`$ distinct sites. We use a [Hamiltonian clock](../references/RELATED_WORK.md#coherent-action-and-storage-rate) to execute one factor per step. The bath is a finite path with vertices $`-4m,\ldots,w+4m`$, $`m=\lceil\sqrt n\rceil`$. Give the edge from $`j-1`$ to $`j`$ hopping amplitude $`P_j/2`$ for $`1\le j\le w`$, and $`I/2`$ otherwise, with the reverse adjoint. Identity edges form a free bath-only background. The decorated edges form the charged perturbation. Each decorated term is a spin operator times a bath coefficient, exactly as required.

Let $`U_j`$ be the product through edge $`j`$, starting with identity at the leftmost vertex. The diagonal change of basis applying $`U_j`$ at vertex $`j`$ reduces this Hamiltonian to ordinary path hopping with amplitude $`1/2`$. Indeed on each central edge $`U_j^\dagger P_j U_{j-1}=I`$. The same basis change reduces the charged part alone to a path of $`w+1`$ sites, of norm $`\cos(\pi/(w+2))\le1`$ for $`w\ge1`$. The empty word is free.

Choose a nonzero smooth function $`a`$ supported in $`(-1,1)`$. The normalized initial bath packet is proportional to $`(-i)^j a((j+2m)/m)`$, entirely left of the decorated edges. The translated comparison packet at time $`u`$ replaces $`j+2m`$ by $`j+2m-u`$ and keeps the initial normalization, of order $`m^{-1/2}`$. Up to $`T=w+4m`$ the packet stays clear of both outer endpoints. For the bare path equation $`i\dot b_j=(b_{j-1}+b_{j+1})/2`$, the phase turns the hopping into a centered first derivative. For $`x=(j+2m-u)/m`$ the hopping replaces $`a'(x)`$ by $`m[a(x+1/m)-a(x-1/m)]/2`$, with error $`O(m^{-2})`$. After the time derivative contributes $`1/m`$ and the normalization contributes $`O(m^{-1/2})`$, Taylor's theorem bounds the pointwise residual by $`O(m^{-7/2})`$ on $`O(m)`$ sites, hence the residual norm is $`O(m^{-3})`$. Unitarity and integration bound the final norm difference by $`O(T/m^3)=o(1)`$.

The comparison packet is now entirely to the right. It has norm $`1+o(1)`$, so normalizing it retains the estimate. Returning to the physical basis applies precisely $`P`$ there. The bound is uniform even with a reference. The action is at most $`T\le\alpha n`$ for all large $`n`$. Time rescaling gives the same action on a prescribed positive interval.

Consequently a uniformly reliable memory must transmit entanglement through the mixture of Pauli words from $`\mathcal D_p^{\otimes n}`$. Words above weight $`qn`$ have exponentially small mass, and every lighter word is implemented to uniformly vanishing error. In particular the same encoder and decoder achieve vanishing infidelity for the maximally entangled logical input through independent uses of the channel. The definition of unassisted quantum capacity gives $`R(\alpha)\le Q(\mathcal D_p)`$ for every $`p\lt \alpha`$. Codes at even lengths can be padded by one unused channel use at odd lengths. This simulation uses the common bath and the norm of the full perturbation. Summing the separate coupling norms or requiring independent localized baths would change its cost.

## Prior coding results

[Ma, Tan and Wright](https://arxiv.org/abs/2510.07158), particularly Definition 1.9 and Theorems 1.11–1.12, establish approximate packing for unrestricted Haar codes and unitary error sets. Their near-isometry criterion motivates the decoder here. The columns for the original Pauli words cannot be an approximate isometry on any singlet code, since $`\sum_i Z_i E_1 C=0`$. Passing to the restricted error span removes these dependencies and produces rectangular maps. The spin count controls their aggregate output norm. [Reference-Free-Erasure-Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/tree/8319f38cc0e6a18e9b390dd3fec11fff932e5013) uses a random singlet space and multiplicity filters with reported erasure locations. Here the decoder receives no locations and must handle coherent weight superpositions from arbitrary admissible histories. Neither ordinary Pauli-channel coding nor flagged-erasure coding alone provides this guarantee.

[Resource accounting](operation-and-resources.md#resources-for-growing-registers) · [Finite checks](../verification/README.md#extensive-action) · [Learning route](../learning/MILESTONES.md)
