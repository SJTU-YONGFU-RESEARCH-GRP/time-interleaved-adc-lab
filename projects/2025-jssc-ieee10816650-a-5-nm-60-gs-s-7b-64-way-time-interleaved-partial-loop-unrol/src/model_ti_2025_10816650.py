"""2-way Time-Interleaved ADC model for 2025-jssc-ieee10816650-a-5-nm-60-gs-s-7b-64-way-time-interleaved-partial-loop-unrol."""
import numpy as np
N_BITS = 7
FS_HZ = 2.000e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 127), 0, 127) / 127.0 * vdd
