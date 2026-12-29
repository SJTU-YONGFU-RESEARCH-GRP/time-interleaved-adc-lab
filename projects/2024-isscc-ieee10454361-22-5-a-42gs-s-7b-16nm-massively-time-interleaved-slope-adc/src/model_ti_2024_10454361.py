"""2-way Time-Interleaved ADC model for 2024-isscc-ieee10454361-22-5-a-42gs-s-7b-16nm-massively-time-interleaved-slope-adc."""
import numpy as np
N_BITS = 7
FS_HZ = 4.200e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 127), 0, 127) / 127.0 * vdd
