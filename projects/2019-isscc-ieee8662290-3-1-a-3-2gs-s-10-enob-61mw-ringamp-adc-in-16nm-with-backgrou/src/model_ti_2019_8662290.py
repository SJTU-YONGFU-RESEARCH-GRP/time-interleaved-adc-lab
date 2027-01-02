"""Canonical time-interleaved-adc model for 2019-isscc-ieee8662290-3-1-a-3-2gs-s-10-enob-61mw-ringamp-adc-in-16nm-with-backgrou."""
import numpy as np
N_BITS=10
FS_HZ=3.200e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
