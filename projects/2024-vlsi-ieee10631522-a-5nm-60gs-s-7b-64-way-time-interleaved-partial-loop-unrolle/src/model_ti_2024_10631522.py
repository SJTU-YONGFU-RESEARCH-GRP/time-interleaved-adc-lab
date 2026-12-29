"""2-way Time-Interleaved ADC model for 2024-vlsi-ieee10631522-a-5nm-60gs-s-7b-64-way-time-interleaved-partial-loop-unrolle."""
import numpy as np
N_BITS = 7
FS_HZ = 6.000e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 127), 0, 127) / 127.0 * vdd
