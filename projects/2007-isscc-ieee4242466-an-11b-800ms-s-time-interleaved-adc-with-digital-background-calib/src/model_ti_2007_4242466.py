"""2-way Time-Interleaved ADC model for 2007-isscc-ieee4242466-an-11b-800ms-s-time-interleaved-adc-with-digital-background-calib."""
import numpy as np
N_BITS = 11
FS_HZ = 8.000e+08
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
