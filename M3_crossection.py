"""
Function which calculates the differential scattering cross section in
the correct units from S_l. In an intermediate step, the scattering
amplitude f(theta) is obtained.

The differential scattering cross section reads

    dsigma/dOmega = |f(theta)|^2,                                    (1)

where

    f(theta) = 1/(2ik) * sum_{l=0}^inf (2l+1)(S_l - 1) P_l(cos(theta))  (2)

is the scattering amplitude.

The summation over l in equation (2) is performed iteratively in this
function and the scattering cross section dsigma/dOmega is plotted for
each step of the iteration. We use the helper function plot_crossection
for plotting.

Inputs:
    Name     size        Description
    ------   ------      -----------
    k        1x1         Value of wave number k
    lmax     1x1         Maximum value l to be considered
    Sl       1x(lmax+1)  Complex array of S-matrix values

Outputs:
    Name     size   Description
    ------   ------ -----------
    theta    1x721  Array of scattering angles (rad)
    dsigma   1x721  Differential cross section dsigma/dOmega (mb/sr)
"""
import numpy as np
from scipy.special import eval_legendre

from alphaC12data import alphaC12data
from plot_crossection import plot_crossection


def M3_crossection(k, lmax, Sl):
    Data = alphaC12data()  # Generates Data

    theta = np.linspace(0, np.pi, 721)
    f = np.zeros_like(theta, dtype=complex)
    dsigma = np.zeros_like(theta)

    for l in range(lmax + 1):
        myleg = eval_legendre(l, np.cos(theta))

        f = f + 1/(2j*k)*(2*l+1)*(Sl[l]-1)*myleg       # add missing code according to eq (2.12)
        dsigma = abs(f)**2*10       # add missing code according to eq (2.13)
        # dsigma should have the units mb/str in order to compare with the
        # experimental data. Recall that mb has the units of area and that
        # all lengths in this lab are expressed in femtometer (fm)

        # the rest is plotting
        plot_crossection(theta, dsigma, l, Data)

    return theta, dsigma
