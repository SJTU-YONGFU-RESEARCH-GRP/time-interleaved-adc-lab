"""Canonical time-interleaved-adc model for 2018-vlsi-ieee8502436-a-112gb-s-pam4-wireline-receiver-using-a-64-way-time-interle."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
