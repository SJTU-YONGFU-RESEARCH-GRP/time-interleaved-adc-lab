"""Canonical time-interleaved-adc model for 2019-jssc-ieee8519759-a-fully-adaptive-19-58-gb-s-pam-4-and-9-5-29-gb-s-nrz-wireli."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
