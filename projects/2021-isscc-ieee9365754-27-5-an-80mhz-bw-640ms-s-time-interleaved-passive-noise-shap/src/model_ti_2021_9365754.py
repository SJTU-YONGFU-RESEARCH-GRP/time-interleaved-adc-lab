"""2-way Time-Interleaved ADC model for 2021-isscc-ieee9365754-27-5-an-80mhz-bw-640ms-s-time-interleaved-passive-noise-shap."""
import numpy as np
N_BITS = 10
FS_HZ = 8.000e+07
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
