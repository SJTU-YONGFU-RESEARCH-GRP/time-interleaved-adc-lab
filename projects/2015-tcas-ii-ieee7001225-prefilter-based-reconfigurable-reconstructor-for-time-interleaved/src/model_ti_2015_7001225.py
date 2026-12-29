"""2-way Time-Interleaved ADC model for 2015-tcas-ii-ieee7001225-prefilter-based-reconfigurable-reconstructor-for-time-interleaved."""
import numpy as np
N_BITS = 10
FS_HZ = 2.000e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
