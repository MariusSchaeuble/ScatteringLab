"""
Loads the experimental alpha-12C differential cross section data.

Returns:
    Data   Nx3 array; column 0 is the scattering angle theta (degrees,
           center-of-mass frame, 6-62 deg), column 1 is the differential
           cross section d(sigma)/d(Omega) in mb/sr, column 2 is its
           experimental uncertainty (mb/sr).
"""
import os

import numpy as np

_DATA_FILE = os.path.join(os.path.dirname(__file__), 'alphaC12data.csv')


def alphaC12data():
    Data = np.loadtxt(_DATA_FILE, delimiter=',', skiprows=1)
    return Data
