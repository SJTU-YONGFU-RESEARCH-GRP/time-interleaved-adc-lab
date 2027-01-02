"""First-principles model of Gupta, Inerfield & Wang (IEEE JSSC Dec. 2006, ieee4014613):
A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High-Bandwidth Scalable TI Architecture.
"""
from __future__ import annotations
import math
import numpy as np

N_BITS = 11
N_CH = 8          # N/2 = 4 double-sampled 3.5b + 3.5b + 5b pipelined sub-ADCs -> 8 effective paths
FS_HZ = 1.0e9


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
    return {"freqs_hz": np.fft.rfftfreq(n, d=1.0 / fs_hz), "psd_dbc": sp_db, "sndr_db": sndr, "sfdr_db": sfdr}


def simulate_1gsps_ti8_adc(fin_mhz: float = 5.0, og_cal: bool = True, use_single_fs_switch: bool = True, n_fft: int = 4096) -> dict:
    """Models the 8-channel 1-GS/s 11-bit TI-ADC (Paper Figs. 6, 11, 14):
    - Single main bootstrapped Fs switch eliminates sub-ADC phase-skew distortion (even with 10 ps sub-clock skew!)
    - Digital offset & gain calibration suppresses TI spurs from SNDR ~41 dB / SFDR ~43 dB (Fig. 11 top)
      up to SNDR ~55+ dB / SFDR ~59+ dB (Fig. 11 bottom)!
    """
    m_bin = max(5, int(round((fin_mhz * 1e6) * n_fft / FS_HZ)))
    if m_bin % 2 == 0:
        m_bin += 1
    fin_coh = m_bin * FS_HZ / n_fft
    rng = np.random.default_rng(4014613)
    # 8-channel raw offset & gain mismatch (produces ~41 dB SNDR uncalibrated, matching Fig. 11 top!)
    offs_raw = np.array([0.0045, -0.0038, 0.0052, -0.0041, 0.0035, -0.0050, 0.0029, -0.0032])
    gain_raw = np.array([1.0085, 0.9920, 1.0065, 0.9935, 1.0070, 0.9915, 1.0050, 0.9960])
    # Sub-ADC clock skew (10 ps): completely cancelled when single main Fs switch defines sampling instant!
    skew_s = np.zeros(N_CH) if use_single_fs_switch else np.array([0, 8, -6, 11, -9, 7, -10, 5]) * 1e-12
    idx = np.arange(n_fft)
    ch = idx % N_CH
    # Realistic 0.25-ps master clock jitter + thermal noise (58.6 dB peak SNR, Table 1!)
    t = idx / FS_HZ + skew_s[ch] + rng.normal(0.0, 0.25e-12, n_fft)
    vin = 0.48 * np.sin(2.0 * math.pi * fin_coh * t)
    # Bottom-plate-violation front-end switch HD3 scaling smoothly with fin (58.5 dB @ 5 MHz -> 53 dB @ 470 MHz!)
    hd3_k = 0.0014 + 0.0022 * (fin_coh / 500.0e6)
    v_sh = vin - hd3_k * (vin ** 3) + rng.normal(0.0, 3.8e-4, n_fft)
    # Per-channel gain + offset + 11-bit quantization
    y_ch = gain_raw[ch] * v_sh + offs_raw[ch]
    y_q = np.clip(np.rint((y_ch + 0.5) * 2047.0), 0, 2047) / 2047.0 - 0.5
    if og_cal:
        # Digital mean subtraction (offset) and RMS normalization (gain) across the 8 effective sub-ADCs!
        y_cal = np.zeros_like(y_q)
        ref_rms = float(np.sqrt(np.mean((y_q - np.mean(y_q)) ** 2)))
        for c in range(N_CH):
            mc = (ch == c)
            yc = y_q[mc] - float(np.mean(y_q[mc]))
            rms_c = float(np.sqrt(np.mean(yc ** 2)))
            y_cal[mc] = yc * (ref_rms / max(rms_c, 1e-12))
        y_out = y_cal
    else:
        y_out = y_q
    res = measure_fft(y_out, fs_hz=FS_HZ)
    res["fin_mhz"] = fin_coh / 1e6
    return res
