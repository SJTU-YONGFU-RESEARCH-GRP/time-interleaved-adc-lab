"""2-way Time-Interleaved ADC model for 2008-vlsi-ieee4585956-a-1-2v-30mw-8b-800ms-s-time-interleaved-adc-in-65nm-cmos."""
import numpy as np
N_BITS = 8
FS_HZ = 8.000e+08
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
