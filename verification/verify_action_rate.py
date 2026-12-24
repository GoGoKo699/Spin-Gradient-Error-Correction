"""Small independent checks for the extensive-action storage bounds. NumPy only."""
from functools import reduce
from itertools import product
from math import comb, log2, pi, sinh
import numpy as np

I = np.eye(2, dtype=complex)
X, Y, Z = [np.array(a, dtype=complex) for a in (
    [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
rng = np.random.default_rng(271828)


def kron(*items):
    return reduce(np.kron, items)


def gaussian(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def evol(H, time=1.0):
    e, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * time * e)) @ v.conj().T


def orth(a):
    u, s, _ = np.linalg.svd(a, full_matrices=False)
    return u[:, s > 1e-9]


def norm(a):
    return np.linalg.norm(a, 2)


def singlet_and_shells():
    n = 4
    d = 2**n
    p = [[kron(*(a if k == j else I for k in range(n)))
          for j in range(n)] for a in (X, Y, Z)]
    J = [sum(pa) / 2 for pa in p]
    e, u = np.linalg.eigh(sum(a @ a for a in J))
    C = u[:, e < 1e-9]
    assert C.shape == (d, 2)
    psi = C.reshape(-1) / np.sqrt(2)  # physical spins then reference
    prev = np.zeros((d * 2, d * 2))
    span = psi[:, None]
    shells = []
    for _ in range(n + 1):
        proj = span @ span.conj().T
        shells.append(kron(proj - prev, I))  # bath last
        prev = proj
        span = orth(np.hstack([span] + [kron(a, I) @ span for pa in p for a in pa]))
    assert norm(prev - np.eye(d*2)) < 1e-9
    N = sum(j * s for j, s in enumerate(shells))
    B = kron(J[0] @ J[0], I, Z) + kron(J[2], I, Y)
    assert norm(N @ B - B @ N) < 1e-9
    K = sum(rng.normal() * kron(a, I, b) for pa in p for a in pa for b in (X, Y, Z))
    K /= norm(K)
    for i, left in enumerate(shells):
        for j, right in enumerate(shells):
            if abs(i-j) > 1:
                assert norm(left @ K @ right) < 1e-9
    # A free exchange preserves total spin, yet acts on multiplicity.
    # Treating it as an allowed free background would break this proof.
    bad = kron(sum(pa[0] @ pa[1] for pa in p), I, I)
    assert norm(N @ bad - bad @ N) > 1
    # A quadratic term is outside the permitted perturbations.
    assert norm(shells[2] @ bad @ shells[0]) > 1
    h = 0.37
    v = evol(B, 1.13) @ evol(B + K, h) @ kron(psi, np.array([1, 0]))
    tail = np.linalg.norm(sum(shells[2:]) @ v)**2
    s = np.arccosh(2 / h)
    bound = np.exp(2*h*sinh(s)-4*s)
    assert 1e-8 < tail <= bound < 1
    print(f"Four-spin tail {tail:.8f}, bound {bound:.8f}")


def full_pauli_average():
    n, k = 3, 2
    d = 2**n
    C = np.linalg.qr(gaussian((d, k)))[0]
    W = np.linalg.qr(gaussian((d, d)))[0].reshape(d//k, k, d)
    phi = np.eye(k).reshape(-1) / np.sqrt(k)
    encoded = kron(C, I) @ phi
    totals = np.zeros(n + 1)
    for tup in product(range(4), repeat=n):
        w = sum(j != 0 for j in tup)
        word = kron(*[(I, X, Y, Z)[j] for j in tup])
        H = sum([np.zeros((d,d), complex)] + [
            (pi/2) * kron(*[(I, X, Y, Z)[j] if idx == m else I for idx in range(n)])
            for m, j in enumerate(tup) if j])
        assert abs(norm(H) - w*pi/2) < 1e-10
        U = evol(H)
        assert norm(U - (-1j)**w * word) < 1e-10
        recovered = (kron(W.reshape(d, d) @ U, I) @ encoded).reshape(-1, k*k)
        totals[w] += np.linalg.norm(recovered @ phi)**2
    assert abs(totals.sum() - d**2 / k**2) < 1e-10
    print(f"Full Pauli fidelity sum {totals.sum():.8f}")


def rates():
    alpha, beta = 0.01, 0.011
    n = 2000
    V = lambda w: sum(comb(n,j)*3**j for j in range(w+1))
    D = comb(n,n//2)//(1+n//2)
    t = int(np.ceil(beta*n))
    k = (D-1)//V(2*t)**2 + 1
    lower = log2(k)/n
    upper = 1-log2(V(int(2*alpha*n/pi)))/(2*n)
    assert 0.5 < lower < upper < 1
    print(f"Finite-size rates {lower:.6f}, {upper:.6f} (unit average fidelity threshold)")


if __name__ == "__main__":
    singlet_and_shells()
    full_pauli_average()
    rates()
