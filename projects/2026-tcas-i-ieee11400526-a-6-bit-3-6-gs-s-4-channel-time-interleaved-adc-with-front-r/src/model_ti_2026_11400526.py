"""2-way Time-Interleaved ADC model for 2026-tcas-i-ieee11400526-a-6-bit-3-6-gs-s-4-channel-time-interleaved-adc-with-front-r."""
import numpy as np
N_BITS = 6
FS_HZ = 2.000e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 63), 0, 63) / 63.0 * vdd
