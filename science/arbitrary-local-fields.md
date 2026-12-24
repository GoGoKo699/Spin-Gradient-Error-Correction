# Singlet storage without spatial calibration

A decoder compiled for one or two known profiles need not correct a third. This page asks how many spins are necessary when the spatial field is completely unknown. **Eight spins suffice and are necessary to protect one logical qubit.** The protection remains deterministic and requires no storage-time operation. The proof counts the spin-one multiplicity and handles the possible degeneracies of the error Gram matrix; the encoder uses two four-spin singlets and one parity constraint.

## Model and exact recovery criterion

Retain the [background and fidelity contract](theorem.md#model-and-criterion), with even $`n`$, spin operators $`S_i^a=\sigma_i^a/2`$, and a code isometry $`C`$ into total spin zero. The weak interaction now allows every site and every Cartesian component independently:

```math
H_{\mathrm g}(t)=\sum_{i=1}^n\sum_{a=x,y,z}S_i^a\otimes B_{i,a}(t),
\qquad h=\int_0^T\|H_{\mathrm g}(t)\|\,dt.
```

The coefficients are unknown and need not commute, either with each other or with the collective background. They may act on a common bath. As before, the initial bath is independent of the encoded logical state and its reference. The background propagator at every intermediate time acts trivially on the multiplicity space of each total-spin sector. The norm-Dyson assumption is unchanged. A single deterministic recovery must work across all interactions, strengths, backgrounds and bath states; all attempts count.

A necessary and sufficient condition for worst-case reference-entangled infidelity of order $`h^4`$ under this contract is

```math
C^\dagger S_i^z S_j^z C = g_{ij} I_k
\qquad (1\le i,j\le n),
```

where $`k`$ is the logical dimension. The real symmetric matrix $`g`$ is positive semidefinite. This one-axis criterion tests arbitrary vector fields because spin symmetry gives

```math
P_0 S_i^a P_0=0,\qquad
P_0 S_i^a S_j^b P_0=\delta_{ab}A_i^\dagger A_j,
```

with reduced maps $`A_i`$ from the spin-zero to spin-one multiplicity spaces, common to all Cartesian components at each site. In particular, $`A_i^\dagger A_j=P_0S_i^zS_j^z P_0`$ on the singlet. The identity and all single-site Pauli errors consequently satisfy the exact Knill–Laflamme conditions on this code.

**Why the condition is necessary.** Let $`W`$ be the Stinespring isometry of any candidate fixed recovery. Test zero background and a trivial bath using the same recovery for the static Hamiltonians $`S_i^z`$. For the maximally entangled logical–reference input, zero-field correctness puts the recovered vector on the ideal logical–reference ray. Quartic infidelity under each static test at angle $`\epsilon`$ implies that the orthogonal amplitude is of order $`\epsilon^2`$. Hence its derivative at zero vanishes. By the full-Schmidt-rank correspondence, $`W S_i^z C`$ factors as the logical identity tensored with a syndrome vector $`|q_i\rangle`$. Isometry preservation gives $`C^\dagger S_i^z S_j^z C=\langle q_i|q_j\rangle I_k`$. The Cartesian reduction then yields the other error products. This uses the same recovery across tests; a field-dependent recovery, or a sequence of recoveries chosen as the strength decreases, is a different contract.

**Why it is sufficient.** If $`g=V\mathrm{diag}(\gamma) V^{\mathsf T}`$ is an orthogonal eigenbasis, each positive mode $`v_\ell`$ yields the multiplicity-space isometry

```math
D_\ell=\frac{\sum_i (v_\ell)_i A_i C}{\sqrt{\gamma_\ell}}.
```

Their ranges are orthogonal since $`D_\ell^\dagger D_{\ell'}=\delta_{\ell\ell'}I_k`$. The zero modes annihilate the code. The decoder inverts these isometries and discards the spin representation and mode flag, with a separate singlet branch and an arbitrary fixed logical output on the complement. In every first-order Dyson term the background before the perturbation acts only on the bath, and the background after it acts only on spin one and the bath. It cannot change any multiplicity image. Thus the zeroth and first orders all factor into the untouched logical–reference vector times a syndrome–bath vector, even when their coefficients share a bath. The norm of the remaining terms is at most $`e^h-1-h`$. Squaring the amplitude outside that ideal ray gives the same nonasymptotic bound as for the calibrated decoder:

```math
1-F_{\mathrm e}\le \min\{1,(e^h-1-h)^2\}.
```

This proof extends the [joint-profile construction](two-profile-recovery.md#joint-susceptibility-and-fixed-recovery) to all site profiles; it requires no gradient calibration. It does not assume independent stochastic errors, and does not establish a white-noise limit or protection against arbitrary higher-weight perturbations.

## Why fewer than eight spins cannot work

Let $`d_1(n)=\binom{n}{n/2-1}-\binom{n}{n/2-2}`$ be the spin-one multiplicity for even $`n\ge2`$ (a binomial with a negative lower index is zero). The orthogonal multiplicity isometries require

```math
k\mathrm{rank}(g)\le d_1(n).
```

The dimension argument alone does not prove the six-spin obstruction: the uniform profile belongs to the kernel, and more null modes could reduce the required syndrome dimension. The following argument characterizes any such extra null mode.

### An extra null mode splits the singlet into clusters

Let $`v`$ be a real vector in the kernel of $`g`$, and define $`G_v^a=\sum_i v_i S_i^a`$. The scalar Gram condition gives $`(G_v^z C)^\dagger(G_v^z C)=0`$, so $`G_v^z C=0`$. The code is a singlet, and rotating the physical axis shows that all three components annihilate the code. The collective generators annihilate it as well. For each nonnegative integer $`p`$, write $`L_p^a=\sum_i v_i^p S_i^a`$, with $`v_i^0=1`$. Thus the collective generators are $`L_0^a`$ and the null-profile generators are $`L_1^a`$. The site commutation relations imply

```math
[L_p^a,L_q^b]=i\sum_c\epsilon_{abc} L_{p+q}^c.
```

If both operators on the left annihilate every stored vector, their commutator does too. Starting with powers zero and one, induction shows that each component for every power annihilates the code. For the distinct real values taken by $`v_i`$, the Vandermonde matrix is invertible. Taking real linear combinations of the powers therefore shows that the collective generators on each equal-value cluster also annihilate the code. Every cluster must be a singlet separately. The full code thus lies in the tensor product of those cluster singlets. Odd clusters have no spin zero and cannot occur for a nonzero code.

### The six-spin obstruction

For six spins, $`d_1(6)=9`$. If $`k\ge2`$, then $`\mathrm{rank}(g)\le4`$. The kernel has dimension at least two and contains the uniform profile. Because $`g`$ is real, there is a nonconstant real null vector. Its equal-value clusters give a nontrivial even partition of six. A partition into three pairs has only one product-singlet dimension. A partition into four spins and a pair has singlet dimension two: the four-spin singlet space tensored with a fixed two-spin singlet. A qubit code must occupy this entire space. In that four-spin sector the pair exchange has two different eigenvalues, or equivalently $`P_0\,\mathbf S_i\cdot\mathbf S_j\,P_0`$ has eigenvalues $`-3/4`$ and $`1/4`$ for a selected pair. It cannot be a scalar on the full code. The single-axis error-product condition would make it scalar by spin symmetry, a contradiction. No six-spin code of dimension at least two admits the required recovery.

The two-spin singlet has dimension one. The four-spin singlet has dimension two, but its entire space has the same nonscalar pair susceptibility just used above. Odd numbers of spin-half particles have no singlet. This excludes all smaller registers.

## An exact encoder at eight spins

In a four-spin block, first couple the spins in two pairs. Use the real orthonormal singlet basis $`|0\rangle_B,|1\rangle_B`$, where the former is the product of the two pair singlets and the latter couples two spin-one triplets to total spin zero. Let

```math
|+i\rangle_B=\frac{|0\rangle_B+i|1\rangle_B}{\sqrt2},\qquad
|-i\rangle_B=\frac{|0\rangle_B-i|1\rangle_B}{\sqrt2}.
```

Take two such blocks, A and B. The encoder is

```math
|0\rangle_L\longmapsto |+i\rangle_A|+i\rangle_B,\qquad
|1\rangle_L\longmapsto |-i\rangle_A|-i\rangle_B.
```

Each same-block product $`S_i^zS_j^z`$ restricts to a real symmetric matrix on the real singlet basis. Such a matrix can contain only the identity and the logical $`X,Z`$ operators, not the logical $`Y`$. Its two diagonal expectations in $`|+i\rangle_B,|-i\rangle_B`$ are equal to half its trace. The cross matrix element between the two stored words vanishes because their other block states are orthogonal. If the two sites belong to different blocks, the compression of the product is zero: each individual spin operator has zero compression to its own block singlet. Hence the full Gram condition holds.

More explicitly, the same-block Gram matrix is

```math
g_B=\frac{1}{3}I_4-\frac{1}{12}\mathbf1\mathbf1^{\mathsf T}.
```

The diagonal entries are $`1/4`$. For an off-diagonal entry, the trace of the pair exchange on the four-spin singlet space is zero; using $`P_{ij}=2\mathbf S_i\cdot\mathbf S_j+I/2`$ and rotational invariance gives the expectation $`-1/12`$. Each block Gram matrix has three positive eigenvalues $`1/3`$ and one zero eigenvalue. Two blocks give $`g=g_A\oplus g_B`$ of rank six, so the inverse syndrome decoder uses six orthogonal spin-one multiplicity flags besides its spin-zero flag. The corrected subspace has dimension $`2(1+3\cdot6)=38`$ inside the eight-spin Hilbert space.

For any larger even register the eight-spin qubit can be padded by fixed singlet pairs, whose within-pair susceptibilities are scalar and whose cross-cluster products vanish. Thus eight is a sharp existence threshold among even registers, not merely an isolated feasible size.

The two blocks are not an assumption about the bath or noise. They define the encoder only. Their fields can all fluctuate independently. The code uses a parity constraint which erases the in-block error-product distinction without requiring a separate full quantum error-correcting code for an arbitrary encoded-block error.

## An exact block-architecture dimension law

For any integer $`m\ge1`$, take $`m`$ separate four-spin singlet blocks. The physical storage space is their product, of dimension $`2^m`$, before imposing the code. Write the block basis using the two vectors $`|\pm i\rangle_B`$ and span all their tensor products with an even number of minus labels. The resulting code has dimension

```math
k_{\mathrm{blocks}}(m)=2^{m-1}.
```

In this basis, either traceless real-symmetric logical operator $`X`$ or $`Z`$ flips the sign label of its block. It sends every even-parity word into the orthogonal odd-parity space. Every within-block pair susceptibility thus compresses to its scalar part, including for coherent superpositions of more than two words. A cross-block pair susceptibility compresses to zero exactly as above. The Gram matrix is block diagonal with $`m`$ copies of $`g_B`$, and the decoder and quartic bound apply with no assumption of block-local dynamics during storage. The single-block construction for $`m=1`$ stores only one logical level, so does not encode a qubit.

This dimension is optimal **within the stated block-singlet product space**. Choose any one block and one pair exchange in it. Its compression to that product space has eigenvalues $`-1,+1`$ with equal multiplicities $`2^{m-1}`$. By the scalar-compression dimension bound in the [one-profile theorem](theorem.md#scalar-compression-and-the-dimension-formula), no higher-dimensional code can compress it to a scalar. Thus the parity code attains the optimum for this architecture and encodes $`m-1`$ logical qubits in $`4m`$ spins. The optimum over the unrestricted global singlet sector for larger registers, including the maximal protected dimension at eight spins, is not decided by this architecture theorem.

## Endpoint resources and interpretation

The eight-spin threshold counts storage spins, not generic decoder gates, fresh ancillas or execution time. The direct deterministic inverse uses the code and first-order syndrome subspaces, with projectors and an arbitrary fixed logical output on the complement. With a physical output that is a four-spin singlet qubit, an ideal exchange-only endpoint can append one fresh singlet pair. The remaining six discarded spins have spin-one multiplicity nine, enough for the six independent flags, and spin-zero multiplicity five, enough for the original singlet branch. For each occupied sector the required multiplicity-frame isometry extends to a special unitary, possibly choosing the extension on unused directions. Independent exchange controllability on the occupied multiplicity spaces then supplies an implementation; the result uses the same representation-space control premise as the [two-profile endpoint](two-profile-recovery.md#exchange-only-output-to-a-singlet-qubit). No ancilla other than the fresh singlet pair is required in that exchange-unitary-then-discard construction. Without the pair, four discarded spins have only three spin-one copies and cannot carry six orthogonal multiplicity flags into the same four-spin singlet output. This necessity is for that specified output and deterministic exchange-unitary-then-discard architecture, not for arbitrary CPTP recovery.

The endpoint operation corrects first-order leakage. The bound gives high fidelity for weak total action. Exact correction also covers every channel whose Kraus operators lie in the span of the identity and single-site Pauli errors. Finite local rotations at many sites can contain higher-weight terms, and exchange noise can act inside a spin multiplicity. The pulse count and noise during endpoint gates require separate analysis.

For a growing register, the [action-density problem](action-rate.md) allows a total perturbation proportional to the number of spins. A [different encoder and decoder](sharp.md) achieve a rate approaching one as the action density goes to zero. They allow small residual errors on low-weight terms. Consequently this asymptotic result leaves the exact finite-size dimension problem intact.

[Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md) · [Learning milestones](../learning/MILESTONES.md)
