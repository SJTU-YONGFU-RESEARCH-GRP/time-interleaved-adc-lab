"""2-way Time-Interleaved ADC model for 2016-isscc-ieee7418111-27-8-a-0-076mm2-12b-26-5mw-600ms-s-4-interleaved-subranging."""
import numpy as np
N_BITS = 12
FS_HZ = 6.000e+08
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
