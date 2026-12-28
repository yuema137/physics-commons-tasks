"""Reconstruct the PC-90138 example and check its physical and logical edges."""

import numpy as np


def marginal(state, *axes):
    x = np.moveaxis(state, axes, range(len(axes))).reshape(2 ** len(axes), -1)
    return x @ x.conj().T


def concurrence(rho):
    y = np.array([[0, -1j], [1j, 0]])
    flip = np.kron(y, y)
    spectrum = np.linalg.eigvals(rho @ flip @ rho.conj() @ flip)
    assert np.max(abs(spectrum.imag)) < 1e-12 and spectrum.real.min() > -1e-12
    roots = np.sqrt(spectrum.real.clip(min=0))
    return max(0, 2 * roots.max() - roots.sum())


def edges(state):
    return np.array([[concurrence(marginal(state, i, j))
                      for j in range(2, state.ndim)] for i in range(2)])


core = np.array([[10, 0, 0, 0], [0, 2, 1, 0], [0, 1, 2, 0], [0, 0, 0, 1]])
core = core.reshape((2,) * 4) / np.sqrt(111)
code = np.array([[1, 0, 0, 0], [0, 1, 1, 0]]) / np.sqrt([[1], [2]])
state = (core @ code).reshape((2,) * 5)
rho = marginal(state, 0, 1)
np.testing.assert_allclose(rho, marginal(core, 0, 1), atol=1e-14)
np.testing.assert_allclose(np.linalg.eigvalsh(rho) * 111, [1, 1, 9, 100])
assert np.linalg.matrix_rank(marginal(state, 3, 4)) == 2
physical, logical = edges(state), edges(core)
a = 11 * np.sqrt(2) - 2 * np.sqrt(10)
b = 22 * np.sqrt(2) - np.sqrt(7)
np.testing.assert_allclose(111 * physical, [[42, a, a], [14, b, b]], rtol=1e-12)
np.testing.assert_allclose(111 * logical, [[42, 14], [14, 42]], rtol=1e-12)
assert np.all((physical[:, 1:] ** 2).sum(axis=1) <= logical[:, 1] ** 2)
purity = np.trace(rho @ rho)
np.testing.assert_allclose(purity, 10083 / 12321)
print(f"P={purity:.12f} y={(physical**2).sum():.12f} logical={(logical**2).sum():.12f}")
