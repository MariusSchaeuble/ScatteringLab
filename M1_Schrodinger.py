"""
A function which solves the radial Schroedinger equation numerically.
Plots the radial solution for every partial wave and returns its value
and its derivative at rmax for later use.

A standard ODE solver is used: scipy.integrate.solve_ivp with method
'RK45' (a Dormand-Prince Runge-Kutta pair).

The ODE, which we want to solve, is itself defined in the function
myuprim.

For plotting purposes, we call plot_R in this function.

Inputs:
    Name     size     Description
    ------   ------   -----------
    hbarc    1x1      Value of hbar*c
    mred     1x1      Value of the reduced mass mu
    k        1x1      Value of wave number k
    lmax     1x1      Maximum value l to be considered
    rmax     1x1      Radial distance R, where the boundary between the inner and outer region is drawn
    name     string   Name of the person/group/collaboration who has/have achieved the solution

Outputs:
    Name     size          Description
    ------   ------        -----------
    u        list(lmax+1)  Radial wave function u_l(r) (and its derivative) for each l, as returned by solve_ivp
    r        list(lmax+1)  Radial grid for each l
    uend     (lmax+1)x2    Complex array of values of the radial wave function u_l(R) and its derivative u_l'(R) for l=0,...,lmax
"""
import time

import numpy as np
from scipy.integrate import solve_ivp
from IPython.display import clear_output
import matplotlib.pyplot as plt

from plot_R import plot_R, plot_R_interactive


def myuprim(rr, uu, k, l, mred, hbarc):
    V0 = -116.51; RV = 2.559; aV = 0.8313  # Woods-Saxon
    W0 = -16.94;  RW = 4.165; aW = 0.5277  # parameters, page 3

    # potentials
    Vrr = V0/(1 + np.exp((rr- RV)/aV))
    Wrr = W0/(1 + np.exp((rr-RW)/aW))

    #p = None  # add missing code according to equation (2.6)
    p = l*(l+1)/rr**2 + 2*mred/(hbarc)**2*(Vrr + 1j*Wrr) - k**2

    return np.array([uu[1], p * uu[0]])


def M1_Schrodinger(hbarc, mred, k, lmax, rmax, name):
    u = [None] * (lmax + 1)
    r = [None] * (lmax + 1)
    uend = np.zeros((lmax + 1, 2), dtype=complex)

    for l in range(lmax + 1):
        rmin = (l + 1) ** 2 / (l + 10) / 50
        ustart = np.array([rmin ** (l + 1), (l + 1) * rmin ** l], dtype=complex)  # boundary value at r=rmin

        # solution to first order set, write radial grid and wave functions:
        sol = solve_ivp(myuprim, [rmin, rmax], ustart, method='RK45',
                         args=(k, l, mred, hbarc), rtol=1e-6, atol=1e-9)
        r[l] = sol.t
        u[l] = sol.y.T

        uend[l, :] = u[l][-1, :]  # remember solution at rmax

        clear_output(wait=True)
        plt.figure()
        plot_R(l, r[l], u[l], name, rmax)
        plt.show()
        time.sleep(0.25)

    # slider to revisit the radial wave function for any partial wave l
    plot_R_interactive(r, u, name, rmax, lmax)

    return u, r, uend
