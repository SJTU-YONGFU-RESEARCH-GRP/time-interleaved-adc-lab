"""Canonical time-interleaved-adc model for 2019-tcas-i-ieee8626146-digital-iterative-harmonic-rejection-and-image-cancellation."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
