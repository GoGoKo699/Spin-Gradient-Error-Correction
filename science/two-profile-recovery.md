# Recovering from a ramp and a local spin field

A six-spin singlet can protect a logical qutrit from a calibrated ramp with unknown time dependence. If an independent fluctuating field can also act at one site, the exact protected dimension at equal spacing is two. The qubit below has a single deterministic endpoint decoder for both fields, including when their histories are noncommuting operators on the same bath. The [arbitrary-local-field theorem](arbitrary-local-fields.md) removes the two-profile restriction and proves the exact minimum register size for a protected singlet qubit.

## Joint susceptibility and fixed recovery

Use the [singlet storage model](theorem.md#model-and-criterion) with two real spatial profiles $`x^{(1)},x^{(2)}`$. The input code is an isometry $`C`$ into the spin-zero sector, with projector $`P_0`$. Use the same spin normalization $`S_i^a=\sigma_i^a/2`$. During the hold the gradient Hamiltonian and its integrated strength are

```math
\begin{aligned}
G_{r,a}&=\sum_i x_i^{(r)}S_i^a,\\
H_{\mathrm g}(t)&=\sum_{r=1}^2\sum_{a=x,y,z}G_{r,a}\otimes B_{r,a}(t),\\
h&=\int_0^T\|H_{\mathrm g}(t)\|\,dt.
\end{aligned}
```

The bath operators $`B_{r,a}(t)`$ can share a bath, fail to commute, and have arbitrary time dependence within the norm-Dyson assumption. The collective background can use that same bath. At every intermediate time its propagator acts trivially on each spin multiplicity space. The initial bath can be mixed and is independent of the logical input and its reference. Recovery knows the two spatial profiles and is fixed across the histories and strengths.

The [vector selection rule](theorem.md#spin-reduction) gives $`G_{r,a}P_0=A_r\otimes |a\rangle`$, where $`A_r`$ maps the spin-zero multiplicity to the spin-one multiplicity. The Cartesian basis is common to both profiles. Hence the exact error products on the singlet are

```math
\begin{aligned}
P_0G_{r,a}G_{s,b}P_0&=\delta_{ab}M_{rs},\\
M_{rs}&=A_r^\dagger A_s=P_0G_{r,z}G_{s,z}P_0.
\end{aligned}
```

The two $`z`$ components commute. Therefore $`M_{12}=M_{21}`$ is Hermitian. A code admits a fixed recovery with worst-case reference-entangled infidelity of order $`h^4`$ for all allowed histories exactly when there is a matrix of scalars $`K`$ such that

```math
C^\dagger M_{rs}C=K_{rs}I\qquad (r,s\in\{1,2\}).
```

**Sufficiency.** The matrix $`K`$ is positive semidefinite. Diagonalize it and take the corresponding linear combinations of $`A_1C`$ and $`A_2C`$. Dividing by the square roots of their positive eigenvalues gives isometries with mutually orthogonal ranges. Combinations with eigenvalue zero vanish. In each range, invert the multiplicity isometry while transferring its profile label and the spin-one representation to a discarded syndrome. Invert the code on the spin-zero sector into a separate syndrome. This extends to a trace-preserving decoder by assigning the unused subspace a fixed logical output.

Purify the bath and keep the reference in the recovery dilation. The background before a first-order insertion of $`G_{r,a}`$ acts on the bath only. The background after it acts on the spin-one representation and bath only. Each contribution therefore reaches the decoder with the logical state stored in one of the corrected multiplicity isometries. The zeroth and first orders leave that logical state and reference together, tensored with a syndrome and bath vector. This argument holds for a common bath with noncommuting coefficients. Its operator products at second and higher orders enter the same norm remainder, bounded by $`e^h-1-h`$. Projection away from the ideal logical–reference ray and squaring gives

```math
1-F_{\mathrm e}\le \min\{1,(e^h-1-h)^2\}.
```

**Necessity.** Use the same decoder on static fields $`G_{r,z}`$ with trivial bath and background. At zero field, the Stinespring isometry $`W`$ of the decoder maps the encoded maximally entangled input to the ideal logical–reference ray tensored with an environment state. Quartic infidelity forces the first derivative of the orthogonal component to vanish for each static field. Full Schmidt rank then yields $`WG_{r,z}C=I\otimes |s_r\rangle`$ for an environment vector $`|s_r\rangle`$. Taking cross products for this same $`W`$ proves the scalar condition, including the cross term $`M_{12}`$.

## An exact six-spin qubit

Take $`x^{(1)}=(0,1,2,3,4,5)`$ and $`x^{(2)}=(1,0,0,0,0,0)`$. Denote the compressed ramp square by $`A=M_{11}`$ and the cross term by $`B=M_{12}`$. The local field gives $`M_{22}=I/4`$. Thus only the two Hermitian matrices $`A`$ and $`B`$ require simultaneous scalar compression.

Use the [lexicographic, free-column singlet basis](theorem.md#four-and-six-spins), with basis matrix $`Q`$ obtained from the kernel of total raising. Take the two columns of the following matrix in that basis and normalize them after applying $`Q`$.

```math
V=\begin{pmatrix}
0 & 2\\
-1 & 6\\
1 & 6\\
0 & -8\\
0 & 7
\end{pmatrix},\qquad
U=QV,\qquad
U^\dagger U=\begin{pmatrix}12&0\\0&1716\end{pmatrix}.
```

For the two $`z`$ operators, their diagonal on a three-down-spin subset $`D`$ is $`\sum_i x_i^{(r)}/2-\sum_{i\in D}x_i^{(r)}`$. Substitution gives $`U^\dagger G_{1,z}^2U=\mathrm{diag}(35,5005)`$ and $`U^\dagger G_{1,z}G_{2,z}U=\mathrm{diag}(-5,-715)`$. Along with $`G_{2,z}^2=I/4`$, these give the exact normalized Gram matrix

```math
K=\begin{pmatrix}
35/12 & -5/12\\
-5/12 & 1/4
\end{pmatrix},\qquad \det K=5/9.
```

Both profile combinations have positive syndrome weight. One spin-zero code branch and two spin-one multiplicity branches suffice for the endpoint recovery. Each spin-one branch carries a three-dimensional spin representation.

### Why three logical levels fail

By Hermitian interlacing a rank-three scalar compression in dimension five must equal the median eigenvalue. The [ramp susceptibility](theorem.md#four-and-six-spins) has median $`35/12`$. The scaled operator $`12B`$ has characteristic polynomial

```math
p_{12B}(u)=(u+9)\big((u+9)^2-76\big)\big((u+9)^2-44\big).
```

The median of $`B`$ is $`-3/4`$ because the two quadratic pairs of the scaled polynomial are each centered at $`-9`$. A common rank-three compression forces $`13/6`$ to be an eigenvalue of $`A+B`$. Exact evaluation in the singlet basis gives $`\det((13/6)I-A-B)=1573/3888`$. Any higher-rank code contains a rank-three subcode. The six-spin device therefore protects exactly two levels against both profiles.

### Generic six-spin profiles with one local field

For any profile $`x^{(1)}`$ and fixed site field $`x^{(2)}`$, the [Li–Poon–Sze theorem](https://arxiv.org/abs/0706.1540) applied to $`A+iB`$ on the five-dimensional singlet guarantees a common rank-two compression. A rank-three compression requires the characteristic polynomial of $`A+B`$ to share a root with the monic polynomial whose roots are the pairwise sums of eigenvalues of $`A`$ and $`B`$. The resultant of those polynomials is polynomial in the profile coordinates because the singlet basis is fixed.

To verify that it is a nonzero polynomial, scale the three operators by twelve at the equally spaced ramp to obtain integer coordinate matrices. Modulo $`19`$, the characteristic polynomial of $`12B`$ is $`(u-5)(u+4)(u+9)^3`$. Let $`p`$ be the characteristic polynomial of $`12A`$. The determinants of $`p(12(A+B)-bI)`$ for $`b=5,-4,-9`$ are respectively $`4,1,17`$ modulo $`19`$. Thus no pairwise sum is a root of the third polynomial in the algebraic closure of the field modulo nineteen. The two monic integer polynomials have nonzero resultant at this profile. A rank-three code can occur only on a proper algebraic subset of profiles, so the generic maximal dimension is two.

## A quantitative qutrit error floor

On the equally spaced device, center the ramp by subtracting $`5/2`$ from each site. This leaves $`A`$ and $`B`$ on the singlet unchanged. Define the two test fields $`E_\pm=G_{1,z}\pm G_{2,z}`$ and apply $`\exp(-i\theta E_\pm)`$ in two separate experiments. They have norm at most five in the chosen units. Their squares compressed to the singlet are $`A\pm2B+I/4`$. Exact inertia gives

```math
\mathrm{med}(A+2B)>13/5,\qquad
\mathrm{med}(A-2B)>22/5.
```

In each threshold test the corresponding shifted form has two negative pivots and three positive pivots. Since the median of $`A`$ is $`35/12`$, the sum of the medians of $`A+2B`$ and $`A-2B`$ exceeds twice that of $`A`$ by more than $`7/6`$.

For any rank-three code and any fixed recovery exact at zero field, take the maximally entangled logical–reference input. Put $`F_\pm=WE_\pm C`$ and decompose it into its component $`I\otimes s_\pm`$ along the ideal Choi ray and a residual $`R_\pm`$. Then its leading angle-squared infidelity coefficient is $`c_\pm=\|R_\pm\|_{\mathrm{HS}}^2/3`$. The vector $`s_\pm`$ is the average of the three diagonal environment vectors of $`F_\pm`$, so $`\|s_\pm\|\le\|F_\pm\|\le 5`$. Consequently the compression $`D_\pm=C^\dagger E_\pm^2 C`$ obeys

```math
\|D_\pm-\|s_\pm\|^2 I\|\le 10\sqrt{3c_\pm}.
```

In particular its width, the difference of its largest and smallest eigenvalues, is at most $`20\sqrt{3c_\pm}`$. Interlacing places each ambient median of $`E_\pm^2`$ on the singlet at most at the largest eigenvalue of $`D_\pm`$. It also places the median of $`A`$ at least at the smallest eigenvalue of $`C^\dagger AC`$. Use $`D_++D_-=2C^\dagger AC+I/2`$ to conclude

```math
\begin{aligned}
\Delta&=\lambda_{\max}(D_+)+\lambda_{\max}(D_-)
           -\lambda_{\min}(D_++D_-),\\
\frac{7}{6}&<\Delta\le 40\sqrt{3\max(c_+,c_-)}.
\end{aligned}
```

Thus at least one static field has a leading quadratic coefficient of at least $`49/172800`$ for this input. The coefficient uses the angle multiplying the centered physical field. A recovery with a nonzero error already at zero field also fails the quartic condition.

## Exchange-only output to a singlet qubit

At the endpoint, append one fresh singlet pair and use four of the eight spins as a four-spin singlet output qubit. The discarded four spins have two singlet copies and three spin-one copies. Allocate one singlet to the original code branch and two spin-one copies to the resolved profile branches. Within each occupied total-spin sector the prescribed mapping of these frames extends to a special unitary on its multiplicity space. The eight-spin spin-zero and spin-one multiplicities have dimensions 14 and 28. [Independent exchange controllability](https://arxiv.org/abs/quant-ph/0004064) on those multiplicities implements the two maps with individually controlled exchange on a connected graph, using swaps for routing if necessary.

Discard the four syndrome spins and score any output outside the target singlet qubit as infidelity. The quartic bound still follows since the exact zeroth- and first-order contributions are in the correct output ray. Keeping the same four-spin output with only the six storage spins leaves two discarded spins. They supply one spin-one copy, whereas both orthogonal profile flags require two copies under an exchange unitary followed by discard. The construction gives a workspace count and an existence result. A native pulse count, continued noise during gates, and an abstract decoded qubit with a reset branch each require separate resources.

[Verification](../verification/README.md) · [Learning milestones](../learning/MILESTONES.md) · [Related work](../references/RELATED_WORK.md)
