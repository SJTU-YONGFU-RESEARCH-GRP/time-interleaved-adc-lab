# A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Vanessa H.-C. Chen, Lawrence Pileggi |
| Affiliations | Department of Electrical and Computer Engineering, Carnegie Mellon University, Pittsburgh, PA, USA (V. H.-C. Chen now with Qualcomm, San Diego, CA, USA) |
| Venue | IEEE Journal of Solid-State Circuits (JSSC) |
| Venue type | journal |
| Year | 2014 |
| Volume / issue / pages | Vol. 49, No. 12, pp. 2891–2901 (Dec. 2014) |
| Paper DOI | [10.1109/JSSC.2014.2364043](https://doi.org/10.1109/JSSC.2014.2364043) |
| arXiv | Not applicable |
| URL | https://ieeexplore.ieee.org/document/6951454 |
| Keywords | ADC, background calibration, gain calibration, high speed, low power, mismatch, offset calibration, time-interleaving, timing skew calibration |
| Open access | No (IEEE copyrighted) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents a 20 GS/s, 6-bit, 8-way time-interleaved (TI) flash ADC in 32 nm CMOS SOI consuming 69.5 mW from a 0.9 V supply (excluding I/O and input clock buffers), achieving 30.7 dB SNDR (4.81 ENOB) at Nyquist and 123.9 fJ/conv-step FoM.
- Exploits process mismatch of minimum-sized transistors via combinatorial redundancy (selecting 6 of 12 differential pairs per comparator and 6 of 12 aligning clock-buffer units per channel) rather than upsizing devices or adding capacitive/delay-line loading.
- Introduces an embedded time-to-digital converter (TDC) calibration scheme using an extra reference sub-ADC ($\text{ADC}_{\text{REF}}$ clocked at $2.2\text{ GHz} = 1/(9T_s)$) and a shared 8b current-steering calibration DAC with a 100 fs programmable delay line, reducing timing-skew spurs by ~20 dB (from 21.5 dB to 39.4 dB SFDR at 8.18 GHz).
- Calibrates comparator static/dynamic offset, inter-channel gain/offset, and timing skew in the background using $\text{ADC}_{\text{REF}}$ to substitute for each main channel sequentially, maintaining performance across $0^\circ\text{C}\text{–}70^\circ\text{C}$ at $\le 2\text{ Hz}$ recalibration rate.

## Problem statement

Ultra-high-speed (>10 GS/s, 4–6 bit) ADCs for DSP-based wireline and optical transceivers face a severe power-accuracy trade-off. Using minimum-sized transistors in comparators and clock buffers minimizes parasitic capacitance and dynamic power, but introduces large static threshold mismatches and high-speed dynamic parasitic-capacitance mismatches. In time-interleaved architectures, inter-channel offset, gain, and timing-skew mismatches create spurs and elevate the noise floor at high input frequencies. Conventional remedies—upsizing devices, adding output-node trim capacitors, deploying a power-hungry global two-rank track-and-hold (T/H), or using per-channel analog delay lines and FFT/cross-correlation DSP—either degrade bandwidth or consume prohibitive power.

## Motivation

High-throughput serial links and optical coherent/multimode transceivers [1]–[4] rely on front-end ADCs to enable flexible digital equalization and timing recovery. As port density and aggregate data rates scale past 10–56 Gb/s, the front-end ADC often dominates receiver power. A low-complexity, on-chip background calibration architecture that turns minimum-sized, mismatch-prone transistors into a strength—eliminating resistor ladders, per-channel delay lines, and input-statistics-dependent DSP—enables >20 GS/s operation below 70 mW in scaled SOI CMOS.

## Prior art

- **TI-SAR and TI-Pipelined ADCs ([5]–[11], [24]–[26]):** Achieve high speed via massive interleaving (e.g., 64-way TI-SAR [25] at 90 GS/s, 667 mW; 8-way/multi-way TI-SAR [6], [7] at 24–40 GS/s, 1.2–1.5 W), which complicates multi-phase clock distribution and increases area/power, or use a master T/H [11], [26] that adds front-end power/linearity burden.
- **TI-Flash with background calibration ([12], [13]):** El-Chammas and Murmann [12] (12 GS/s, 5b, 81 mW) use cross-correlation timing-skew calibration, which depends on input signal statistics. Huang et al. [13] (16 GS/s, 6b, 435 mW) require a special zero-crossing reference signal.
- **Combinatorial redundancy & stochastic flash ([15], [16], [19], [21]):** Keskin et al. [16] and Chen & Pileggi [19] showed that selecting subsets of minimum-sized differential pairs can calibrate static/dynamic comparator offsets; stochastic flash ADCs [21] avoid resistor ladders via random offsets but require large comparator counts unless combined with intentional offset shifting.
- **This work:** Combines intentional-offset-shifted combinatorial-redundancy flash sub-ADCs [19] with a new embedded TDC timing-skew calibration [20] using a single shared calibration DAC and $\text{ADC}_{\text{REF}}$ substitution, avoiding input-statistics dependence and per-channel delay lines.

## Category of work

Primary: `ti-adc`  
Secondary: `circuit-design`  
Note: 8-way 20 GS/s 6-bit TI-flash ADC in 32 nm CMOS SOI with combinatorial-redundancy dynamic offset calibration and embedded-TDC background timing-skew calibration.

## Method / approach

### Overall Architecture
- **8+1 TI-Flash topology (Fig. 1, Fig. 12):** Eight identical 6-bit flash sub-ADCs ($\text{ADC}_1\text{–ADC}_8$) operate at $f_s/8 = 2.5\text{ GS/s}$ ($50\text{ ps}$ phase spacing, $T_s = 50\text{ ps}$), fed by distributed bottom-plate bootstrapped T/Hs. An additional identical sub-ADC ($\text{ADC}_{\text{REF}}$) enables background calibration by periodically substituting for any main channel $\text{ADC}_M$ ($M = 1\text{–}8$) without interrupting conversion.
- **Clocking & Reference:** A 2.5 GHz DLL generates the 8 nominal sampling phases ($\text{CLK}_1\text{–CLK}_8$). A shared 8-bit current-steering DAC (6b thermometer + 1 LSB/2 shift bit + common-mode current) driven by a 12b programmable delay line (5b coarse, 7b fine with $100\text{ fs}$ step) provides both voltage-domain checking windows and timing-edge test waveforms.

### Dynamic Offset, Gain, and Inter-Channel Calibration
- **Combinatorial redundancy (Fig. 2, Fig. 16):** Each of the 63 comparators per sub-ADC has 12 selectable minimum-sized input differential pairs ($M_1\text{–}M_4$ with switches $\text{Sel}$). Always enabling 6 of 12 pairs yields $\binom{12}{6} = 924$ subsets with constant tail current and >99.7% probability of meeting offset specs without adding output trim capacitors.
- **$\pm 1/4$ LSB checking window (Fig. 3, Fig. 4):** Instead of slow full-CDF ramp sweeps, the DAC applies $V_{\text{th},n} + 1/4\text{ LSB}$ and $V_{\text{th},n} - 1/4\text{ LSB}$ for $N$ samples at full clock speed. A subset is accepted if upper-bound logic-1 probability $P_H > 0.5$ and lower-bound $P_L < 0.5$, bounding single-channel INL below $0.5\text{ LSB}$. Because all sub-ADCs are calibrated against the same DAC transfer curve, inter-channel offset and gain mismatches are simultaneously removed.

### Embedded Time-to-Digital Timing-Skew Calibration
1. **Sampling edge estimation (Fig. 5–7):** $\text{ADC}_{\text{REF}}$ is clocked at $\text{CLK}_{\text{REF}} \approx 2.2\text{ GHz}$ with period $9T_s$ ($8T_s + T_s$), so its edges step sequentially across the ideal sampling instants of $\text{ADC}_1\text{–ADC}_8$. The DAC outputs a 139 MHz ($144T_s$) two-level ($1/4$ and $3/4$ FSR, ideal codes 16 and 48) square wave $V_{\text{CAL}}$ controlled by $\text{CLK}_{\text{DAC}}$. Sweeping the 12b delay line in 100 fs fine steps (200 samples per step) locates the pair of delay codes $(\text{delay}_k, \text{delay}_{k+1})$ where $\text{ADC}_{\text{REF}}$ transitions from HIGH to LOW, bracketing each ideal sampling edge within $\Delta T = 100\text{ fs}$. These 8 code pairs are stored in a digital LUT.
2. **Sampling edge correction (Fig. 8–11):** $\text{ADC}_{\text{REF}}$ substitutes for $\text{ADC}_M$, and the LUT codes $(\text{delay}_k, \text{delay}_{k+1})$ drive the DAC to create a timing checking window around $\text{ADC}_M$'s ideal edge. $\text{ADC}_M$'s clock buffer consists of 12 selectable buffer units; 6 of 12 are enabled (924 combinations) to exploit random delay mismatch for sub-100 fs tuning (>99.7% success probability in Monte Carlo, Fig. 10) without per-channel analog delay lines.

### Circuit Blocks
- **Bottom-plate fast-tracking bootstrapped T/H (Fig. 14–15):** $100\text{ fF}$ sampling capacitor $C_H$; clock booster ($C_1, C_2, C_3$) and diode-assisted gate clamp ($M_2$ + body-source diode of $M_1$) speed up $V_{\text{GS}}$ charging to $V_{\text{DD}} = 0.9\text{ V}$.
- **Gain-enhanced comparator (Fig. 16):** Preamp ($M_0\text{–}M_8$) with cross-coupled gain enhancement ($>30\text{ GHz}$ post-layout BW, $60\ \mu\text{A}$, $<190\ \mu\text{V}$ input-referred noise; intentional $M_5\text{–}M_{10}$ ratioing spans $300\text{ mV}_{\text{pp-diff}}$ FSR without a resistor ladder) followed by a regenerative latch ($M_9\text{–}M_{17}$) reset during sampling to mitigate SOI history effects.
- **Wallace-tree encoder (Fig. 13):** 63-to-6 ones counter (9 full-adder critical path) tolerates unordered comparator trip points and suppresses bubble/sparkle errors.

### Key Metric
$$\text{FoM} = \frac{\text{Power}}{2^{\text{ENOB}} \times f_s} \tag{1}$$

## Experimental setup

- **Technology & die:** IBM 32 nm CMOS SOI; $2\text{ mm} \times 2\text{ mm}$ die, active ADC area $< 0.25\text{ mm}^2$ (Fig. 20).
- **Supply & clocking:** $0.9\text{ V}$ supply; external 2.5 GHz clock ($<0.1\text{ ps}_{\text{rms}}$ jitter); 6-layer PCB separating analog and digital power/ground planes with on-chip decoupling.
- **Test & readout:** Outputs decimated by 129 on-chip and captured via logic analyzer; 32,768-point FFT for dynamic measurements; 4 chip samples characterized across frequency and $0^\circ\text{C}\text{–}70^\circ\text{C}$.

## Results summary

- **Static linearity (Fig. 21):** Single-channel DNL improves to $+0.27/{-0.23}\text{ LSB}$ and INL to $+0.22/{-0.19}\text{ LSB}$. Overall 8-channel calibrated DNL is $+0.47/{-0.42}\text{ LSB}$ and INL is $+0.42/{-0.38}\text{ LSB}$.
- **Dynamic performance at 20 GS/s (Fig. 22–24):** At $f_{\text{in}} = 8.18\text{ GHz}$, timing-skew calibration improves SFDR from $21.5\text{ dB}$ to $39.4\text{ dB}$ ($\sim 20\text{ dB}$ spur reduction) and SNDR from $17.9\text{ dB}$ to $31.7\text{ dB}$. Across frequency, SNDR is $34.8\text{ dB}$ ($5.49\text{ ENOB}$) at low frequency and $30.7\text{ dB}$ ($4.81\text{ ENOB}$) at Nyquist ($\sim 10\text{ GHz}$), consistent across 4 chips.
- **Jitter & temperature:** Estimated total jitter is $0.3\text{ ps}_{\text{rms}}$ and residual timing skew is $<0.15\text{ ps}_{\text{rms}}$. Unrecalibrated SNDR drops by $10\text{ dB}$ over $0^\circ\text{C}\text{–}70^\circ\text{C}$, which is recovered by background recalibration at $\le 2\text{ Hz}$.
- **Power & FoM (Table I):** Total core power (calibration off) is $69.5\text{ mW}$ ($57.6\text{ mW}$ in 8 sub-ADCs + $11.9\text{ mW}$ in 8-phase DLL), yielding $77.3\text{ fJ/conv-step}$ at low $f_{\text{in}}$ and $123.9\text{ fJ/conv-step}$ ($124\text{ fJ/conv-step}$ in Table I) at Nyquist. Occasionally-on calibration consumes $10.9\text{ mW}$ ($7.2\text{ mW}$ $\text{ADC}_{\text{REF}}$ + $3.2\text{ mW}$ DAC + $0.5\text{ mW}$ logic), representing 13.5% of total power when active and 25% of area.

## Contributions

- A 20 GS/s 6-bit 8-way TI-flash ADC in 32 nm CMOS SOI achieving $69.5\text{ mW}$ and $124\text{ fJ/conv-step}$ FoM at Nyquist.
- Full-speed dynamic offset calibration using 6-of-12 combinatorial redundancy in minimum-sized comparator input pairs and a $\pm 1/4\text{ LSB}$ checking window, simultaneously correcting static/dynamic comparator offsets and inter-channel gain/offset mismatches without resistor ladders or trim capacitors.
- An embedded TDC timing-skew calibration using one reference sub-ADC ($\text{ADC}_{\text{REF}}$ clocked at $9T_s$) and a shared current-steering DAC with a 100 fs programmable delay line, combined with 6-of-12 combinatorial aligning clock buffers.
- Background operation via $\text{ADC}_{\text{REF}}$ channel substitution, maintaining calibrated performance across $0^\circ\text{C}\text{–}70^\circ\text{C}$ without interrupting conversion.

## Innovations

- **Embedded TDC via sub-ADC + vernier-like $9T_s$ reference clock:** Rather than building a dedicated high-speed TDC or relying on input-signal statistics [12] or external zero-crossing tones [13], the paper turns $\text{ADC}_{\text{REF}}$ into an edge-sampling TDC at $2.2\text{ GHz}$ ($9T_s$) to build a 100 fs-resolution timing LUT, then transfers those edges to each sub-ADC via the shared calibration DAC.
- **Dual-domain combinatorial redundancy:** Extends combinatorial element selection [16], [19] from comparator voltage offsets to clock-buffer delay alignment (6 of 12 buffer slices), achieving $<100\text{ fs}$ timing resolution without per-channel varactor/current-starved delay lines.
- **Analysis:** Unifying comparator offset, inter-channel gain/offset, and timing-skew calibration around a single shared DAC and $\text{ADC}_{\text{REF}}$ keeps calibration area overhead to 25% and active calibration power to 13.5% (and near-zero when duty-cycled at $\le 2\text{ Hz}$).

## Novelty assessment

| Field | Value |
|-------|-------|
| Novelty score | 4 / 5 |
| Closest priors | [12] El-Chammas & Murmann (JSSC '11); [13] Huang et al. (JSSC '11); [16] Keskin et al. (JSSC '11); [19] Chen & Pileggi (VLSI '13) |
| Delta vs priors | Analysis: Extends [19]'s combinatorial dynamic offset calibration from a single 5 GS/s flash channel to an 8-way 20 GS/s TI-ADC and introduces a deterministic embedded-TDC timing-skew calibration (using a $9T_s$ $\text{ADC}_{\text{REF}}$ + shared DAC + 6-of-12 aligning clock buffers) that eliminates [12]'s input-statistics dependence and [13]'s special zero-crossing reference. |
| Corpus peers used | none (0 of 27 refs resolved to corpus peers) |
| Confidence | high |

### Relative to cited references

- **vs [12] (12 GS/s 5b TI-Flash, 81 mW, 459 fJ/c-s):** [12] uses cross-correlation timing-skew calibration that depends on input signal statistics and uses analog delay tuning; this work achieves deterministic skew sensing via $\text{ADC}_{\text{REF}}$ and discrete combinatorial buffer selection, reaching 20 GS/s and 124 fJ/c-s.
- **vs [13] (16 GS/s 6b TI-Flash, 435 mW, 1325 fJ/c-s):** [13] requires a special zero-crossing reference signal and consumes 6.3x more power; this work uses an on-chip 8b current-steering DAC and minimum-sized SOI devices.
- **vs [16], [19] (Combinatorial redundancy flash):** [16] introduced combinatorial redundancy for static offset and [19] demonstrated a single-channel 5 GS/s flash with dynamic offset calibration; this work scales the concept to 20 GS/s time-interleaving and transfers the same 6-of-12 statistical selection principle to time-domain clock-edge alignment.

### Score rationale

Analysis: Strong structural differentiation (4/5). While the single-channel combinatorial flash core builds directly on the authors' prior VLSI '13 work [19] and [16], the embedded-TDC timing-skew calibration architecture—repurposing $\text{ADC}_{\text{REF}}$ at $9T_s$ with a shared DAC and combinatorial aligning buffers—is a genuinely distinct, low-overhead mechanism that solves the input-dependence and power bottlenecks of [12] and [13] and achieves a 3.7x–10.7x FoM improvement over prior TI-flash designs in Table I.

## Limitations and future work

- **Temperature sensitivity:** Without recalibration, SNDR degrades by $10\text{ dB}$ over $0^\circ\text{C}\text{–}70^\circ\text{C}$ because intentional comparator trip points rely on intrinsic transistor $V_{\text{th}}$; requires background recalibration (at $\le 2\text{ Hz}$).
- **Area and calibration power overhead:** The 9th channel ($\text{ADC}_{\text{REF}}$), calibration DAC, and digital logic add 25% active area and $10.9\text{ mW}$ (13.5% total power) when calibration is continuously on.
- **External clock & jitter floor:** High-frequency SNDR rolls off above ~6 GHz due to external clock jitter ($<0.1\text{ ps}_{\text{rms}}$), internal clock-path jitter ($0.3\text{ ps}_{\text{rms}}$ total), and residual skew ($<0.15\text{ ps}_{\text{rms}}$).
- **On-chip decimation for test:** Outputs are decimated by 129 for logic-analyzer capture; full-rate 20 GS/s digital back-end integration is not demonstrated on-chip.

## Research opportunity

- **Gap from prior art:** Prior TI-flash skew calibrators either relied on input statistics [12] or external zero-crossing tones [13], while TI-SARs [6], [7], [25] required 24–64 interleaved channels with complex clock distribution.
- **Gap from this paper:** The design relies on a 32 nm SOI process with strong $V_{\text{th}}$ temperature sensitivity ($10\text{ dB}$ SNDR loss without recalibration), uses an on-chip decimation-by-129 test interface, and assumes a 6b resolution ceiling where $\binom{12}{6}=924$ subsets suffice.
- **Concrete opportunities:**
  - Analysis: Replace the 63-comparator flash sub-ADC with a 2b/cycle or loop-unrolled SAR sub-ADC using the same 6-of-12 combinatorial comparator and embedded-TDC skew calibration to push resolution to 7–8 bits without exponential comparator scaling.
  - Analysis: Incorporate a temperature-compensated bias or lightweight foreground-plus-event-triggered recalibration loop that wakes $\text{ADC}_{\text{REF}}$ only on $\Delta T$ sensor triggers, cutting average calibration power well below $1\text{ mW}$.
  - Analysis: Extend the $9T_s$ $\text{ADC}_{\text{REF}}$ embedded-TDC concept to calibrate bandwidth/RC mismatch in distributed T/Hs alongside timing skew, addressing the 6–10 GHz SNDR roll-off seen in Fig. 23–24.

## Pros and cons

### Pros

- Excellent energy efficiency ($124\text{ fJ/conv-step}$ at Nyquist, $69.5\text{ mW}$ core power) and compact active area ($0.25\text{ mm}^2$) at 20 GS/s, outperforming prior TI-flash [12], [13] and TI-SAR [6], [7] benchmarks in Table I.
- Measured across 4 silicon dies (Fig. 24) with consistent dynamic performance, demonstrating robustness of statistical element selection across chip-to-chip variation.
- Input-signal-independent background calibration that corrects offset, gain, and timing skew using a single shared DAC and $\text{ADC}_{\text{REF}}$.

### Cons

- **Analysis:** Strong reliance on 32 nm CMOS SOI process mismatch ($\sigma_{V_T}$, delay spread); porting to FinFET or bulk processes with different mismatch statistics may require re-sizing the 12-unit combinatorial arrays or adjusting subset count.
- **Analysis:** Severe uncalibrated thermal drift ($10\text{ dB}$ SNDR loss over $0^\circ\text{C}\text{–}70^\circ\text{C}$), making continuous or periodic background recalibration mandatory in practical systems.
- **Analysis:** The reported $69.5\text{ mW}$ figure excludes the $10.9\text{ mW}$ calibration power (though duty-cycled at $\le 2\text{ Hz}$ it is negligible) as well as I/O and input clock buffers, and measurements use a 129x decimated output.

## Benchmarks and tables

### Table I: PERFORMANCE SUMMARY AND COMPARISON

Source page 10.  
Asset: [table_01.png](./tables/table_01.png)

| Parameter | Poulton ISSCC '03 [5] | Schvan ISSCC '08 [6] | Greshishchev ISSCC '10 [7] | Huang JSSC '11 [13] | El-Chammas JSSC '11 [12] | This Work |
|---|---|---|---|---|---|---|
| Structure | TI-Pipelined | TI-SAR | TI-SAR | TI-Flash | TI-Flash | TI-Flash |
| Technology | 180nm | 90nm | 65nm | 65nm | 65nm | 32nm SOI |
| Supply Voltage (V) | – | 1/2.5 | 1/1.2/2.5 | 1.5 | 1.1 | 0.9 |
| Sampling Rate (GS/s) | 20 | 24 | 40 | 16 | 12 | 20 |
| Resolution (bit) | 8 | 6 | 6 | 6 | 5 | 6 |
| Power (mW) | 9000 | 1200 | 1500 | 435 | 81 | 69.5 |
| DNL (LSB) | 0.3 | 0.5 | 0.25 | 0.6 | 0.5 | 0.47 |
| INL (LSB) | 0.4 | 0.5 | 0.1 | 0.7 | 0.5 | 0.42 |
| SNDR (dB) @ High Input Frequency | 29.5 | 26.4 | 25.2 | 28 | 25.1 | 30.7 |
| Active Area ($\text{mm}^2$) | – | 16 | 16 | 1.47 | 0.44 | 0.25 |
| Input Capacitance (pF) | 4.0 | 1.2 | – | 1.8 | 1.1 | 1.0 |
| Figure of Merit (fJ/c-s) | 18453 | 2916 | 2512 | 1325 | 459 | 124 |

## Figures

### Figure 1: Time-interleaved ADC architecture.

![Figure 1](./figures/figure_01.png)

*Page 2. Interpretation: Top-level 8+1 time-interleaved ADC block diagram showing 8 sub-ADCs at 2.5 GS/s, $\text{ADC}_{\text{REF}}$, shared DAC with programmable delay line, DLL, digital estimation, and output combiner.*

### Figure 2: Dynamic offset calibration.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Preamp schematic with 12 selectable minimum-sized differential pairs creating controlled $\Delta I$ to cancel both static $V_{\text{th}}$ and dynamic parasitic-capacitance ($\Delta C_p$) mismatches.*

### Figure 3: Conventional methodology. (a) Dithering of comparator outputs. (b) Cumulative density function of comparator outputs.

![Figure 3](./figures/figure_03.png)

*Page 3. Interpretation: Conventional comparator trip-point characterization by finding the 50% logic-1 dithering point via a fine-stepped DC ramp and CDF estimation.*

### Figure 4: (a) 1/4 LSB as calibration checking window. (b) Applied to each level.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Fast $\pm 1/4\text{ LSB}$ checking-window method requiring only $P_H > 0.5$ and $P_L < 0.5$ at the window boundaries, applied across all 63 levels to bound INL $< 0.5\text{ LSB}$.*

### Figure 5: Timing diagram of the calibration algorithm.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Vernier-like timing relationship between 2.5 GHz sub-ADC clocks ($8T_s$) and 2.2 GHz $\text{CLK}_{\text{REF}}$ ($9T_s$), stepping $\text{ADC}_{\text{REF}}$ across all 8 sub-ADC sampling instants.*

### Figure 6: (a) Block diagram for edge estimation of the sampling clock. (b) Timing diagram for edge estimation of $\text{ADC}_1$. (c) Timing diagram for edge estimation of $\text{ADC}_2$.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Embedded-TDC loop using a 12b programmable delay line on $\text{CLK}_{\text{DAC}}$ and a 139 MHz ($144T_s$) two-level $V_{\text{CAL}}$ waveform to sweep across $\text{ADC}_1$ and $\text{ADC}_2$ sampling edges.*

### Figure 7: Edge detection of the sampling clock.

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Bracketing the $\text{CLK}_{\text{REF}}$ sampling edge between two adjacent 100 fs DAC delay settings ($\text{delay}_k$ outputting HIGH and $\text{delay}_{k+1}$ outputting LOW).*

### Figure 8: Block diagram during sampling edge correction.

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: Background skew correction setup where $\text{ADC}_{\text{REF}}$ substitutes for $\text{ADC}_M$ while $\text{ADC}_M$'s 12-unit aligning clock buffer is tuned to fall inside the stored $(\text{delay}_k, \text{delay}_{k+1})$ window.*

### Figure 9: Aligning clock buffer.

![Figure 9](./figures/figure_09.png)

*Page 5. Interpretation: Combinatorial aligning clock buffer consisting of 12 selectable parallel buffer units controlled by the timing-skew calibration logic.*

### Figure 10: Successful probability of the aligning buffers meeting the timing skew specification.

![Figure 10](./figures/figure_10.png)

*Page 5. Interpretation: MATLAB Monte Carlo simulation showing >99.7% probability of meeting a 100 fs timing-skew specification using 6-of-12 buffer selection.*

### Figure 11: Timing skew calibration for the sampling edge of each sub-ADC.

![Figure 11](./figures/figure_11.png)

*Page 5. Interpretation: Illustration of aligning all 8 sub-ADC sampling clocks ($\text{CLK}_{1\_\text{CAL}}\text{–CLK}_{8\_\text{CAL}}$) into their respective $\Delta T$ timing checking windows.*

### Figure 12: Architecture of the 6 b time-interleaved ADC.

![Figure 12](./figures/figure_12.png)

*Page 5. Interpretation: Detailed system block diagram showing the 8+1 sub-ADCs, shared 8b current-steering DAC, 12b programmable delay line, 2.5 GHz DLL, aligning buffers, and digital calibration processor.*

### Figure 13: Structure of the sub-ADC.

![Figure 13](./figures/figure_13.png)

*Page 6. Interpretation: 6-bit flash sub-ADC using a distributed T/H, 63 intentionally offset-shifted comparators with 12-pair selection registers, and a Wallace-tree adder.*

### Figure 14: (a) Schematic and (b) timing diagram of the bottom-plate T/H. (c) Schematic of the bootstrapped switch.

![Figure 14](./figures/figure_14.png)

*Page 6. Interpretation: Bottom-plate 100 fF T/H circuit, non-overlapping clock phases, and fast-tracking bootstrapped switch with clock booster and diode-assisted gate clamp.*

### Figure 15: Response of gate voltage of (a) the conventional bootstrapped switch and (b) the fast-tracking bootstrapped switch.

![Figure 15](./figures/figure_15.png)

*Page 7. Interpretation: Conceptual comparison showing shorter charging time $t_{\text{charge}}$ for $V_{\text{GATE}}$ to reach $V_{\text{DD}} + V_{\text{IN}}$ in the fast-tracking bootstrapped switch.*

### Figure 16: Comparator schematic. (a) Gain-enhanced preamplifier. (b) Regenerative latch.

![Figure 16](./figures/figure_16.png)

*Page 7. Interpretation: Transistor-level comparator with 12 selectable differential pairs ($M_1\text{–}M_4$), cross-coupled gain enhancement ($M_5\text{–}M_8$), and resettable regenerative latch ($M_9\text{–}M_{17}$).*

### Figure 17: Block diagram of the DLL.

![Figure 17](./figures/figure_17.png)

*Page 7. Interpretation: 2.5 GHz 8-stage voltage-controlled delay line DLL with phase detector, charge pump, and per-phase combinatorial aligning buffers.*

### Figure 18: Schematic of the calibration DAC.

![Figure 18](./figures/figure_18.png)

*Page 8. Interpretation: Cascoded 8-bit current-steering DAC with 63 thermometer unit cells ($I_u$), one half-unit cell ($I_u/2$) for $\pm 1/4\text{ LSB}$ window shifting, and common-mode current source ($I_{\text{CM}}$).*

### Figure 19: Algorithm flow of the overall background calibration.

![Figure 19](./figures/figure_19.png)

*Page 8. Interpretation: Sequential background calibration flow: calibrate $\text{ADC}_{\text{REF}}$ voltage offsets, calibrate $\text{ADC}_{1\text{–}8}$ voltage offsets via substitution, collect ideal sampling edges with $\text{ADC}_{\text{REF}}$, and calibrate $\text{ADC}_{1\text{–}8}$ timing skew.*

### Figure 20: Chip micrograph of the time-interleaved ADC.

![Figure 20](./figures/figure_20.png)

*Page 8. Interpretation: Die photograph in 32 nm CMOS SOI ($2\text{ mm} \times 2\text{ mm}$ total padframe, $<0.25\text{ mm}^2$ active area) with labeled $\text{ADC}_{1\text{–}8}$, $\text{ADC}_{\text{REF}}$, DAC, DLL, and Digital blocks.*

### Figure 21: Measured single-channel DNL before and after calibration.

![Figure 21](./figures/figure_21.png)

*Page 9. Interpretation: Measured single-channel DNL/INL improving from multi-LSB uncalibrated errors to $+0.27/{-0.23}\text{ LSB}$ DNL and $+0.22/{-0.19}\text{ LSB}$ INL after dynamic offset calibration.*

### Figure 22: Measured output spectrum of $F_{\text{in}} = 8.18\text{ GHz}$ before and after timing-skew calibration.

![Figure 22](./figures/figure_22.png)

*Page 9. Interpretation: 32,768-point FFT at 20 GS/s showing timing-skew spurs suppressed by ~20 dB (SFDR improving from 21.5 dB to 39.4 dB; SNDR from 17.9 dB to 31.7 dB).*

### Figure 23: Measured dynamic performance versus input frequency at 20 GS/s.

![Figure 23](./figures/figure_23.png)

*Page 9. Interpretation: SNDR vs. input frequency at 20 GS/s showing 34.8 dB at low frequency and 30.7 dB at Nyquist with timing-skew calibration enabled.*

### Figure 24: Measured dynamic performance versus input frequency at 20 GS/s of four chips.

![Figure 24](./figures/figure_24.png)

*Page 9. Interpretation: Consistent SNDR vs. input frequency across four measured 32 nm SOI chip samples.*

### Figure 25: Performance comparison with state-of-the-art works.

![Figure 25](./figures/figure_25.png)

*Page 9. Interpretation: FoM vs. $F_{\text{snyq}}$ plot comparing this work (124 fJ/conv-step at 10 GHz Nyquist) against ISSCC & VLSI 1997–2014 ADCs.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. M. Harwood, N. Warke, R. Simpson, T. Leslie, A. Amerasekera, S. Batty, D. Colman, E. Carr, V. Gopinathan, S. Hubbins, P. Hunt, A. Joy, P. Khandelwal, B. Killips, T. Krause, S. Lytollis, A. Pickering, M. Saxton, D. Sebastio, G. Swanson, A. Szczepanek, T. Ward, J. Williams, R. Williams, and T. Willwerth, "A 12.5 Gb/s SerDes in 65 nm CMOS using a baud-rate ADC with digital receiver equalization and clock recovery," in *IEEE ISSCC Dig. Tech. Papers*, 2007, pp. 436–437.
2. O. E. Agazzi, M. R. Hueda, D. E. Crivelli, H. S. Carrer, A. Nazemi, G. Luna, F. Ramos, R. López, C. Grace, B. Kobeissy, C. Abidin, M. Kazemi, M. Kargar, C. Marquez, S. Ramprasad, F. Bollo, V. Posse, S. Wang, G. Asmanis, G. Eaton, N. Swenson, T. Lindsay, and P. Voois, "A 90 nm CMOS DSP MLSD transceiver with integrated AFE for electronic dispersion compensation of multimode optical fibers at 10 Gb/s," *IEEE J. Solid-State Circuits*, vol. 43, no. 12, pp. 2939–2957, Dec. 2008.
3. J. Cao, B. Zhang, U. Singh, D. Cui, A. Vasani, A. Garg, W. Zhang, N. Kocaman, D. Pi, B. Raghavan, H. Pan, I. Fujimori, and A. Momtaz, "A 500 mW ADC-based CMOS AFE with digital calibration for 10 Gb/s serial links over KR-backplane and multimode fiber," *IEEE J. Solid-State Circuits*, vol. 45, no. 6, pp. 1172–1185, Jun. 2010.
4. A. Varzaghani, A. Kasapi, D. N. Loizos, S.-H. Paik, S. Verma, S. Zogopoulos, and S. Sidiropoulos, "A 10.3-GS/s, 6-Bit Flash ADC for 10G Ethernet Applications," *IEEE J. Solid-State Circuits*, vol. 48, no. 12, pp. 3038–3048, Dec. 2013.
5. K. Poulton, R. Neff, B. Setterberg, B. Wuppermann, T. Kopley, R. Jewett, J. Pernillo, C. Tan, and A. Montijo, "A 20 GS/s 8b ADC with a 1 MB memory in 0.18 μm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2003, pp. 318–319.
6. P. Schvan, J. Bach, C. Falt, P. Flemke, R. Gibbins, Y. Greshishchev, N. Ben-Hamida, D. Pollex, J. Sitch, S.-C. Wang, and J. Wolczanski, "A 24 GS/s 6b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2008, pp. 544–545.
7. Y. M. Greshishchev, J. Aguirre, M. Besson, R. Gibbins, C. Falt, P. Flemke, N. Ben-Hamida, D. Pollex, P. Schvan, and S.-C. Wang, "A 40 GS/s 6b ADC in 65 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2010, pp. 390–391.
8. I. Dedic, "56 Gs/s ADC: Enabling 100 GbE," in *Proc. Opt. Fiber Commun. Conf.*, 2010, pp. 1–3.
9. P. Bower and I. Dedic, "High speed converters and DSP for 100G and beyond," *Optical Fiber Technology*, vol. 17, no. 5, pp. 464–471, Oct. 2011.
10. E. Janssen, K. Doris, A. Zanikopoulos, A. Murroni, G. van der Weide, Y. Lin, L. Alvado, F. Darthenay, and Y. Fregeais, "An 11b 3.6 GS/s Time-Interleaved SAR ADC in 65 nm," in *IEEE ISSCC Dig. Tech. Papers*, 2013, pp. 464–465.
11. B. Setterberg, K. Poulton, S. Ray, D. J. Huber, V. Abramzon, G. Steinbach, J. P. Keane, B. Wuppermann, M. Clayson, M. Martin, R. Pasha, E. Peeters, A. Jacobs, F. Demarsin, A. Al-Adnani, and P. Brandt, "A 14b 2.5 GS/s 8-way-interleaved pipelined ADC with background calibration and digital dynamic linearity correction," in *IEEE ISSCC Dig. Tech. Papers*, 2013, pp. 466–467.
12. M. El-Chammas and B. Murmann, "A 12 GS/s 81-mW 5-bit time-interleaved flash ADC with background timing skew calibration," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 838–847, Apr. 2011.
13. C.-C. Huang, C.-Y. Wang, and J.-T. Wu, "A CMOS 6-bit 16-GS/s time-interleaved ADC using digital background calibration techniques," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 848–858, Apr. 2011.
14. M. J. M. Pelgrom, A. C. J. Duinmaijer, and A. P. G. Welbers, "Matching properties of MOS transistors," *IEEE J. Solid-State Circuits*, vol. 24, no. 5, pp. 1433–1439, Oct. 1989.
15. M. P. Flynn, C. Donovan, and L. Sattler, "Digital calibration incorporating redundancy of flash ADCs," *IEEE Trans. Circuits Syst. II, Analog Digit. Signal Process.*, vol. 50, no. 5, pp. 205–213, May 2003.
16. G. Keskin, J. Proesel, J.-O. Plouchart, and L. Pileggi, "Exploiting combinatorial redundancy for offset calibration in flash ADCs," *IEEE J. Solid-State Circuits*, vol. 46, no. 8, pp. 1904–1918, Aug. 2011.
17. G. Van der Plas, S. Decoutere, and S. Donnay, "A 0.16 pJ/conversion-step 2.5 mW 1.25 GS/s 4b ADC in a 90 nm digital CMOS process," in *IEEE ISSCC Dig. Tech. Papers*, 2006, pp. 566–567.
18. A. Nikoozadeh and B. Murmann, "An analysis of latch comparator offset due to load capacitor mismatch," *IEEE Trans. Circuits Syst. II, Exp. Briefs*, vol. 53, no. 12, pp. 1398–1402, Dec. 2006.
19. V. H.-C. Chen and L. Pileggi, "An 8.5 mW 5 GS/s 6b Flash ADC with dynamic offset calibration in 32 nm CMOS SOI," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2013, pp. 264–265.
20. V. H.-C. Chen and L. Pileggi, "A 69.5 mW 20 GS/s 6b time-interleaved ADC with embedded time-to-digital calibration in 32 nm CMOS SOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 380–381.
21. S. Weaver, B. Hershberg, and U.-K. Moon, "Digitally synthesized stochastic flash ADC using only standard digital cells," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2011, pp. 266–267.
22. E. Alpman, H. Lakdawala, L. R. Carley, and K. Soumyanath, "A 1.1 V 50 mW 2.5 GS/s 7b time-interleaved C-2C SAR ADC in 45 nm LP digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2009, pp. 76–77.
23. D. Crivelli, M. Hueda, H. Carrer, J. Zachan, V. Gutnik, M. Del Barco, R. Lopez, G. Hatcher, J. Finochietto, M. Yeo, A. Chartrand, N. Swenson, P. Voois, and O. Agazzi, "A 40 nm CMOS Single-Chip 50 Gb/s DP-QPSK/BPSK Transceiver With Electronic Dispersion Compensation for Coherent Optical Channels," in *IEEE ISSCC Dig. Tech. Papers*, 2012, pp. 328–329.
24. L. Kull, T. Toifl, M. Schmatz, P. A. Francese, C. Menolfi, M. Braendli, M. Kossel, T. Morf, T. M. Andersen, and Y. Leblebici, "A 35 mW 8b 8.8 GS/s SAR ADC with Low-Power Capacitive Reference Buffers in 32 nm Digital SOI CMOS," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2013, pp. 260–261.
25. L. Kull, T. Toifl, M. Schmatz, P. A. Francese, C. Menolfi, M. Braendli, M. Kossel, T. Morf, T. M. Andersen, and Y. Leblebici, "A 90 GS/s 8b 667 mW 64 Interleaved SAR ADC in 32 nm Digital SOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 378–379.
26. S. L. Tual, P. N. Singh, C. Curis, and P. Dautriche, "A 20 GHz-BW 6b 10 GS/s 32 mW Time-Interleaved SAR ADC with Master T&H in 28 nm UTBB FDSOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 382–383.
27. B. Murmann, "ADC Performance Survey 1997–2014," [Online]. Available: http://www.stanford.edu/~murmann/adcsurvey.html

## Extraction notes

- Pass 0: copied PDF to `paper.pdf`; captured 21 figures via `capture_figures.py` and manually cropped missed Figs. 3, 6, 14, 15 plus Table I at 3x via `fitz`; initialized `tables/tables_manifest.json` to `[]`; generated `audit_manifest.json`.
- Pass 1: initial structured digest drafted in UTF-8.

### Pass 2 audit log:

- Page 1: Checked bibliographic metadata (title, authors, affiliations, JSSC Dec. 2014, DOI `10.1109/JSSC.2014.2364043`), abstract metrics (20 GS/s, 6b, 32 nm CMOS SOI, 69.5 mW, 30.7 dB SNDR at Nyquist, 124 fJ/conv-step, 20 dB spur reduction), and Section I introduction/prior-art framing [1]–[13].
- Page 2: Checked Section II architecture (8 sub-ADCs at 2.5 GS/s, 50 ps phase spacing, distributed T/Hs, DLL, $\text{ADC}_{\text{REF}}$), Section III-A dynamic offset calibration (6-of-12 = 924 subsets, >99.7% probability), and Figs. 1–2.
- Page 3: Checked Figs. 3–5 (Fig. 3 missed by regex, manually cropped), $\pm 1/4\text{ LSB}$ checking window ($P_H > 0.5, P_L < 0.5$, INL $<0.5\text{ LSB}$), and Section III-B1 embedded-TDC sampling edge estimation ($\text{CLK}_{\text{REF}}$ at $9T_s$, $144T_s$ DAC signal, $1/4$ and $3/4$ FSR).
- Page 4: Checked Figs. 6–8 (Fig. 6 missed by regex, manually cropped), 100 fs fine delay step, 200 samples per delay, ideal codes 48/16, Section III-B2 sampling edge correction, and 6-of-12 aligning buffer (>99.7% at 100 fs).
- Page 5: Checked Figs. 9–12, 2.2 GHz $\text{ADC}_{\text{REF}}$ clock during LUT build, Section IV overview, and Section IV-A sub-ADC details (100 fF sampling capacitor, SOI reset).
- Page 6: Checked Figs. 13–14 (Fig. 14 missed by regex, manually cropped), $300\text{ mV}_{\text{pp}}$ FSR, 126 checking steps, 129x output decimation, and Section IV-A1 bottom-plate fast-tracking bootstrapped switch at 0.9 V.
- Page 7: Checked Figs. 15–17 (Fig. 15 missed by regex, manually cropped), Section IV-A2 gain-enhanced comparator ($>30\text{ GHz}$ BW, $60\ \mu\text{A}$, $<190\ \mu\text{V}$ noise, 0.5 fF nonselected gate cap), Section IV-A3 Wallace tree (9 FA critical path), Section IV-B DLL & aligning buffer, and Section IV-C calibration DAC intro.
- Page 8: Checked Figs. 18–20, 12b programmable delay line (5b coarse, 7b fine @ 100 fs), Section IV-D background calibration flow (3b intrinsic resolution, 25% area / 13.5% power overhead).
- Page 9: Checked Figs. 21–25, Section V measurement results ($<0.25\text{ mm}^2$ active area, DNL/INL numbers, 8.18 GHz spectrum, 34.8 dB low-$f_{\text{in}}$ / 30.7 dB Nyquist SNDR, 4-chip plot, $0.3\text{ ps}_{\text{rms}}$ jitter, $<0.15\text{ ps}_{\text{rms}}$ skew, $10\text{ dB}$ drift over $0^\circ\text{C}\text{–}70^\circ\text{C}$, $\le 2\text{ Hz}$ recalibration, 69.5 mW breakdown).
- Page 10: Checked Table I (all 6 columns and 12 rows), Eq. (1) FoM ($123.9\text{ fJ/conv-step}$ Nyquist, $77.3\text{ fJ/conv-step}$ low-$f_{\text{in}}$), calibration power breakdown ($7.2 + 3.2 + 0.5 = 10.9\text{ mW}$), Section VI conclusion, and References [1]–[9].
- Page 11: Checked References [10]–[27] and author biographies.

### Pass 3 accuracy audit:

- Verified: Author names (`Vanessa H.-C. Chen`, `Lawrence Pileggi`), JSSC Vol. 49 No. 12 pp. 2891–2901 Dec. 2014, DOI `10.1109/JSSC.2014.2364043`; all 12 rows × 6 columns of Table I against `tables/table_01.png`; power breakdown ($57.6 + 11.9 = 69.5\text{ mW}$ core; $7.2 + 3.2 + 0.5 = 10.9\text{ mW}$ calibration); static DNL/INL ($+0.27/{-0.23}$, $+0.22/{-0.19}$ single-channel; $+0.47/{-0.42}$, $+0.42/{-0.38}$ overall); dynamic SNDR/SFDR/FoM ($34.8\text{ dB}$ / $5.49\text{ ENOB}$ / $77.3\text{ fJ/c-s}$ low-$f_{\text{in}}$; $30.7\text{ dB}$ / $4.81\text{ ENOB}$ / $123.9\text{ fJ/c-s}$ Nyquist; 8.18 GHz SFDR $21.5 \to 39.4\text{ dB}$, SNDR $17.9 \to 31.7\text{ dB}$); all 27 references.
- Corrected: Manually cropped Figs. 3, 6, 14, 15 (missed by text-layer regex) and re-cropped Figs. 4, 19, 24, 25 at 3x via `fitz` to eliminate adjacent-figure/text bleed and axis-label clipping.

### Pass 3: Figure selection

- Fig. 1: `c_column_raster` — clean single-column raster without page number header.
- Fig. 2: `c_column_raster` — clean single-column raster without IEEE running header.
- Fig. 3: manual 3x `fitz` crop (`figure_03.png`) — missed by regex.
- Fig. 4: `d_full_width_raster` selected in manifest; canonical `figure_04.png` overwritten with clean right-column 3x `fitz` crop (excludes Fig. 3).
- Fig. 5: `c_column_raster` — clean single-column timing diagram.
- Fig. 6: manual 3x `fitz` crop (`figure_06.png`) — missed by regex.
- Fig. 7: `c_column_raster` — clean single-column raster without IEEE running header.
- Fig. 8: `c_column_raster` — clean single-column block diagram.
- Fig. 9: `c_column_raster` — clean single-column raster without running header.
- Fig. 10: `a_column_vector` — clean single-column plot with axis labels.
- Fig. 11: `c_column_raster` — clean single-column timing diagram.
- Fig. 12: `c_column_raster` — clean full architecture diagram.
- Fig. 13: `c_column_raster` — clean single-column sub-ADC diagram.
- Fig. 14: manual 3x `fitz` crop (`figure_14.png`) — missed by regex.
- Fig. 15: manual 3x `fitz` crop (`figure_15.png`) — missed by regex.
- Fig. 16: `d_full_width_raster` — clean comparator schematic without right-column text bleed.
- Fig. 17: `c_column_raster` — clean single-column DLL block diagram.
- Fig. 18: `c_column_raster` — clean single-column calibration DAC schematic.
- Fig. 19: `b_full_width_vector` selected in manifest; canonical `figure_19.png` overwritten with clean right-column 3x `fitz` crop.
- Fig. 20: `a_column_vector` — clean chip micrograph with 2 mm scale bars.
- Fig. 21: `c_column_raster` — clean DNL/INL plot without running header.
- Fig. 22: `a_column_vector` — clean 8.18 GHz spectrum plot.
- Fig. 23: `c_column_raster` — clean SNDR vs. $f_{\text{in}}$ plot without running header.
- Fig. 24: `a_column_vector` selected in manifest; canonical `figure_24.png` overwritten with clean right-column 3x `fitz` crop.
- Fig. 25: `c_column_raster` selected in manifest; canonical `figure_25.png` overwritten with clean right-column 3x `fitz` crop (excludes Fig. 24).
