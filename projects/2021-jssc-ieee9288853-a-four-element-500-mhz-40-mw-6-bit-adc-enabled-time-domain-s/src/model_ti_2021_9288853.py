"""Canonical time-interleaved-adc model for 2021-jssc-ieee9288853-a-four-element-500-mhz-40-mw-6-bit-adc-enabled-time-domain-s."""
import numpy as np
N_BITS=6
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
