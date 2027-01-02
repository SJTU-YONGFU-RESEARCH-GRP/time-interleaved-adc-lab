"""Canonical time-interleaved-adc model for 2016-isscc-ieee7418106-27-3-area-efficient-1gs-s-6b-sar-adc-with-charge-injection-c."""
import numpy as np
N_BITS=6
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
