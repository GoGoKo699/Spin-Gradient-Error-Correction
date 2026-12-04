"""Check the exact spectra and finite recovery examples using Python and NumPy."""

from fractions import Fraction
from itertools import combinations

import numpy as np


def multiply(left, right):
    """Multiply small rational matrices."""
    return [
        [sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def reduced_rows(matrix):
    """Return the rational reduced row echelon form and its pivot columns."""
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    pivots = []
    for column in range(len(rows[0])):
        pivot = next(
            (i for i in range(rank, len(rows)) if rows[i][column]),
            None,
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        leading = rows[rank][column]
        rows[rank] = [value / leading for value in rows[rank]]
        for i, row in enumerate(rows):
            if i != rank and row[column]:
                scale = row[column]
                rows[i] = [a - scale * b for a, b in zip(row, rows[rank])]
        pivots.append(column)
        rank += 1
        if rank == len(rows):
            break
    return rows, pivots


def singlet_basis(weights):
    """Use the kernel of total spin raising in the zero-magnetization sector."""
    n = len(weights)
    down = [frozenset(sites) for sites in combinations(range(n), n // 2)]
    one_fewer = [frozenset(sites) for sites in combinations(range(n), n // 2 - 1)]
    raising = [[int(row < column) for column in down] for row in one_fewer]
    rows, pivots = reduced_rows(raising)
    free = [i for i in range(len(down)) if i not in pivots]
    basis = [[Fraction(i == j) for j in free] for i in range(len(down))]
    for i, pivot in enumerate(pivots):
        basis[pivot] = [-rows[i][j] for j in free]
    labels = [sum(1 << i for i in sites) for sites in down]
    gradient_z = [Fraction(sum(weights), 2) - sum(weights[i] for i in s) for s in down]
    return basis, labels, gradient_z


def diagonal_form(basis, diagonal):
    weighted = [[value * weight for value in row] for row, weight in zip(basis, diagonal)]
    return multiply(list(zip(*basis)), weighted)


def operator_from_form(gram, form):
    dimension = len(gram)
    augmented, pivots = reduced_rows([g + f for g, f in zip(gram, form)])
    assert pivots == list(range(dimension))
    return [row[dimension:] for row in augmented]


def characteristic_polynomial(operator):
    """Return descending monic coefficients via Newton's identities."""
    dimension = len(operator)
    # Newton's identities convert traces of powers into characteristic coefficients.
    coefficients = [Fraction(1)]
    power = operator
    traces = [Fraction(0)]
    for order in range(1, dimension + 1):
        traces.append(sum(power[i][i] for i in range(dimension)))
        coefficient = -sum(
            coefficients[order - j] * traces[j] for j in range(1, order + 1)
        ) / order
        coefficients.append(coefficient)
        power = multiply(power, operator)
    return coefficients


def susceptibility_polynomial(basis, gradient_z):
    gram = multiply(list(zip(*basis)), basis)
    form = diagonal_form(basis, [value**2 for value in gradient_z])
    return characteristic_polynomial(operator_from_form(gram, form))


def convolve(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    value = Fraction(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            value = -value
        diagonal = rows[column][column]
        value *= diagonal
        for i in range(column + 1, len(rows)):
            scale = rows[i][column] / diagonal
            rows[i] = [entry - scale * leading for entry, leading in zip(rows[i], rows[column])]
    return value


def combine_matrices(left, right, weight):
    return [[a + weight * b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(left, right)]


def check_generic_obstruction(a_matrix, b_matrix):
    """Certify the eigenvalue-sum obstruction in the finite field of order 19."""
    prime = 19
    scaled_a = [[12 * value for value in row] for row in a_matrix]
    scaled_b = [[12 * value for value in row] for row in b_matrix]
    assert all(value.denominator == 1 for matrix in (scaled_a, scaled_b) for row in matrix for value in row)
    a_polynomial = characteristic_polynomial(scaled_a)
    b_polynomial = characteristic_polynomial(scaled_b)
    root_factorization = convolve(convolve([1, -5], [1, 4]), [1, 27, 243, 729])
    assert all((a - b) % prime == 0 for a, b in zip(b_polynomial, root_factorization))
    scaled_sum = combine_matrices(scaled_a, scaled_b, 1)
    size = len(scaled_sum)
    identity = [[int(i == j) for j in range(size)] for i in range(size)]
    for root, expected in zip((5, -4, -9), (4, 1, 17)):
        shifted_sum = combine_matrices(scaled_sum, identity, -root)
        evaluation = identity
        for coefficient in a_polynomial[1:]:
            evaluation = combine_matrices(multiply(evaluation, shifted_sum), identity, coefficient)
            evaluation = [[value % prime for value in row] for row in evaluation]
        assert determinant(evaluation) % prime == expected


def check_two_profile_exact(basis, ramp, local):
    """Check the exact encoder, rank-three obstruction, and inertia witnesses."""
    ramp_square = [value**2 for value in ramp]
    cross_products = [x * y for x, y in zip(ramp, local)]
    gram = multiply(list(zip(*basis)), basis)
    a_form = diagonal_form(basis, ramp_square)
    b_form = diagonal_form(basis, cross_products)
    a_matrix = operator_from_form(gram, a_form)
    b_matrix = operator_from_form(gram, b_form)
    b_coefficients = convolve(convolve([4, 3], [144, 216, 5]), [144, 216, 37])
    assert characteristic_polynomial(b_matrix) == [Fraction(value, 82944) for value in b_coefficients]

    shift = combine_matrices(combine_matrices(a_form, b_form, 1), gram, Fraction(-13, 6))
    assert -determinant(shift) / determinant(gram) == Fraction(1573, 3888)
    for sign, threshold in ((1, Fraction(13, 5)), (-1, Fraction(22, 5))):
        shift = combine_matrices(combine_matrices(a_form, b_form, 2 * sign), gram, -threshold)
        minors = [Fraction(1)] + [
            determinant([row[:size] for row in shift[:size]]) for size in range(1, 6)
        ]
        pivots = [current / previous for previous, current in zip(minors, minors[1:])]
        assert sum(value < 0 for value in pivots) == 2
        assert sum(value > 0 for value in pivots) == 3
    check_generic_obstruction(a_matrix, b_matrix)

    coefficients = [[0, 2], [-1, 6], [1, 6], [0, -8], [0, 7]]
    code = multiply(basis, coefficients)
    diags = ([1] * len(ramp), ramp_square, cross_products, [value**2 for value in local])
    for diagonal, expected in zip(diags, ((12, 1716), (35, 5005), (-5, -715), (3, 429))):
        assert diagonal_form(code, diagonal) == [[expected[0], 0], [0, expected[1]]]
    print("Two-profile qubit: exact compression, qutrit obstruction, and inertia verified.")
    return code


def collective_components(weights):
    """Construct the three weighted Pauli sums in the computational basis."""
    dimension = 1 << len(weights)
    gx, gy, gz = np.zeros((3, dimension, dimension), dtype=complex)
    for label in range(dimension):
        for site, weight in enumerate(weights):
            flipped = label ^ (1 << site)
            sign = -1 if label & (1 << site) else 1
            gx[flipped, label] += weight / 2
            gy[flipped, label] += 1j * sign * weight / 2
            gz[label, label] += sign * weight / 2
    return gx, gy, gz


def singlet_eigensystem(basis, labels, gradient_z, physical_dimension):
    singlet, _ = np.linalg.qr(np.array(basis, dtype=float))
    diagonal = np.array(gradient_z, dtype=float)
    values, vectors = np.linalg.eigh(singlet.T @ (diagonal[:, None] ** 2 * singlet))
    eigenstates = np.zeros((physical_dimension, len(values)))
    eigenstates[labels, :] = singlet @ vectors
    return values, eigenstates


def mix_extremes(values, eigenstates, target):
    weight = (values[-1] - target) / (values[-1] - values[0])
    return np.sqrt(weight) * eigenstates[:, 0] + np.sqrt(1 - weight) * eigenstates[:, -1]


def recovery_for_code(code, gradients, susceptibility):
    """Invert the polar syndrome isometry and reset the uncorrected subspace."""
    eigenvalues, eigenvectors = np.linalg.eigh(susceptibility)
    retained = eigenvalues > 1e-12
    support = eigenvectors[:, retained]
    normalized = code @ (support / np.sqrt(eigenvalues[retained]))
    copies = [gradient @ normalized for gradient in gradients]
    code_and_errors = np.column_stack([code, *copies])
    np.testing.assert_allclose(
        code_and_errors.conj().T @ code_and_errors,
        np.eye(code_and_errors.shape[1]),
        atol=1e-12,
    )
    known_branches = [code.conj().T, *(support @ copy.conj().T for copy in copies)]
    failure = np.eye(code.shape[0]) - code_and_errors @ code_and_errors.conj().T
    np.testing.assert_allclose(failure @ failure, failure, atol=1e-12)
    return known_branches, failure


def propagate(hamiltonian, time, state):
    energies, vectors = np.linalg.eigh(hamiltonian)
    return vectors @ (np.exp(-1j * time * energies)[:, None] * (vectors.conj().T @ state))


def orthogonal_weight(branch, target):
    overlap = np.vdot(target, branch)
    residual = branch - overlap * target
    return np.linalg.norm(residual) ** 2


def recovered_infidelity(state, bath_dimension, target, recovery):
    """Evaluate exact CPTP entanglement infidelity on a chosen purification."""
    branches, failure = recovery
    physical = state.reshape(failure.shape[0], bath_dimension, target.shape[1])
    infidelity = 0.0
    for bath in range(bath_dimension):
        spin_reference = physical[:, bath, :]
        infidelity += sum(
            orthogonal_weight(branch @ spin_reference, target) for branch in branches
        )
        failed = failure @ spin_reference
        # Each failed physical coordinate is decoded as the fixed logical ket |0>.
        overlaps = failed @ target[0, :].conj()
        infidelity += np.linalg.norm(failed) ** 2 - np.linalg.norm(overlaps) ** 2
    return infidelity


def check_static(code, gradients, recovery):
    target = np.eye(code.shape[1]) / np.sqrt(code.shape[1])
    initial = code @ target
    elapsed = (0.04, 0.02, 0.01, 0.005, 0.0025)
    passive_rates = []
    recovered_rates = []
    print("Static z gradient, maximally entangled qutrit input")
    print("angle       passive infidelity    recovered infidelity")
    for t in elapsed:
        state = propagate(gradients[2], t, initial)
        passive = orthogonal_weight(state, initial)
        recovered = recovered_infidelity(state, 1, target, recovery)
        passive_rates.append(passive / t**2)
        recovered_rates.append(recovered / t**4)
        print(f"{t:9.4g} {passive:20.10g} {recovered:20.10g}")
    np.testing.assert_allclose(passive_rates[-2:], [35 / 12] * 2, rtol=1e-4)
    assert 0 < recovered_rates[-1] < 5
    np.testing.assert_allclose(recovered_rates[-3:], [recovered_rates[-1]] * 3, rtol=1e-3)


def check_static_frontier(values, eigenstates, gradients):
    """At rank four, compare the polar decoder with the sharp quadratic loss."""
    low, high = values[1], values[3]
    middle = (low + high) / 2
    mixture = mix_extremes(values, eigenstates, middle)
    code = np.column_stack((eigenstates[:, 1:4], mixture))
    susceptibility = np.diag([low, values[2], high, middle])
    recovery = recovery_for_code(code, gradients, susceptibility)
    axis = np.array([0.23, -0.4, 0.7])
    axis /= np.linalg.norm(axis)
    generator = sum(weight * gradient for weight, gradient in zip(axis, gradients))
    target = np.diag(np.sqrt([0.5, 0.0, 0.5, 0.0]))
    initial = code @ target
    expected_coefficient = (np.sqrt(high) - np.sqrt(low)) ** 2 / 4
    for theta in (0.01, 0.005, 0.0025):
        state = propagate(generator, theta, initial)
        infidelity = recovered_infidelity(state, 1, target, recovery)
        np.testing.assert_allclose(infidelity / theta**2, expected_coefficient, rtol=2e-3)
    print(f"Rank-four static optimum: {expected_coefficient:.8f} × angle² at leading order")
    print(f"Simulated at angle {theta}: {(infidelity / theta**2):.8f} × angle²")


def check_bath_history(code, gradients, recovery):
    """Exercise noncommuting collective and gradient couplings to the same bath."""
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1.0, -1.0])
    jx, jy, jz = collective_components([1] * 6)
    gx, gy, gz = gradients

    schedule = [
        (0.32, 3 * np.kron(jx, z) + np.kron(jz, y), np.kron(gx, x) + 0.1 * np.kron(gz, y)),
        (0.37, 2 * np.kron(jy, x) - np.kron(jx, y), np.kron(gy, z) - 0.25 * np.kron(gz, x)),
    ]
    np.testing.assert_allclose(np.linalg.norm(jz @ code), 0.0, atol=1e-12)
    print("Two noncommuting intervals with a shared qubit bath")
    check_shared_bath_schedule(code, recovery, schedule, [0.6, 0.3, 0.1])


def check_shared_bath_schedule(code, recovery, schedule, schmidt_weights):
    gradient_norm = sum(t * np.linalg.norm(gradient, ord=2) for t, _, gradient in schedule)
    rank = len(schmidt_weights)
    # The logical input is entangled with an untouched reference, with a nondiagonal marginal.
    reference_basis = np.fft.fft(np.eye(rank)) / np.sqrt(rank)
    target = reference_basis @ np.diag(np.sqrt(schmidt_weights))
    bath_input = np.array([[1], [1j]]) / np.sqrt(2)
    initial = np.kron(code @ target, bath_input)
    rates = []
    print("strength    recovered infidelity   uniform bound")
    for strength in (0.02, 0.01, 0.005, 0.0025):
        state = initial
        for t, collective, gradient in schedule:
            state = propagate(collective + strength * gradient, t, state)
        infidelity = recovered_infidelity(state, 2, target, recovery)
        h = strength * gradient_norm
        bound = (np.expm1(h) - h) ** 2
        assert 0 < infidelity <= bound
        rates.append(infidelity / strength**4)
        print(f"{strength:9.4g} {infidelity:20.10g} {bound:20.10g}")
    np.testing.assert_allclose(rates[-2:], [rates[-1]] * 2, rtol=0.02)


def check_two_profile_history(exact_code, labels, ramp_gradients):
    code = np.zeros((64, 2))
    code[labels] = np.asarray(exact_code, dtype=float) / np.sqrt([12, 1716])
    local_gradients = collective_components([1, 0, 0, 0, 0, 0])
    gram = np.array([[35, -5], [-5, 3]]) / 12
    values, modes = np.linalg.eigh(gram)
    normalized_gradients = [
        (mode[0] * ramp + mode[1] * local) / np.sqrt(value)
        for value, mode in zip(values, modes.T)
        for ramp, local in zip(ramp_gradients, local_gradients)
    ]
    recovery = recovery_for_code(code, normalized_gradients, np.eye(2))

    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1.0, -1.0])
    jx, jy, jz = collective_components([1] * 6)
    gx, gy, gz = ramp_gradients
    lx, ly, lz = local_gradients
    schedule = [
        (0.32, 3 * np.kron(jx, z) + np.kron(jz, y), np.kron(gx, x) + 0.4 * np.kron(lz, y)),
        (0.37, 2 * np.kron(jy, x) - np.kron(jx, y), np.kron(gy, z) - 0.3 * np.kron(lx, x) + 0.2 * np.kron(lz, z)),
        (0.21, np.kron(jx, y) - 0.4 * np.kron(jz, x), 0.6 * np.kron(gz, x) + 0.5 * np.kron(ly, z)),
    ]
    print("Ramp and local field with noncommuting coefficients on one bath")
    check_shared_bath_schedule(code, recovery, schedule, [0.63, 0.37])


def main():
    basis4, _, diagonal4 = singlet_basis(range(4))
    assert susceptibility_polynomial(basis4, diagonal4) == [
        Fraction(1), Fraction(-10, 3), Fraction(4, 3),
    ]
    print("n=4 exact polynomial: (3λ² − 10λ + 4)/3")

    basis6, labels6, diagonal6 = singlet_basis(range(6))
    exact6 = convolve([144, -840, 1225], [192, -3920, 20356, -12015])
    assert susceptibility_polynomial(basis6, diagonal6) == [
        Fraction(coefficient, 27648) for coefficient in exact6
    ]
    print("n=6 exact polynomial: (12λ − 35)²(192λ³ − 3920λ² + 20356λ − 12015)/27648")

    gradients = collective_components(range(6))
    values, eigenstates = singlet_eigensystem(basis6, labels6, diagonal6, 64)
    print("n=6 susceptibility spectrum:", np.round(values, 8))
    strength = 35 / 12
    np.testing.assert_allclose(values[1:3], strength, atol=1e-12)
    mixture = mix_extremes(values, eigenstates, strength)
    code = np.column_stack((eigenstates[:, 1:3], mixture))
    recovery = recovery_for_code(code, gradients, strength * np.eye(3))
    check_static(code, gradients, recovery)
    check_bath_history(code, gradients, recovery)
    check_static_frontier(values, eigenstates, gradients)
    _, _, local_diagonal = singlet_basis([1, 0, 0, 0, 0, 0])
    exact_qubit = check_two_profile_exact(basis6, diagonal6, local_diagonal)
    check_two_profile_history(exact_qubit, labels6, gradients)
    print("All checks passed.")


if __name__ == "__main__":
    main()
