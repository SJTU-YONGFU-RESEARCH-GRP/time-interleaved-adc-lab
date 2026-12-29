"""2-way Time-Interleaved ADC model for 2026-isscc-ieee11409345-11-6-an-8b-20gs-s-time-interleaved-adc-with-2-6mw-1gs-s-hybr."""
import numpy as np
N_BITS = 8
FS_HZ = 2.000e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
