"""Canonical time-interleaved-adc model for 2024-isscc-ieee10454418-7-7-a-2-16pj-b-112gb-s-pam-4-transceiver-with-time-interleav."""
import numpy as np
N_BITS=4
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*15),0,15)/15.0*vdd
