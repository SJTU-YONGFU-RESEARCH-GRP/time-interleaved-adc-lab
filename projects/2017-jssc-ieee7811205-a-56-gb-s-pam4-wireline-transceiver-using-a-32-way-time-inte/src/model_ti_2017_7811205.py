"""Canonical time-interleaved-adc model for 2017-jssc-ieee7811205-a-56-gb-s-pam4-wireline-transceiver-using-a-32-way-time-inte."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
