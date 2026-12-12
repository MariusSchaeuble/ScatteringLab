"""
Simple helper function to plot the phase shift delta_l as a function of
l = 0 ... lmax.

Inputs:
    Name         size         Description
    ------       ------       -----------
    phaseshift   1x(lmax+1)   Array of phase shifts delta_l
    lmax         1x1          Maximum considered value l
"""
import numpy as np
import matplotlib.pyplot as plt


def plot_phaseshift(phaseshift, lmax):
    phaseshift = np.asarray(phaseshift, dtype=float)
    # make delta_l vary in a smooth manner with l (i.e. prevent jumps of
    # 2*pi), and make delta_l go to 0 (rather than e.g. -2*pi) for l -> infinity
    phaseshift = np.flip(np.unwrap(np.flip(2 * phaseshift))) / 2

    plt.figure()
    plt.plot(np.arange(lmax + 1), phaseshift, 'o')
    plt.title('phase shift as a function of l')
    plt.xlabel('l')
    plt.ylabel(r'$\delta_l$ (rad)')
    plt.show()
