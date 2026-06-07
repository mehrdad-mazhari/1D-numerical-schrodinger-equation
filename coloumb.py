import numpy as np
from scipy.linalg import eigh_tridiagonal
import matplotlib.pyplot as plt

def calc(n, v, p):
    hbar = 1.054571817e-34
    m = 9.1093837015e-31
    e_charge = 1.602176634e-19
    epsilon0 = 8.8541878128e-12
    k = 1 / (4 * np.pi * epsilon0)

    L = 1.0e-8
    h = L / (n - 1)

    x_full = np.linspace(-L/2, L/2, n)
    x = x_full[1:-1]

    const = hbar**2 / (2 * m)
    a = 1.0e-11

    V = -k * e_charge**2 / np.sqrt(x**2 + a**2)

    d = 2 * const / h**2 + V
    e = -const / h**2 * np.ones(n - 3)

    E, psi = eigh_tridiagonal(d, e)

    eV = 1.602176634e-19
    E = E / eV

    H = (np.diag(d) + np.diag(e, 1) + np.diag(e, -1)) / eV

    with open("Coulomb_Energies_Expectation.txt", "w") as f:
        for i in range(psi.shape[1]):
            expect = np.vdot(psi[:, i], H @ psi[:, i]).real
            diff = abs(expect - E[i])
            f.write(
                f"State {i+1}: <psi|H|psi> = {expect:.6e} eV, "
                f"E = {E[i]:.6e} eV, diff = {diff:.2e}\n"
            )

    avg_norm = 0.0
    for i in range(psi.shape[1]):
        norm = np.trapz(np.abs(psi[:, i])**2, x)
        avg_norm += norm
    norm=avg_norm / psi.shape[1]
    print(f"{norm/h:.6f} average Norm for Coulomb pottential model states")

    if v == 1:
        states = np.arange(1, len(E) + 1)
        plt.plot(states, E, linewidth=3)
        plt.xlabel("State number")
        plt.ylabel("E (eV)")
        plt.title("Coulomb model in a 1D box\nEnergy levels")
        plt.grid(True)

    elif v == 2:
        if p == ["All"]:
            for i in range(psi.shape[1]):
                plt.plot(x, psi[:, i], label=f"$\\psi_{{{i+1}}}$")
        elif p[0] == "range":
            for i in range(p[1], p[2] + 1):
                plt.plot(x, psi[:, i-1], label=f"$\\psi_{{{i}}}$")
        else:
            p = sorted(p)
            for i in p:
                plt.plot(x, psi[:, i-1], label=f"$\\psi_{{{i}}}$")

        plt.xlabel("x (m)")
        plt.ylabel("Wavefunction")
        plt.title("Coulomb model in a 1D box\nWavefunctions")
        plt.legend()
        plt.grid(True)

    else:
        if p == ["All"]:
            for i in range(psi.shape[1]):
                plt.plot(x, psi[:, i]**2, label=f"$|\\psi_{{{i+1}}}|^2$")
        elif p[0] == "range":
            for i in range(p[1], p[2] + 1):
                plt.plot(x, psi[:, i-1]**2, label=f"$|\\psi_{{{i}}}|^2$")
        else:
            p = sorted(p)
            for i in p:
                plt.plot(x, psi[:, i-1]**2, label=f"$|\\psi_{{{i}}}|^2$")

        plt.xlabel("x (m)")
        plt.ylabel(r"$|\psi|^2$")
        plt.title("Coulomb model in a 1D box\nRelative probability density")
        plt.legend()
        plt.grid(True)

    return E, psi, x
