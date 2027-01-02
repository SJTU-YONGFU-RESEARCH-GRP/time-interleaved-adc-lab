"""First-principles behavioral & analytical model for Stepanovic & Nikolic (IEEE JSSC Apr. 2013):
'A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB ERBW of 1.5 GHz in 65 nm CMOS'.

Implements:
  - 24-way TI 11-bit sub-radix-1.85 SAR ADC (CDAC = 50 fF, CLSB = 50 aF, fs = 2.8 GS/s)
  - Direct/Reverse Switching (DS/RS) 180-deg rotational LMS linearity & offset self-calibration (Figs. 5-6, Eqs. 1-5)
  - RC-mismatched derivative estimator D(s) (Delta_R = 220 Ohm) + multiplier-free sign-sign LMS timing skew
    calibration with dead zone delta driving 5-bit 300-fs MOS-cap delay cells (Figs. 7-9, Eq. 6)
  - 24-channel 1379.56 MHz coherent FFT before vs. after calibration (Fig. 17) & 5 MHz-3 GHz ERBW sweep (Fig. 21)
"""
from __future__ import annotations

import math
import numpy as np

FS_HZ = 2.8e9
M_CH = 24
N_BITS = 11
RADIX_NOM = 1.85
CDAC_F = 50.0e-15
DELTA_R_OHM = 220.0
R_BASE_OHM = 220.0
DT_STEP_S = 300.0e-15  # 300 fs step, 31 steps (+/-4.8 ps)


def nominal_subradix_weights(n_bits: int = N_BITS, radix: float = RADIX_NOM) -> np.ndarray:
    """Normalized sub-radix-1.85 bit weights summing to 1023.0 (10-bit equivalent span)."""
    raw = np.array([radix ** (n_bits - 1 - k) for k in range(n_bits)], dtype=float)
    return raw / np.sum(raw) * 1023.0


def sar_convert_ds_rs(v_in: np.ndarray, phys_weights: np.ndarray, reverse: np.ndarray | bool = False) -> np.ndarray:
    """11-bit sub-radix SAR conversion supporting Direct Switching (DS, reverse=False)
    and Reverse Switching (RS, reverse=True): RS of v_in equals bit-complement DS of (FS - v_in) (Fig. 5-6).
    Input v_in in [0, 1023]. Returns raw bit matrix [N, n_bits] in {0, 1}.
    """
    v_in = np.asarray(v_in, dtype=float)
    fs = float(np.sum(phys_weights))
    rev = np.broadcast_to(np.asarray(reverse, dtype=bool), v_in.shape)
    v_eff = np.where(rev, fs - v_in, v_in)
    n_b = len(phys_weights)
    bits = np.zeros((len(v_in), n_b), dtype=int)
    v_acc = np.zeros(len(v_in), dtype=float)
    for k in range(n_b):
        cand = v_acc + phys_weights[k]
        b = (v_eff >= cand).astype(int)
        bits[:, k] = b
        v_acc += b * phys_weights[k]
    # For RS, invert bits to map back into normal polarity (180-deg rotational symmetry around midscale!)
    bits = np.where(rev[:, None], 1 - bits, bits)
    return bits


def rc_derivative_tf(freqs_hz: np.ndarray, r_ohm: float = R_BASE_OHM, dr_ohm: float = DELTA_R_OHM, c_f: float = CDAC_F) -> np.ndarray:
    """Section IV-D / Fig. 8 transfer function D(s) = s*C*dR / ((1+sCR)*(1+sC(R+dR)))."""
    s = 1j * 2.0 * math.pi * freqs_hz
    return (s * c_f * dr_ohm) / ((1.0 + s * c_f * r_ohm) * (1.0 + s * c_f * (r_ohm + dr_ohm)))


def run_ds_rs_and_timing_calibration(
    n_iter: int = 8000,
    seed: int = 2013,
) -> dict:
    """Run Stepanovic & Nikolic 24-ch background calibration:
      1) DS/RS LMS self-calibration on SAR0 + channel-to-SAR0 weight/offset alignment (Eqs. 3-5)
      2) RC-derivative sign-sign LMS timing skew calibration driving 300-fs quantized delay cells (Fig. 9)
    """
    rng = np.random.default_rng(seed)
    w_ideal = nominal_subradix_weights()
    # Realistic 4-chip-matching systematic + random mismatch (Fig. 18-20):
    # Systematic radix skew (~6 ENOB uncalibrated), sigma_os = 14 mV (~7.9 LSB on 1.8 Vpp), sigma_t = 0.69 ps
    sys_err = np.array([0.045, -0.038, 0.032, -0.025, 0.022, -0.018, 0.015, -0.012, 0.010, -0.008, 0.005])
    w_phys_0 = w_ideal * (1.0 + sys_err + rng.normal(0.0, 0.010, N_BITS))
    w_phys_ch = np.array([w_ideal * (1.0 + sys_err + rng.normal(0.0, 0.012, N_BITS)) for _ in range(M_CH)])
    vos_ch_lsb = rng.normal(0.0, 7.9, M_CH)   # 14 mV / (1800 mV / 1024) = 7.96 LSB
    dt_ch_s = rng.normal(0.0, 0.69e-12, M_CH)

    # 1. Self-calibrate SAR0 via DS/RS alternating pairs + align all 24 channels to SAR0 (vectorized SAR + fast LMS!)
    w_dig_0 = w_ideal.copy()
    w_dig_ch = np.tile(w_ideal, (M_CH, 1))
    vos_dig_ch = np.zeros(M_CH, dtype=float)
    mu_w0 = 2.0 ** (-7)
    mu_wk = 2.0 ** (-7)
    mu_o = 2.0 ** (-5)

    # Busy calibration sine ~ 900 MHz (Section VII), pre-computed DS/RS bits for fast convergence
    n_cal = max(n_iter, 16000)
    t_cal = np.arange(n_cal) / (FS_HZ / 25.0)
    v_cal = 511.5 + 460.0 * np.sin(2.0 * math.pi * 899.64e6 * t_cal) + rng.uniform(-5.0, 5.0, n_cal)
    v_cal = np.clip(v_cal, 10.0, 1013.0)
    b_ds_all = sar_convert_ds_rs(v_cal, w_phys_0, reverse=False)
    b_rs_all = sar_convert_ds_rs(v_cal, w_phys_0, reverse=True)
    v_sym_off = 0.85
    for i in range(n_cal):
        bd = b_ds_all[i]
        br = b_rs_all[i]
        e_sym = float((np.dot(w_dig_0, bd) + v_sym_off) - np.dot(w_dig_0, br))
        w_dig_0 -= mu_w0 * e_sym * (bd - br)
        v_sym_off -= (2.0 * mu_w0) * e_sym
        w_dig_0 *= 1023.0 / np.sum(w_dig_0)

    # Align each TI channel's digital weights and offset to calibrated SAR0
    n_ch_cal = 6000
    v_ch_base = v_cal[:n_ch_cal]
    d0_ref = b_ds_all[:n_ch_cal] @ w_dig_0
    for ch in range(M_CH):
        bk_all = sar_convert_ds_rs(np.clip(v_ch_base + vos_ch_lsb[ch], 0.0, 1023.0), w_phys_ch[ch], reverse=False)
        wc = w_dig_ch[ch].copy()
        vo = 0.0
        for i in range(n_ch_cal):
            bk = bk_all[i]
            err = float(d0_ref[i] - (np.dot(wc, bk) + vo))
            wc += mu_wk * err * bk
            vo += mu_o * err
        w_dig_ch[ch] = wc
        vos_dig_ch[ch] = vo

    # 2. RC-derivative sign-sign LMS timing calibration driving 300-fs MOS-cap delay cells (Fig. 9)
    dt_code = np.zeros(M_CH, dtype=float)
    f_cal = 899.64e6
    for ch in range(M_CH):
        acc = 0.0
        for i in range(600):
            ph = 2.0 * math.pi * f_cal * (i / (FS_HZ / 25.0))
            dt_res = dt_ch_s[ch] - round(acc) * DT_STEP_S
            # Input derivative D ~ cos(ph), timing error e = -D * dt_res
            d_est = 460.0 * 2.0 * math.pi * f_cal * math.cos(ph) * (CDAC_F * DELTA_R_OHM)
            if abs(d_est) > 0.05:  # dead zone delta (Eq. 6)
                e_t = -460.0 * (math.sin(ph + 2.0 * math.pi * f_cal * dt_res) - math.sin(ph))
                # sign(e_t) * sign(d_est) = -sign(dt_res)
                sgn_upd = -1.0 if (e_t * d_est) > 0 else 1.0
                acc += 0.04 * sgn_upd
        dt_code[ch] = np.clip(round(acc), -15, 15)
    dt_after_s = dt_ch_s - dt_code * DT_STEP_S

    return {
        "w_phys_ch": w_phys_ch,
        "w_dig_ch": w_dig_ch,
        "vos_ch_lsb": vos_ch_lsb,
        "vos_dig_ch": vos_dig_ch,
        "dt_before_s": dt_ch_s,
        "dt_after_s": dt_after_s,
        "dt_code": dt_code.astype(int),
        "rms_dt_before_ps": float(np.std(dt_ch_s) * 1e12),
        "rms_dt_after_ps": float(np.std(dt_after_s) * 1e12),
    }


def simulate_ti_spectrum(
    cal_state: dict,
    fin_target_hz: float = 1379.56e6,
    n_fft: int = 2048,
    calibrated: bool = True,
    jitter_s: float = 280.0e-15,
    noise_lsb: float = 1.05,
    seed: int = 7,
) -> dict:
    """24-channel 2.8-GS/s TI-SAR coherent FFT before vs. after calibration (Fig. 17, Fig. 21)."""
    rng = np.random.default_rng(seed)
    m_bin = int(round(fin_target_hz / FS_HZ * n_fft))
    if m_bin % 2 == 0:
        m_bin += 1
    fin = m_bin * FS_HZ / n_fft
    n_idx = np.arange(n_fft)
    ch_idx = n_idx % M_CH
    dt_arr = cal_state["dt_after_s"][ch_idx] if calibrated else cal_state["dt_before_s"][ch_idx]
    t = n_idx / FS_HZ + dt_arr + rng.normal(0.0, jitter_s, n_fft)
    # 3-GHz input RC bandwidth roll-off
    atten = 1.0 / math.sqrt(1.0 + (fin / 3.2e9) ** 2)
    amp = 460.0 * atten
    v_in = 511.5 + amp * np.sin(2.0 * math.pi * fin * t) + rng.normal(0.0, noise_lsb, n_fft)

    out = np.zeros(n_fft, dtype=float)
    w_nom = nominal_subradix_weights()
    for ch in range(M_CH):
        mask = (ch_idx == ch)
        vc = np.clip(v_in[mask] + cal_state["vos_ch_lsb"][ch], 0.0, 1023.0)
        bits = sar_convert_ds_rs(vc, cal_state["w_phys_ch"][ch], reverse=False)
        if calibrated:
            out[mask] = bits @ cal_state["w_dig_ch"][ch] + cal_state["vos_dig_ch"][ch]
        else:
            out[mask] = bits @ w_nom

    y = (out - np.mean(out)) * np.hanning(n_fft)
    sp = np.abs(np.fft.rfft(y))
    sp_norm = sp / max(float(np.max(sp[2:])), 1e-15)
    sp_db = 20.0 * np.log10(np.maximum(sp_norm, 1e-10))
    fb = int(np.argmax(sp[2:]) + 2)
    sig_p = float(np.sum(sp[max(1, fb - 2) : fb + 3] ** 2))
    tot_p = float(np.sum(sp[2:] ** 2))
    sndr = float(10.0 * np.log10(sig_p / max(tot_p - sig_p, 1e-20)))
    sp_nf = sp.copy(); sp_nf[:3] = 0.0; sp_nf[max(0, fb - 2) : fb + 3] = 0.0
    sfdr = float(20.0 * np.log10(max(float(sp[fb]), 1e-15) / max(float(np.max(sp_nf)), 1e-15)))
    return {
        "freqs_hz": np.fft.rfftfreq(n_fft, d=1.0 / FS_HZ),
        "psd_dbc": sp_db,
        "fin_hz": fin,
        "sndr_db": sndr,
        "sfdr_db": sfdr,
        "enob": (sndr - 1.76) / 6.02,
    }
