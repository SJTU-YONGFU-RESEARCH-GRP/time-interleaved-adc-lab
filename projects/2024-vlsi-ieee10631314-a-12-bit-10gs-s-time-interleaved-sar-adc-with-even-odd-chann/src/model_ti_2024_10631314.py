"""2-way Time-Interleaved ADC model for 2024-vlsi-ieee10631314-a-12-bit-10gs-s-time-interleaved-sar-adc-with-even-odd-chann."""
import numpy as np
N_BITS = 12
FS_HZ = 1.000e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
