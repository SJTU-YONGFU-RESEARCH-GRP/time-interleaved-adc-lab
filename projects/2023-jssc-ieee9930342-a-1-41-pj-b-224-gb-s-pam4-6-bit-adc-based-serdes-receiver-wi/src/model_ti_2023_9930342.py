"""Canonical time-interleaved-adc model for 2023-jssc-ieee9930342-a-1-41-pj-b-224-gb-s-pam4-6-bit-adc-based-serdes-receiver-wi."""
import numpy as np
N_BITS=6
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
