"""Canonical time-interleaved-adc model for 2021-jssc-ieee9360313-an-8-bit-10-ghz-21-mw-time-interleaved-sar-adc-with-grouped."""
import numpy as np
N_BITS=8
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
