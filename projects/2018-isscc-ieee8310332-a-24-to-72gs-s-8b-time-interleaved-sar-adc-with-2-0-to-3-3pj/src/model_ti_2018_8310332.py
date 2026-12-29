"""2-way Time-Interleaved ADC model for 2018-isscc-ieee8310332-a-24-to-72gs-s-8b-time-interleaved-sar-adc-with-2-0-to-3-3pj."""
import numpy as np
N_BITS = 8
FS_HZ = 7.200e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
