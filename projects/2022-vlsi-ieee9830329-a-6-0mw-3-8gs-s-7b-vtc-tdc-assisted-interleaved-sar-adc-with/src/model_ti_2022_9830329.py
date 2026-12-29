"""2-way Time-Interleaved ADC model for 2022-vlsi-ieee9830329-a-6-0mw-3-8gs-s-7b-vtc-tdc-assisted-interleaved-sar-adc-with."""
import numpy as np
N_BITS = 7
FS_HZ = 3.800e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 127), 0, 127) / 127.0 * vdd
