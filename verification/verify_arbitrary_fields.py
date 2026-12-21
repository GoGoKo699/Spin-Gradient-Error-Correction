"""Verify the all-site singlet encoder, site Gram and fixed endpoint recovery."""
from fractions import Fraction
from itertools import product
from math import comb

import numpy as np
from verify_spin_gradient import (
    check_shared_bath_schedule, collective_components, recovery_for_code,
)


def real_block_basis():
    """Unnormalized real pair-singlet and triplet-triplet singlets."""
    u = [0] * 16
    v = [0] * 16
    for label, coefficient in ((5, 1), (6, -1), (9, -1), (10, 1)):
        u[label] = coefficient
        v[label] = -1
    v[3] = v[12] = 2
    return u, v


def check_exact_block():
    """Rational Gram test, total-spin-zero and representation dimensions."""
    u, v = real_block_basis()
    assert sum(a * b for a, b in zip(u, v)) == 0
    norms = [sum(a * a for a in w) for w in (u, v)]
    assert norms == [4, 12]
    for w in (u, v):
        assert all(value == 0 or label.bit_count() == 2 for label, value in enumerate(w))
        raised = [0] * 16
        for label, value in enumerate(w):
            for site in range(4):
                if (label >> site) & 1:
                    raised[label ^ (1 << site)] += value
        assert raised == [0] * 16
    # The diagonal expectation of a real symmetric matrix in either logical
    # Y eigenstate is half its normalized basis trace.
    for i, j in product(range(4), repeat=2):
        zpair = [Fraction((-1) ** (((label >> i) & 1) + ((label >> j) & 1)), 4)
                 for label in range(16)]
        diagonal = [sum(Fraction(a * a, norm) * z for a, z in zip(w, zpair))
                    for w, norm in zip((u, v), norms)]
        assert sum(diagonal) / 2 == (Fraction(1, 4) if i == j else Fraction(-1, 12))
    # The selected pair exchange is diagonal with different eigenvalues.
    def swap01(w):
        return [w[label ^ (3 if (label & 1) != ((label >> 1) & 1) else 0)]
                for label in range(16)]
    assert swap01(u) == [-a for a in u]
    assert swap01(v) == v
    def multiplicity_one(n):
        return comb(n, n // 2 - 1) - (comb(n, n // 2 - 2) if n >= 4 else 0)
    assert [multiplicity_one(n) for n in (4, 6, 8, 10)] == [3, 9, 28, 90]
    assert comb(2, 1) - comb(2, 0) == 1
    assert comb(4, 2) - comb(4, 1) == 2
    print("Exact four-spin Gram: diagonal 1/4, off diagonal -1/12; pair exchange ±1.")
    print("Exact spin-one multiplicities: d1(4)=3, d1(6)=9, d1(8)=28.")


def parity_code(blocks):
    u, v = real_block_basis()
    u = np.asarray(u) / 2
    v = np.asarray(v) / np.sqrt(12)
    signs = ((u + 1j * v) / np.sqrt(2), (u - 1j * v) / np.sqrt(2))
    words = []
    for labels in product(range(2), repeat=blocks):
        if sum(labels) % 2:
            continue
        word = np.array([1.0 + 0.0j])
        for label in labels:
            word = np.kron(word, signs[label])
        words.append(word)
    return np.column_stack(words)


def site_images(code, site):
    """Apply spin-half X,Y,Z at one site without a dense operator."""
    labels = np.arange(code.shape[0])
    sign = 1 - 2 * ((labels >> site) & 1)
    flipped = labels ^ (1 << site)
    return (code[flipped] / 2, -1j * sign[:, None] * code[flipped] / 2,
            sign[:, None] * code / 2)


def check_parity_code(blocks):
    """Full error Gram including every cross-block product."""
    n = 4 * blocks
    k = 1 << (blocks - 1)
    code = parity_code(blocks)
    assert code.shape == (1 << n, k)
    images_by_site = [site_images(code, site) for site in range(n)]
    for a in range(3):
        np.testing.assert_allclose(sum(images[a] for images in images_by_site), 0, atol=1e-12)
    images = np.column_stack((code, *(image for images in images_by_site for image in images)))
    block_gram = np.eye(4) / 3 - np.ones((4, 4)) / 12
    gram = np.kron(np.eye(blocks), block_gram)
    expected = np.zeros((1 + 3 * n, 1 + 3 * n))
    expected[0, 0] = 1
    expected[1:, 1:] = np.kron(gram, np.eye(3))
    residual = np.max(np.abs(images.conj().T @ images - np.kron(expected, np.eye(k))))
    assert residual <= 1e-12
    assert np.linalg.matrix_rank(gram, tol=1e-12) == 3 * blocks
    print(f"{n}-spin parity code, logical dimension {k}: error-product residual {residual:.3g}, site Gram rank {3 * blocks}.")
    return code


def check_eight_spin_history(code):
    """Construct every positive syndrome and exercise distinct local fields."""
    n = 8
    fields = [collective_components(np.eye(n)[site]) for site in range(n)]
    helmert = np.array([[1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3]], dtype=float)
    helmert /= np.linalg.norm(helmert, axis=1)[:, None]
    gradients = []
    for block in range(2):
        for mode in helmert:
            gradients.extend(np.sqrt(3) * component for component in collective_components(
                np.pad(mode, (4 * block, 4 * (1 - block)))
            ))
    assert len(gradients) == 18
    recovery = recovery_for_code(code, gradients, np.eye(2))
    assert len(recovery[0]) == 19  # identity + 6 spatial modes × 3 spin components
    jx, jy, jz = collective_components([1] * n)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1.0, -1.0])
    # All eight local fields appear in the three steps, with noncommuting
    # coefficient operators on one bath. The background is not weakened.
    schedule = [
        (0.23, 1.7 * np.kron(jx, z) - 0.6 * np.kron(jy, y),
         np.kron(fields[0][0], x) + 0.7 * np.kron(fields[1][2], y)
         - 0.3 * np.kron(fields[4][1], z)),
        (0.32, 0.8 * np.kron(jz, x) - 1.1 * np.kron(jx, y),
         np.kron(fields[2][1], z) + 0.5 * np.kron(fields[5][0], x)
         + 0.4 * np.kron(fields[6][2], y)),
        (0.34, 0.9 * np.kron(jy, z) + 0.3 * np.kron(jz, y),
         0.8 * np.kron(fields[3][0], y) - 0.4 * np.kron(fields[7][2], x)),
    ]
    print("Eight-spin fixed decoder with noncommuting local fields on a shared bath:")
    check_shared_bath_schedule(code, recovery, schedule, [0.61, 0.39])


def main():
    check_exact_block()
    code = check_parity_code(2)
    check_parity_code(3)
    check_eight_spin_history(code)
    print("All-site checks passed. The minimality and uniform bounds follow from the analytic proof.")


if __name__ == "__main__":
    main()
