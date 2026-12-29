"""2-way Time-Interleaved ADC model for 2015-vlsi-ieee7231250-a-6b-46gs-s-adc-with-23ghz-bw-and-sparkle-code-error-correct."""
import numpy as np
N_BITS = 6
FS_HZ = 4.600e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 63), 0, 63) / 63.0 * vdd
