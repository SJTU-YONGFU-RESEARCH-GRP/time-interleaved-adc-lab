"""Canonical time-interleaved-adc model for 2016-jssc-ieee7488190-a-150-khz-80-mhz-bw-discrete-time-analog-baseband-for-softwa."""
import numpy as np
N_BITS=10
FS_HZ=1.500e+05
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*255),0,255)/255.0*vdd
