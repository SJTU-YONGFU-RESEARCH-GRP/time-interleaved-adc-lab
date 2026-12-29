"""Canonical time-interleaved-adc model for 2003-isscc-ieee1234317-a-2-gs-s-6-b-adc-in-0-18-spl-mu-m-cmos."""
import numpy as np
N_BITS=6
FS_HZ=2.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
