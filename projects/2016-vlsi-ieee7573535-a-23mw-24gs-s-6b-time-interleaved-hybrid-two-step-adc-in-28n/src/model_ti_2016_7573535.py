"""2-way Time-Interleaved ADC model for 2016-vlsi-ieee7573535-a-23mw-24gs-s-6b-time-interleaved-hybrid-two-step-adc-in-28n."""
import numpy as np
N_BITS = 6
FS_HZ = 2.400e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 63), 0, 63) / 63.0 * vdd
