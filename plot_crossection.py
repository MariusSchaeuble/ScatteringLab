"""
Simple helper function which plots the (running) differential cross
section together with the experimental data points, updated for every
partial wave l included in the sum.
"""
import time

import numpy as np
import matplotlib.pyplot as plt
from IPython.display import clear_output


def plot_crossection(theta, dsigma, l, Data):
    clear_output(wait=True)
    plt.figure()
    plt.semilogy(Data[:, 0], Data[:, 1], '.', color='r')
    plt.semilogy(theta * 180 / np.pi, dsigma, color='b')
    plt.title(f'including partial waves l <= {l:3.0f}')
    plt.xlabel(r'scattering angle $\theta$')
    plt.ylabel(r'$d\sigma/d\Omega$')
    plt.show()
    time.sleep(0.2)
