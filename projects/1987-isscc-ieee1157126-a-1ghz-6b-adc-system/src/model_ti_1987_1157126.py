"""Canonical time-interleaved-adc model for 1987-isscc-ieee1157126-a-1ghz-6b-adc-system."""
import numpy as np
N_BITS=6
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
