"""Canonical time-interleaved-adc model for 2016-vlsi-ieee7573474-a-56gb-s-pam4-wireline-transceiver-using-a-32-way-time-inter."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
