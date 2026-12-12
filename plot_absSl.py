"""
Simple helper function to plot the absolute value of S as a function of
l = 0 ... lmax.

Inputs:
    Name     size     Description
    ------   ------   -----------
    Sl       1x(lmax+1)   Array of values of S_l
    lmax     1x1      Maximum considered value l
"""
import numpy as np
import matplotlib.pyplot as plt


def plot_absSl(Sl, lmax):
    Sl = np.asarray(Sl)

    plt.figure()
    plt.scatter(np.arange(lmax + 1), np.abs(Sl))
    plt.title('abs(S_l)')
    plt.xlabel('l')
    plt.show()
