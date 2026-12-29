"""2-way Time-Interleaved ADC model for 2026-jssc-ieee11736890-a-2-4-gs-s-7-5-mhz-bw-95-4-db-dr-ct-4-time-interleaved-secon."""
import numpy as np
N_BITS = 10
FS_HZ = 5.000e+06
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
