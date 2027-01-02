"""Canonical time-interleaved-adc model for 2018-tcas-i-ieee8170317-a-maximum-likelihood-sequence-detection-powered-adc-based-se."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
