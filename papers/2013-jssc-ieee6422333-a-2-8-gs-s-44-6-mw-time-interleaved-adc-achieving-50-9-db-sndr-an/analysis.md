# A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Dušan Stepanović, Borivoje Nikolić |
| Affiliations | University of California, Berkeley, CA, USA; Agilent Technologies, Santa Clara, CA, USA |
| Venue | IEEE Journal of Solid-State Circuits (JSSC) |
| Venue type | journal |
| Year | 2013 |
| Volume / issue / pages | Vol. 48, No. 4, pp. 971–982 |
| Paper DOI | https://doi.org/10.1109/JSSC.2013.2239005 |
| arXiv | N/A |
| URL | https://ieeexplore.ieee.org/document/6422333 |
| Keywords | A/D, ADC, background, calibration, CMOS, converters, linearity, SAR, time-interleaved, timing |
| Open access | No (IEEE subscription / licensed) |

**PDF:** [paper.pdf](./paper.pdf)  
**Bundle:** [paper.md](./paper.md) | [complexity.md](./complexity.md) | [rating.md](./rating.md)

## TL;DR

- **Problem:** Multi-GS/s ADCs ($\ge 2.5\text{ GS/s}$, $\sim 8$ ENOB) suffer from high power overhead when using front-end T/H buffers/resamplers, while scaling SAR CDAC capacitors to thermal-noise limits ($<1\text{ fF}$) causes severe capacitor mismatch and inter-channel skew degrades wideband SNDR.
- **Method:** A 24-way time-interleaved (TI) 11-bit sub-radix-1.85 SAR ADC in 65 nm CMOS scales the CDAC LSB capacitor to 50 aF ($C_{\text{DAC}} = 50\text{ fF}$) and removes front-end buffering, relying on two identical calibration channels ($\text{SAR0}$, $\text{SARt}$) with PRNG-randomized direct/reverse switching and an RC-mismatched derivative estimator ($\Delta R \approx 220\ \Omega$) for digital background LMS calibration of capacitor, offset, gain, and timing mismatches.
- **Main result:** At 2.8 GS/s and 1.2 V supply, the prototype consumes 44.6 mW, achieves 50.9 dB peak SNDR (8.1 ENOB), $>48.2\text{ dB}$ SNDR across the entire first Nyquist zone (1.5 GHz ERBW), $>55\text{ dB}$ SFDR up to 2 GHz, and a Nyquist FoM of 76 fJ/conv-step (78 fJ/conv-step from minimum Nyquist ENOB in Section VII), in $0.18\text{ mm}^2$ analog core area ($1.7\text{ mm}^2$ total die).
- **Why it matters:** Demonstrates that thermal-noise-limited sub-100 aF CDACs paired with multiplier-free sign/shift LMS background calibration can push TI-SAR energy efficiency below 80 fJ/conv-step at multi-GS/s rates without an accurate algorithmic reference ADC or power-hungry front-end sampler.

## Problem statement

Direct-sampling TV receivers and 60 GHz wireless baseband links require ADCs operating above 2.5 GS/s with $\sim 8$ effective bits of resolution. Existing multi-GS/s flash, folding-interpolating, or buffered time-interleaved SAR ADCs (e.g., [1], [3], [16]) consume hundreds of milliwatts because of front-end track-and-hold (T/H) buffers, resampling networks, and large capacitive loads.

To approach the energy efficiency of 100 MHz-class SAR ADCs, each interleaved SAR channel must shrink its capacitive DAC (CDAC) down to the thermal-noise limit ($C_{\text{LSB}} < 1\text{ fF}$), and the architecture must eliminate the common front-end sampler. However, sub-1 fF capacitors exhibit severe systematic and random mismatch (limiting uncalibrated linearity to $\sim 6\text{ ENOB}$), and removing the front-end sampler exposes the 24-channel array to inter-channel offset, gain, and sampling-clock timing skew.

## Motivation

At 2.8 GS/s and 8–9 ENOB, thermal noise allows a total single-channel DAC capacitance of only $\sim 50\text{ fF}$ (50 aF LSB for an 11-bit sub-radix-1.85 array). Designing custom 3D-modeled capacitors or split/C-2C arrays to maintain 10-bit matching at this scale either fails due to routing parasitics or increases total capacitance and power. Meanwhile, prior background calibration using an accurate algorithmic reference ADC [20] doubles the analog design effort, and prior timing-skew estimators using FFTs [11], [13], fractional-delay filters [21], or 1-bit correlation [22] add excessive digital hardware or input-statistics sensitivity. A unified, low-overhead background calibration scheme that uses identical SAR channels for both linearity and timing calibration unlocks compact, thermal-noise-limited TI-SAR arrays.

## Prior art

- **Buffered/resampled TI-SAR and flash ADCs:** Doris et al. [1] interleaved 64 SAR channels at 2.6 GS/s (48.5 dB SNDR up to Nyquist) but consumed 480 mW due to input resampling and buffering. Louwsma et al. [16] interleaved 16 two-step SAR channels at 1.35 GS/s (7.7 ENOB, 175 mW) with per-channel T/H buffers and residue amplifiers. Commercial flash/folding ADCs [3], [15] also lag in energy efficiency.
- **Small-capacitor CDACs:** Split-capacitor and C-2C arrays [7], [18] reduce capacitor spread but suffer from parasitic sensitivity and higher total capacitance for a given $kT/C$ noise floor. Careful layout at 1.5 fF unit capacitance [19] does not easily extend to 50 aF.
- **Background linearity calibration:** Liu et al. [20] used a sub-radix-2 SAR array calibrated via LMS against an accurate algorithmic reference ADC, requiring two distinct ADC designs.
- **Timing skew calibration:** Jamal et al. [21] used high-power digital fractional-delay filters. Poulton et al. [11] and Greshishchev et al. [13] used FFT processing and calibration DACs. El-Chammas and Murmann [22] used an auxiliary 1-bit ADC to maximize correlation with TI channels, which depends strongly on input statistics.

## Category of work

Primary: `ti-adc`  
Secondary: `calibration-algorithm`  
Note: 24-way 2.8 GS/s 65 nm CMOS time-interleaved sub-radix-1.85 SAR ADC with 50 aF LSB CDAC and digital background LMS calibration for capacitor, offset, gain, and timing mismatches.

## Method / approach

- **24-Way TI-SAR Architecture with Dual Reference Channels:**
  - $M = 24$ identical TI SAR channels sample at $f_s / 24$; two identical auxiliary channels ($\text{SAR0}$ and $\text{SARt}$) sample at $f_s / 25$, cycling alignment across all 24 TI channels every 24 reference samples.
  - Each reference channel is accompanied by two dummy channels (Fig. 13) to keep input impedance constant across all sampling phases.
  - Each channel uses an $N = 11$-bit fully differential CDAC with nominal radix 1.85 ($C_{\text{DAC}} = 50\text{ fF}$, $C_{\text{LSB}} = 50\text{ aF}$ using M4–M5 parallel-plate PDK capacitors), a clocked sense-amplifier comparator [23], and a modified top-plate bootstrapped switch [24] with $V_{dd}$-tied bodies on $M_1$–$M_3$ and gate precharge $M_{13}$.
  - Digital output of channel $x$ is a weighted sum of raw bits plus offset:

$$D_{\text{out}} = \sum_{i=0}^{N-1} C_{d,i} d_i + V_{osd}$$

- **Direct/Reverse Switching Linearity Calibration (No Accurate Reference ADC):**
  - A PRNG randomly toggles `sw` in $\text{SAR0}$ between **direct switching (DS)** ($C_{N-1} \to V_{rp}$, others $\to V_{rn}$) and **reverse switching (RS)** ($C_{N-1} \to V_{rn}$, others $\to V_{rp}$), while TI channels stay in a fixed mode.
  - Because RS of $V_{\text{in}}$ equals DS of $V_{rp} - V_{\text{in}}$ with one's-complement bit inversion, the DS and RS transfer curves are $180^\circ$ rotations around mid-scale and overlap only when digital weights match the true radix-2-equivalent capacitor ratios.
  - LMS updates use power-of-two step size $\mu$ (shift + AND, no multipliers) and 4 fractional bits on $e = D_{\text{out}}^0 - D_{\text{out}}^k$:

$$C_{di, j+1}^0 = C_{di, j}^0 - 2\mu e d_i^0, \quad C_{di, j+1}^k = C_{di, j}^k + 2\mu e d_i^k, \quad V_{osd, j+1}^k = V_{osd, j}^k + 2\mu e$$

- **RC-Mismatched Derivative Timing Calibration:**
  - $\text{SARt}$ samples simultaneously with $\text{SAR0}$ through a series poly resistor $\Delta R \approx 220\ \Omega$, halving $\text{SARt}$'s front-end bandwidth and yielding $D(s) = sC\Delta R / ((1+sCR)(1+sC(R+\Delta R)))$.
  - Digital subtraction $D = D_{\text{out}}^0 - D_{\text{out}}^t$ estimates the input derivative.
  - Using $\text{sgn}(e) \cdot \text{sgn}(D)$ with a dead zone $\delta$ around zero on $D$ avoids hardware multipliers, removes frequency-dependent loop gain, and disables updates at low frequencies.
  - Mixed-signal feedback tunes 5-bit thermometer-coded MOS capacitor banks ($31$ units, $\Delta t_{\text{step}} = 300\text{ fs}$, $\pm 4.8\text{ ps}$ range) in the bottom-plate clock buffers (residual rms skew $\Delta t_{\text{step}}/\sqrt{6}$).

## Experimental setup

- **Technology & Die:** ST 65 nm 7M1P CMOS; $1.03 \times 1.66\text{ mm}^2$ total die (including pads and 14k $\times$ 11-bit on-chip capture memory); $0.4 \times 0.45\text{ mm}^2$ ($0.18\text{ mm}^2$) analog core; $0.23 \times 0.76\text{ mm}^2$ synthesized/P&R'd calibration logic ($\sim 10\text{ mW}$ estimated).
- **Test Conditions:** $f_s = 2.8\text{ GS/s}$ (also swept at 1, 2, 3 GHz), $V_{dd} = 1.2\text{ V}$, $1.8\text{ V}_{\text{pp-diff}}$ input, room temperature, clock source jitter $<40\text{ fs}_{\text{rms}}$.
- **Calibration Protocol:** Calibrated with a $\sim 900\text{ MHz}$, $2.2\text{ V}_{\text{pp-diff}}$ sinusoid; coefficients frozen during single-tone frequency sweeps (5 MHz to 3 GHz) to include bandwidth mismatch effects. Four chips characterized for mismatch statistics.

## Results summary

- **Calibration Gain:** At $f_{\text{in}} = 1379.56\text{ MHz}$, calibration improves SNDR from 31.6 dB to 49.7 dB and SFDR from 39.2 dB to 59 dB ($>19\text{ dB}$ gain on both).
- **Frequency & Amplitude Performance:** Peak low-frequency SNDR is 50.9 dB (8.1 ENOB); SNDR stays $>48.2\text{ dB}$ across the entire first Nyquist zone (1.4 GHz); ERBW is 1.5 GHz; SFDR stays $>55\text{ dB}$ up to 2 GHz; input bandwidth $>3\text{ GHz}$. Fitted rms jitter is 320 fs (110 fs near $k f_s/2$).
- **Power & FoM:** Total power at 2.8 GS/s with ongoing calibration is 44.6 mW ($E_c = 16\text{ pJ}$): SAR Logic 43%, Calibration 23%, Clock 19%, Input & Comparators 12%, References 3%. FoM is 56 fJ/conv-step (low-frequency ENOB) and 76 fJ/conv-step (abstract) / 78 fJ/conv-step (Section VII text, minimum first-Nyquist ENOB).
- **Uncalibrated Mismatch Limits (4 chips):** Capacitor mismatch $\sim 6\text{ ENOB}$ (systematic layout mismatch dominates), offset $\sigma = 14\text{ mV}$ ($\sim 5.2\text{ ENOB}$), timing skew $\sigma = 0.69\text{ ps}$ ($\sim 7\text{ ENOB}$).

## Contributions

- A 24-way time-interleaved 11-bit SAR ADC in 65 nm CMOS achieving 2.8 GS/s, 50.9 dB peak SNDR, 1.5 GHz ERBW, and 44.6 mW without front-end input buffering or resampling.
- Thermal-noise-limited CDAC sizing down to a 50 aF LSB using standard PDK M4–M5 parallel-plate capacitors without custom 3D modeling.
- A digital background linearity, offset, and gain calibration algorithm using an identical SAR reference channel with PRNG-controlled direct/reverse switching, eliminating the need for a separate accurate algorithmic reference ADC.
- A low-overhead mixed-signal background timing-skew calibration scheme using a second RC-mismatched reference channel ($\Delta R \approx 220\ \Omega$) for derivative estimation and sign-based LMS updates driving 300 fs-step MOS-capacitor delay cells.

## Innovations

- **Symmetric DS/RS Self-Calibration of Reference Channel:** *Analysis:* Using a single-bit PRNG to alternate direct and reverse switching on an identical SAR reference channel ($\text{SAR0}$) exploits the $180^\circ$ rotational symmetry of radix-$<2$ SAR transfer curves so that $\text{SAR0}$ self-linearizes while simultaneously serving as the reference for all 24 TI channels.
- **Passive-Resistor Bandwidth-Mismatch Derivative Estimator:** *Analysis:* Adding an uncalibrated poly resistor ($\Delta R \approx 220\ \Omega$) in series with $\text{SARt}$ creates a zero at DC in $D(s)$ between $\text{SAR0}$ and $\text{SARt}$ without analog differentiators, and using $\text{sgn}(e)\cdot\text{sgn}(D)$ with a dead zone $\delta$ removes amplitude/frequency sensitivity and hardware multipliers.

## Novelty assessment

| Field | Value |
|-------|-------|
| Novelty score | 4 / 5 |
| Closest priors | [20] Liu et al. (2009); [22] El-Chammas & Murmann (2011); [1] Doris et al. (2011) |
| Delta vs priors | Analysis: Eliminates the separate algorithmic reference ADC of [20] via DS/RS switching on an identical SAR channel, eliminates the input-statistics-dependent 1-bit correlation of [22] via an RC-mismatched derivative channel, and removes the 480 mW front-end T/H buffering of [1] via 50 aF LSB thermal-noise-limited CDACs. |
| Corpus peers used | none (run novelty_context.py after DOI resolution to check) |
| Confidence | high |

### Relative to cited references

- **vs [20] (Liu et al., ISSCC 2009):** [20] used LMS background calibration on a sub-radix-2 SAR array but required designing a separate accurate algorithmic reference ADC. This paper replaces that algorithmic ADC with an identical SAR channel ($\text{SAR0}$) using randomized direct/reverse switching.
- **vs [22] (El-Chammas & Murmann, JSSC 2011):** [22] used an auxiliary 1-bit ADC to maximize correlation for background timing skew calibration, which depends heavily on input signal statistics. This paper uses an RC-mismatched SAR channel ($\text{SARt}$) to estimate the input derivative directly and drives sign-LMS edge tuning.
- **vs [1] (Doris et al., JSSC 2011):** [1] achieved 2.6 GS/s and 48.5 dB Nyquist SNDR in 65 nm CMOS using 64 interleaved SAR channels with input resampling/buffering at 480 mW. This paper achieves 2.8 GS/s and $>48.2\text{ dB}$ Nyquist SNDR at 44.6 mW ($>10\times$ lower power) by removing front-end buffers and shrinking the CDAC LSB to 50 aF.

### Score rationale

Analysis: Strong architectural and algorithmic differentiation (4 / 5). While sub-radix-2 SAR LMS calibration [20], analog clock-edge tuning [22], and bootstrapped switches [24] existed, the combination of (1) DS/RS self-linearization on an identical SAR reference channel, (2) passive-$\Delta R$ derivative estimation for sign-LMS timing calibration, and (3) unbuffered 50 aF LSB CDACs yielding a $>10\times$ power reduction over [1] at comparable speed/resolution represents a clear structural advance that became a widely cited TI-SAR blueprint.

## Limitations and future work

- **Busy-Input & Amplitude/Frequency Conditions:** Linearity calibration requires at least $2N + 1$ distinct input values with a full-rank observation matrix; timing calibration requires $|D| > \delta$ (Eq. (6)), otherwise foreground training is needed.
- **PVT Sensitivity of Frozen Coefficients:** Comparator offsets (and to a lesser extent delay cells at high $f_{\text{in}}$) are sensitive to supply voltage and temperature shifts, requiring recalibration if $V_{dd}$ or $T$ changes significantly.
- **Reference Channel DC Offset:** Channel offsets are calibrated relative to $\text{SAR0}$, so overall ADC DC offset equals $\text{SAR0}$'s offset unless separately calibrated.
- **High-Frequency & Speed Limits:** At $\ge 3\text{ GHz}$ sampling, DAC settling errors and top-plate bootstrapped switch speed limit SNDR; at large amplitudes ($>3/4$ FS), top-plate switch distortion limits SNDR before channel saturation. Standard-cell SAR logic/drivers could be custom-designed for further power savings.

## Research opportunity

- *Analysis:* **Bandwidth-Mismatch Calibration:** Freezing coefficients at 900 MHz leaves frequency-dependent bandwidth mismatch between channels uncalibrated; extending $\text{SARt}$'s RC-difference concept or adding lightweight digital FIR mismatch equalization could push ERBW beyond 2 GHz.
- *Analysis:* **PVT-Resilient Continuous Foreground/Background Hybrid:** Since comparator offset dominates $V_{dd}/T$ drift, a low-duty-cycle background offset-only refresh (without requiring high-frequency busy inputs for timing) could maintain calibration across temperature swings at negligible power.
- *Analysis:* **Custom Dynamic SAR Logic:** SAR logic accounts for 43% of total power (19.2 mW) due to standard-cell implementation; migrating to custom dynamic logic in FinFET/FD-SOI nodes would substantially lower the 76–78 fJ/conv-step FoM.

## Pros and cons

### Pros

- Eliminates front-end T/H buffers and resampling, achieving 44.6 mW at 2.8 GS/s ($>10\times$ power reduction vs [1]).
- Eliminates the separate accurate reference ADC of [20] by using an identical SAR channel with DS/RS switching.
- Multiplier-free digital LMS implementation (powers of two, sign-sign updates, 4 fractional bits) keeps calibration area ($0.175\text{ mm}^2$) and power ($\sim 10\text{ mW}$) compact.
- Thorough silicon validation across 4 chips, including frequency sweeps (5 MHz–3 GHz), sampling-rate sweeps (1–3 GS/s), amplitude sweeps, and mismatch extraction.

### Cons

- Calibration requires a "busy" high-frequency input exceeding the timing dead zone $\delta$ (Eq. (6)) when running continuously in the background.
- Calibrating at a single frequency (~900 MHz) and freezing coefficients leaves channel bandwidth mismatch uncompensated at higher frequencies.
- Standard-cell SAR logic dominates the power budget (43%), and residual 300 fs clock-tuning quantization limits 1.4 GHz SNDR to $\sim 59\text{ dB}$.

## Benchmarks and tables

### Table I: Performance Summary

Source page 11.  
Data: [PNG](./tables/table_I.png)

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

## Figures

### Figure 1: Energy per conversion versus sampling frequency for a single-channel and a time-interleaved ADC

![Figure 1](./figures/figure_01.png)

*Page 2. Illustrates why interleaving $M$ channels scales $f_s$ to $M f_{\max}$ while adding interleaving overhead above the single-channel core energy.*

### Figure 2: High-level block diagram of the proposed time-interleaved ADC architecture

![Figure 2](./figures/figure_02.png)

*Page 3. Shows the $M=24$ TI SAR channels, $\text{SAR0}$ and $\text{SARt}$ (with $\Delta R$), PRNG `sw` control, delay cells $\Delta t_0 \dots \Delta t_M$, and digital timing/linearity LMS engines.*

### Figure 3: Simplified schematic of the analog part of a SAR ADC channel

![Figure 3](./figures/figure_03.png)

*Page 3. Single-ended representation of the $N=11$-bit radix-1.85 CDAC, comparator, SAR logic, and switches.*

### Figure 4: Digital part of a SAR ADC channel

![Figure 4](./figures/figure_04.png)

*Page 3. Weighted-sum reconstruction $D_{\text{out}} = \sum C_{d,i} d_i + V_{osd}$ in $\text{SAR}x\text{\_D}$.*

### Figure 5: Illustration of direct and reverse switching in a SAR ADC

![Figure 5](./figures/figure_05.png)

*Page 4. Compares bit-testing capacitor connections for direct switching (a)–(c) and reverse switching (d)–(f).*

### Figure 6: Transfer characteristic of direct and reverse switching in a 6-bit radix-1.8 SAR ADC

![Figure 6](./figures/figure_06.png)

*Page 4. Shows the $180^\circ$ rotational symmetry between DS and RS transfer curves around mid-scale.*

### Figure 7: Graphical illustration of the sampling error due to a timing mismatch

![Figure 7](./figures/figure_07.png)

*Page 5. Illustrates $e \approx -D\Delta t$ at nominal sampling instant $nT$ vs actual $nT + \Delta t$.*

### Figure 8: Derivative estimation concept and implementation block diagram

![Figure 8](./figures/figure_08.png)

*Page 5. (a) Two mismatched RC networks ($R$ vs $R+\Delta R$); (b) implementation using $\text{SAR0}$ and $\text{SARt}$ to form $D$.*

### Figure 9: Block diagram of a practical implementation of timing calibration

![Figure 9](./figures/figure_09.png)

*Page 6. Sign-based LMS loop ($\text{sgn}(e) \cdot \text{sgn}(D)$) with dead zone on $D$, step $\mu_{\Delta t}$, accumulator, and quantizer.*

### Figure 10: Comparator schematic

![Figure 10](./figures/figure_10.png)

*Page 6. Clocked sense-amplifier latch ($M_1$–$M_6$, tail $M_{\text{clk}}$, reset $M_{r1}$–$M_{r6}$).*

### Figure 11: Layout illustration of a differential capacitive DAC

![Figure 11](./figures/figure_11.png)

*Page 6. M4–M5 parallel-plate differential CDAC layout down to 50 aF LSB.*

### Figure 12: Schematic of the top-plate bootstrapped switch

![Figure 12](./figures/figure_12.png)

*Page 7. Modified bootstrapped switch with CMOS turn-on switches, $V_{dd}$-tied bodies on $M_1$–$M_3$, gate precharge $M_{13}$, and non-overlapping clock generator.*

### Figure 13: Clock signals with timing diagrams

![Figure 13](./figures/figure_13.png)

*Page 8. Sampling network with 24 TI channels, reference channel, and two dummy channels, plus top/bottom-plate clock timing.*

### Figure 14: Generation of bottom-plate sampling clocks

![Figure 14](./figures/figure_14.png)

*Page 8. AC-coupled differential sinusoidal clock input, shared low-$V_{th}$ first-stage buffer, per-channel gating, $C_{\text{D2T}}$ tuning, and second-stage inverters.*

### Figure 15: Implementation of clock tuning

![Figure 15](./figures/figure_15.png)

*Page 9. Bank of 31 thermometer-coded MOS capacitors providing 5-bit tuning ($\Delta t_{\text{step}} = 300\text{ fs}$, $\pm 4.8\text{ ps}$).*

### Figure 16: Die photo

![Figure 16](./figures/figure_16.png)

*Page 9. 65 nm CMOS prototype ($1.03 \times 1.66\text{ mm}^2$ total) showing analog core, digital calibration, and capture memory.*

### Figure 17: Spectrum before and after calibration for $f_{\text{in}} = 1379.56\text{ MHz}$

![Figure 17](./figures/figure_17.png)

*Page 9. SNDR/SFDR improves from 31.6/39.2 dB before calibration to 49.7/59 dB after calibration.*

### Figure 18: Radix values on four different chips

![Figure 18](./figures/figure_18.png)

*Page 10. Extracted bit-position radices across 4 chips showing systematic layout mismatch dominating random variation.*

### Figure 19: Offset values on four different chips

![Figure 19](./figures/figure_19.png)

*Page 10. Channel offsets across 24 channels and 4 chips ($\sigma = 14\text{ mV}$).*

### Figure 20: Timing mismatches on four different chips

![Figure 20](./figures/figure_20.png)

*Page 10. Channel timing mismatches across 24 channels and 4 chips ($\sigma = 0.69\text{ ps}$).*

### Figure 21: Performance plots versus input frequency

![Figure 21](./figures/figure_21.png)

*Page 10. SNDR, SFDR, SNR, THD, T&G, and OFFSET vs $f_{\text{in}}$ from 5 MHz to 3 GHz at $f_s = 2.8\text{ GHz}$, $V_{dd} = 1.2\text{ V}$.*

### Figure 22: SNDR versus input frequency for sampling frequencies of 1 GHz, 2 GHz, 2.8 GHz and 3 GHz

![Figure 22](./figures/figure_22.png)

*Page 11. Shows bootstrap leakage roll-off at lower $f_s$ and DAC/switch settling limits at $\ge 3\text{ GHz}$.*

### Figure 23: SNDR versus input signal level for three input frequencies

![Figure 23](./figures/figure_23.png)

*Page 11. Linearity vs input amplitude at 19.88 MHz, 899.64 MHz, and 1398.04 MHz.*

### Figure 24: Power consumption breakdown at $f_s = 2.8\text{ GHz}$, $V_{dd} = 1.2\text{ V}$

![Figure 24](./figures/figure_24.png)

*Page 11. 44.6 mW total: SAR Logic 43%, Calibration 23%, Clock 19%, Input & Comparators 12%, References 3%.*

### Figure 25: Energy per conversion for all ADCs with $f_s > 1\text{ GHz}$ (ISSCC/VLSI 1997–2012)

![Figure 25](./figures/figure_25.png)

*Page 11. Places this work at 16 pJ ($P/f_s$) and 48.2 dB Nyquist SNDR, well below the 100 fJ/conv-step line.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. K. Doris et al., "A 480 mW 2.6 GS/s 10 b time-interleaved ADC with 48.5 dB SNDR up to Nyquist in 65 nm CMOS," *IEEE J. Solid-State Circuits*, vol. 46, no. 12, pp. 2821–2833, Dec. 2011.
2. PHY/MAC draft standard, IEEE 802.11ad, 2010.
3. ADC10D1000/1500 Low Power, 10-bit, Dual 1.0/1.5 GSPS or Single 2.0/3.0 GSPS ADC. [Online]. Available: www.ti.com/products/adc10d1500
4. Y. Chai and J. T. Wu, "A 5.37 mW 10 b 200 MS/s dual-path pipelined ADC," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 462–463.
5. B. Verbruggen et al., "A 1.7 mW 11 b 250 MS/s 2 interleaved fully dynamic pipelined SAR ADC in 40 nm digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 466–467.
6. B. Malki et al., "A 70 dB DR 10 b 0–80 MS/s current-integrating SAR ADC with adaptive dynamic range," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 470–471.
7. M. Yoshioka et al., "A 10 b 50 MS/s 820 uW SAR ADC with on-chip digital calibration," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 384–385.
8. C. C. Liu et al., "A 10 b 100 MS/s 1.13 mW SAR ADC with binary-scaled error compensation," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 386–387.
9. W. Black and D. Hodges, "Time interleaved converter arrays," *IEEE J. Solid-State Circuits*, vol. SC-15, no. 6, pp. 1022–1029, Dec. 1980.
10. J. Corcoran et al., "A 1 GHz 6 b ADC system," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 1987, pp. 102–103.
11. K. Poulton et al., "A 20-Gsample/s 8 b ADC with 1-MByte memory in 0.18-um CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2003, pp. 318–319.
12. P. Schvan et al., "A 24 GS/s 6 b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2008, pp. 390–391.
13. D. Greshishchev et al., "A 40 GS/s 6 b ADC in 90 nm CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2010, pp. 390–391.
14. D. Crivelli et al., "A 40 nm CMOS single-chip 50 Gb/s DP-QPSK/BPSK transceiver with electronic dispersion compensation for coherent optical channels," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2012, pp. 328–329.
15. 8-Bit, 2.2 Gsps ADC with Track/Hold Amplifier and 1:4 Demultiplexed LVDS Outputs. [Online]. Available: www.maxim-ic.com/datasheet/index.mvp/id/5391
16. S. M. Louwsma et al., "A 1.35 GS/s, 10 b, 175 mW time-interleaved AD converter in 0.13 um CMOS," *IEEE J. Solid-State Circuits*, vol. 43, no. 4, pp. 778–786, Apr. 2008.
17. C. Vogel, "The impact of combined channel mismatch effects in time-interleaved ADCs," *IEEE Trans. Instrum. Meas.*, vol. 54, no. 1, pp. 415–427, Feb. 2005.
18. E. Alpman et al., "A 1.1 V 50 mW 2.5 GS/s 7 b time-interleaved C-2C SAR ADC in 45 nm LP digital CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2009, pp. 76–77.
19. F. Kuttner, "A 1.2-V 10-b 20-Msample/s nonbinary successive approximation ADC in 0.13-um CMOS," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2002, pp. 176–177.
20. W. Liu et al., "A 600 MS/s 30 mW 0.13 um CMOS ADC array achieving over 60 dB SFDR with adaptive digital equalization," in *IEEE ISSCC Dig. Tech. Papers*, Feb. 2009, pp. 82–83.
21. S. Jamal et al., "A 10-b 120-Msample/s time-interleaved analog-to-digital converter with digital background calibration," *IEEE J. Solid-State Circuits*, vol. 37, no. 12, pp. 1618–1627, Dec. 2002.
22. M. El-Chammas and B. Murmann, "A 12-GS/s 81-mW 5-bit time-interleaved flash ADC with background timing skew calibration," *IEEE J. Solid-State Circuits*, vol. 46, no. 4, pp. 838–847, Apr. 2011.
23. P. Nuzzo et al., "Noise analysis of regenerative comparators for reconfigurable ADC architectures," *IEEE Trans. Circuits Syst. I: Reg. Papers*, vol. 55, no. 6, pp. 1441–1454, Jul. 2008.
24. A. Abo and P. Gray, "A 1.5-V, 10-bit, 14.3-MS/s CMOS pipeline analog-to-digital converter," *IEEE J. Solid-State Circuits*, vol. 34, no. 5, pp. 599–606, May 1999.
25. B. Murmann, ADC Performance Survey 1997–2012 Stanford Univ. [Online]. Available: http://www.stanford.edu/~murmann/adc-survey.html

## Extraction notes

- Pass 0: copied `paper.pdf` (no move/delete), captured figures via `capture_figures.py` + manual 3x `fitz` crops for Fig. 1, 2, 5, 6, 18, 20, 23, 25 and Table I; initialized `tables/tables_manifest.json` to `[]`; generated `audit_manifest.json`.
- Pass 1: drafted `analysis.md` (UTF-8) and Pass 1b bundle (`paper.md`, `complexity.md`, `rating.md`).

### Pass 2 audit log:

- Page 1: fig_caps=[0 (ref to Fig. 1)] table_caps=[0] raster_imgs=[0]; Pass 2 — captured bibliographic metadata, DOI, affiliations, abstract, and Section I prior-art comparisons ([1]–[16]); Pass 3 — verified 2.8 GS/s, 44.6 mW, 50.9 dB SNDR, 48.2 dB Nyquist SNDR, 76 fJ/conv-step, $1.03 \times 1.66\text{ mm}^2$.
- Page 2: fig_caps=[1] table_caps=[0] raster_imgs=[1]; Pass 2 — added Fig. 1 (cropped at 3x from top-left), Section II efficiency/calibration trade-offs ([17]–[22]), and Section III architecture overview; Pass 3 — verified Fig. 1 caption and $f_s/M$ vs $f_s/(M+1)$ sampling rates.
- Page 3: fig_caps=[2, 3, 4] table_caps=[0] raster_imgs=[3]; Pass 2 — added Fig. 2 (manual 3x crop), Fig. 3, Fig. 4, Eq. (1), and Section IV-A DS/RS switching; Pass 3 — verified Eq. (1) and 11-bit radix-1.85 CDAC parameters.
- Page 4: fig_caps=[5, 6] table_caps=[0] raster_imgs=[2]; Pass 2 — added Fig. 5 (manual 3x crop) and Fig. 6 (re-cropped single-column at 3x), Section IV-B calibration goal; Pass 3 — verified Fig. 5 and Fig. 6 visual alignment.
- Page 5: fig_caps=[7, 8] table_caps=[0] raster_imgs=[2]; Pass 2 — added Eq. (2)–(5), Section IV-C $2N+1$ rank condition, Fig. 7, Fig. 8, and $\Delta R \approx 220\ \Omega$ $D(s)$ transfer function; Pass 3 — verified signs in Eq. (3)–(5) and $e = -D\Delta t$.
- Page 6: fig_caps=[9, 10, 11] table_caps=[0] raster_imgs=[3]; Pass 2 — added Fig. 9, Fig. 10, Fig. 11, Eq. (6) dead-zone condition, and Eq. (7) thermal-noise SNR; Pass 3 — verified comparator device labels ($M_1$–$M_6$, $M_{\text{clk}}$, $M_{r1}$–$M_{r6}$) and 50 aF M4–M5 plate capacitor details.
- Page 7: fig_caps=[12] table_caps=[0] raster_imgs=[1]; Pass 2 — added Fig. 12 bootstrapped switch details ($v_{nc} \approx 0.4\text{ mV}$, $C_p \approx C_{\text{DAC}} = 50\text{ fF}$, 0.8 nF decoupling) and Section VI-B clocking; Pass 3 — verified 60 dB $kT/C$ and 59 dB comparator SNR figures.
- Page 8: fig_caps=[13, 14] table_caps=[0] raster_imgs=[2]; Pass 2 — added Fig. 13, Fig. 14, dummy channels, $\Delta t_{\text{step}} = 300\text{ fs}$, $\pm 4.8\text{ ps}$ range, and $\Delta t_{\text{step}}/\sqrt{6}$ rms residual skew; Pass 3 — verified 31 MOS capacitors (5-bit thermometer-coded).
- Page 9: fig_caps=[15, 16, 17] table_caps=[0] raster_imgs=[3]; Pass 2 — added Fig. 15, Fig. 16, Fig. 17, synthesis area ($0.23 \times 0.76\text{ mm}^2$, $\sim 10\text{ mW}$), 14k $\times$ 11-bit capture memory, and 1379.56 MHz calibration spectra; Pass 3 — verified before (31.6/39.2 dB) and after (49.7/59 dB) SNDR/SFDR.
- Page 10: fig_caps=[18, 19, 20, 21] table_caps=[0] raster_imgs=[4]; Pass 2 — added Fig. 18 (re-cropped), Fig. 19, Fig. 20 (manual 3x crop), Fig. 21, 4-chip mismatch stats ($\sigma_{\text{os}} = 14\text{ mV}$, $\sigma_t = 0.69\text{ ps}$), and jitter analysis (320 fs / 110 fs); Pass 3 — verified 50.9 dB peak SNDR, $>48.2\text{ dB}$ to Nyquist, 1.5 GHz ERBW, $>55\text{ dB}$ SFDR to 2 GHz.
- Page 11: fig_caps=[22, 23, 24, 25] table_caps=[1 (Table I)] raster_imgs=[5]; Pass 2 — added Fig. 22, Fig. 23 (re-cropped), Fig. 24, Fig. 25 (manual 3x crop), Table I (`table_I.png` + Markdown), power breakdown, and FoM figures; Pass 3 — verified all 13 rows of Table I against `table_I.png` and noted 76 vs 78 fJ/conv-step discrepancy between Abstract and Section VII.
- Page 12: fig_caps=[0] table_caps=[0] raster_imgs=[2]; Pass 2 — captured Acknowledgment and all 25 References (`[1]`–`[25]`); Pass 3 — verified reference count (25) and author biographies.

### Pass 3 accuracy audit:

- Verified: All 25 figures (including Fig. 2 and Fig. 5 missed by regexes) and Table I are present, visually verified, and matched to their captions.
- Verified: All 7 numbered equations plus $D(s)$ transfer function and all 25 references match the PDF.
- Corrected: Re-cropped Fig. 1, 6, 18, 20, 23, 25 at 3x via `fitz` to eliminate column bleed or full-page insets; noted the 76 fJ/conv-step (Abstract) vs 78 fJ/conv-step (Section VII text) FoM difference.

### Pass 3: Figure selection

- Fig. 1: `manual_fitz_3x_crop_verified` — cropped cleanly from page 2 top-left (manifest had matched page 1 text).
- Fig. 2: `manual_fitz_3x_crop_verified` — missed by regexes, cropped cleanly from page 3 top full-width.
- Fig. 3: `b_full_width_vector` (default OK)
- Fig. 4: `a_column_vector` (default OK)
- Fig. 5: `manual_fitz_3x_crop_verified` — missed by regexes, cropped cleanly from page 4 top full-width.
- Fig. 6: `manual_fitz_3x_crop_verified` — re-cropped single-column from page 4 bottom-right (default bled across columns).
- Fig. 7: `a_column_vector` (default OK)
- Fig. 8: `a_column_vector` (default OK)
- Fig. 9: `a_column_vector` (default OK)
- Fig. 10: `c_column_raster` (default OK)
- Fig. 11: `c_column_raster` (default OK)
- Fig. 12: `b_full_width_vector` (default OK)
- Fig. 13: `b_full_width_vector` (default OK)
- Fig. 14: `c_column_raster` (default OK)
- Fig. 15: `a_column_vector` (default OK)
- Fig. 16: `a_column_vector` (default OK)
- Fig. 17: `c_column_raster` (default OK)
- Fig. 18: `manual_fitz_3x_crop_verified` — re-cropped single-column from page 10 top-left (default bled across columns).
- Fig. 19: `c_column_raster` (default OK)
- Fig. 20: `manual_fitz_3x_crop_verified` — cropped cleanly from page 10 top-right (replaced `z_page_inset`).
- Fig. 21: `a_column_vector` (default OK)
- Fig. 22: `a_column_vector` (default OK)
- Fig. 23: `manual_fitz_3x_crop_verified` — re-cropped single-column from page 11 middle-left (default bled across columns).
- Fig. 24: `a_column_vector` (default OK)
- Fig. 25: `manual_fitz_3x_crop_verified` — cropped cleanly from page 11 bottom-right (replaced `z_page_inset`).
