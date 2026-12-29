"""2-way Time-Interleaved ADC model for 2025-jssc-ieee11143234-a-12-8-gs-s-time-interleaved-sub-sampling-adc-front-end-with."""
import numpy as np
N_BITS = 10
FS_HZ = 3.200e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
