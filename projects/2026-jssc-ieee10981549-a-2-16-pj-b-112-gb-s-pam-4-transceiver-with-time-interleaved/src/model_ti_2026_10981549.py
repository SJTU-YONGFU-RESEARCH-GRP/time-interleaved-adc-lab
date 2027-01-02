"""Canonical time-interleaved-adc model for 2026-jssc-ieee10981549-a-2-16-pj-b-112-gb-s-pam-4-transceiver-with-time-interleaved."""
import numpy as np
N_BITS=4
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*15),0,15)/15.0*vdd
