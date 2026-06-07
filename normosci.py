import numpy as np
from scipy.linalg import eigh_tridiagonal
import matplotlib.pyplot as plt

def calc(n,v,p):
    hbar = 1.054571817e-34          # J*s
    m = 9.1093837015e-31            # kg (electron mass)
    omega = 1.0e15                  # rad/s
    L = 1.0e-8                      # 10 nm total width
    h = L / (n - 1)
    x_full = np.linspace(-L/2, L/2, n)
    x = x_full[1:-1]                # interior points only
    const = hbar**2 / (2*m)
    # Exact harmonic oscillator potential: V(x) = 1/2 m omega^2 x^2
    V = 0.5 * m * omega**2 * x**2
    # Tridiagonal Hamiltonian entries
    d = 2 * const / h**2 + V
    e = -const / h**2 * np.ones(n - 3)
    # Solve eigenvalue problem and norm check
    E , psi = eigh_tridiagonal(d,e)
    normpsi=psi
    avg_norm = 0.0
    for i in range(psi.shape[1]):
        norm = np.trapz(np.abs(psi[:, i])**2, x)
        avg_norm += norm
    norm=avg_norm / psi.shape[1]
    print(f"{norm/h:.6f} average Norm for Harmonic Oscillator model states")
    # Convert energies to eV
    eV = 1.602176634e-19
    E = E / eV
    H = (np.diag(d) + np.diag(e, 1) + np.diag(e, -1)) / eV

    with open("Harmonic_oscillator_Energies_Expectation", "w") as f:
        for i in range(psi.shape[1]):
            expect = np.vdot(psi[:, i], H @ psi[:, i]).real
            diff = abs(expect - E[i])

            f.write(
                f"State {i+1}: <psi|H|psi> = {expect:.6e} eV, "
                f"E = {E[i]:.6e} eV, diff = {diff:.2e}\n"
        )
    if(v==1):
        states=np.arange(1,len(E)+1)
        plt.plot(states, E , color='black' , linewidth=5)
        plt.xlabel("States Number")
        plt.ylabel("E (eV)")
        plt.title("Harmonic oscillator\nin a 1D Box Energy")
        plt.grid(True)
        indi=np.arange(1,len(E)+1)
        data=np.column_stack((indi,E))
        np.savetxt("Harmonic_oscillator_Energies",data,fmt=['%d _ ','%.6e eV'])
        #plt.show()
    elif(v==2):
        #plt.figure()
        if p == ["All"]:
            for i in range(psi.shape[1]):
                plt.plot(x, psi[:, i])
        elif(p[0]=="range"):
            for i in range(p[1],p[2]+1):
                plt.plot(x, psi[:,i-1],label=f"$\\psi_{{{i}}}$")
        else:
            p=sorted(p)
            for i in p:
                plt.plot(x, psi[:,i-1],label=f"$\\psi_{{{i}}}$")
                indi=np.arange(1,len(psi[:,i-1])+1)
                data=np.column_stack((indi,psi[:,i-1]))
                np.savetxt("Harmonic_Oscillator_Psi",data,fmt=['%d _ ','%.6e'])
        plt.xlabel("x (m)")
        plt.ylabel("Wavefunction")
        plt.title("     Harmonic Oscillator\nin a 1D Box Wavefunctions")
        plt.legend()
        plt.grid(True)
        #plt.show()
    else:
        if p == ["All"]:
            for i in range(psi.shape[1]):
                plt.plot(x, psi[:, i]**2)
        elif(p[0]=="range"):
            for i in range(p[1],p[2]+1):
                plt.plot(x, psi[:,i-1]**2,label=f"$\\psi_{{{i}}}$")
        else:
            p=sorted(p)
            for i in p:
                plt.plot(x, psi[:,i-1]**2,label=f"$\\psi_{{{i}}}$")
        plt.xlabel("x (m)")
        plt.ylabel("Wavefunction")
        plt.title("     Harmonic Oscillator function\nin a 1D Box Relative probability density ")
        plt.legend()
        plt.grid(True)

        
