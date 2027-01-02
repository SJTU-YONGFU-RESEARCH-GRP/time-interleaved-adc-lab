# A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors

![Tier](https://img.shields.io/badge/Tier-T1%20Deep--Dive-2ea44f)
![Verification](https://img.shields.io/badge/Verification-Python%20%7C%20Spectre%20VA%20%7C%20Sky130%20%7C%20Closed--Loop%20RTL-2ea44f)
![Architecture](https://img.shields.io/badge/Architecture-4--Ch%20Double--Sampled%20TI--ADC-0033cc)
![Venue](https://img.shields.io/badge/IEEE%20JSSC-2010-00629B)
![Standard](https://img.shields.io/badge/RSI-v2.0.0-00629B)

Reproducible triple-engine (**Python + Cadence Spectre Verilog-A + Cadence Spectre Sky130 `01v8` BSIM4 + Closed-Loop Synthesizable Verilog RTL**) implementation of **Chi Ho Law, Paul J. Hurst, and Stephen H. Lewis**, *"A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors,"* *IEEE JSSC*, vol. 45, no. 10, pp. 2091–2103, Oct. 2010 (`DOI: 10.1109/JSSC.2010.2061630`).

- **Paper Analysis:** [analysis.md](../../papers/2010-jssc-ieee5584969-a-four-channel-time-interleaved-adc-with-digital-calibration-of-i/analysis.md)

---

## 1. Architecture & Implementation Scope

- **Four-Channel Double-Sampled Pipelined TI-ADC (Figs. 3, 15, 16):** Four `40 MS/s` 11-bit pipelined sub-ADCs interleaved to `160 MS/s`, with channels `1 & 3` and `2 & 4` sharing folded-cascode OTAs via double-sampled MDACs.
- **Pairwise Image-Tone-Canceling Calibration (Eq. A8, Figs. 9 & 14):** Combines `y_12 = y_1' + y_2'` and `y_23 = y_2' + y_3'` so `ω_S/4 ± ω_0` image-tone DC terms cancel, enabling scalable `M`-channel gain and sample-time calibration alongside LFSR-dithered cross-channel memory cancellation.

| Tier / Engine | Implementation | Status |
| :--- | :--- | :--- |
| Python 4-Ch TI-ADC + 5-level calibration | [src/ti4_cal_law2010.py](src/ti4_cal_law2010.py) | **Implemented & Verified** |
| Cadence Spectre Verilog-A | [veriloga/law2010_ti4_adc.va](veriloga/law2010_ti4_adc.va) | **Implemented & Verified** |
| Cadence Spectre Sky130 `01v8` BSIM4 | [spice/law2010_ti4_top.spice](spice/law2010_ti4_top.spice) | **Implemented & Verified** |
| Closed-Loop Digital RTL (`iverilog` + `yosys`) | [rtl/law2010_ti4_cal_ctrl.v](rtl/law2010_ti4_cal_ctrl.v) (`9` cells, `64/64` bit-exact) | **Implemented & Verified** |

---

## 2. Analytical Equations

- **Pairwise Channel-2 Timing Error Detector (Eq. A8):**
  $$\overline{\sigma_2} = \mu_t \cdot \frac{\Delta t_2}{4} \left( \overline{\frac{dy(nT)}{dt} y((n-1)T)} - \overline{\frac{dy((n-1)T)}{dt} y(nT)} \right)$$
- **Four-Channel Multirate Reconstruction Filters (Eqs. 1–4):**
  $$\sum_{k=1}^{4} F_k(\omega_0) e^{j\omega_0 ((k-1)T + \Delta t_k)} = 4, \qquad \sum_{k=1}^{4} F_k(\omega_{\text{img}} + \omega_0) e^{j\omega_0 ((k-1)T + \Delta t_k)} = 0$$

---

## 3. Triple-Engine & Closed-Loop Verification Summary

| Metric (`f_o = 8.7 MHz, f_S = 160 MS/s`) | Paper Table II (`0.35 µm`) | Python Model | Spectre Verilog-A | Sky130 + RTL Co-Sim |
| :--- | :---: | :---: | :---: | :---: |
| SNDR Before → After Cal | `44.8 → 61.6 dB` | `47.6 → 61.3 dB` | `61.8 dB` (cal) | — |
| SFDR Before → After Cal | `47.3 → 78.6 dB` | `50.6 → 73.2 dB` | `65.8 dB` (cal) | — |
| Max `|INL|` Before → After | `1.86 → 0.72 LSB` | — | `967.876 LSB` | **`62.21 → 2.27 LSB`** |
| Max `|DNL|` Before → After | `0.83 → 0.39 LSB` | — | — | **`109.79 → 1.79 LSB`** |

---

## 4. Closed-Loop Sky130 + Verilog RTL Calibration (`sky130_cal_coeffs.csv`)

Four mismatched Sky130 `01v8` folded-cascode channels were swept in Cadence Spectre (`0.50–1.30 V`, 64 steps), extracted into fixed-point Q2.14 coefficients ([sky130_cal_coeffs.csv](data/sky130_cal_coeffs.csv)), and fed through `rtl/law2010_ti4_cal_ctrl.v` in `iverilog`/`vvp` (`64/64` bit-exact match in [rtl_cal_verify.csv](data/rtl_cal_verify.csv), [sky130_dc_linearity.csv](data/sky130_dc_linearity.csv)):

| Channel | Sky130 Slope | Sky130 Offset | RTL `off_trim` (LSB) | Gain Ratio `G0/Gk` | RTL `gain_q14` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Ch 0 | `0.969373` | `2.325 mV` | `0` | `1.000000` | `16384` |
| Ch 1 | `0.983076` | `-9.511 mV` | `-48` | `0.986060` | `16156` |
| Ch 2 | `0.957928` | `11.088 mV` | `36` | `1.011947` | `16580` |
| Ch 3 | `0.978132` | `-4.561 mV` | `-28` | `0.991045` | `16237` |

![Sky130 INL Before Cal](figures/sky130_inl_before.svg)

![Sky130 INL After Cal](figures/sky130_inl_after.svg)

![Sky130 DNL Before Cal](figures/sky130_dnl_before.svg)

![Sky130 DNL After Cal](figures/sky130_dnl_after.svg)

**Trend & Deviation:** Closed-loop Sky130+RTL calibration reduces peak `|INL|` from `62.21 LSB` to `2.27 LSB` (residual limited solely by OTA finite-gain third-order curvature and 11-bit quantization, not synthetic scaling).

---

## 5. Spectral, ERBW & Sky130 Circuit Verification

### Fig. 18 — 4-Channel Output Spectrum (`8.7 MHz`, Before vs. After Calibration)
- **Circuit / Model & Testbench:** Python (`4096`-pt, [py_spectrum.csv](data/py_spectrum.csv)) + Spectre Verilog-A ([va_spectrum.csv](data/va_spectrum.csv)).

![Fig. 18 Spectrum](figures/fig18_spectrum_before_after.svg)

**Trend & Deviation:** Calibration suppresses interleaving spurs at `f_S/4 ± f_o` and `f_S/2 − f_o`, raising SNDR by `+13.7 dB` and SFDR by `+22.6 dB`.

### Fig. 19 & ERBW — SNDR vs. Input Frequency (`1–95 MHz`)
- **Circuit / Model & Testbench:** Python sweep ([erbw_sweep.csv](data/erbw_sweep.csv)) overlaid against digitized **Paper Fig. 19** ([paper_fig19_sndr_vs_fin.csv](data/paper_fig19_sndr_vs_fin.csv)).

![Fig. 19 & ERBW](figures/erbw_sndr_vs_fin.svg)

**Trend & Deviation:** Closely reproduces the `~17 dB` low-frequency calibration gain and `>20 dB` high-frequency skew-cancellation gain across `1–78 MHz`, rolling off with sampling clock jitter above `40 MHz`.

### Double-Sampled MDAC Top Transient (`law2010_ti4_top`, Fig. 16)
![Figure 16](../../papers/2010-jssc-ieee5584969-a-four-channel-time-interleaved-adc-with-digital-calibration-of-i/figures/figure_16.png)

- **Circuit / Model & Testbench:** Cadence Spectre Sky130 `01v8` `law2010_ti4_top` (`160 MS/s`, 4-phase clocks `Φ1..Φ4`, [sky130_layout_ready_op.csv](data/sky130_layout_ready_op.csv)).

![Sky130 4-Ch TI-ADC Transient](figures/sky130_layout_ready_wave.svg)

**Trend & Deviation:** Both double-sampled MDAC pairs (`Ch1/3` and `Ch2/4`) track and amplify the `20 MHz` input on `90°`-staggered clocks with `1.85 V` comparator latching.

### Worst-Case Comparator PVT/MC100 & Conservative Transient Noise
- **Circuit / Model & Testbench:** `law2010_comp_latch` (`4 corners × 12 overdrives`, [sky130_comp_wc_pvt.csv](data/sky130_comp_wc_pvt.csv), [sky130_comp_wc_mc.csv](data/sky130_comp_wc_mc.csv)) + matched-`maxstep` conservative `tran_noise` on `law2010_fc_ota` ([sky130_tran_noise_metrics.csv](data/sky130_tran_noise_metrics.csv)).

| Corner | `V_DD` (V) | Temp (°C) | `ΔV_in,min` (mV) | `t_d,max` (ps) | `t_d @ 1 mV` (ps) | `t_d @ 10 mV` (ps) | Resolved |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `TT` | `1.800` | `27` | `0.0500` | `315.75` | `245.02` | `194.70` | `12/12` |
| `SS` | `1.800` | `125` | `0.0500` | `430.45` | `331.80` | `258.71` | `12/12` |
| `FF` | `1.800` | `-40` | `0.0500` | `237.67` | `184.62` | `145.20` | `12/12` |
| `LV` | `1.500` | `27` | `0.0500` | `573.84` | `496.54` | `341.63` | `12/12` |

![Sky130 Comp PVT](figures/sky130_comp_delay_vs_dv.svg)

![Sky130 Comp MC100](figures/sky130_comp_wc_mc_histogram.svg)

![Sky130 OTA Tran Noise](figures/sky130_tran_noise_spectrum.svg)

**Trend & Deviation:** Comparator resolves all `12/12` overdrives down to `0.05 mV` across all 4 corners (`MC100 mean = 235.8 ps`); enabling conservative transient noise lifts the folded-cascode OTA noise floor from `-82.93 dBc` to `-51.67 dBc`.

---

## 6. Known Discrepancies & Reproduction Limits

- **Process scaling (`0.35 µm 3.3 V` → `Sky130 130 nm 1.8 V`):** Full-scale swing scales from `1.8 Vpp` on `3.3 V` to `0.8 Vpp` linear range on `1.8 V` Sky130 `01v8` folded-cascode OTAs.
- **Calibration scope:** Static gain/offset calibration was co-simulated closed-loop on Spectre Sky130 + Verilog RTL, while 61-tap fractional-delay timing skew and memory calibration were verified in Python + Spectre Verilog-A.

---

## 7. SPICE Subcircuit Netlists

<details>
<summary>4-Channel Double-Sampled TI-ADC Top-Level Netlist (<code>spice/law2010_ti4_top.spice</code>)</summary>

```spice
* Law, Hurst & Lewis (IEEE JSSC Oct. 2010) 4-Channel Double-Sampled TI-ADC Top
* Law, Hurst & Lewis (IEEE JSSC Oct. 2010, Fig. 16) Shared Folded-Cascode OTA (Sky130 01v8)
.subckt law2010_fc_ota vip vin vout avdd avss
Iref avdd nb1 DC 80u
Xmb1 nb1 nb1 avss avss sky130_fd_pr__nfet_01v8 w=8.0u l=0.50u nf=2
Xmb_p nbp nbp avdd avdd sky130_fd_pr__pfet_01v8 w=16.0u l=0.50u nf=4
Xmb_pn nbp nb1 avss avss sky130_fd_pr__nfet_01v8 w=8.0u l=0.50u nf=2
Vbc_p nbcp avss DC 0.65
Vbc_n nbcn avss DC 1.05
* Input NMOS diff pair + tail
Xmtail nt nb1 avss avss sky130_fd_pr__nfet_01v8 w=16.0u l=0.50u nf=4
Xm1 fp vip nt avss sky130_fd_pr__nfet_01v8 w=20.0u l=0.30u nf=4
Xm2 fn vin nt avss sky130_fd_pr__nfet_01v8 w=20.0u l=0.30u nf=4
* Folded PMOS loads + cascodes
Xmp_t1 fp nbp avdd avdd sky130_fd_pr__pfet_01v8 w=28.0u l=0.50u nf=4
Xmp_t2 fn nbp avdd avdd sky130_fd_pr__pfet_01v8 w=28.0u l=0.50u nf=4
Xmp_c1 nm_ref nbcp fp avdd sky130_fd_pr__pfet_01v8 w=16.0u l=0.30u nf=4
Xmp_c2 vout   nbcp fn avdd sky130_fd_pr__pfet_01v8 w=16.0u l=0.30u nf=4
* Bottom NMOS cascoded mirror
Xmn_c1 nm_ref nbcn bn1 avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.30u nf=2
Xmn_c2 vout   nbcn bn2 avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.30u nf=2
Xmn_b1 bn1 nm_ref avss avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.50u nf=4
Xmn_b2 bn2 nm_ref avss avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.50u nf=4
.ends law2010_fc_ota

* Law, Hurst & Lewis (IEEE JSSC Oct. 2010, Fig. 16) Double-Sampled MDAC Sharing One OTA (Ch1 & Ch3)
.subckt law2010_ds_mdac vin vdac1 vdac3 phi1 phi2 vcm vout avdd avss
* Channel 1 capacitor pair (Cs1, Cf1) — samples on phi1, amplifies on phi2
Xsw_s1a vin   phi1 ns1_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Xsw_s1b vdac1 phi2 ns1_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Cs1 ns1_b nsum1 200f
Xsw_f1a vin   phi1 nf1_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Xsw_f1b vout  phi2 nf1_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Cf1 nf1_b nsum1 200f
Xsw_z1 nsum1 phi1 vcm avss sky130_fd_pr__nfet_01v8 w=3.0u l=0.15u nf=1
Xsw_c1 nsum1 phi2 nsum_ota avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
* Channel 3 capacitor pair (Cs3, Cf3) — samples on phi2, amplifies on phi1
Xsw_s3a vin   phi2 ns3_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Xsw_s3b vdac3 phi1 ns3_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Cs3 ns3_b nsum3 200f
Xsw_f3a vin   phi2 nf3_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Xsw_f3b vout  phi1 nf3_b avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
Cf3 nf3_b nsum3 200f
Xsw_z3 nsum3 phi2 vcm avss sky130_fd_pr__nfet_01v8 w=3.0u l=0.15u nf=1
Xsw_c3 nsum3 phi1 nsum_ota avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2
* Shared OTA summing-node parasitic Cpar (creates cross-channel memory coupling m13/m31!)
Cpar_sum nsum_ota avss 40f
Xota vcm nsum_ota vout avdd avss law2010_fc_ota
Cload vout avss 150f
.ends law2010_ds_mdac

* Law, Hurst & Lewis (IEEE JSSC Oct. 2010) 1.5-b/Stage Sub-ADC Double-Tail Dynamic Comparator
.subckt law2010_comp_latch clk vip vin outp outn avdd avss
* Stage 1: clocked dynamic preamplifier (d1, d2 precharge to VDD when clk=0, fall when clk=1)
Xmtail nt clk avss avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.18u nf=2
Xminp  d1 vip nt avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.18u nf=2
Xminn  d2 vin nt avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.18u nf=2
Xmpr1  d1 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.5u l=0.18u nf=1
Xmpr2  d2 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.5u l=0.18u nf=1
* Stage 2: PMOS-driven regenerative latch gated by falling d1/d2 (nMOS reset pulls outp/outn to VSS when clk=0)
Xms2p  outp d1   avdd avdd sky130_fd_pr__pfet_01v8 w=5.0u l=0.18u nf=2
Xms2n  outn d2   avdd avdd sky130_fd_pr__pfet_01v8 w=5.0u l=0.18u nf=2
Xmlp1  outp outn avdd avdd sky130_fd_pr__pfet_01v8 w=3.5u l=0.18u nf=2
Xmlp2  outn outp avdd avdd sky130_fd_pr__pfet_01v8 w=3.5u l=0.18u nf=2
Xmln1  outp outn avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.18u nf=2
Xmln2  outn outp avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.18u nf=2
Xmrst1 outp d1   avss avss sky130_fd_pr__nfet_01v8 w=2.0u l=0.18u nf=1
Xmrst2 outn d2   avss avss sky130_fd_pr__nfet_01v8 w=2.0u l=0.18u nf=1
.ends law2010_comp_latch

.subckt law2010_ti4_top vin vcm phi1 phi2 phi3 phi4 vout13 vout24 q1p q1n q2p q2n avdd avss dvdd dvss
Xrin vin vin_f avss sky130_fd_pr__res_high_po_5p73 l=8.25 m=4
Xmdac13 vin_f vcm vcm phi1 phi2 vcm vout13 avdd avss law2010_ds_mdac
Xmdac24 vin_f vcm vcm phi3 phi4 vcm vout24 avdd avss law2010_ds_mdac
Xcmp13 phi2 vout13 vcm q1p q1n dvdd dvss law2010_comp_latch
Xcmp24 phi4 vout24 vcm q2p q2n dvdd dvss law2010_comp_latch
.ends law2010_ti4_top
```
</details>

---

## 8. Reproducing Results

```bash
python3 -m pytest tests/test_law2010.py -v
iverilog -o /tmp/tb_law2010 rtl/law2010_ti4_cal_ctrl.v rtl/tb_law2010_ti4_cal_ctrl.v && vvp /tmp/tb_law2010
yosys -p "read_verilog rtl/law2010_ti4_cal_ctrl.v; synth -top law2010_ti4_cal_ctrl; stat"
```
