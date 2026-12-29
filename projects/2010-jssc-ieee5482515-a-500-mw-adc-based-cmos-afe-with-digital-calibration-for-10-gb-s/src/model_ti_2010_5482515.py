"""Canonical time-interleaved-adc model for 2010-jssc-ieee5482515-a-500-mw-adc-based-cmos-afe-with-digital-calibration-for-10-gb-s."""
import numpy as np
N_BITS=8
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
