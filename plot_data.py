"""
Plots the experimental alpha-12C differential cross section data on a
logarithmic scale.
"""
import matplotlib.pyplot as plt

from alphaC12data import alphaC12data


def plot_data():
    Data = alphaC12data()

    plt.figure()
    plt.semilogy(Data[:, 0], Data[:, 1], '.', color='b')
    plt.title(r'$\alpha$ $^{12}$C at 172.5 MeV lab')
    plt.xlabel('CM scattering angle in degrees')
    plt.ylabel(r'Differential cross section $d\sigma/d\Omega$ in mb/str')
    plt.show()
