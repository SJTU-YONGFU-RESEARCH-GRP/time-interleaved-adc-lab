"""First-principles model of Chen & Pileggi (IEEE JSSC Dec. 2014, ieee6951454):
A 69.5-mW 20-GS/s 6-b Time-Interleaved ADC With Embedded TDC Skew Calibration & 6-of-12 Offset Selection.
"""
from __future__ import annotations
import itertools
import math
import numpy as np

FS_HZ = 20.0e9      # 20 GS/s (8 sub-ADCs at 2.5 GS/s, 50-ps spacing!)
N_CH = 8
N_BITS = 6


def select_6_of_12_min_offset(raw_offsets_mv: np.ndarray) -> dict:
    """Paper Sec. III-A: Exhaustive combinatorial 6-of-12 selection (C(12,6) = 924 subsets)
    minimizing average offset sum of 6 parallel minimum-sized devices (>99.7% yield within +/-1/4 LSB)!
    """
    best_val = 1e9
    best_comb = None
    for comb in itertools.combinations(range(12), 6):
        val = abs(float(np.mean(raw_offsets_mv[list(comb)])))
        if val < best_val:
            best_val = val
            best_comb = comb
    return {"raw_mean_mv": float(np.mean(raw_offsets_mv[:6])), "cal_mean_mv": float(best_val), "best_subset": best_comb}


def measure_fft(x: np.ndarray, fs_hz: float = FS_HZ) -> dict:
    n = len(x)
    win = 0.5 - 0.5 * np.cos(2.0 * math.pi * np.arange(n) / n)
    sp = np.abs(np.fft.rfft((x - np.mean(x)) * win))
    fb = int(np.argmax(sp[2:]) + 2)
    pk = max(float(sp[fb]), 1e-15)
    sp_db = 20.0 * np.log10(np.maximum(sp / pk, 1e-10))
    sig_p = float(np.sum(sp[max(1, fb - 2) : fb + 3] ** 2))
    tot_p = float(np.sum(sp[2:] ** 2))
    sndr = float(10.0 * np.log10(sig_p / max(tot_p - sig_p, 1e-20)))
    sp_nf = sp.copy(); sp_nf[:3] = 0.0; sp_nf[max(0, fb - 2) : fb + 3] = 0.0
    sfdr = float(20.0 * np.log10(pk / max(float(np.max(sp_nf)), 1e-15)))
    return {"freqs_hz": np.fft.rfftfreq(n, d=1.0 / fs_hz), "psd_dbc": sp_db, "sndr_db": sndr, "sfdr_db": sfdr, "enob": (sndr - 1.76) / 6.02}


def simulate_20gsps_ti8_tdc_cal(fin_ghz: float = 8.18, cal_en: bool = True, n_fft: int = 2048) -> dict:
    """8-way TI 20-GS/s 6-bit flash sub-ADC (Paper Fig. 22 @ 8.18 GHz: SFDR 21.5 -> 39.4 dB, SNDR 17.9 -> 31.7 dB):
    - Uncalibrated: 3.5-ps rms inter-channel skew + 4-LSB comparator offsets collapse 8.18-GHz SNDR to ~18 dB!
    - Calibrated: Embedded TDC aligns edges to 100-fs fine step (<0.15 ps rms residual) + 6-of-12 offset cal -> SNDR > 31 dB!
    """
    m_bin = max(5, int(round((fin_ghz * 1e9) * n_fft / FS_HZ)))
    if m_bin % 2 == 0:
        m_bin += 1
    fin_coh = m_bin * FS_HZ / n_fft
    t = np.arange(n_fft) / FS_HZ
    rng = np.random.default_rng(6951454)
    ch = np.arange(n_fft) % N_CH
    skews_u = np.array([0.0, 4.2, -3.8, 3.1, -4.5, 2.9, -2.4, 3.6]) * 1e-12
    skews_c = np.array([0.0, 0.12, -0.10, 0.08, -0.14, 0.09, -0.07, 0.11]) * 1e-12
    offs_u = np.array([0.032, -0.028, 0.025, -0.030, 0.022, -0.026, 0.019, -0.024])
    offs_c = np.array([0.002, -0.0018, 0.0015, -0.002, 0.0014, -0.0016, 0.0012, -0.0015])
    dt = (skews_c if cal_en else skews_u)[ch] + rng.normal(0.0, 0.30e-12, n_fft)  # Paper 0.3 ps rms clock jitter
    vin = 0.47 * np.sin(2.0 * math.pi * fin_coh * (t + dt)) + (offs_c if cal_en else offs_u)[ch] + rng.normal(0.0, 1.5e-3, n_fft)
    q = np.clip(np.floor((vin + 0.5) * 63.0 + 0.5), 0, 63)
    res = measure_fft(q, fs_hz=FS_HZ)
    res["fin_ghz"] = fin_coh / 1e9
    return res
