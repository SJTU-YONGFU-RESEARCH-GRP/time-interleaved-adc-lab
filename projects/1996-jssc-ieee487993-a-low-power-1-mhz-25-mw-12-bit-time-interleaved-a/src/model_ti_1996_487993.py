"""2-way Time-Interleaved ADC model for 1996-jssc-ieee487993-a-low-power-1-mhz-25-mw-12-bit-time-interleaved-a."""
import numpy as np
N_BITS = 12
FS_HZ = 1.000e+06
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
