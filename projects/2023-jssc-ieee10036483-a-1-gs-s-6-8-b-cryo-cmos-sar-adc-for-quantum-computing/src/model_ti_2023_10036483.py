"""Canonical time-interleaved-adc model for 2023-jssc-ieee10036483-a-1-gs-s-6-8-b-cryo-cmos-sar-adc-for-quantum-computing."""
import numpy as np
N_BITS=8
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
