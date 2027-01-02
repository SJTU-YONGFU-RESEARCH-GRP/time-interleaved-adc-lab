"""Canonical time-interleaved-adc model for 2021-jssc-ieee9205848-a-112-gb-s-pam-4-long-reach-wireline-transceiver-using-a-36."""
import numpy as np
N_BITS=10
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
