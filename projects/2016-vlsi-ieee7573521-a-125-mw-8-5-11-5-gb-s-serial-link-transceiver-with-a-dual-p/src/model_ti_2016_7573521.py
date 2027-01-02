"""Canonical time-interleaved-adc model for 2016-vlsi-ieee7573521-a-125-mw-8-5-11-5-gb-s-serial-link-transceiver-with-a-dual-p."""
import numpy as np
N_BITS=6
FS_HZ=1.000e+09
def convert(v, vdd=1.8):
    return np.clip(np.round((v/vdd)*63),0,63)/63.0*vdd
