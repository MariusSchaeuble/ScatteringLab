"""
Return the value of the Wood Saxon Potential

    V(r) = V0 / (1 + exp((r - RV) / aV)).

Inputs:
    Name     size     Description
    ------   ------   -----------
    V0       1x1      Value of V0
    RV       1x1      Value of RV
    aV       1x1      Value of aV
    rr       1xN      Array of values of r, where the potential should be evaluated

Outputs:
    Name     size     Description
    ------   ------   -----------
    wsp      1xN      Array of values of the potential at each value r
"""
import numpy as np


def WoodSaxonPot(V0, RV, aV, rr):
    rr = np.asarray(rr, dtype=float)
    wsp = V0 / (1 + np.exp((rr - RV) / aV))
    return wsp
