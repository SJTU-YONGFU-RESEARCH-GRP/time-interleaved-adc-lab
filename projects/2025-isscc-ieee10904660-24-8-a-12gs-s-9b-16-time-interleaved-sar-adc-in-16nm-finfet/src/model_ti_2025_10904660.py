"""2-way Time-Interleaved ADC model for 2025-isscc-ieee10904660-24-8-a-12gs-s-9b-16-time-interleaved-sar-adc-in-16nm-finfet."""
import numpy as np
N_BITS = 9
FS_HZ = 1.200e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
