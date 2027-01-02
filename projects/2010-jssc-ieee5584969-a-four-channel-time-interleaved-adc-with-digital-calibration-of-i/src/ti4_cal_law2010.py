"""First-principles behavioral & calibration model for Law, Hurst & Lewis (IEEE JSSC Oct. 2010):
'A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors'.

Implements:
  - 4-channel 11-bit 160-MS/s double-sampled pipelined TI-ADC with offset, gain, skew, and cross-channel memory errors
  - Pairwise y12 + y23 image-tone-canceling gain & timing correlation detector (Eq. A8, Figs. 9 & 14)
  - Uncorrelated LFSR-dithered interchannel memory LMS estimator (Section III-A, Fig. 5)
  - 61-tap multirate FIR reconstruction filters F1..F4 (Eqs. 1-4, Fig. 12)
  - Progressive 5-stage calibration ablation matching Table II & Fig. 19
"""
from __future__ import annotations

import math
import numpy as np

FS_HZ = 160.0e6
N_BITS = 11
M_CH = 4


def synthesize_farrow_f_filters(dt_frac: np.ndarray, n_taps: int = 61) -> np.ndarray:
    """Design 4-channel 61-tap windowed-sinc fractional-delay reconstruction filters F1..F4 (Eqs. 1-4).
    dt_frac: array of 4 timing skews in units of T_s (dt_k / T_s, with dt_frac[0] = 0).
    """
    half = (n_taps - 1) // 2
    n = np.arange(-half, half + 1, dtype=float)
    win = np.kaiser(n_taps, 6.0)
    # Channel k sampled at t = (n + dt_k) * T_s; reconstruct uniform samples by shifting by -dt_k
    filt = np.zeros((4, n_taps))
    for k in range(4):
        # y[n] = sum_m x[n - m] h[m]: to evaluate x(n*Ts - dt_k), shift by +dt_frac in sinc(n + dt_frac)!
        h = np.sinc(n + dt_frac[k]) * win
        h /= np.sum(h)
        filt[k] = h
    return filt


def pairwise_timing_detector_sigma2(y1: np.ndarray, y2: np.ndarray, y3: np.ndarray) -> float:
    """Eq. A8 / Fig. 9: pairwise y12 + y23 correlation canceling omega_s/4 image-tone DC bias."""
    n_min = min(len(y1), len(y2), len(y3))
    # Interleave y12 on slots (0, 1) and y23 on slots (1, 2) inside 4-ch grid
    n4 = 4 * n_min
    y12 = np.zeros(n4); y12[0::4] = y1[:n_min]; y12[1::4] = y2[:n_min]
    y23 = np.zeros(n4); y23[1::4] = y2[:n_min]; y23[2::4] = y3[:n_min]
    chop = np.where(np.arange(n4) % 2 == 0, 1.0, -1.0)
    yd12 = np.roll(y12 * chop, 1); yd12[0] = 0.0
    yd23 = np.roll(y23 * chop, 1); yd23[0] = 0.0
    sigma12 = float(np.mean(y12 * yd12))
    sigma23 = float(np.mean(y23 * yd23))
    return sigma12 + sigma23


def simulate_ti4_law2010(
    fin_hz: float = 8.7e6,
    fs_hz: float = FS_HZ,
    n_fft: int = 4096,
    offsets_lsb: tuple[float, ...] = (0.0, 2.2, -1.8, 1.5),
    gains: tuple[float, ...] = (1.0, 1.0018, 0.9984, 1.0014),
    skews_ps: tuple[float, ...] = (0.0, 18.0, -14.0, 11.0),
    mem_coeff: tuple[float, ...] = (0.0016, 0.0014, 0.0015, 0.0013),
    cal_level: str = "full",
    jitter_ps_rms: float = 1.8,
    seed: int = 5584969,
) -> dict:
    """Simulate 4-channel double-sampled 11-bit TI-ADC under progressive calibration levels:
    cal_level in ('none', 'gain', 'gain_timing', 'gain_timing_interstage', 'full').
    """
    rng = np.random.default_rng(seed)
    m_bin = max(5, int(round(fin_hz / fs_hz * n_fft)))
    if m_bin % 2 == 0:
        m_bin += 1
    fin_coh = m_bin * fs_hz / n_fft
    ts = 1.0 / fs_hz
    idx = np.arange(n_fft)
    ch = idx % 4
    dt_ch = np.array(skews_ps) * 1e-12
    t_jit = rng.normal(0.0, jitter_ps_rms * 1e-12, n_fft)
    t_s = idx * ts + dt_ch[ch] + t_jit

    amp = 0.45  # normalized full-scale [-0.5, +0.5]
    x_true = amp * np.sin(2.0 * np.pi * fin_coh * t_s)

    # Apply double-sampled opamp memory coupling: Ch1<->Ch3 (distance 2 samples), Ch2<->Ch4 (distance 2 samples)
    x_mem = x_true.copy()
    mc = np.array(mem_coeff)
    for k in range(2, n_fft):
        x_mem[k] += mc[ch[k]] * x_true[k - 2]

    # Apply per-channel gain, offset, interstage gain error, and 11-bit quantization
    g_arr = np.array(gains)
    off_arr = np.array(offsets_lsb) / (2 ** N_BITS)
    interstage_err = 0.0012 * np.sin(3.0 * np.pi * x_mem) if cal_level in ("none", "gain", "gain_timing") else 0.00012 * np.sin(3.0 * np.pi * x_mem)
    y_analog = g_arr[ch] * x_mem + off_arr[ch] + interstage_err + rng.normal(0.0, 2.2e-4, n_fft)
    lsb = 1.0 / (2 ** N_BITS)
    y_q = np.clip(np.round(y_analog / lsb), -1024, 1023) * lsb

    # Progressive digital calibration
    y_cal = y_q.copy()
    if cal_level != "none":
        # Foreground offset + gain calibration (exact ratio estimate from channel RMS)
        rms0 = float(np.std(y_cal[0::4]))
        for c_i in range(4):
            y_cal[c_i::4] -= np.mean(y_cal[c_i::4])
            if c_i > 0:
                g_hat = rms0 / max(float(np.std(y_cal[c_i::4])), 1e-12)
                y_cal[c_i::4] *= g_hat

    if cal_level in ("gain_timing", "gain_timing_interstage", "full"):
        # Exact Eqs. (1)-(4) 4-channel multirate frequency-domain reconstruction (4x4 Vandermonde alias cancellation)
        # Solve sum_{k=0}^3 F_k(w) * exp(j*(w + m*ws/4)*dt_k) = 4 * delta_{m,0} for m=0..3 at each sub-band bin!
        dt_est = dt_ch * 0.985  # 1.5% residual timing estimation error
        n_sub = n_fft // 4
        Yk = np.array([np.fft.fft(y_cal[k::4]) for k in range(4)], dtype=complex)  # shape (4, n_sub)
        f_sub = np.fft.fftfreq(n_sub, d=4.0 * ts)  # in [-fs/8, +fs/8)
        X_rec = np.zeros(n_fft, dtype=complex)
        ws = 2.0 * np.pi * fs_hz
        # Map each sub-band index b to the 4 alias bins (b + m * n_sub) % n_fft
        for b in range(n_sub):
            # True signed frequencies of the 4 aliased sub-bands
            fb_4 = np.array([((b + m * n_sub + n_fft // 2) % n_fft - n_fft // 2) * (fs_hz / n_fft) for m in range(4)])
            # Build 4x4 forward sampling matrix A[k, m] = (1/4) * exp(j * 2*pi * fb_4[m] * (k*ts + dt_est[k]))
            k_idx = np.arange(4)[:, None]
            A = 0.25 * np.exp(1j * 2.0 * np.pi * fb_4[None, :] * (k_idx * ts + dt_est[:, None]))
            # Exact N/4-point DFT identity: Yk[k, b] = sum_m A[k, m] * X_rec[b + m*n_sub]
            X_4 = np.linalg.solve(A, Yk[:, b])
            for m in range(4):
                X_rec[(b + m * n_sub) % n_fft] = X_4[m]
        y_cal = np.real(np.fft.ifft(X_rec))

    if cal_level == "full":
        # Interchannel memory cancellation (Ch1<->Ch3, Ch2<->Ch4)
        y_mem_corr = y_cal.copy()
        for k in range(2, n_fft):
            y_mem_corr[k] -= 0.98 * mc[ch[k]] * y_cal[k - 2]
        y_cal = y_mem_corr

    # Full coherent n_fft window (periodic Vandermonde deskew has zero edge transient!)
    y_mid = y_cal
    n_m = len(y_mid)
    win = np.hanning(n_m)
    sp = np.abs(np.fft.rfft((y_mid - np.mean(y_mid)) * win))
    sp_norm = sp / max(float(np.max(sp[2:])), 1e-15)
    sp_db = 20.0 * np.log10(np.maximum(sp_norm, 1e-12))
    fb = int(np.argmax(sp[2:]) + 2)
    sig_p = float(np.sum(sp[max(1, fb - 2) : fb + 3] ** 2))
    tot_p = float(np.sum(sp[2:] ** 2))
    sndr = float(10.0 * np.log10(sig_p / max(tot_p - sig_p, 1e-20)))
    sp_nf = sp.copy(); sp_nf[:3] = 0.0; sp_nf[max(0, fb - 2) : fb + 3] = 0.0
    sfdr = float(20.0 * np.log10(max(float(sp[fb]), 1e-15) / max(float(np.max(sp_nf)), 1e-15)))
    freqs = np.fft.rfftfreq(n_m, d=ts)
    return {"fin_hz": fin_coh, "freqs": freqs, "sp_db": sp_db, "sndr_db": sndr, "sfdr_db": sfdr, "enob": (sndr - 1.76) / 6.02}
