"""2-way Time-Interleaved ADC model for 2026-vlsi-ieee11577610-an-8bit-4-8gs-s-10-9fj-conv-step-ti-sar-adc-with-4bit-3cycle."""
import numpy as np
N_BITS = 8
FS_HZ = 4.800e+09
def convert_ti2(v: np.ndarray, off1: float = 0.004, g1: float = 0.003, vdd: float = 1.8) -> np.ndarray:
    x = v.copy(); x[1::2] = x[1::2] * (1.0 + g1) + off1
    return np.clip(np.round((x / vdd) * 255), 0, 255) / 255.0 * vdd
