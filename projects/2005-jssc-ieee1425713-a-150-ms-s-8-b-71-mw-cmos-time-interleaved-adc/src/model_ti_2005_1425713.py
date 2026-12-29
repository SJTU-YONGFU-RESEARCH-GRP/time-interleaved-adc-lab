"""2-way Time-Interleaved ADC model for 2005-jssc-ieee1425713-a-150-ms-s-8-b-71-mw-cmos-time-interleaved-adc."""
import numpy as np
N_BITS = 8
FS_HZ = 2.000e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
