"""Canonical time-interleaved-adc model for 2016-tcas-i-ieee7206568-digitally-enhanced-wideband-i-q-downconversion-receiver-with."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
