"""2-way Time-Interleaved ADC model for 2022-vlsi-ieee9830308-an-8-bit-56gs-s-64x-time-interleaved-adc-with-bootstrapped-s."""
import numpy as np
N_BITS = 8
FS_HZ = 5.600e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
