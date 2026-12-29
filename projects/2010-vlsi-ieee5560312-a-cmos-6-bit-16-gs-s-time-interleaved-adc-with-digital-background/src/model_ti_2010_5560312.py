"""2-way Time-Interleaved ADC model for 2010-vlsi-ieee5560312-a-cmos-6-bit-16-gs-s-time-interleaved-adc-with-digital-background."""
import numpy as np
N_BITS = 6
FS_HZ = 2.000e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 63), 0, 63) / 63.0 * vdd
