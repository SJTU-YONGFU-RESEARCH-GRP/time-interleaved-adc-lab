"""Canonical time-interleaved-adc model for 2023-jssc-ieee10250903-a-52-5-db-2-time-interleaved-2-8-gs-s-sar-adc-with-5-bit-cyc."""
import numpy as np
N_BITS=5
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*31),0,31)/31.0*vdd
