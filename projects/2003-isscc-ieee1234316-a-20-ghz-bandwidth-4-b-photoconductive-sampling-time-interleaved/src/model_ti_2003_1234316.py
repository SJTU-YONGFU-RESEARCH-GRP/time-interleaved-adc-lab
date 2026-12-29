"""2-way Time-Interleaved ADC model for 2003-isscc-ieee1234316-a-20-ghz-bandwidth-4-b-photoconductive-sampling-time-interleaved."""
import numpy as np
N_BITS = 4
FS_HZ = 2.000e+10
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 15), 0, 15) / 15.0 * vdd
