# Exact spin-gradient correction in a singlet register

This page treats one supplied spatial profile. The [joint recovery theorem](two-profile-recovery.md) gives the fixed-recovery condition when two profiles act and the exact six-spin dimension when one profile is a local field. When no spatial profile is supplied, the [all-site theorem](arbitrary-local-fields.md) proves that eight spins are the minimum for a protected singlet qubit.

## Model and criterion

Let $`n=2m`$ spin-half particles have spin operators $`S_i^a=\sigma_i^a/2`$ in units with $`\hbar=1`$. Write $`J_a=\sum_i S_i^a`$ and decompose the register under collective rotations as

```math
\mathcal H_S=\bigoplus_j \mathcal M_j\otimes \mathcal V_j.
```

Here $`\mathcal V_j`$ is the spin-$`j`$ representation and $`\mathcal M_j`$ is its multiplicity space. The singlet sector $`P_0\mathcal H_S`$ has dimension $`D=\binom{2m}{m}/(m+1)`$. A code is an isometry $`C:\mathbb C^k\longrightarrow P_0\mathcal H_S`$.

The background system–bath propagator is assumed to act trivially on every multiplicity space. At any intermediate times $`t,s`$ it has the form

```math
U_0(t,s)=\bigoplus_j I_{\mathcal M_j}\otimes U_j(t,s),
```

where $`U_j`$ acts on the spin representation and bath. Collective rotations and collective spin–bath couplings obey this assumption. The same bath can participate in both the background and the gradient. Any bath state is permitted initially, independently of the logical input and its reference.

The perturbation uses one supplied real profile $`x=(x_1,\ldots,x_n)`$ and has the Hamiltonian

```math
H_g(t)=\sum_{a\in\{x,y,z\}}G_a\otimes B_a(t),
\qquad
G_a=\sum_i x_i S_i^a.
```

The bath operators and their time dependence are unknown. We assume the interaction-picture Dyson expansion exists in norm, as it does for bounded, norm-integrable perturbations. Define the integrated interaction strength by

```math
h=\int_0^T \|H_g(t)\|\,dt.
```

Adding a uniform constant to the profile changes only the collective term, which the model already allows. The recovery is one deterministic channel at time $`T`$. It depends on the code and profile and is fixed across bath states, background propagators, strengths and gradient histories. There is no control during storage. For a pure logical and reference input $`|\psi\rangle_{LR}`$, entanglement infidelity means one minus the overlap of the recovered logical–reference state with $`|\psi\rangle\langle\psi|`$. The guarantee takes the worst case over such inputs.

## Exact dimension theorem

Define the positive singlet susceptibility operator

```math
M=P_0G_z^2P_0\big|_{P_0\mathcal H_S}.
```

A rank-$`k`$ singlet code admits a fixed recovery with worst-case entanglement infidelity of order $`h^4`$ for all allowed histories if and only if

```math
C^\dagger M C=\lambda I_k
```

for some real $`\lambda`$. The recovery constructed below gives the nonasymptotic bound

```math
1-F_{\mathrm e}\ \le\ \min\{1,(e^h-1-h)^2\}
```

for every purified input and every permitted background. Let $`\lambda_1\le\cdots\le\lambda_D`$ be the eigenvalues of $`M`$, including multiplicity. The possible scalar values for rank $`k`$ form the interval $`[\lambda_k,\lambda_{D-k+1}]`$ when that interval is nonempty. In particular, the exact maximal rank is

```math
k_{\max}(M)=\max\{ k\in\{1,\ldots,D\}:\lambda_k\le\lambda_{D-k+1}\}.
```

The rank is exactly $`\lceil D/2\rceil`$ when the susceptibility spectrum is simple and can be larger at degenerate profiles. For generic real profiles it is simple.

### Spin reduction

The three operators $`G_a`$ transform as a vector under collective rotations. A vector operator on a singlet has output entirely in the spin-one sector. Choose a Cartesian orthonormal basis $`|a\rangle`$ for $`\mathcal V_1`$ that transforms as the same vector representation. The spin-zero to spin-one vector intertwiner is unique on the representation factors, so there is a single reduced map $`A:\mathcal M_0\longrightarrow\mathcal M_1`$ such that

```math
G_a|\phi\rangle=A|\phi\rangle\otimes|a\rangle
\quad\text{for all }|\phi\rangle\in P_0\mathcal H_S.
```

Consequently $`P_0G_aP_0=0`$, and

```math
P_0G_aG_bP_0=\delta_{ab}A^\dagger A
=\delta_{ab}M.
```

Thus a single operator captures all three components of this error space.

### Sufficiency and recovery

Suppose $`C^\dagger M C=\lambda I_k`$. If $`\lambda>0`$, then $`AC/\sqrt{\lambda}`$ is a multiplicity-space isometry. The two parts of the recovery are as follows.

1. On the original singlet code, apply $`C^\dagger`$ and store an orthogonal singlet-success flag.
2. On $`\mathrm{ran}(AC)\otimes\mathcal V_1`$, invert the multiplicity isometry and transfer the entire spin-one representation to a discarded syndrome register.

The two corrected subspaces are orthogonal. Their complement may be sent to a fixed logical state with a separate flag, giving a trace-preserving recovery. This channel is unchanged by collective rotations on its input because those rotations act only on the discarded representation factors. If $`\lambda=0`$, all three first-order errors vanish on the code and no spin-one part is needed.

At zeroth order $`U_0(T,0)`$ acts on the bath only on the encoded state. In the first Dyson term, the part to the right of each $`G_a`$ acts on the bath only, and the part to its left acts on the spin-one representation and bath only. Each first-order term therefore has the same multiplicity isometry $`AC/\sqrt{\lambda}`$ when that isometry is needed. After recovery the zeroth and first-order output vectors both factor as the original $`|\psi\rangle_{LR}`$ times a syndrome and bath vector. This holds for any bath purification. By moving to the interaction picture, the sum of operator norms of Dyson terms of order at least two is bounded by $`\sum_{r\ge2}h^r/r!=e^h-1-h`$. The projection onto the orthogonal complement of $`|\psi\rangle_{LR}`$ thus has norm at most that remainder. Its squared norm is exactly the infidelity.

### Necessity for one fixed recovery

Assume a fixed recovery gives order-four infidelity for every allowed history. Use zero background and a trivial bath. Let $`W`$ be a Stinespring isometry for that recovery, and let $`|\Omega\rangle`$ be maximally entangled between the logical input and a reference of dimension $`k`$. At zero noise the output has unit overlap with $`|\Omega\rangle`$, so $`WC`$ is the logical identity tensored with a fixed environment vector.

Apply a static unitary $`e^{-i\epsilon G_a}`$ for each axis $`a`$. The projected output vector orthogonal to $`|\Omega\rangle`$ has norm of order $`\epsilon^2`$ by the order-four infidelity assumption. Its first derivative at zero vanishes. The full-Schmidt-rank Choi correspondence then gives an environment vector $`|s_a\rangle`$ such that $`WG_a C=I_L\otimes |s_a\rangle`$. Taking products and using the isometry of $`W`$ yields

```math
C^\dagger G_aG_b C=\langle s_a|s_b\rangle I_L.
```

The spin reduction with $`a=b=z`$ forces the scalar susceptibility compression. This argument establishes a converse for the required uniform fixed-recovery task using only its static test subfamily.

### Scalar compression and the dimension formula

For a target $`\lambda`$, let $`p,z,q`$ be the numbers of eigenvalues strictly below, equal to and strictly above $`\lambda`$. Compression of $`M-\lambda I`$ to zero is possible at rank at most $`z+\min(p,q)`$. A larger subspace would intersect the positive or negative eigenspace nontrivially by a dimension count. To achieve the bound, keep the entire zero eigenspace, pair orthogonal eigenvectors on opposite sides, and take one norm-one combination from each pair whose expectation of $`M`$ is $`\lambda`$. Disjoint pairs and the zero eigenspace make all cross terms vanish. The rank condition is exactly $`\lambda_k\le\lambda\le\lambda_{D-k+1}`$. This is the Hermitian higher-rank numerical-range characterization. [Choi, Kribs and Życzkowski](https://arxiv.org/abs/math/0511278)

Every profile admits at least $`\lceil D/2\rceil`$ dimensions. In terms of qubit registers, this costs at most one encoded qubit relative to using the full singlet sector. Since $`D`$ is Catalan, its logarithm is $`n-\tfrac32\log_2 n+O(1)`$. This count assumes ideal endpoint operations and makes no claim about their implementation cost.

## Why simple spectra are generic

Using the spin reduction and spherical symmetry, write the susceptibility as

```math
M=\frac13 P_0\left(\sum_aG_a^2\right)P_0
=\frac14\left(\sum_i x_i^2\right)I+\frac23 P_0H_n(x)P_0,
\qquad
H_k(x)=\sum_{1\le i\lt j\le k}x_i x_j\,\mathbf S_i\cdot\mathbf S_j.
```

We exhibit weights at every prefix length $`k\ge2`$ such that $`H_k`$ has simple eigenvalues within every spin multiplicity block and the eigenvalues of different blocks are disjoint. At $`k=2`$, take distinct nonzero weights. The single exchange distinguishes the singlet and triplet.

For the induction, shift all current weights by a common real $`c`$. The shift preserves both spectral properties for all but finitely many $`c`$. Indeed, the discriminants on each multiplicity space and the resultants between blocks are polynomials in $`c`$ and are nonzero at $`c=0`$ by the induction hypothesis. For each spin $`j>0`$ eigenspace of the shifted $`H_k`$, the restriction of the shifted vector $`\sum_i (x_i+c)\mathbf S_i`$ to that eigenspace is $`\gamma\mathbf J^{(k)}`$. The vector representation occurs once in the operators on a spin-$`j`$ irreducible representation. Moreover, $`\gamma=c+O(1)`$ uniformly across these eigenspaces, because the unshifted $`z`$ component has bounded norm and $`\|J_z^{(k)}\|=j\ge 1/2`$ in each such block. Choose $`c`$ large enough that all these $`\gamma`$ are positive while avoiding the finite bad set.

Append a spin with weight $`t`$. At $`t=0`$ an old eigenmultiplet with spin $`j>0`$ has one descendant in each of the total spin-$`j+1/2`$ and spin-$`j-1/2`$ blocks. Their first derivatives in $`t`$ are the eigenvalues of $`\gamma\mathbf J^{(k)}\cdot\mathbf S_{k+1}`$ on the two descendants, namely $`\gamma j/2`$ and $`-\gamma(j+1)/2`$. They are distinct. A spin-zero eigenmultiplet has one descendant. Distinct old eigenvalues remain separated for sufficiently small nonzero $`t`$, hence the new prefix again has both properties.

At even $`n`$ this produces a simple spectrum witness in the singlet. Since the singlet susceptibility entries are polynomial in the weights, repeated eigenvalues occur only on the zero set of a nonzero discriminant polynomial. The statement therefore holds outside a proper real algebraic subset of profiles. Profiles with reflection symmetry or repeated coordinates can have degeneracies. Their exact coding ranks still follow the interval formula.

## Four and six spins

With four spins the singlet multiplicity is two. Let $`P_{ij}`$ exchange two spins. On the singlet multiplicity, complementary pairs give the same operator, for example $`P_{12}=P_{34}`$. In a basis that couples pairs 12 and 34 first, the only singlet channels are singlet–singlet and triplet–triplet, so the two swaps have the same eigenvalues on both. Relabeling proves the other two equalities. The three representatives $`P_{12},P_{13},P_{14}`$ are traceless and sum to zero, using $`\sum_{i\lt j}P_{ij}=0`$ on the singlet and $`P_{ij}=2\mathbf S_i\cdot\mathbf S_j+I/2`$. The representatives $`P_{12}`$ and $`P_{13}`$ are linearly independent. On the paired state $`|s_{12}\rangle |s_{34}\rangle`$ their expectations are $`-1`$ and $`1/2`$, and both are Hermitian involutions. Thus the only scalar exchange combination of these three has all coefficients equal.

The coefficients of the three exchanges in $`H_4`$ are proportional to $`x_1x_2+x_3x_4`$, $`x_1x_3+x_2x_4`$, and $`x_1x_4+x_2x_3`$. The first two differ by $`(x_1-x_4)(x_2-x_3)`$, which is nonzero for distinct weights. The full four-spin singlet is therefore never a code of rank two for distinct weights. This statement concerns encoders restricted to the singlet sector.

The six-spin singlet has dimension five and always admits a rank-three code. One exact witness uses weights $`x=(0,1,2,3,4,5)`$ and a target susceptibility of $`35/12`$. In the $`J_z=0`$ computational basis index the states by the three down spins $`S`$ and form the raising matrix $`T_{R,S}=\mathbf 1\{R\subset S\}`$ with two-element row labels $`R`$. Its kernel is the singlet. If $`Q`$ is any rational basis matrix for this kernel and $`g_S=15/2-\sum_{i\in S}x_i`$, then the susceptibility is represented in those coordinates by

```math
(Q^\mathsf{T}Q)^{-1}Q^\mathsf{T}\mathrm{diag}(g_S^2)Q.
```

Its monic characteristic polynomial in $`u`$ is

```math
\frac{(12u-35)^2(192u^3-3920u^2+20356u-12015)}{27648}.
```

There is one eigenvalue below $`35/12`$ and two above, as the cubic has a root in each of $`(0,1)`$, $`(7,8)`$, and $`(12,13)`$. Take the full $`35/12`$ eigenspace and one weighted mixture of low and high eigenvectors. This gives a qutrit with exactly the susceptibility required for its recovery.
