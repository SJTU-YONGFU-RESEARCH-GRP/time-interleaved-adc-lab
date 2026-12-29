"""2-way Time-Interleaved ADC model for 2014-jssc-ieee6951454-a-69-5-mw-20-gs-s-6b-time-interleaved-adc-with-embedded-time-to-d."""
import numpy as np
N_BITS = 6
FS_HZ = 2.000e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 63), 0, 63) / 63.0 * vdd
