"""Canonical time-interleaved-adc model for 2019-isscc-ieee8662490-3-3-a-5gs-s-158-6mw-12b-passive-sampling-8-interleaved-hybri."""
import numpy as np
N_BITS=12
FS_HZ=5.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
