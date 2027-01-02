"""Canonical time-interleaved-adc model for 2023-isscc-ieee10067627-17-1-a-2x-lnterleaved-9b-2-8g8s-s-5b-cycle-sar-adc-with-line."""
import numpy as np
N_BITS=9
FS_HZ=3.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
