"""
In this function, we assemble the S-matrix by matching the radial
solutions in the outer and inner regions. In the instructions we have
seen that we can write

    S_l = (beta*h_l^-(kR) - kR*h_l'^-(kR)) / (beta*h_l^+(kR) - kR*h_l'^+(kR)),

where

    h_l^{+-}(x) = -y_l(x) +- i*j_l(x)

and h_l^{+-}'(x) = d/dx h_l^{+-}(x).

So in order to compute the S-matrix for every considered l, we need to
evaluate the spherical Hankel functions h_l^{+-}(kR) and their
derivatives h_l^{+-}'(kR) at R. Furthermore we also need beta, which is
given by

    beta = R*u2(R)/u1(R) - 1,

where u1(R) and u2(R) are the inner solutions at R obtained by executing
M1_Schrodinger.

We use here the helper functions sphbesselj/sphbessely in order to
evaluate h_l^+(kR).

The function produces also a set of plots using plot_absSl, plot_Sl, and
plot_phaseshift.

Inputs:
    Name     size        Description
    ------   ------      -----------
    uend     (lmax+1)x2  Complex array of values of the radial wave function u_l(R) and its derivative u_l'(R) for l=0,...,lmax
    lmax     1x1         Maximum value l to be considered
    rmax     1x1         Radial distance R, where the boundary between the inner and outer region is drawn
    k        1x1         Value of wave number k

Outputs:
    Name         size        Description
    ------       ------      -----------
    Sl           1x(lmax+1)  Complex array of S-matrix values
    phaseshift   1x(lmax+1)  Array of phase shifts delta_l
"""
import numpy as np
from scipy.special import spherical_jn, spherical_yn

from plot_absSl import plot_absSl
from plot_Sl import plot_Sl, plot_Sl_interactive
from plot_phaseshift import plot_phaseshift


def sphbesselj(L, x):
    """Spherical Bessel function of the first kind, j_l(x), for an array of l-values L."""
    return spherical_jn(np.asarray(L), x)


def sphbessely(L, x):
    """Spherical Bessel function of the second kind, y_l(x), for an array of l-values L."""
    return spherical_yn(np.asarray(L), x)


def M2_Smatrix(uend, lmax, rmax, k):
    L = np.arange(lmax + 1)  # here, L is an array
    x = k * rmax
    x1 = x + 0.0001
    hplus = -sphbessely(L, x) + 1j * sphbesselj(L, x)
    hplus1 = -sphbessely(L, x1) + 1j * sphbesselj(L, x1)
    hplusprim = (hplus1 - hplus) / (x1 - x)

    hminus = np.conj(hplus)
    hminusprim = np.conj(hplusprim)

    beta = rmax*uend[:, 1]/uend[:, 0] - 1        # add missing code according to eq (2.10)
    Sl = (beta*hminus - x*hminusprim)/(beta*hplus - x*hplusprim)          # add missing code according to eq (2.11)

    rad = abs(Sl)
    normSl = Sl/rad

    phaseshift = np.angle(normSl)/2  # add missing code according to eq (2.9)

    # the rest is plotting
    plot_absSl(Sl, lmax)
    plot_Sl(Sl, lmax)
    plot_Sl_interactive(Sl, lmax)  # slider to revisit S_l for any partial wave l
    plot_phaseshift(phaseshift, lmax)

    return Sl, phaseshift
