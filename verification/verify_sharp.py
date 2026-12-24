"""Independent finite checks of restricted error, reversed blocks and bath path."""
import numpy as np
from itertools import combinations
from math import comb, log2
from verify_action_rate import I, X, Y, Z, kron, norm


def restricted():
    n = 4
    N = 2**n
    paulis = [kron(*(p if k == j else I for k in range(n))) for p in (X,Y,Z) for j in range(n)]
    e,U = np.linalg.eigh(sum(sum(paulis[j:j+n]) @ sum(paulis[j:j+n]) for j in (0,n,2*n)))
    C = U[:, e < 1e-9]
    D = C.shape[1]
    words = np.stack([C] + [p @ C for p in paulis]).reshape(1+3*n,-1)
    # The naive unquotiented Pauli dictionary has exact linear dependencies.
    assert norm(sum(words[-n:])) < 1e-9
    _,s,right = np.linalg.svd(words,full_matrices=False)
    L = np.count_nonzero(s>1e-9)
    E = np.sqrt(D) * right[:L].reshape(L,N,D)
    assert L == 1 + 3*(n-1)
    assert norm(sum(a.conj().T @ a for a in E) - np.eye(D)*L) < 1e-9
    S = sum(a @ a.conj().T for a in E) / D
    # The restricted word image decomposes as 1 singlet, 3 spin-one copies.
    assert np.allclose(np.linalg.eigvalsh(S), [0]*5 + [0.5]*2 + [1]*9)
    k = 2
    A = np.zeros((D*k,N,k*L),complex)
    for a in range(D):
        for x in range(k):
            A[a*k+x,:,x*L:(x+1)*L] = E[:,:,a].T / np.sqrt(D)
    blocks = np.einsum("uni,vnj->uvij",A.conj(),A)
    assert norm(sum(blocks[u,u] for u in range(D*k)) - np.eye(k*L)) < 1e-9
    dim = D*k*k*L
    direct = blocks.transpose(0,2,1,3).reshape(dim,dim)
    reverse = blocks.transpose(1,2,0,3).reshape(dim,dim)
    assert abs(norm(direct)-k*norm(S)) < 1e-9
    assert norm(reverse) <= L/D + 1e-9
    assert norm(direct-reverse) > 0.1
    print(f"Restricted rank {L} from {1+3*n} words, block norms {norm(direct):.5f}, {norm(reverse):.5f}")


def polar_recovery(n):
    """Work entirely in the balanced-weight basis to test the Z sector."""
    k = 2
    sites = range(n)
    parent = list(combinations(sites, n // 2))
    children = {bits: j for j, bits in enumerate(combinations(sites, n // 2 - 1))}
    # Kernel of collective spin raising on the balanced slice.
    rows = []
    columns = []
    Zs = np.ones((len(parent), n))
    for j, bits in enumerate(parent):
        Zs[j, bits] = -1
        for i in range(len(bits)):
            rows.append(children[bits[:i] + bits[i+1:]])
            columns.append(j)
    rows, columns = np.array(rows), np.array(columns)

    def apply(indices, source, size, x):
        y = np.zeros((size,k))
        np.add.at(y, indices, x[source])
        return y

    # On the zero-magnetization slice, J_minus J_plus has eigenvalues
    # spin*(spin+1). Multiply the factors in descending spin order.
    def raising(x):
        return apply(rows, columns, len(children), x)

    rng = np.random.default_rng(3128)
    sample = rng.normal(size=(len(parent), k))
    projected = sample.copy()
    for spin in range(n//2,0,-1):
        J2 = apply(columns, rows, len(parent), raising(projected))
        projected -= J2/(spin*(spin+1))
    C = np.linalg.qr(projected)[0]
    assert norm(raising(C)) < 1e-10
    # Remove the collective null mode. Permutations and total Z give the
    # normalized restricted pair Gram n/(n-1) on the orthogonal subspace.
    basis = np.linalg.qr(np.eye(n)[:,1:] - np.eye(n)[:,[0]])[0]
    contrasts = Zs @ basis * np.sqrt((n-1) / n)
    F = np.column_stack((np.ones(len(parent)), contrasts))
    M = (F[:,:,None] * C[:,None,:]).reshape(len(parent), n*k)
    epsilon = norm(M.T @ M - np.eye(n*k))
    if n == 12:
        # A particular finite sample can miss the sufficient Gram test.
        assert 0.5 < epsilon < 1
        print(f"12-spin sample misses the sufficient test ({epsilon:.6f})")
        return
    assert 0 < epsilon < 0.5
    U, _, Vh = np.linalg.svd(M, full_matrices=False)
    polar = U @ Vh
    assert norm(polar.T @ polar - np.eye(n*k)) < 1e-10
    assert norm(polar-M) <= epsilon
    # A single coherent error superposition applied to a Bell input.
    packet = rng.normal(size=n) + 1j * rng.normal(size=n)
    damaged = (F @ packet)[:,None] * C
    damaged /= np.linalg.norm(damaged)
    decoded = (polar.T @ damaged).reshape(n, k, k)
    success = np.linalg.norm(np.trace(decoded,axis1=1,axis2=2))**2 / k
    assert 0 < 1-success <= epsilon**2/(1-epsilon)
    print(f"{n}-spin Gram error {epsilon:.6f}, conditional Z-sector fidelity {success:.6f}")


def spin_bound():
    # Count magnetic weights by integer convolution. Subtract adjacent
    # counts to find spin multiplicities without a concentration estimate.
    for n in (40, 100, 500):
        t = n//10
        count = [0]*(t+1)
        weights = np.array([1],dtype=object)
        volume = 0
        for w in range(t+1):
            if w:
                weights = np.convolve(weights, [1,1,1])
            volume += comb(n,w)*3**w
            for j in range(w+1):
                multiplicity = weights[w+j] - (weights[w+j+1] if j<w else 0)
                count[j] += comb(n,w)*(2*j+1)*multiplicity
        assert sum(count) == volume
        for j, size in enumerate(count):
            r = n//2-j
            sector = (2*j+1)*(comb(n,r)-comb(n,r-1))
            assert size*2**n <= (n+1)**2 * volume * sector
    alpha = 0.01
    rate = 1 + (1-alpha)*log2(1-alpha) + alpha*log2(alpha/3)
    assert 0.90335 < rate < 0.90336
    print(f"Hashing lower bound at action density 0.01 is {rate:.8f}")


def path_signs():
    # Three different physical sites, with a complex Y factor.
    p = [kron(X,I,I),kron(I,Y,I),kron(I,I,Z)]
    d = 8
    charged = np.zeros((6*d,6*d),complex)
    free = charged.copy()
    gauge = charged.copy()
    cumulative = np.eye(d)
    def sl(i):
        return slice(i*d,(i+1)*d)
    gauge[sl(0),sl(0)] = cumulative
    for j,P in enumerate([np.eye(d)]+p+[np.eye(d)],1):
        H = free if j in (1,5) else charged
        H[sl(j),sl(j-1)] = H[sl(j-1),sl(j)] = P/2
        cumulative = P @ cumulative
        gauge[sl(j),sl(j)] = cumulative
    bare = np.diag(np.ones(5),1)/2
    bare = bare+bare.T
    assert norm(gauge.conj().T@(free+charged)@gauge - kron(bare,np.eye(d))) < 1e-9
    assert norm(charged) < 1
    assert np.allclose(cumulative,kron(X,Y,Z))
    assert abs(norm(charged) - np.cos(np.pi/5)) < 1e-9
    print(f"Charged path norm {norm(charged):.7f}")


def packet(m,sign):
    w = m*m
    j = np.arange(-4*m,w+4*m+1)
    u = (j+2*m)/m
    v = (sign*1j)**j * np.maximum(0,1-u*u)**5
    v = v/np.linalg.norm(v)
    # Odd periodic extension gives the finite Dirichlet path propagator via FFT.
    odd = np.r_[0,v,0,-v[::-1]]
    y = np.fft.ifft(np.fft.fft(odd)*np.exp(-1j*(w+4*m)*np.cos(2*np.pi*np.fft.fftfreq(len(odd)))))
    y = y[1:len(j)+1]
    assert abs(np.linalg.norm(y)-1)<1e-9
    return np.linalg.norm(y[j<w])**2


if __name__ == "__main__":
    restricted()
    polar_recovery(12)
    polar_recovery(14)
    spin_bound()
    path_signs()
    errs = [packet(m,-1) for m in (16,32,64,128)]
    assert np.all(np.diff(errs)<0) and errs[-1] < 1e-3
    print("Leftover packet weights", [f"{x:.3g}" for x in errs])
