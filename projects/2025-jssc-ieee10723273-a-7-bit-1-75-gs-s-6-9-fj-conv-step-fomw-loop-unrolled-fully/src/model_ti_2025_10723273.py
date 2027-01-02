"""Canonical time-interleaved-adc model for 2025-jssc-ieee10723273-a-7-bit-1-75-gs-s-6-9-fj-conv-step-fomw-loop-unrolled-fully."""
import numpy as np
N_BITS=7
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*127),0,127)/127.0*vdd
