"""2-way Time-Interleaved ADC model for 2007-vlsi-ieee4342768-a-7b-1-1gs-s-reconfigurable-time-interleaved-adc-in-90nm-cmos."""
import numpy as np
N_BITS = 7
FS_HZ = 1.100e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 127), 0, 127) / 127.0 * vdd
