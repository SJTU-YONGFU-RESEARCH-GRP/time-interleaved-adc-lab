"""Canonical time-interleaved-adc model for 2021-tcas-i-ieee9300235-a-redundancy-based-background-calibration-for-comparator-off."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
