"""Canonical time-interleaved-adc model for 2020-jssc-ieee8952650-112-gb-s-pam4-adc-based-serdes-receiver-with-resonant-afe-fo."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
