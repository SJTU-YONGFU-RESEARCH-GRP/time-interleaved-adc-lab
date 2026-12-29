"""Canonical time-interleaved-adc model for 1994-isscc-ieee344641-a-100-mhz-output-rate-analog-to-digital-interfa."""
import numpy as np
N_BITS=8
FS_HZ=1.000e+08
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
