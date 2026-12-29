"""Canonical time-interleaved-adc model for 2001-isscc-ieee912544-a-serial-link-transceiver-based-on-8-gsample-."""
import numpy as np
N_BITS=8
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
