# A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS

**Authors:** Dušan Stepanović, Member, IEEE, and Borivoje Nikolić, Senior Member, IEEE  
**Publication:** *IEEE Journal of Solid-State Circuits*, Vol. 48, No. 4, April 2013, pp. 971–982  
**DOI:** [10.1109/JSSC.2013.2239005](https://doi.org/10.1109/JSSC.2013.2239005)  
**Links:** [paper.pdf](./paper.pdf) | [analysis.md](./analysis.md) | [complexity.md](./complexity.md) | [rating.md](./rating.md)

---

## Abstract (Summary)

- Presents a 24-way time-interleaved (TI) successive-approximation-register (SAR) ADC in 65 nm CMOS operating at 2.8 GS/s with 8.1 peak ENOB.
- Capacitive DAC (CDAC) unit elements are scaled down to thermal-noise limits rather than matching limits, yielding a 50 aF LSB capacitance to minimize power and area.
- An on-chip digital background calibration engine corrects per-channel capacitor mismatches as well as inter-channel offset, gain, and timing mismatches.
- Measured at 2.8 GS/s from a 1.2 V supply with a $1.8\text{ V}_{\text{pp-diff}}$ input, the prototype consumes 44.6 mW, achieves 50.9 dB peak SNDR, maintains $>48.2\text{ dB}$ SNDR across the first Nyquist zone (1.5 GHz ERBW), occupies $1.03 \times 1.66\text{ mm}^2$ (including pads and test memory), and achieves a Nyquist FoM of 76 fJ/conversion-step (78 fJ/conversion-step using minimum Nyquist ENOB in Table I text).

---

## I. Introduction

- Emerging applications such as direct-sampling TV receivers [1] and 60 GHz wireless local/personal-area communications [2] require ADCs with sampling rates $>2.5\text{ GS/s}$ and $\sim 8$ effective bits.
- Prior $>2.5\text{ GS/s}$ ADCs (e.g., [1], [3]) exhibit much lower energy efficiency than 100 MHz-class ADCs [4]–[8].
- Time-interleaving [9] enables multi-GS/s operation [10]–[14] and improves efficiency over flash/folding-interpolating ADCs [3], [15].
  - [16] interleaved 16 two-step SAR ADCs (7.7 ENOB at 1.35 GS/s, 175 mW), requiring per-channel T/H buffers and residue amplifiers.
  - [1] interleaved 64 SAR ADCs (8+ ENOB at 2.6 GS/s), but input resampling/buffering and large area resulted in 480 mW total power.
- This work interleaves 24 charge-redistribution SAR channels without front-end buffering/resampling, using aggressive capacitor downsizing (50 aF LSB) plus low-overhead digital background calibration for capacitor, offset, gain, and timing mismatches.

---

## II. Energy Efficiency of Time-Interleaved SAR ADCs

![Figure 1](./figures/figure_01.png)

*Figure 1: Energy per conversion ($P/f_s$) versus sampling frequency for a single-channel and a time-interleaved ADC.*

- Interleaving $M$ channels scales effective sampling rate by $M$, adding overhead from multi-phase clock generation/distribution, input/reference distribution, and mismatch calibration [17].
- Sub-100 nm SAR ADCs with switched-capacitor CDACs are highly efficient below 200 MHz and 8–12 bits [5]–[8].
- Scaling CDAC capacitors down to the thermal-noise floor pushes the smallest capacitor below 1 fF, where random process variation and systematic layout mismatch limit linearity.
- Prior small-cap solutions—split/C-2C arrays [7], [18] (sensitive to parasitics, higher total $C$ for thermal noise) and careful layout at 1.5 fF unit cap [19]—do not scale easily below 1 fF.
- Prior LMS background calibration [20] used a sub-radix-2 SAR array calibrated against an accurate algorithmic reference ADC, doubling design effort. This work replaces the accurate reference ADC with an identical copy of the TI SAR channel using two conversion modes.
- For timing mismatch, common front-end samplers incur buffer power/noise penalties; digital fractional-delay filters [21] are power/area heavy; analog edge-tuning methods using FFT/calibration DACs [11], [13] or 1-bit correlation [22] either add complex digital hardware or depend heavily on input statistics. This work estimates the input derivative via an RC-mismatched auxiliary channel and tunes sampling clock edges via mixed-signal LMS.

---

## III. Architecture

![Figure 2](./figures/figure_02.png)

*Figure 2: High-level block diagram of the proposed time-interleaved ADC architecture, outlining analog and digital sections.*

- The system comprises $M = 24$ parallel TI SAR channels, two identical calibration reference channels ($\text{SAR0}$ and $\text{SARt}$), and a digital LMS calibration engine.
- TI channels sample at $f_s / M$; reference channels sample at $f_s / (M + 1)$, so every 24 consecutive reference samples align with 24 different TI channels.
- Control signal `sw` selects between direct and reverse switching modes: a PRNG randomizes `sw` in $\text{SAR0}$ and $\text{SARt}$, while TI channels operate in a fixed mode.
- A series poly resistor $\Delta R$ precedes $\text{SARt}$ for input derivative estimation.

![Figure 3](./figures/figure_03.png)

*Figure 3: Simplified schematic of the analog part of a SAR ADC channel.*

- Each channel's analog core (fully differential in silicon) uses an $N = 11$-bit CDAC with nominal radix 1.85, a comparator, SAR logic, and switches, outputting raw bits $d_{N-1}, \dots, d_0$.

![Figure 4](./figures/figure_04.png)

*Figure 4: Digital part of a SAR ADC channel.*

- Each channel's digital backend ($\text{SAR}x\text{\_D}$) computes the calibrated output as a weighted sum of raw bits plus an offset term $V_{osd}$:

$$D_{\text{out}} = \sum_{i=0}^{N-1} C_{d,i} d_i + V_{osd} \tag{1}$$

- Linearity calibration updates $C_{d,i}$ and $V_{osd}$ purely digitally; timing calibration tunes clock-edge delay cells $\Delta t_0 \dots \Delta t_M$ via mixed-signal feedback ($\Delta t_0$ tuning in $\text{SAR0}$ doubles the tuning range; $\text{SARt}$ tuning is optional).

---

## IV. Linearity Calibration

### A. Direct and Reverse Switching

![Figure 5](./figures/figure_05.png)

*Figure 5: Illustration of direct and reverse switching in a SAR ADC for (a)–(c) direct switching and (d)–(f) reverse switching.*

- After sampling onto all capacitors, **direct switching (DS)** connects $C_{N-1}$ to $V_{rp}$ and all other capacitors to $V_{rn}$ for MSB resolution; **reverse switching (RS)** connects $C_{N-1}$ to $V_{rn}$ and all others to $V_{rp}$.
- Subsequent bit-testing steps invert this initial bias symmetrically, and resolved bits connect each tested capacitor to $V_{rp}$ (for `'1'`) or $V_{rn}$ (for `'0'`).

![Figure 6](./figures/figure_06.png)

*Figure 6: Transfer characteristic of direct and reverse switching in a 6-bit radix-1.8 SAR ADC.*

- Because RS of $V_{\text{in}}$ is equivalent to DS of $V_{rp} - V_{\text{in}}$ with one's-complement bit inversion, the DS and RS transfer curves are $180^\circ$ rotations of each other around mid-scale.
- They coincide only when the digital weights match the true radix-2-equivalent capacitor ratios, enabling error-driven LMS calibration without a high-accuracy reference ADC.

### B. Algorithm

- Comparing $\text{SAR0}$ against the $k$-th TI channel ($k = 1, \dots, 24$) yields the error:

$$e = D_{\text{out}}^0 - D_{\text{out}}^k = \sum_{i=0}^{N-1} C_{di}^0 d_i^0 - \sum_{i=0}^{N-1} C_{di}^k d_i^k - V_{osd}^k, \quad k = 1, 2, \dots, 24 \tag{2}$$

- Applying LMS updates to the weights (stored with 4 fractional bits; $\mu$ chosen as a power of two to replace multipliers with shifts/ANDs):

$$C_{di, j+1}^0 = C_{di, j}^0 - 2\mu e d_i^0 \tag{3}$$

$$C_{di, j+1}^k = C_{di, j}^k + 2\mu e d_i^k \tag{4}$$

$$V_{osd, j+1}^k = V_{osd, j}^k + 2\mu e \tag{5}$$

- Channel offsets are calibrated relative to $\text{SAR0}$, so overall ADC DC offset equals $\text{SAR0}$'s offset.

### C. Limitations of the Algorithm

- The input must be sufficiently "busy" (diverse amplitudes) during calibration: (2) has $2N + 1$ unknowns, requiring at least $2N + 1$ distinct input values and a full-rank ($2N + 1$) observation matrix for unique convergence.

---

## V. Timing Calibration

### A. Basic Idea

![Figure 7](./figures/figure_07.png)

*Figure 7: Graphical illustration of the sampling error due to a timing mismatch, $\Delta t$.*

- Timing error $\Delta t$ produces a sampling error $e \approx -D \Delta t$, where $D$ is the input derivative at the nominal sampling instant, yielding the LMS update:

$$\Delta t_{i+1} = \Delta t_i + 2\mu e D$$

### B. Derivative Estimation

![Figure 8](./figures/figure_08.png)

*Figure 8: Derivative estimation (a) concept and (b) implementation block diagram.*

- $\text{SARt}$ samples simultaneously with $\text{SAR0}$ through an added poly resistor $\Delta R \approx 220\ \Omega$ (halving $\text{SARt}$'s front-end bandwidth).
- The differential transfer function between the two RC networks is:

$$D(s) = \frac{s C \Delta R}{(1 + sCR)(1 + sC(R + \Delta R))}$$

- The zero at DC provides a derivative estimate $D$ upon digital subtraction of $\text{SAR0}$ and $\text{SARt}$ outputs, without requiring precise knowledge of $\Delta R$.

### C. Practical Implementation

![Figure 9](./figures/figure_09.png)

*Figure 9: Block diagram of a practical implementation of timing calibration.*

- Replacing $e$ and $D$ with their signs ($\text{sgn}(e) \cdot \text{sgn}(D)$) eliminates hardware multipliers and removes input-frequency amplitude dependence from the loop.
- A dead zone $\delta$ around zero on $D$ disables updates at low input frequencies (where residual nonlinearities could corrupt $\text{sgn}(D)$ and timing skew is benign).
- Behavioral simulations confirm simultaneous convergence of timing and linearity calibration.

### D. Algorithm Limitations

- Calibration is active only when $|D| > \delta$. For a sinusoid of amplitude $A$ and frequency $\omega$, this requires:

$$A > \delta \frac{\sqrt{(1 + (\omega C R)^2)(1 + (\omega C (R + \Delta R))^2)}}{\omega C \Delta R} \tag{6}$$

- When not satisfied by the ambient signal, foreground training can be used.

---

## VI. Circuit Implementation

### A. Single SAR ADC Channel

![Figure 10](./figures/figure_10.png)

*Figure 10: Comparator schematic.*

- Uses a clocked sense-amplifier latch [23] ($M_1$–$M_2$ input pair, $M_3$–$M_6$ cross-coupled inverters, tail $M_{\text{clk}}$, reset switches $M_{r1}$–$M_{r6}$).

![Figure 11](./figures/figure_11.png)

*Figure 11: Layout illustration of a differential capacitive DAC.*

- CDAC capacitors are parallel-plate M4–M5 structures down to 50 aF (standard PDK devices, no custom 3D modeling), allowing signal/driver routing underneath with minimal ratio disturbance.
- Total thermal noise is budgeted to $\sim 56\text{ dB}$ SNR (9 ENOB), split equally between $kT/C$ sampling noise ($\sim 60\text{ dB}$) and comparator noise ($v_{nc} \approx 0.4\text{ mV}_{\text{rms}}$, $\sim 59\text{ dB}$), with $C_p \approx C_{\text{DAC}} = 50\text{ fF}$ and $2\text{ V}_{\text{pp-diff}}$ full scale:

$$\text{SNR} = \frac{P_{\text{sig}}}{2\gamma \frac{kT}{C_{\text{DAC}}}\left(1 + \frac{C_p}{C_{\text{DAC}}}\right) + v_{nc}^2 \left(1 + \frac{C_p}{C_{\text{DAC}}}\right)^2} \tag{7}$$

- DAC switches settle in $\sim 7\tau$; two on-chip 0.8 nF MOS decoupling capacitors serve even/odd channels' positive reference, with shared ground as negative reference.

![Figure 12](./figures/figure_12.png)

*Figure 12: Schematic of the top-plate bootstrapped switch.*

- Top-plate sampling uses a modified bootstrapped switch [24] with CMOS turn-on switches ($M_5$–$M_6$, $M_7$–$M_8$), $V_{dd}$-tied bodies on $M_1$–$M_3$ (lowering $V_{th}$ and limiting terminal stress to $\le V_{dd}$), and $M_{13}$ precharging $M_0$'s gate to $V_{dd} - V_{th}$.
- SAR logic and DAC drivers use manually placed standard CMOS cells.

### B. Clock Generation

![Figure 13](./figures/figure_13.png)

*Figure 13: Clock signals with timing diagrams.*

- Two dummy channels accompany each reference channel ($\text{SAR0}$ and $\text{SARt}$) to maintain constant input impedance across all sampling phases.
- Bottom-plate clocks fall before top-plate switches close; top-plate phases $\phi_1 \dots \phi_M$ come from a circular shift register, while reference phases $\phi_r, \phi_{d1}, \phi_{d2}$ use flip-flops on the same master clock.

![Figure 14](./figures/figure_14.png)

*Figure 14: Generation of bottom-plate sampling clocks.*

- Differential sinusoidal master clock is AC-coupled into a shared low-$V_{th}$ inverter first stage (self-biased via $R_{\text{BIAS}}$) and routed on thick M7 wires to per-channel CMOS gating switches and low-$V_{th}$ second-stage buffers (with $R_{\text{BIG}}$ holding switches closed during conversion).

![Figure 15](./figures/figure_15.png)

*Figure 15: Implementation of clock tuning.*

- Fine delay tuning ($C_{\text{D2T}}$) uses 31 thermometer-coded MOS capacitors (5-bit control), giving $\Delta t_{\text{step}} = 300\text{ fs}$ and $\pm 4.8\text{ ps}$ range.
- Residual rms timing mismatch is $\Delta t_{\text{step}} / \sqrt{6}$, limiting SNDR at 1.4 GHz to $\sim 59\text{ dB}$.

### C. Calibration Logic

- Synthesized and P&R'd in Verilog ($0.23\text{ mm} \times 0.76\text{ mm}$, $\sim 10\text{ mW}$ estimated power):
  1. Always-on weighted-sum datapath.
  2. LMS update engine (can be gated after convergence, run periodically, or run continuously with busy inputs).

---

## VII. Experimental Results

![Figure 16](./figures/figure_16.png)

*Figure 16: Die photo.*

- Fabricated in ST 65 nm 7M1P CMOS; total die area $1.03 \times 1.66\text{ mm}^2$ (with pads and 14k $\times$ 11-bit on-chip capture memory); analog core area $0.4 \times 0.45\text{ mm}^2$ ($0.18\text{ mm}^2$).
- Default test conditions: $f_s = 2.8\text{ GS/s}$, $V_{dd} = 1.2\text{ V}$, $1.8\text{ V}_{\text{pp-diff}}$ input, room temperature; calibrated with a $\sim 900\text{ MHz}$, $2.2\text{ V}_{\text{pp-diff}}$ tone and frozen coefficients for frequency sweeps.

![Figure 17](./figures/figure_17.png)

*Figure 17: Spectrum before and after calibration for $f_{\text{in}} = 1379.56\text{ MHz}$ (before: SNDR = 31.6 dB, SFDR = 39.2 dB; after: SNDR = 49.7 dB, SFDR = 59 dB).*

- Calibration improves both SNDR and SFDR by $>19\text{ dB}$ near Nyquist.

![Figure 18](./figures/figure_18.png)

*Figure 18: Radix values on four different chips.*

![Figure 19](./figures/figure_19.png)

*Figure 19: Offset values on four different chips.*

![Figure 20](./figures/figure_20.png)

*Figure 20: Timing mismatches on four different chips.*

- Extracted uncalibrated limits across four chips: capacitor mismatch $\sim 6\text{ ENOB}$ (dominated by systematic layout mismatch), offset mismatch $\sigma = 14\text{ mV}$ ($\sim 5.2\text{ ENOB}$), timing mismatch $\sigma = 0.69\text{ ps}$ ($\sim 7\text{ ENOB}$).

![Figure 21](./figures/figure_21.png)

*Figure 21: Performance plots versus input frequency ($f_s = 2.8\text{ GHz}$, $V_{dd} = 1.2\text{ V}$).*

- Achieves 50.9 dB peak SNDR at low $f_{\text{in}}$, $>48.2\text{ dB}$ SNDR up to Nyquist (1.4 GHz), 1.5 GHz ERBW, and $>55\text{ dB}$ SFDR up to 2 GHz.
- Fitted rms jitter is 320 fs across most frequencies, dropping to 110 fs near $k f_s / 2$ due to reduced digital activity in each half-ADC (clock source jitter $<40\text{ fs}_{\text{rms}}$).

![Figure 22](./figures/figure_22.png)

*Figure 22: SNDR versus input frequency for sampling frequencies of 1 GHz, 2 GHz, 2.8 GHz and 3 GHz.*

![Figure 23](./figures/figure_23.png)

*Figure 23: SNDR versus input signal level for three input frequencies.*

- Lower $f_s$ yields slightly higher low-frequency SNDR but faster high-frequency roll-off due to bootstrap switch charge leakage; at $\ge 3\text{ GHz}$, DAC settling and switch speed dominate.
- Amplitude sweep shows SNDR leveling off above $\sim 3/4$ full scale due to top-plate switch distortion before channel saturation.

![Figure 24](./figures/figure_24.png)

*Figure 24: Power consumption breakdown at $f_s = 2.8\text{ GHz}$, $V_{dd} = 1.2\text{ V}$.*

- Total power at 2.8 GS/s with calibration running is 44.6 mW ($E_c = P/f_s = 16\text{ pJ}$): SAR Logic 43%, Calibration 23%, Clock 19%, Input & Comparators 12%, References 3%.
- FoM is 56 fJ/conv-step (low-frequency ENOB) and 76–78 fJ/conv-step (minimum first-Nyquist ENOB: abstract reports 76 fJ/conv-step; Section VII text reports 78 fJ/conv-step).

![Table I](./tables/table_I.png)

### Table I: Performance Summary

| Parameter | Value |
|---|---|
| Sampling rate | 2.8 GS/s |
| Resolution | 11b (10b with $<0.5\text{ dB}$ SNDR loss) |
| Peak SNDR | 50.9 dB |
| SNDR | $>48\text{ dB}$ (up to 1.5 GHz) |
| SFDR | $>55\text{ dB}$ (up to 2 GHz) |
| ERBW | 1.5 GHz |
| Input Bandwidth | $>3\text{ GHz}$ |
| Input | $1.8\text{ V}_{\text{pp-diff}}$ |
| Chip area | $1.7\text{ mm}^2$ |
| Analog core area | $0.18\text{ mm}^2$ |
| Technology | ST 65nm CMOS |
| Supply voltage | 1.2 V |
| Power | 44.6 mW |

![Figure 25](./figures/figure_25.png)

*Figure 25: Energy per conversion for all ADCs with $f_s > 1\text{ GHz}$ published at ISSCC and VLSI conferences from 1997 to 2012.*

---

## VIII. Conclusions

- Demonstrated a 2.8 GS/s, 44.6 mW 24-way TI SAR ADC in 65 nm CMOS with 8.1 peak ENOB, 1.5 GHz ERBW, and $<78\text{ fJ/conv-step}$ across the first Nyquist zone.
- Thermal-noise-limited CDAC scaling (50 aF LSB) combined with low-overhead digital background calibration for capacitor, offset, gain, and timing mismatches enables compact, high-efficiency wideband conversion for mm-wave baseband, direct-sampling TV, and digital spectrometer applications.

---

## Author Affiliations & Manuscript Info

- **Manuscript History:** Received August 28, 2012; revised November 21, 2012; accepted December 12, 2012; published online January 28, 2013; current version March 22, 2013. Approved by Guest Editor Vivek De.
- **Funding:** Supported in part by the Intel-Noyce fellowship and the C2S2 Focus Center (FCRP, Semiconductor Research Corporation). Chip fabrication donated by STMicroelectronics.
- **Authors:** Dušan Stepanović and Borivoje Nikolić were/are with the University of California, Berkeley, CA, USA, and Agilent Technologies, Santa Clara, CA, USA (Stepanović joined Agilent Technologies in 2012; Nikolić is Professor at UC Berkeley).

---

## References

1. K. Doris et al., "A 480 mW 2.6 GS/s 10 b time-interleaved ADC with 48.5 dB SNDR up to Nyquist in 65 nm CMOS," *IEEE J. Solid-State Circuits*, vol. 46, no. 12, pp. 2821–2833, Dec. 2011.
2. PHY/MAC draft standard, IEEE 802.11ad, 2010.
3. ADC10D1000/1500 Low Power, 10-bit, Dual 1.0/1.5 GSPS or Single 2.0/3.0 GSPS ADC. [Online]. Available: www.ti.com/products/adc10d1500
4. Y. Chai and J. T. Wu, "A 5.37 mW 10 b 200 MS/s dual-path pipelined ADC," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 462–463.
5. B. Verbruggen et al., "A 1.7 mW 11 b 250 MS/s 2 interleaved fully dynamic pipelined SAR ADC in 40 nm digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 466–467.
6. B. Malki et al., "A 70 dB DR 10 b 0–80 MS/s current-integrating SAR ADC with adaptive dynamic range," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 470–471.
7. M. Yoshioka et al., "A 10 b 50 MS/s 820 $\mu$W SAR ADC with on-chip digital calibration," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 384–385.
8. C. C. Liu et al., "A 10 b 100 MS/s 1.13 mW SAR ADC with binary-scaled error compensation," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 386–387.
9. W. Black and D. Hodges, "Time interleaved converter arrays," *IEEE J. Solid-State Circuits*, vol. SC-15, no. 6, pp. 1022–1029, Dec. 1980.
10. J. Corcoran et al., "A 1 GHz 6 b ADC system," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 1987, pp. 102–103.
11. K. Poulton et al., "A 20-Gsample/s 8 b ADC with 1-MByte memory in 0.18-$\mu$m CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2003, pp. 318–319.
12. P. Schvan et al., "A 24 GS/s 6 b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2008, pp. 390–391.
13. D. Greshishchev et al., "A 40 GS/s 6 b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 390–391.
14. D. Crivelli et al., "A 40 nm CMOS single-chip 50 Gb/s DP-QPSK/BPSK transceiver with electronic dispersion compensation for coherent optical channels," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 328–329.
15. 8-Bit, 2.2 Gsps ADC with Track/Hold Amplifier and 1:4 Demultiplexed LVDS Outputs. [Online]. Available: www.maxim-ic.com/datasheet/index.mvp/id/5391
16. S. M. Louwsma et al., "A 1.35 GS/s, 10 b, 175 mW time-interleaved AD converter in 0.13 $\mu$m CMOS," *IEEE J. Solid-State Circuits*, vol. 43, no. 4, pp. 778–786, Apr. 2008.
17. C. Vogel, "The impact of combined channel mismatch effects in time-interleaved ADCs," *IEEE Trans. Instrum. Meas.*, vol. 54, no. 1, pp. 415–427, Feb. 2005.
18. E. Alpman et al., "A 1.1 V 50 mW 2.5 GS/s 7 b time-interleaved C-2C SAR ADC in 45 nm LP digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2009, pp. 76–77.
19. F. Kuttner, "A 1.2-V 10-b 20-Msample/s nonbinary successive approximation ADC in 0.13-$\mu$m CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2002, pp. 176–177.
20. W. Liu et al., "A 600 MS/s 30 mW 0.13 $\mu$m CMOS ADC array achieving over 60 dB SFDR with adaptive digital equalization," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2009, pp. 82–83.
21. S. Jamal et al., "A 10-b 120-Msample/s time-interleaved analog-to-digital converter with digital background calibration," *IEEE J. Solid-State Circuits*, vol. 37, no. 12, pp. 1618–1627, Dec. 2002.
22. M. El-Chammas and B. Murmann, "A 12-GS/s 81-mW 5-bit time-interleaved flash ADC with background timing skew calibration," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 838–847, Apr. 2011.
23. P. Nuzzo et al., "Noise analysis of regenerative comparators for reconfigurable ADC architectures," *IEEE Trans. Circuits Syst. I: Reg. Papers*, vol. 55, no. 6, pp. 1441–1454, Jul. 2008.
24. A. Abo and P. Gray, "A 1.5-V, 10-bit, 14.3-MS/s CMOS pipeline analog-to-digital converter," *IEEE J. Solid-State Circuits*, vol. 34, no. 5, pp. 599–606, May 1999.
25. B. Murmann, ADC Performance Survey 1997–2012 Stanford Univ. [Online]. Available: http://www.stanford.edu/~murmann/adc-survey.html
