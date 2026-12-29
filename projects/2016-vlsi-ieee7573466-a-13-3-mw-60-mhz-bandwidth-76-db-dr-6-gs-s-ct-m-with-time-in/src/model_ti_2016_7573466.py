"""2-way Time-Interleaved ADC model for 2016-vlsi-ieee7573466-a-13-3-mw-60-mhz-bandwidth-76-db-dr-6-gs-s-ct-m-with-time-in."""
import numpy as np
N_BITS = 10
FS_HZ = 6.000e+07
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
