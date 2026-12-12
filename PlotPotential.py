"""
Simple helper function to plot the Wood Saxon potential. For a closer
description of the input parameters see the documentation of the Wood
Saxon Potential in WoodSaxonPot.py.

Inputs:
    Name     size     Description
    ------   ------   -----------
    V0       1x1      Value of V0
    RV       1x1      Value of RV
    aV       1x1      Value of aV
"""
import numpy as np
import matplotlib.pyplot as plt

from WoodSaxonPot import WoodSaxonPot


def PlotPotential(V0, RV, aV):
    r = np.linspace(0.01, 20, 200)
    potential = WoodSaxonPot(V0, RV, aV, r)

    plt.figure()
    plt.plot(r, potential, color='b')
    plt.title('Wood Saxon potential')

    plt.text(0.5, 0.05,
             f'For V_0={V0:.2f} R_V = {RV:.3f} a_v = {aV:.4f}',
             horizontalalignment='center', verticalalignment='bottom',
             transform=plt.gca().transAxes)

    plt.xlabel('Distance r from origin (fm)')
    plt.ylabel('V(r) (MeV)')
    plt.show()
