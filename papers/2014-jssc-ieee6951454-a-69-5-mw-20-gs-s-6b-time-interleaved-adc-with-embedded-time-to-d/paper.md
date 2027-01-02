# A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI

**Authors:** Vanessa H.-C. Chen (Member, IEEE), Lawrence Pileggi (Fellow, IEEE)  
**Publication:** *IEEE Journal of Solid-State Circuits*, Vol. 49, No. 12, pp. 2891–2901, December 2014 | DOI: [10.1109/JSSC.2014.2364043](https://doi.org/10.1109/JSSC.2014.2364043)  
**Links:** [paper.pdf](./paper.pdf) | [analysis.md](./analysis.md) | [complexity.md](./complexity.md) | [rating.md](./rating.md)

---

## Abstract

- Implements a 20 GS/s, 6-bit time-interleaved (TI) ADC in 32 nm CMOS SOI using an embedded time-to-digital converter (TDC) to sense inter-channel timing skew.
- Exploits random process mismatch in minimum-sized transistors to calibrate both clock misalignment and dynamic comparator offset errors at high speed.
- Uses low-complexity background calibration to suppress gain, offset, and delay mismatches, cutting timing-skew spurs by 20 dB.
- Achieves 30.7 dB SNDR at Nyquist while consuming 69.5 mW (124 fJ/conv-step FoM).

---

## I. Introduction

- DSP-based wireline and optical transceivers [1]–[4] rely on front-end ADCs (>10 GS/s, $\ge 4$ bits) for flexible digital equalization and timing recovery, where ADC power often limits port density.
- Time-interleaved SAR ADCs [8], [10] require tens to over a hundred channels, complicating high-frequency clock distribution; TI-flash ADCs need far fewer channels.
- Minimum-sized transistors in comparators and clock buffers reduce parasitic capacitance and power, but introduce large static/dynamic mismatches (offset, gain, timing skew).
- Prior skew-calibration approaches either require a power-hungry global two-rank track-and-hold (T/H) [11], expensive FFT computation [5]–[7], input-statistics-dependent cross-correlation [12], or special zero-crossing reference tones [13].
- This work demonstrates a 20 GS/s 6-bit TI-flash ADC in IBM 32 nm CMOS SOI with background voltage-domain and time-domain calibration.

---

## II. Architecture Overview of the Time-Interleaved ADC

![Figure 1](./figures/figure_01.png)  
*Figure 1: Time-interleaved ADC architecture.*

- Eight identical 6-bit flash sub-ADCs ($\text{ADC}_1\text{–ADC}_8$) operate at $f_s / 8 = 2.5\text{ GS/s}$ with $50\text{ ps}$ ($T_s$) phase spacing.
- Distributed T/Hs replace a global T/H to relax speed–power trade-offs; an output combiner merges the 8 sub-ADC streams into the 20 GS/s digital output.
- A 2.5 GHz delay-locked loop (DLL) generates the eight nominal clock phases ($\text{CLK}_1\text{–CLK}_8$).
- One additional sub-ADC ($\text{ADC}_{\text{REF}}$) and a shared low-frequency current-steering DAC support background calibration.

---

## III. Calibration Algorithms

### A. Dynamic Offset Calibration

![Figure 2](./figures/figure_02.png)  
*Figure 2: Dynamic offset calibration.*

- Upsizing devices per Pelgrom's law [14] increases power and capacitive loading; prior redundancy/DAC schemes [15]–[17] target static offsets or add output-node trim capacitors that slow multi-GHz comparators [18].
- Each comparator uses combinatorial redundancy [16], [19]: 12 minimum-sized selectable differential pairs ($M_1\text{–}M_4$ with switches $\text{Sel}$), from which 6 are always enabled ($\binom{12}{6} = 924$ subsets), creating a controlled differential current $\Delta I$ to cancel both static $V_{\text{th}}$ and dynamic $\Delta C_p$ mismatches with $>99.7\%$ yield.

![Figure 3](./figures/figure_03.png)  
*Figure 3: Conventional methodology. (a) Dithering of comparator outputs. (b) Cumulative density function of comparator outputs.*

- Conventional fine-step DC ramp CDF sweeps (Fig. 3) are too slow to search 924 subsets in the presence of unknown comparator noise.

![Figure 4](./figures/figure_04.png)  
*Figure 4: (a) 1/4 LSB as calibration checking window. (b) Applied to each level.*

- Instead, a $\pm 1/4\text{ LSB}$ checking window is applied directly at full clock speed: $N$ samples at $V_{\text{th},n} + 1/4\text{ LSB}$ must yield logic-1 probability $P_H > 0.5$, and $N$ samples at $V_{\text{th},n} - 1/4\text{ LSB}$ must yield $P_L < 0.5$, bounding single-channel INL $< 0.5\text{ LSB}$.
- Because all 8 sub-ADCs are calibrated against the same DAC transfer curve, inter-channel offset and gain mismatches are eliminated simultaneously.

### B. Embedded Time-to-Digital Calibration

![Figure 5](./figures/figure_05.png)  
*Figure 5: Timing diagram of the calibration algorithm.*

#### 1) Sampling Edge Estimation

- $\text{ADC}_{\text{REF}}$ is clocked at $\text{CLK}_{\text{REF}} \approx 2.2\text{ GHz}$ with period $9T_s = 8T_s + T_s$, stepping its sampling edge sequentially across the ideal sampling instants of $\text{ADC}_1\text{–ADC}_8$ [12], [20].
- The shared DAC generates a $139\text{ MHz}$ ($144T_s$) two-level square wave $V_{\text{CAL}}$ toggling between $1/4$ and $3/4$ full-scale range (ideal codes 16 and 48) to mitigate noise while limiting DAC slew power.

![Figure 6](./figures/figure_06.png)  
*Figure 6: (a) Block diagram for edge estimation of the sampling clock. (b) Timing diagram for edge estimation of $\text{ADC}_1$. (c) Timing diagram for edge estimation of $\text{ADC}_2$.*

- A 12-bit programmable delay line (5b coarse, 7b fine with $100\text{ fs}$ step) shifts $\text{CLK}_{\text{DAC}}$ until $V_{\text{CAL}}$ transitions across each $\text{CLK}_{\text{REF}}$ edge.

![Figure 7](./figures/figure_07.png)  
*Figure 7: Edge detection of the sampling clock.*

- Using 200 samples per delay setting to average out jitter, the controller records the two adjacent delay codes $(\text{delay}_k, \text{delay}_{k+1})$ where $\text{ADC}_{\text{REF}}$ transitions from HIGH (48) to LOW (16), storing a 100 fs-resolution timing LUT for all 8 channels.

#### 2) Sampling Edge Correction

![Figure 8](./figures/figure_08.png)  
*Figure 8: Block diagram during sampling edge correction.*

- $\text{ADC}_{\text{REF}}$ substitutes for $\text{ADC}_M$ in normal operation while the DAC replays $(\text{delay}_k, \text{delay}_{k+1})$ to form a $\Delta T$ timing checking window for $\text{ADC}_M$.

![Figure 9](./figures/figure_09.png)  
*Figure 9: Aligning clock buffer.*

![Figure 10](./figures/figure_10.png)  
*Figure 10: Successful probability of the aligning buffers meeting the timing skew specification.*

- Each sub-ADC clock buffer comprises 12 selectable parallel buffer units (Fig. 9), with 6 always enabled (924 combinations) to maintain constant drive strength while exploiting random delay variation for $>99.7\%$ probability of $<100\text{ fs}$ skew (Fig. 10).

![Figure 11](./figures/figure_11.png)  
*Figure 11: Timing skew calibration for the sampling edge of each sub-ADC.*

- Only simple accumulators (no lead/lag phase detector or full-rate synchronization clock) are needed, and $\text{ADC}_{\text{REF}}$ operates at $2.2\text{ GHz}$—close to the $2.5\text{ GHz}$ channel rate.

---

## IV. ADC Architecture and Circuit Implementation

![Figure 12](./figures/figure_12.png)  
*Figure 12: Architecture of the 6 b time-interleaved ADC.*

- System comprises 8 flash sub-ADCs ($\text{ADC}_1\text{–ADC}_8$) at $2.5\text{ GS/s}$, $\text{ADC}_{\text{REF}}$, 2.5 GHz DLL, 8b current-steering DAC, 12b programmable delay line, and on-chip digital calibration processor.

### A. Sub-ADCs

![Figure 13](./figures/figure_13.png)  
*Figure 13: Structure of the sub-ADC.*

- Distributed bottom-plate T/H with $C_H = 100\text{ fF}$ avoids charge-redistribution loss with the low-capacitance comparator array.
- 63 preamplifiers use intentional unbalanced loading ratios to shift offset distributions across the $300\text{ mV}_{\text{pp}}$ full-scale range, eliminating the analog resistor ladder and avoiding the massive comparator count of pure stochastic flash ADCs [21].
- Comparators reset during sampling phases to suppress SOI history effects; outputs from the Wallace-tree encoder are decimated by 129 for test readout.

#### 1) Bootstrapped Track-and-Hold

![Figure 14](./figures/figure_14.png)  
*Figure 14: (a) Schematic and (b) timing diagram of the bottom-plate T/H. (c) Schematic of the bootstrapped switch.*

- Bottom-plate sampling ($\text{CLK}_B$ turns off before $\text{CLK}_{Ae}$) makes charge injection signal-independent to first order.
- A fast-tracking bootstrapped switch [22] at $V_{\text{DD}} = 0.9\text{ V}$ uses clock booster ($C_1, C_2, C_3$) and diode-assisted gate clamping ($M_2$ + body-to-source PN diode of $M_1$) to keep $V_{\text{GS},1} \approx V_{\text{DD}}$ and reduce gate charging time $t_{\text{charge}}$ (Fig. 15).

![Figure 15](./figures/figure_15.png)  
*Figure 15: Response of gate voltage of (a) the conventional bootstrapped switch and (b) the fast-tracking bootstrapped switch.*

#### 2) Comparator Design

![Figure 16](./figures/figure_16.png)  
*Figure 16: Comparator schematic. (a) Gain-enhanced preamplifier. (b) Regenerative latch.*

- Gain-enhanced preamplifier ($M_0\text{–}M_8$) isolates kickback and provides $3\text{–}5\times$ gain via near-minimum-sized cross-coupled devices ($>30\text{ GHz}$ post-layout BW, $\sim 60\ \mu\text{A}$, $<190\ \mu\text{V}$ input-referred noise).
- Ratios of $M_5\text{–}M_{10}$ create 63 intentional thresholds across $300\text{ mV}_{\text{pp-diff}}$; 6 unselected input pairs add only $\sim 0.5\text{ fF}$ gate capacitance per comparator.
- Regenerative latch ($M_9\text{–}M_{17}$) resets via $M_{17}$ during $\text{CLK}_{\text{COM}}$ reset phase.

#### 3) Wallace Tree Adder

- 63-to-6 ones counter (9 full adders on critical path) permits unordered comparator trip-point assignment (helpful when edge comparators have wider offset spread) and improves bubble/metastability immunity [4].

### B. Clock Phase Generator

![Figure 17](./figures/figure_17.png)  
*Figure 17: Block diagram of the DLL.*

- **DLL:** Phase detector, charge pump ($V_c$), and 8-stage voltage-controlled delay line locked to one $2.5\text{ GHz}$ period ($400\text{ ps}$, $50\text{ ps}$/stage).
- **Clock Buffer:** 12-unit combinatorial aligning buffers at each DLL tap provide discrete sub-100 fs delay tuning.

### C. Calibration DAC

![Figure 18](./figures/figure_18.png)  
*Figure 18: Schematic of the calibration DAC.*

- Cascoded current-steering DAC with 63 thermometer unit cells ($I_u$), one half-unit cell ($I_u/2$) to shift levels by $\pm 1/4\text{ LSB}$, and $I_{\text{CM}}$ common-mode source driving resistive loads $R$.
- Driven by a monotonic 12b programmable delay line (5b coarse across 8 channels, 7b fine at $100\text{ fs}$ step) with clock-reshaping buffers.

### D. Calibration Implementation

![Figure 19](./figures/figure_19.png)  
*Figure 19: Algorithm flow of the overall background calibration.*

- Uncalibrated intentional-offset flash sub-ADCs have $\sim 3$-bit intrinsic resolution and drift with temperature.
- Background sequence (Fig. 19): (1) calibrate $\text{ADC}_{\text{REF}}$ offsets; (2) substitute $\text{ADC}_{\text{REF}}$ for $\text{ADC}_{1\text{–}8}$ sequentially to calibrate voltage offsets; (3) collect 8 ideal sampling edges with $\text{ADC}_{\text{REF}}$; (4) substitute $\text{ADC}_{\text{REF}}$ for $\text{ADC}_{1\text{–}8}$ sequentially for timing-skew calibration; repeat in background as needed.
- Calibration hardware ($\text{ADC}_{\text{REF}}$, DAC, logic) adds $25\%$ area and $13.5\%$ active power when on.

---

## V. Measurement Results

![Figure 20](./figures/figure_20.png)  
*Figure 20: Chip micrograph of the time-interleaved ADC.*

- Fabricated in IBM 32 nm CMOS SOI ($2\text{ mm} \times 2\text{ mm}$ die, $<0.25\text{ mm}^2$ active ADC area); tested on a 6-layer PCB separating analog and digital supplies.

![Figure 21](./figures/figure_21.png)  
*Figure 21: Measured single-channel DNL before and after calibration.*

- Single-channel DNL/INL improves to $+0.27/{-0.23}\text{ LSB}$ and $+0.22/{-0.19}\text{ LSB}$; overall 8-channel DNL/INL is $+0.47/{-0.42}\text{ LSB}$ and $+0.42/{-0.38}\text{ LSB}$.

![Figure 22](./figures/figure_22.png)  
*Figure 22: Measured output spectrum of $F_{\text{in}} = 8.18\text{ GHz}$ before and after timing-skew calibration.*

- At $8.18\text{ GHz}$ ($N = 32768$), timing-skew calibration boosts SFDR from $21.5\text{ dB}$ to $39.4\text{ dB}$ ($\sim 20\text{ dB}$ spur reduction) and SNDR from $17.9\text{ dB}$ to $31.7\text{ dB}$.

![Figure 23](./figures/figure_23.png)  
*Figure 23: Measured dynamic performance versus input frequency at 20 GS/s.*

![Figure 24](./figures/figure_24.png)  
*Figure 24: Measured dynamic performance versus input frequency at 20 GS/s of four chips.*

- Measured SNDR at 20 GS/s is $34.8\text{ dB}$ ($5.49\text{ ENOB}$) at low $f_{\text{in}}$ and $30.7\text{ dB}$ ($4.81\text{ ENOB}$) at Nyquist, consistent across 4 chips (Fig. 24).
- High-frequency roll-off is limited by external clock jitter ($<0.1\text{ ps}_{\text{rms}}$), total estimated jitter ($0.3\text{ ps}_{\text{rms}}$), and residual skew ($<0.15\text{ ps}_{\text{rms}}$).
- Unrecalibrated SNDR drops $10\text{ dB}$ across $0^\circ\text{C}\text{–}70^\circ\text{C}$, fully recovered by background recalibration at $\le 2\text{ Hz}$.
- Core power (cal off) is $69.5\text{ mW}$ at $0.9\text{ V}$ ($57.6\text{ mW}$ in 8 sub-ADCs + $11.9\text{ mW}$ in 8-phase DLL); calibration consumes $10.9\text{ mW}$ when on ($7.2\text{ mW}$ $\text{ADC}_{\text{REF}}$, $3.2\text{ mW}$ DAC, $0.5\text{ mW}$ logic).

$$\text{FoM} = \frac{\text{Power}}{2^{\text{ENOB}} \times f_s} \tag{1}$$

- Achieves $77.3\text{ fJ/conv-step}$ at low $f_{\text{in}}$ and $123.9\text{ fJ/conv-step}$ ($124\text{ fJ/conv-step}$) at Nyquist.

![Figure 25](./figures/figure_25.png)  
*Figure 25: Performance comparison with state-of-the-art works.*

### Table I: Performance Summary and Comparison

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

---

## VI. Conclusion

- Demonstrates a 20 GS/s 6-bit TI-flash ADC using minimum-sized transistors and a shared DAC + programmable delay line to calibrate dynamic offset, inter-channel gain/offset, and timing skew in background.
- Repurposes $\text{ADC}_{\text{REF}}$ as an embedded TDC and uses 6-of-12 combinatorial redundancy in both comparator preamps and aligning clock buffers, achieving state-of-the-art power efficiency ($69.5\text{ mW}$, $124\text{ fJ/conv-step}$) above 20 GS/s.

---

## Author Affiliations & Manuscript Info

- **Manuscript history:** Received April 27, 2014; revised August 22, 2014 and September 22, 2014; accepted September 24, 2014; published November 10, 2014; current version November 20, 2014. Approved by Guest Editor Lucien J. Breems. Supported by C2S2 Focus Center (FCRP/SRC).
- **Vanessa H.-C. Chen:** Was with ECE, Carnegie Mellon University, Pittsburgh, PA, USA; now with Qualcomm, San Diego, CA, USA (`vanessachen@alumni.cmu.edu`).
- **Lawrence Pileggi:** ECE, Carnegie Mellon University, Pittsburgh, PA, USA (`pileggi@cmu.edu`).
- **Acknowledgments:** R. Carley, J. Weldon, J. Paramesh, E. Chen (CMU); J.-O. Plouchart (IBM); C.-C. Lee (Realtek Semiconductor).

---

## References

1. M. Harwood et al., "A 12.5 Gb/s SerDes in 65 nm CMOS using a baud-rate ADC with digital receiver equalization and clock recovery," in *IEEE ISSCC Dig. Tech. Papers*, 2007, pp. 436–437.
2. O. E. Agazzi et al., "A 90 nm CMOS DSP MLSD transceiver with integrated AFE for electronic dispersion compensation of multimode optical fibers at 10 Gb/s," *IEEE J. Solid-State Circuits*, vol. 43, no. 12, pp. 2939–2957, Dec. 2008.
3. J. Cao et al., "A 500 mW ADC-based CMOS AFE with digital calibration for 10 Gb/s serial links over KR-backplane and multimode fiber," *IEEE J. Solid-State Circuits*, vol. 45, no. 6, pp. 1172–1185, Jun. 2010.
4. A. Varzaghani et al., "A 10.3-GS/s, 6-Bit Flash ADC for 10G Ethernet Applications," *IEEE J. Solid-State Circuits*, vol. 48, no. 12, pp. 3038–3048, Dec. 2013.
5. K. Poulton et al., "A 20 GS/s 8b ADC with a 1 MB memory in 0.18 μm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2003, pp. 318–319.
6. P. Schvan et al., "A 24 GS/s 6b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2008, pp. 544–545.
7. Y. M. Greshishchev et al., "A 40 GS/s 6b ADC in 65 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2010, pp. 390–391.
8. I. Dedic, "56 Gs/s ADC: Enabling 100 GbE," in *Proc. Opt. Fiber Commun. Conf.*, 2010, pp. 1–3.
9. P. Bower and I. Dedic, "High speed converters and DSP for 100G and beyond," *Optical Fiber Technology*, vol. 17, no. 5, pp. 464–471, Oct. 2011.
10. E. Janssen et al., "An 11b 3.6 GS/s Time-Interleaved SAR ADC in 65 nm," in *IEEE ISSCC Dig. Tech. Papers*, 2013, pp. 464–465.
11. B. Setterberg et al., "A 14b 2.5 GS/s 8-way-interleaved pipelined ADC with background calibration and digital dynamic linearity correction," in *IEEE ISSCC Dig. Tech. Papers*, 2013, pp. 466–467.
12. M. El-Chammas and B. Murmann, "A 12 GS/s 81-mW 5-bit time-interleaved flash ADC with background timing skew calibration," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 838–847, Apr. 2011.
13. C.-C. Huang, C.-Y. Wang, and J.-T. Wu, "A CMOS 6-bit 16-GS/s time-interleaved ADC using digital background calibration techniques," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 848–858, Apr. 2011.
14. M. J. M. Pelgrom, A. C. J. Duinmaijer, and A. P. G. Welbers, "Matching properties of MOS transistors," *IEEE J. Solid-State Circuits*, vol. 24, no. 5, pp. 1433–1439, Oct. 1989.
15. M. P. Flynn, C. Donovan, and L. Sattler, "Digital calibration incorporating redundancy of flash ADCs," *IEEE Trans. Circuits Syst. II*, vol. 50, no. 5, pp. 205–213, May 2003.
16. G. Keskin, J. Proesel, J.-O. Plouchart, and L. Pileggi, "Exploiting combinatorial redundancy for offset calibration in flash ADCs," *IEEE J. Solid-State Circuits*, vol. 46, no. 8, pp. 1904–1918, Aug. 2011.
17. G. Van der Plas, S. Decoutere, and S. Donnay, "A 0.16 pJ/conversion-step 2.5 mW 1.25 GS/s 4b ADC in a 90 nm digital CMOS process," in *IEEE ISSCC Dig. Tech. Papers*, 2006, pp. 566–567.
18. A. Nikoozadeh and B. Murmann, "An analysis of latch comparator offset due to load capacitor mismatch," *IEEE Trans. Circuits Syst. II*, vol. 53, no. 12, pp. 1398–1402, Dec. 2006.
19. V. H.-C. Chen and L. Pileggi, "An 8.5 mW 5 GS/s 6b Flash ADC with dynamic offset calibration in 32 nm CMOS SOI," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2013, pp. 264–265.
20. V. H.-C. Chen and L. Pileggi, "A 69.5 mW 20 GS/s 6b time-interleaved ADC with embedded time-to-digital calibration in 32 nm CMOS SOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 380–381.
21. S. Weaver, B. Hershberg, and U.-K. Moon, "Digitally synthesized stochastic flash ADC using only standard digital cells," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2011, pp. 266–267.
22. E. Alpman, H. Lakdawala, L. R. Carley, and K. Soumyanath, "A 1.1 V 50 mW 2.5 GS/s 7b time-interleaved C-2C SAR ADC in 45 nm LP digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, 2009, pp. 76–77.
23. D. Crivelli et al., "A 40 nm CMOS Single-Chip 50 Gb/s DP-QPSK/BPSK Transceiver With Electronic Dispersion Compensation for Coherent Optical Channels," in *IEEE ISSCC Dig. Tech. Papers*, 2012, pp. 328–329.
24. L. Kull et al., "A 35 mW 8b 8.8 GS/s SAR ADC with Low-Power Capacitive Reference Buffers in 32 nm Digital SOI CMOS," in *Symp. VLSI Circuits Dig. Tech. Papers*, 2013, pp. 260–261.
25. L. Kull et al., "A 90 GS/s 8b 667 mW 64 Interleaved SAR ADC in 32 nm Digital SOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 378–379.
26. S. L. Tual, P. N. Singh, C. Curis, and P. Dautriche, "A 20 GHz-BW 6b 10 GS/s 32 mW Time-Interleaved SAR ADC with Master T&H in 28 nm UTBB FDSOI," in *IEEE ISSCC Dig. Tech. Papers*, 2014, pp. 382–383.
27. B. Murmann, "ADC Performance Survey 1997–2014," [Online]. Available: http://www.stanford.edu/~murmann/adcsurvey.html
