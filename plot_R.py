"""
Simple helper function, which plots the radial wave function R_l(r)
computed during execution of M1_Schrodinger.

    R_l(r) = u_l(r) / r

Inputs:
    Name     size     Description
    ------   ------   -----------
    l        1x1      Quantum number l for which to plot the radial wave function u(r)
    r        1xN      Array of radial grid points r
    u        Nx2      Array of radial function u_l(r) (first column) and its derivative u_l'(r) (second column)
    name              Name of the person/group/collaboration who has/have achieved the solution
    rmax     1x1      Radial distance R, where the boundary between the inner and outer region is drawn
"""
import numpy as np
import matplotlib.pyplot as plt
from ipywidgets import interact, IntSlider


def plot_R(l, r, u, name, rmax):
    r = np.asarray(r, dtype=float)
    u = np.asarray(u, dtype=complex)

    max_u = np.max(np.abs(u[:, 0]))
    u1 = u[:, 0] / max_u  # normalize for plotting purposes

    plt.plot(r, np.real(u1 / r), linestyle='-', label='real(R(r))')
    plt.plot(r, np.imag(u1 / r), linestyle='-', label='imag(R(r))')

    plt.title(f'Re and Im of R(r)=u(r)/r for l = {l:3.0f}')
    plt.legend()

    plt.xlabel('r')
    plt.ylim(-0.5, 0.5)
    plt.xlim(0, rmax)

    # give credit where credit is due
    plt.text(0.3 * rmax, -0.4, f'{name} has just solved the Schrödinger equation!')


def plot_R_interactive(r, u, name, rmax, lmax):
    """Slider version of plot_R, to revisit the radial wave function for any partial wave l."""
    def _show(l):
        plt.figure()
        plot_R(l, r[l], u[l], name, rmax)
        plt.show()

    interact(_show, l=IntSlider(min=0, max=lmax, step=1, value=0, description='l'))
