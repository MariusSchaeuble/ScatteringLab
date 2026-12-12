"""
Simple helper function to plot S_l in the complex plane as a function of l.

Inputs:
    Name     size         Description
    ------   ------       -----------
    Sl       1x(lmax+1)   Array of values of S_l
    lmax     1x1          Maximum considered value l
"""
import time

import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display
from ipywidgets import interact, IntSlider


def _draw_Sl_frame(Sl, lmax, l):
    theta = np.linspace(0, 2 * np.pi, 1001)
    unit_circ = np.cos(theta) + 1j * np.sin(theta)

    fig, ax = plt.subplots()
    ax.plot(Sl.real, Sl.imag, '.')
    ax.plot(unit_circ.real, unit_circ.imag, color='k')
    ax.set_title('S_l in complex plane.')
    ax.text(-1, 1.1, 'Are all points on the unit circle?')
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect('equal')

    ax.plot(Sl[l].real, Sl[l].imag, 'o', color='red')
    ax.text(-1, 1.0, f'l ={l:3.0f}')
    return fig


def plot_Sl(Sl, lmax):
    Sl = np.asarray(Sl)

    # Animate in place using a single updatable display slot, so this
    # doesn't clear any other output already shown in the same cell
    # (unlike IPython.display.clear_output, which clears everything in
    # the cell's output area).
    handle = None
    for l in range(lmax + 1):
        fig = _draw_Sl_frame(Sl, lmax, l)

        if handle is None:
            handle = display(fig, display_id=True)
        else:
            handle.update(fig)
        plt.close(fig)
        time.sleep(0.25)


def plot_Sl_interactive(Sl, lmax):
    """Slider version of plot_Sl, to revisit S_l on the unit circle for any partial wave l."""
    Sl = np.asarray(Sl)

    def _show(l):
        fig = _draw_Sl_frame(Sl, lmax, l)
        plt.show()
        plt.close(fig)

    interact(_show, l=IntSlider(min=0, max=lmax, step=1, value=0, description='l'))
