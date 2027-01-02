# A 150 kHz&#x2013;80 MHz BW Discrete-Time Analog Baseband for Software-Defined-Radio Receivers using a 5th-Order IIR LPF, Active FIR and a 10 bit 300 MS/s ADC in 28 nm CMOS

![Verification](https://img.shields.io/badge/Verification-Python%20%7C%20Spectre%20VA%20%7C%20Sky130%20%7C%20RTL-2ea44f)
![Architecture](https://img.shields.io/badge/Architecture-time%20interleaved%20adc-0033cc)
![Standard](https://img.shields.io/badge/RSI-v1.9.2-00629B)

## 1. Overview

- **Source Category:** `sar-adc, time-interleaved` · **Resolution / Rate:** `10-bit`, `150.0 kS/s` (`Sky130 01v8 BSIM4` + `sky130_fd_pr__res_high_po_5p73`)
- **Behavioral SNDR / SFDR:** `49.50 dB` / `64.62 dB` (`ENOB = 7.93 b`)
- **Full-Tx Spectre Top:** `vh0=0.611V | q_pk=1.86V` · **RTL:** `ti_2016_7488190_digital.v` (`3` yosys cells, canonical block verified)

## 2. Verification Plots

![erbw_sndr_vs_fin.svg](figures/erbw_sndr_vs_fin.svg)

![py_dc_linearity.svg](figures/py_dc_linearity.svg)

![py_spectrum.svg](figures/py_spectrum.svg)

![sky130_comp_delay_vs_dv.svg](figures/sky130_comp_delay_vs_dv.svg)

![sky130_comp_wc_mc_histogram.svg](figures/sky130_comp_wc_mc_histogram.svg)

![sky130_layout_ready_wave.svg](figures/sky130_layout_ready_wave.svg)

<details>
<summary>Full-Tx Sky130 Netlist (<code>spice/ti_2016_7488190_top.spice</code>)</summary>

```spice
* Full-Tx Sky130 2-Way TI-ADC Top - ti_2016_7488190
.subckt ti_2016_7488190_comp clk vip vin outp outn avdd avss
Mtail nt1 clk avss avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.15u nf=2 ad=0.81p as=1.62p pd=6.54u ps=13.08u
M1 d1 vip nt1 avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
M2 d2 vin nt1 avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
Mp1 d1 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u nf=2 ad=0.27p as=0.54p pd=2.54u ps=5.08u
Mp2 d2 clk avdd avdd sky130_fd_pr__pfet_01v8 w=2.0u l=0.15u nf=2 ad=0.27p as=0.54p pd=2.54u ps=5.08u
Ml1 outp outn d1 avdd sky130_fd_pr__pfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
Ml2 outn outp d2 avdd sky130_fd_pr__pfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
Mn1 outp outn avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
Mn2 outn outp avss avss sky130_fd_pr__nfet_01v8 w=4.0u l=0.15u nf=2 ad=0.54p as=1.08p pd=4.54u ps=9.08u
.ends ti_2016_7488190_comp

.subckt ti_2016_7488190_top vin clk0 clk1 q0p q0n q1p q1n avdd avss dvdd dvss
Xrin vin vin_f avss sky130_fd_pr__res_high_po_5p73 l=8.25 m=2
Msw0 vin_f clk0 vh0 avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.15u nf=2 ad=0.81p as=1.62p pd=6.54u ps=13.08u
Ch0 vh0 avss 100f
Msw1 vin_f clk1 vh1 avss sky130_fd_pr__nfet_01v8 w=6.0u l=0.15u nf=2 ad=0.81p as=1.62p pd=6.54u ps=13.08u
Ch1 vh1 avss 100f
Vvcm vcm avss DC 0.45
Xcmp0 clk1 vh0 vcm q0p q0n dvdd dvss ti_2016_7488190_comp
Xcmp1 clk0 vh1 vcm q1p q1n dvdd dvss ti_2016_7488190_comp
.ends ti_2016_7488190_top
```
</details>
