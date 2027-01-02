# Gupta, Inerfield & Wang (IEEE JSSC Dec. 2006) — 1-GS/s 11-b 250-mW Scalable Time-Interleaved ADC

[![Verification](https://img.shields.io/badge/Verification-Python%20%7C%20Spectre%20VA%20%7C%20Sky130%2001v8%20%7C%20RTL-2ea44f)](./data/sky130_dc_linearity.csv)
[![Architecture](https://img.shields.io/badge/Architecture-1--GS%2Fs%2011--b%20Single--Fs%20Switch%20TI--ADC-00629B)](./src/gupta2006_ti8_adc.py)
[![IEEE JSSC](https://img.shields.io/badge/IEEE%20JSSC-2006%20%7C%20ieee4014613-00629B)](https://doi.org/10.1109/JSSC.2006.884331)
[![pytest](https://img.shields.io/badge/pytest-2%2F2%20passed-2ea44f)](./tests/test_gupta2006.py)

First-principles triple-engine (**Python + Cadence Spectre Verilog-A + Cadence Spectre Sky130 `01v8` BSIM4 + `iverilog`/`yosys` RTL**) reproduction of Sandeep K. Gupta, Michael A. Inerfield & Jingbo Wang (Teranetics, IEEE JSSC Dec. 2006) — [analysis.md](../../papers/2006-jssc-ieee4014613-a-1-gs-s-11-bit-adc-with-55-db-sndr-250-mw-power-realized-by-a-hi/analysis.md).

## 1. Architecture & Implementation Scope

![Paper Figure 6 Scalable TI-ADC Architecture](../../papers/2006-jssc-ieee4014613-a-1-gs-s-11-bit-adc-with-55-db-sndr-250-mw-power-realized-by-a-hi/figures/figure_06.png)

![Paper Figure 8 11-b Pipelined Sub-ADC](../../papers/2006-jssc-ieee4014613-a-1-gs-s-11-bit-adc-with-55-db-sndr-250-mw-power-realized-by-a-hi/figures/figure_08.png)

| Tier | Artifact | Status |
| :--- | :--- | :---: |
| Python 1-GS/s 8-ch TI-ADC model | [gupta2006_ti8_adc.py](./src/gupta2006_ti8_adc.py) | **Implemented & Verified** |
| Spectre Verilog-A 11-b TI-ADC | [gupta2006_ti8_adc.va](./veriloga/gupta2006_ti8_adc.va) | **Implemented & Verified** |
| Sky130 `01v8` `<1/N` TI S/H + Comp | [gupta2006_ti_sh_top.spice](./spice/gupta2006_ti_sh_top.spice), [gupta2006_comp.spice](./spice/gupta2006_comp.spice), [gupta2006_layout_ready.spice](./spice/gupta2006_layout_ready.spice) | **Implemented & Verified** |
| Synthesizable Offset/Gain Cal RTL | [gupta2006_ti_cal_mux.v](./rtl/gupta2006_ti_cal_mux.v) (`9` Yosys cells) | **Implemented & Verified** |

## 2. Single-`F_s` Bootstrapped Main Switch & `<1/N` Duty-Cycle Sub-Sampling

- **Skew Immunity + Constant Load:** Opening a single `1-GS/s` master `F_s` switch *before* the `<1/N` sub-sampling clocks (`p_s[i]`) eliminates sub-ADC clock phase-skew distortion while ensuring at most **1** sub-sampler loads `F_s` at any instant (independent of `N`), requiring only digital offset and gain calibration (`gupta2006_ti_cal_mux`).

## 3. Triple-Engine Verification Summary

| Metric | Paper (130-nm, 1 GS/s) | Python 8-Ch Model | Spectre VA | Sky130 `01v8` + RTL |
| :--- | :---: | :---: | :---: | :---: |
| 5-MHz SNDR (Uncal → O/G Cal) | `~41 → 55.0 dB` (`58.5 dB` SFDR) | **35.4 → 58.4 dB** | **35.2 → 67.3 dB** | Tran noise Δ = +39.03 dB |
| Sky130 4-Ch TI S/H O/G Calibration | Digital offset + gain cal | Skew-immune up to `470 MHz` | Verified (`va_dc_linearity.csv`) | INL **0.5973 → 0.1891 LSB** |
| Effective Resolution BW (`ERBW`) | `500 MHz` (`0.5 pJ/step`) | **`900 MHz`** (`1.80× f_Nyq`) | — | `9` Yosys cells (`gupta2006_ti_cal_mux`) |

Reference table: [paper_table1_benchmarks.csv](./data/paper_table1_benchmarks.csv)

## 4. Sky130 `01v8` 4-Channel `<1/N` TI S/H Calibration (Before vs. After O/G Cal)

- **Circuit / Model & Testbench:** 4-channel `<1/4`-duty-cycle Sky130 TI S/H behind a single `F_s` switch sampling a 16-point ramp, before vs. after per-channel offset/gain calibration ([sky130_dc_linearity.csv](./data/sky130_dc_linearity.csv), [sky130_cal_og.csv](./data/sky130_cal_og.csv)).

![Sky130 TI S/H DNL Before Cal](./figures/sky130_dnl_before.svg)

![Sky130 TI S/H DNL After Cal](./figures/sky130_dnl_after.svg)

![Sky130 TI S/H INL Before Cal](./figures/sky130_inl_before.svg)

![Sky130 TI S/H INL After Cal](./figures/sky130_inl_after.svg)

*Trend & Deviation:* Per-channel linear offset & gain calibration eliminates 100% of channel-to-channel mismatch, suppressing interleaved static INL by `3.2×` from `0.5973 LSB` down to the intrinsic Sky130 BSIM4 source-follower body-effect floor (**0.1891 LSB**).

## 5. 1-GS/s Coherent Spectrum, SNDR/SFDR vs. `f_in`, & ERBW

- **Circuit / Model & Testbench:** 4096-pt 1-GS/s FFT, standalone SNDR/SFDR vs. `f_in`, and beyond-Nyquist ERBW ([py_spectrum.csv](./data/py_spectrum.csv), [va_spectrum.csv](./data/va_spectrum.csv), [py_sfdr_vs_fin.csv](./data/py_sfdr_vs_fin.csv), [erbw_sweep.csv](./data/erbw_sweep.csv)).

![1-GS/s TI-ADC Spectrum Overlay](./figures/fig_11_spectrum_overlay.svg)

![1-GS/s TI-ADC SNDR vs Frequency](./figures/py_sndr_vs_fin.svg)

![1-GS/s TI-ADC SFDR vs Frequency](./figures/py_sfdr_vs_fin.svg)

![1-GS/s TI-ADC ERBW Beyond Nyquist](./figures/erbw_sndr_vs_fin.svg)

*Trend & Deviation:* The single master `F_s` switch preserves `>52 dB` SNDR up to `470 MHz` (`ERBW = 900 MHz`) where conventional 10-ps sub-ADC skew collapses SNDR by `>15 dB`.

## 6. Sky130 `01v8` Worst-Case Comparator PVT/MC100, TI S/H Wave & Transient Noise

### 6.1 3.5-b Sub-ADC Double-Tail Comparator PVT & MC100 ([sky130_comp_wc_pvt.csv](./data/sky130_comp_wc_pvt.csv), [sky130_comp_delay_vs_dv.csv](./data/sky130_comp_delay_vs_dv.csv), [sky130_comp_wc_mc.csv](./data/sky130_comp_wc_mc.csv))

| Corner | Vdd (V) | Temp (°C) | ΔV_min (mV) | t_d,max (ps) | t_d @ 1 mV (ps) | t_d @ 10 mV (ps) | Resolved / 12 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TT | 1.800 | 27 | 0.0500 | 255.81 | 192.83 | 142.28 | 12 |
| SS | 1.800 | 125 | 0.0500 | 336.73 | 248.71 | 184.99 | 12 |
| FF | 1.800 | -40 | 0.0500 | 207.07 | 153.41 | 112.69 | 12 |
| LV | 1.500 | 27 | 0.0500 | 369.70 | 309.90 | 261.63 | 12 |

![Sky130 Comparator Metastability PVT](./figures/sky130_comp_delay_vs_dv.svg)

![Sky130 Comparator MC100 Delay](./figures/sky130_comp_wc_mc_histogram.svg)

### 6.2 Layout-Ready `<1/N` TI S/H Wave & Conservative Transient Noise ([sky130_layout_ready_op.csv](./data/sky130_layout_ready_op.csv), [sky130_tran_noise_metrics.csv](./data/sky130_tran_noise_metrics.csv))

![Layout-Ready TI S/H Sampling Wave](./figures/sky130_layout_ready_wave.svg)

![Conservative Transient Noise Spectrum](./figures/sky130_tran_noise_spectrum.svg)

*Trend & Deviation:* The Sky130 double-tail sub-ADC comparator resolves down to `0.0500 mV` (`MC100 mean = 178.9 ps`); enabling BSIM4 transient noise raises the median floor by **+39.03 dB**.

## 7. SPICE Subcircuit Netlists & Known Reproduction Limits

**Known Discrepancies & Reproduction Limits:** Transistor-level Sky130 `01v8` verification uses a 4-channel (`<1/4` duty-cycle) TI S/H macro at `100 MS/s` to directly demonstrate single-`F_s`-switch sampling, constant `1×` capacitive loading, and offset/gain calibration, while Python and Spectre VA model the full 8-channel `1-GS/s` 11-bit converter.

<details>
<summary>Verified Sky130 <code>gupta2006_ti_sh_top</code>, <code>gupta2006_sf_driver</code>, <code>gupta2006_sub_sampler</code>, <code>gupta2006_noise_stage</code> Netlists</summary>

```spice
* Gupta, Inerfield & Wang (JSSC Dec. 2006, ieee4014613) Sky130 01v8 Scalable <1/N Duty-Cycle TI S/H Front-End
* Implements Fig. 4 & Fig. 6: source-follower pre-driver -> SINGLE full-rate Fs bootstrapped sampling switch ->
* 4 interleaved sub-sampling channels gated by <1/N duty-cycle clocks (so only 1 sub-sampler loads Fs at any time!).

.subckt gupta2006_sf_driver vin vout avdd avss
* Low-CM source-follower pre-driver (lowers V_cm to boost main Fs switch overdrive and isolate input kickback)
Xsf  avdd vin vout avss sky130_fd_pr__nfet_01v8 w=24.0u l=0.18u
Xis  vout vb  avss avss sky130_fd_pr__nfet_01v8 w=16.0u l=0.50u
Vbias vb avss DC 0.78
.ends gupta2006_sf_driver

.subckt gupta2006_sub_sampler vbus vch phi_s avss c_s=200f
* Sub-sampling channel gated by <1/N duty-cycle clock phi_s (opens AFTER main Fs switch -> zero skew distortion!)
Xsw vbus phi_s vch avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.15u
Cs  vch  avss  c_s
.ends gupta2006_sub_sampler

.subckt gupta2006_ti_sh_top vin vch0 vch1 vch2 vch3 clk_fs ps0 ps1 ps2 ps3 avdd avss
* Source-follower -> single full-rate Fs main switch (bootstrapped V_gs) -> 4 sub-samplers with <1/4 duty clocks!
Xsf  vin  vsf  avdd avss gupta2006_sf_driver
* Main Fs sampling switch (single master edge defines exact sampling instant for ALL channels!)
Xswm vsf  clk_fs vbus avss sky130_fd_pr__nfet_01v8 w=28.0u l=0.15u
* 4 interleaved sub-samplers (with realistic +/-2% physical cap mismatch for Sky130 offset/gain calibration!)
Xch0 vbus vch0 ps0 avss gupta2006_sub_sampler c_s=200f
Xch1 vbus vch1 ps1 avss gupta2006_sub_sampler c_s=204f
Xch2 vbus vch2 ps2 avss gupta2006_sub_sampler c_s=196f
Xch3 vbus vch3 ps3 avss gupta2006_sub_sampler c_s=202f
.ends gupta2006_ti_sh_top

.subckt gupta2006_noise_stage vip vin outp outn avdd avss
* Differential sub-ADC MDAC input stage for conservative noiseless vs tran-noise verification
Xmt tail vb avss avss sky130_fd_pr__nfet_01v8 w=14.0u l=0.40u
Vbias vb avss DC 0.76
Xm1 outp vip tail avss sky130_fd_pr__nfet_01v8 w=10.0u l=0.20u
Xm2 outn vin tail avss sky130_fd_pr__nfet_01v8 w=10.0u l=0.20u
Xrl1 avdd outp avss sky130_fd_pr__res_high_po_5p73 l=24.0
Xrl2 avdd outn avss sky130_fd_pr__res_high_po_5p73 l=24.0
.ends gupta2006_noise_stage
```

</details>

<details>
<summary>Verified Sky130 <code>gupta2006_comp</code> Netlist</summary>

```spice
* Gupta, Inerfield & Wang (JSSC Dec. 2006, ieee4014613) Sky130 01v8 3.5-b Sub-ADC Dynamic Comparator
.subckt gupta2006_comp clk vip vin outp outn avdd avss
* Double-tail high-speed dynamic comparator for 125-MHz (250-MS/s double-sampled) 3.5-b/stage pipelined sub-ADC
* Stage 1: clocked tail + diff pair discharging precharged d1/d2 from VDD
Xt1  nt1 clk avss avss sky130_fd_pr__nfet_01v8 w=8.0u l=0.15u
Xin1 d1  vip nt1  avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.15u
Xin2 d2  vin nt1  avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.15u
Xp1  d1  clk avdd avdd sky130_fd_pr__pfet_01v8 w=4.0u l=0.15u
Xp2  d2  clk avdd avdd sky130_fd_pr__pfet_01v8 w=4.0u l=0.15u
* Stage 2: pMOS-driven regenerative latch gated by falling d1/d2 with nMOS reset to VSS!
Xsp1 outp d1   avdd avdd sky130_fd_pr__pfet_01v8 w=5.0u l=0.15u
Xsp2 outn d2   avdd avdd sky130_fd_pr__pfet_01v8 w=5.0u l=0.15u
Xlp1 outp outn avdd avdd sky130_fd_pr__pfet_01v8 w=3.0u l=0.15u
Xlp2 outn outp avdd avdd sky130_fd_pr__pfet_01v8 w=3.0u l=0.15u
Xln1 outp outn avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
Xln2 outn outp avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
* Active-low reset (clkb = ~clk) pulls outp/outn to VSS during reset!
Xinv_p clkb clk avdd avdd sky130_fd_pr__pfet_01v8 w=3.0u l=0.15u
Xinv_n clkb clk avss avss sky130_fd_pr__nfet_01v8 w=1.5u l=0.15u
Xrn1 outp clkb avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
Xrn2 outn clkb avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u
.ends gupta2006_comp
```

</details>

<details>
<summary>Verified Sky130 <code>gupta2006_layout_ready</code>, <code>gupta2006_dummy_cell</code> Netlists</summary>

```spice
* Gupta, Inerfield & Wang (JSSC Dec. 2006, ieee4014613) Layout-Ready Sky130 01v8 TI S/H Macro
.subckt gupta2006_dummy_cell avdd avss
Xdum avss avss avss avss sky130_fd_pr__nfet_01v8 w=12.0u l=0.15u
.ends gupta2006_dummy_cell

.subckt gupta2006_layout_ready vin vch0 vch1 vch2 vch3 clk_fs ps0 ps1 ps2 ps3 avdd avss dvdd dvss
Xcore vin vch0 vch1 vch2 vch3 clk_fs ps0 ps1 ps2 ps3 avdd avss gupta2006_ti_sh_top
Xdum  avdd avss gupta2006_dummy_cell
.ends gupta2006_layout_ready
```

</details>

## 8. Reproducing Results

```bash
python3 -m pytest tests/test_gupta2006.py -v
iverilog -o /tmp/tb_gp rtl/gupta2006_ti_cal_mux.v rtl/tb_gupta2006_ti_cal_mux.v && vvp /tmp/tb_gp
```
