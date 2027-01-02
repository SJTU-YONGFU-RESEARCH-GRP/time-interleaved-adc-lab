"""Canonical time-interleaved-adc model for 2025-isscc-ieee10904585-24-3-a-pvt-robust-2-interleaved-2-2gs-s-adc-with-gated-ccro."""
import numpy as np
N_BITS=10
FS_HZ=2.200e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
