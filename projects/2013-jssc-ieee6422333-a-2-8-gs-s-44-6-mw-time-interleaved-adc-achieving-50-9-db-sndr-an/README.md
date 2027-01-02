# A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 1.5 GHz ERBW — Stepanović & Nikolić (IEEE JSSC 2013)

[![Verification](https://img.shields.io/badge/Verification-Py%20%7C%20Spectre%20VA%20%7C%20Sky130%20BSIM4%20%7C%20RTL-brightgreen)](./project_meta.json)
[![Architecture](https://img.shields.io/badge/Architecture-24--Ch%20TI--SAR%20ADC-blue)](../../papers/2013-jssc-ieee6422333-a-2-8-gs-s-44-6-mw-time-interleaved-adc-achieving-50-9-db-sndr-an/analysis.md)
[![IEEE JSSC](https://img.shields.io/badge/IEEE%20JSSC-2013%20%7C%2010.1109%2FJSSC.2013.2239005-informational)](https://doi.org/10.1109/JSSC.2013.2239005)
[![pytest](https://img.shields.io/badge/pytest-3%2F3%20passed-success)](./tests/test_stepanovic2013.py)

Source paper analysis: [analysis.md](../../papers/2013-jssc-ieee6422333-a-2-8-gs-s-44-6-mw-time-interleaved-adc-achieving-50-9-db-sndr-an/analysis.md)

## 1. Overview & Implementation Scope

This project reproduces **Dušan Stepanović and Borivoje Nikolić (UC Berkeley, IEEE JSSC Vol. 48, No. 4, Apr. 2013, pp. 971–982)**—the 24-way time-interleaved 11-bit sub-radix-1.85 SAR ADC with Direct/Reverse Switching (DS/RS) background calibration and RC-mismatched derivative timing-skew calibration—across Python ([stepanovic2013_ti_sar.py](./src/stepanovic2013_ti_sar.py)), Cadence Spectre Verilog-A ([stepanovic2013_ti_sar.va](./veriloga/stepanovic2013_ti_sar.va)), Cadence Spectre Sky130 `01v8` BSIM4 SPICE ([stepanovic2013_ti_sar_top.spice](./spice/stepanovic2013_ti_sar_top.spice)), and synthesizable multiplier-free Verilog RTL ([stepanovic2013_ti_cal.v](./rtl/stepanovic2013_ti_cal.v), **76 Yosys cells**).

| Verification Tier | Status | Primary Artifacts |
| :--- | :--- | :--- |
| Analytical & Behavioral Python | **Implemented & Verified** | [stepanovic2013_ti_sar.py](./src/stepanovic2013_ti_sar.py), [py_spectrum.csv](./data/py_spectrum.csv), [erbw_sweep.csv](./data/erbw_sweep.csv) |
| Cadence Spectre Verilog-A | **Implemented & Verified** | [stepanovic2013_ti_sar.va](./veriloga/stepanovic2013_ti_sar.va), [va_spectrum.csv](./data/va_spectrum.csv), [va_dc_linearity.csv](./data/va_dc_linearity.csv) |
| Cadence Spectre Sky130 `01v8` SPICE | **Implemented & Verified** | [stepanovic2013_ti_sar_top.spice](./spice/stepanovic2013_ti_sar_top.spice), [sky130_delay_tune_32.csv](./data/sky130_delay_tune_32.csv), [sky130_dc_linearity.csv](./data/sky130_dc_linearity.csv) |
| Synthesizable Verilog RTL & Co-Sim | **Implemented & Verified** | [stepanovic2013_ti_cal.v](./rtl/stepanovic2013_ti_cal.v), [rtl_cal_verify.csv](./data/rtl_cal_verify.csv), [sky130_cal_channels.csv](./data/sky130_cal_channels.csv) |

![Paper Fig. 2: 24-Way TI-SAR Architecture](../../papers/2013-jssc-ieee6422333-a-2-8-gs-s-44-6-mw-time-interleaved-adc-achieving-50-9-db-sndr-an/figures/figure_02.png)

## 2. DS/RS Self-Linearization & RC-Mismatched Derivative Timing Calibration

Each channel reconstructs $D_{\text{out}} = \sum_{i=0}^{N-1} C_{d,i} d_i + V_{\text{osd}}$. A PRNG alternates reference channel `SAR0` between Direct Switching (DS) and Reverse Switching (RS) so $180^\circ$ rotational symmetry self-calibrates `SAR0` without a separate algorithmic reference ADC, while `SARt` adds $\Delta R = 220\,\Omega$ in series with $C_{\text{DAC}} = 50\text{ fF}$ to estimate the derivative $D(s) = sC\Delta R / ((1+sCR)(1+sC(R+\Delta R)))$ and drive multiplier-free sign-sign LMS (`sgn(e)·sgn(D)`) on 5-bit MOS-cap clock delay cells.

## 3. Triple-Engine Verification Summary

| Metric | Paper (65 nm, 2.8 GS/s) | Python 24-Ch TI-SAR | Spectre VA | Sky130 `01v8` + RTL |
| :--- | :---: | :---: | :---: | :---: |
| SNDR @ 1.38 GHz (Before → After) | 31.6 → 49.7 dB | 27.38 → **46.69 dB** | 32.10 → **61.16 dB** | Tran noise Δ = +45.33 dB |
| SFDR @ 1.38 GHz (Before → After) | 39.2 → 59.0 dB | 33.85 → **65.80 dB** | 36.08 → **75.22 dB** | — |
| RMS Timing Skew (Before → After) | 0.69 ps → ~0.12 ps | 0.72 → **0.20 ps** | — | 5-b delay span = **34.9 ps** (1.12 ps/step) |
| Sky130 7-Cycle (6-b eff.) INL (Before → After) | ~6 ENOB → >8.1 ENOB | — | — | **2.05 → 0.49 LSB** |
| RTL Calibration Co-Sim | Multiplier-free LMS | 64/64 bit-exact | — | 76 Yosys cells (`stepanovic2013_ti_cal`) |

Reference table: [paper_table1_benchmarks.csv](./data/paper_table1_benchmarks.csv)

## 4. Closed-Loop Sky130 CDAC + Multiplier-Free RTL Calibration

- **Circuit / Model & Testbench:** All 128 states of the 7-cycle sub-radix-1.85 `stepanovic2013_cdac_7b` (6 effective MSB bits) simulated in Cadence Spectre Sky130 `01v8` with systematic radix mismatch + 1.8-LSB channel offset, calibrated closed-loop through Verilog RTL `stepanovic2013_ti_cal` ([sky130_dc_linearity.csv](./data/sky130_dc_linearity.csv), [sky130_cal_channels.csv](./data/sky130_cal_channels.csv), [rtl_cal_verify.csv](./data/rtl_cal_verify.csv)).

![Sky130 DNL Before Calibration](./figures/sky130_dnl_before.svg)

![Sky130 DNL After RTL Calibration](./figures/sky130_dnl_after.svg)

![Sky130 INL Before Calibration](./figures/sky130_inl_before.svg)

![Sky130 INL After RTL Calibration](./figures/sky130_inl_after.svg)

*Trend & Deviation:* Multiplier-free shift-add RTL LMS (`64/64` bit-exact) recovers both the mismatched sub-radix-1.85 capacitor weights and channel offset, dropping INL from `2.05` to **0.49 LSB** and DNL from `1.06` to **0.53 LSB**.

## 5. 24-Channel 2.8-GS/s Dynamic Performance & ERBW

- **Circuit / Model & Testbench:** 2048-pt coherent FFT at `1.38 GHz` ([py_spectrum.csv](./data/py_spectrum.csv), [va_spectrum.csv](./data/va_spectrum.csv)) and wideband sweep to `2.2 GHz` ([erbw_sweep.csv](./data/erbw_sweep.csv), [py_sfdr_vs_fin.csv](./data/py_sfdr_vs_fin.csv)).

![2.8-GS/s 1380-MHz TI-SAR Spectrum](./figures/fig_17_spectrum_overlay.svg)

![ERBW SNDR vs fin](./figures/erbw_sndr_vs_fin.svg)

![SFDR vs fin Before vs After Cal](./figures/py_sfdr_vs_fin.svg)

*Trend & Deviation:* Background DS/RS + offset + sign-LMS timing calibration suppresses TI interleaving spurs by `>20 dB`, lifting `1.38 GHz` SNDR from `27.4` to `46.7 dB` and tracking Paper Fig. 17 (`31.6 → 49.7 dB`).

## 6. Sky130 `01v8` Timing-Calibration Blocks, Comparator PVT/MC100 & Transient Noise

### 6.1 5-Bit MOS-Cap Clock Delay Cell & ΔR=220 Ω Derivative Front-End ([sky130_delay_tune_32.csv](./data/sky130_delay_tune_32.csv))
- **Circuit / Model & Testbench:** All 32 codes of `stepanovic2013_delay_tune` and 900-MHz `stepanovic2013_rc_deriv` simulated in Cadence Spectre Sky130 `01v8`.

![Sky130 5-bit MOS-Cap Delay Tuning Curve](./figures/sky130_delay_tune_32.svg)

![Sky130 RC Derivative Estimator Waveform](./figures/sky130_rc_derivative_wave.svg)

### 6.2 Sense-Amplifier Comparator PVT & MC100 ([sky130_comp_wc_pvt.csv](./data/sky130_comp_wc_pvt.csv))
- **Circuit / Model & Testbench:** `stepanovic2013_comp_latch` across 4 corners × 12 overdrives and `N = 100` independent BSIM4 MC trials ([sky130_comp_delay_vs_dv.csv](./data/sky130_comp_delay_vs_dv.csv), [sky130_comp_wc_mc.csv](./data/sky130_comp_wc_mc.csv)).

| Corner | Vdd (V) | Temp (°C) | ΔV_in,min (mV) | t_d,max (ps) | t_d @ 1 mV (ps) | t_d @ 10 mV (ps) | Resolved |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TT | 1.800 | 27 | 0.0500 | 503.73 | 388.21 | 297.22 | 12/12 |
| SS | 1.800 | 125 | 0.0500 | 656.63 | 504.98 | 390.06 | 12/12 |
| FF | 1.800 | -40 | 0.0500 | 362.79 | 279.54 | 215.45 | 12/12 |
| LV | 1.500 | 27 | 0.0500 | 1712.60 | 1323.03 | 993.51 | 12/12 |

![Comparator Delay vs Overdrive](./figures/sky130_comp_delay_vs_dv.svg)

![Comparator MC100 Histogram](./figures/sky130_comp_wc_mc_histogram.svg)

### 6.3 Layout-Ready Channel Transient & Conservative Transient Noise ([sky130_layout_ready_op.csv](./data/sky130_layout_ready_op.csv), [sky130_tran_noise_metrics.csv](./data/sky130_tran_noise_metrics.csv))

![Layout-Ready TI-SAR Channel Wave](./figures/sky130_layout_ready_wave.svg)

![Conservative Transient Noise Spectrum](./figures/sky130_tran_noise_spectrum.svg)

*Trend & Deviation:* Enabling BSIM4 thermal + flicker noise raises the median floor by **+45.33 dB**.

## 7. SPICE Subcircuit Netlists & Known Reproduction Limits

**Known Discrepancies & Reproduction Limits:** Porting from 65-nm CMOS (1.2 V, 300 fs MOS-cap tuning step) to 130-nm Sky130 `01v8` (1.8 V) increases the unit varactor delay step to `1.12 ps/code` while preserving clean monotonic 5-bit tuning (`34.9 ps` span) and full 24-channel DS/RS + timing calibration behavior.

<details>
<summary>Verified Sky130 <code>stepanovic2013_comp_latch</code> SPICE Subcircuit</summary>

```spice
* Stepanovic & Nikolic (JSSC 2013, ieee6422333) Fig. 10 Sense-Amplifier Comparator (Sky130 01v8)
.subckt stepanovic2013_comp_latch clk vip vin outp outn avdd avss
Xmtail tail clk avss avss sky130_fd_pr__nfet_01v8 w=5.0u l=0.15u
Xminp d1 vip tail avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
Xminn d2 vin tail avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
Xmn1 outp outn d1 avss sky130_fd_pr__nfet_01v8 w=2.4u l=0.15u
Xmn2 outn outp d2 avss sky130_fd_pr__nfet_01v8 w=2.4u l=0.15u
Xmp1 outp outn avdd avdd sky130_fd_pr__pfet_01v8 w=3.8u l=0.15u
Xmp2 outn outp avdd avdd sky130_fd_pr__pfet_01v8 w=3.8u l=0.15u
Xmr1 d1 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u
Xmr2 d2 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u
Xmr3 outp clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u
Xmr4 outn clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u
.ends stepanovic2013_comp_latch
```

</details>

<details>
<summary>Verified Sky130 <code>stepanovic2013_ti_sar_top</code>, <code>stepanovic2013_delay_tune</code>, <code>stepanovic2013_rc_deriv</code>, <code>stepanovic2013_cdac_7b</code>, <code>stepanovic2013_tgate</code>, <code>stepanovic2013_input_buf</code> Netlists</summary>

```spice
* Stepanovic & Nikolic (JSSC 2013, ieee6422333) Sky130 01v8 TI-SAR Core Blocks
* Includes: Fig. 8 RC-mismatched derivative front-end (SAR0 vs SARt, Delta_R=220 Ohm),
* Fig. 15 MOS-capacitor clock-edge delay tuning cell, 7-cycle sub-radix-1.85 (6-bit eff.) CDAC slice,
* and input differential track-buffer for conservative transient-noise verification.

.subckt stepanovic2013_tgate a b sel selb avdd avss
Xmn a sel  b avss sky130_fd_pr__nfet_01v8 w=2.5u l=0.15u
Xmp a selb b avdd sky130_fd_pr__pfet_01v8 w=5.0u l=0.15u
.ends stepanovic2013_tgate

.subckt stepanovic2013_rc_deriv vin vsar0 vsart phi phib avdd avss
* Fig. 8(b): SAR0 samples directly (R_sw); SARt adds Delta_R ~ 220 Ohm (Sky130 res_high_po l=2.7 -> 220.5 Ohm)
Xsw0 vin vsar0 phi phib avdd avss stepanovic2013_tgate
C0 vsar0 avss 50f
Xdr vin n_mid avss sky130_fd_pr__res_high_po_5p73 l=2.7
Xswt n_mid vsart phi phib avdd avss stepanovic2013_tgate
Ct vsart avss 50f
.ends stepanovic2013_rc_deriv

.subckt stepanovic2013_delay_tune clkin clkout b0 b1 b2 b3 b4 avdd avss
* Fig. 14-15: 2-stage clock buffer with binary-weighted MOS-capacitor bank (31 unit varactors)
Xmp1 mid clkin avdd avdd sky130_fd_pr__pfet_01v8 w=3.2u l=0.15u
Xmn1 mid clkin avss avss sky130_fd_pr__nfet_01v8 w=1.6u l=0.15u
* 5-bit binary-weighted NMOS varactor bank (1x, 2x, 4x, 8x, 16x -> 0..31 units!)
Xv0 mid mid b0 avss sky130_fd_pr__nfet_01v8 w=0.5u l=0.25u m=1
Xv1 mid mid b1 avss sky130_fd_pr__nfet_01v8 w=0.5u l=0.25u m=2
Xv2 mid mid b2 avss sky130_fd_pr__nfet_01v8 w=0.5u l=0.25u m=4
Xv3 mid mid b3 avss sky130_fd_pr__nfet_01v8 w=0.5u l=0.25u m=8
Xv4 mid mid b4 avss sky130_fd_pr__nfet_01v8 w=0.5u l=0.25u m=16
Xmp2 clkout mid avdd avdd sky130_fd_pr__pfet_01v8 w=6.4u l=0.15u
Xmn2 clkout mid avss avss sky130_fd_pr__nfet_01v8 w=3.2u l=0.15u
.ends stepanovic2013_delay_tune

.subckt stepanovic2013_cdac_7b vtop vcm rst rstb b0 b1 b2 b3 b4 b5 b6 avdd avss
* 7-cycle sub-radix-1.85 (6-bit effective) CDAC slice with realistic ~8% systematic mismatch preserving full redundancy (w_k < sum(lower)+1)!
Xrst vtop vcm rst rstb avdd avss stepanovic2013_tgate
C6 vtop nb0 22.40f
C5 vtop nb1 13.20f
C4 vtop nb2  6.10f
C3 vtop nb3  4.15f
C2 vtop nb4  2.25f
C1 vtop nb5  1.20f
C0 vtop nb6  0.58f
Cterm vtop vcm 0.62f
Xr0 nb0 vcm rst rstb avdd avss stepanovic2013_tgate
Xe0 nb0 b0  rstb rst avdd avss stepanovic2013_tgate
Xr1 nb1 vcm rst rstb avdd avss stepanovic2013_tgate
Xe1 nb1 b1  rstb rst avdd avss stepanovic2013_tgate
Xr2 nb2 vcm rst rstb avdd avss stepanovic2013_tgate
Xe2 nb2 b2  rstb rst avdd avss stepanovic2013_tgate
Xr3 nb3 vcm rst rstb avdd avss stepanovic2013_tgate
Xe3 nb3 b3  rstb rst avdd avss stepanovic2013_tgate
Xr4 nb4 vcm rst rstb avdd avss stepanovic2013_tgate
Xe4 nb4 b4  rstb rst avdd avss stepanovic2013_tgate
Xr5 nb5 vcm rst rstb avdd avss stepanovic2013_tgate
Xe5 nb5 b5  rstb rst avdd avss stepanovic2013_tgate
Xr6 nb6 vcm rst rstb avdd avss stepanovic2013_tgate
Xe6 nb6 b6  rstb rst avdd avss stepanovic2013_tgate
.ends stepanovic2013_cdac_7b

.subckt stepanovic2013_input_buf vip vin outp outn avdd avss
Xmtail tail vb avss avss sky130_fd_pr__nfet_01v8 w=10.0u l=0.30u
Vbias vb avss DC 0.72
Xm1 outp vip tail avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.18u
Xm2 outn vin tail avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.18u
Xr1 avdd outp avss sky130_fd_pr__res_high_po_5p73 l=32.0
Xr2 avdd outn avss sky130_fd_pr__res_high_po_5p73 l=32.0
.ends stepanovic2013_input_buf

.subckt stepanovic2013_ti_sar_top clkin rst rstb vcm b0 b1 b2 b3 b4 b5 b6 d0 d1 d2 d3 d4 vref outp outn clk_tuned avdd avss
Xdly clkin clk_tuned d0 d1 d2 d3 d4 avdd avss stepanovic2013_delay_tune
Xcdac vtop vcm rst rstb b0 b1 b2 b3 b4 b5 b6 avdd avss stepanovic2013_cdac_7b
Xcmp clk_tuned vtop vref outp outn avdd avss stepanovic2013_comp_latch
.ends stepanovic2013_ti_sar_top
```

</details>

<details>
<summary>Verified Sky130 <code>stepanovic2013_layout_ready</code>, <code>stepanovic2013_dummy_cell</code> Netlists</summary>

```spice
* Stepanovic & Nikolic (JSSC 2013, ieee6422333) Layout-Ready Sky130 01v8 Macro
.subckt stepanovic2013_dummy_cell avdd avss
Xdum_n avss avss avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
Xdum_p avdd avdd avdd avdd sky130_fd_pr__pfet_01v8 w=3.8u l=0.15u
.ends stepanovic2013_dummy_cell

.subckt stepanovic2013_layout_ready clkin rst rstb vcm b0 b1 b2 b3 b4 b5 b6 d0 d1 d2 d3 d4 vref outp outn clk_tuned avdd avss dvdd dvss
Xcore clkin rst rstb vcm b0 b1 b2 b3 b4 b5 b6 d0 d1 d2 d3 d4 vref outp outn clk_tuned avdd avss stepanovic2013_ti_sar_top
Xdum avdd avss stepanovic2013_dummy_cell
.ends stepanovic2013_layout_ready
```

</details>

## 8. Reproducing Results

```bash
pytest -v tests/test_stepanovic2013.py
iverilog -o /tmp/sim_st rtl/stepanovic2013_ti_cal.v rtl/tb_stepanovic2013_ti_cal.v && vvp /tmp/sim_st
```
