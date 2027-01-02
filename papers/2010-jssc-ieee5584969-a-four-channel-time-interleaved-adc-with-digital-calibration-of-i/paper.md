# A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors

**Authors:** Chi Ho Law, Paul J. Hurst, and Stephen H. Lewis  
**Publication:** *IEEE Journal of Solid-State Circuits*, vol. 45, no. 10, pp. 2091–2103, Oct. 2010. DOI: [10.1109/JSSC.2010.2061630](https://doi.org/10.1109/JSSC.2010.2061630)  
**Links:** [paper.pdf](./paper.pdf) | [analysis.md](./analysis.md) | [complexity.md](./complexity.md) | [rating.md](./rating.md)

## Abstract

- **Architecture:** 11-bit, 160-MS/s, four-channel time-interleaved double-sampled pipelined ADC fabricated in 0.35-μm CMOS.
- **Calibration:** Digital calibration corrects interchannel gain/timing mismatches and interchannel memory errors arising from shared-opamp double sampling.
- **Measured Result ($f_o = 8.7\text{ MHz}$):** SNDR improves from 45 dB (44.8 dB in Table II) to 62 dB (61.6 dB in Table II), and SFDR improves from 47 dB (47.3 dB) to 79 dB (78.6 dB).

## I. Introduction

- Time-interleaving $M$ parallel ADCs scales aggregate sampling rate by $M$, but introduces sensitivity to interchannel offset, gain, and sample-time mismatches [1]–[11].
- Prior correlation-based digital calibration [2] handles offset, gain, and timing in two-channel TI-ADCs, but its gain and timing detectors cannot extend directly to $M > 2$ channels.
- Double sampling [12] halves opamp count, area, and power in parallel pipelined ADCs, but opamp sharing without reset introduces finite-gain memory coupling between paired channels.
- This work presents a four-channel TI-ADC (two double-sampled pairs) with digital calibration for interchannel memory, offset, gain, and timing errors.

![Figure 1](./figures/figure_01.png)

*Figure 1: Block diagram of time-interleaved ADC architecture.*

## II. Time-Interleaved ADC Architecture

- **Basic TI-ADC (Fig. 1):** An analog demultiplexer feeds $M$ parallel sub-ADCs operating at $f_S/M$, followed by a digital multiplexer. Area and power scale by $M$.
- **Double-Sampled Pipelined ADC (Fig. 2):** Two channels operating $180^\circ$ out of phase share each stage's opamp across $\Phi_1$ and $\Phi_2$, cutting opamp count, area, and power by $2\times$ [12].
- **Mismatch & Memory Impairments:**
  - *Offset mismatch* creates additive periodic patterns producing tones at integer multiples of $f_S/M$.
  - *Gain mismatch* amplitude-modulates the input, creating spectral images centered at multiples of $f_S/M$.
  - *Sample-time error* phase-modulates the input, creating images at the same frequencies as gain mismatch.
  - *Memory error* arises because opamp summing nodes are never reset between $\Phi_1$ and $\Phi_2$, coupling residue charge across paired channels.

![Figure 2](./figures/figure_02.png)

*Figure 2: Block diagram of a two-channel pipelined ADC with double sampling.*

## III. Digital Calibration

- Analog/mixed-signal skew calibration ([13]–[15]) adjusts clock phases via analog delay cells, risking added clock jitter. Digital calibration instead computes corrected samples via digital filters, avoiding clock-path jitter and scaling with CMOS technology.
- **System Flow (Fig. 3):** Four 40-MS/s pipelined channels clocked $90^\circ$ apart are paired for double sampling (Ch. 1 & 3; Ch. 2 & 4). Channel outputs pass sequentially through interchannel memory calibration, offset (OS) subtraction, gain calibration, and sample-time calibration.

![Figure 3](./figures/figure_03.png)

*Figure 3: Block diagram of the adaptive calibration system.*

![Figure 4](./figures/figure_04.png)

*Figure 4: Operation of the double-sampled multiplying DAC architecture.*

### A. Interchannel Memory Error Calibration

- During $\Phi_1$ (Fig. 4), Ch. 1 samples while Ch. 3 amplifies; during $\Phi_2$, Ch. 3 samples while Ch. 1 amplifies. Finite opamp gain leaves a nonzero input-dependent voltage on the summing-node parasitic capacitance at phase end, coupling into the partner channel.
- Avoiding reset switches or high-gain opamps ([17]), digital background calibration models stage-$i$ cross-coupling coefficients $m_{13,i}$ (Ch. 1→3) and $m_{31,i}$ (Ch. 3→1) (Fig. 5).
- Uncorrelated pseudo-random sequences $r_1, r_3$ (peak-to-peak amplitude $1/8$ full scale) are added to stage-$i$ DASC outputs. Correlating Ch. 3's output with $r_1$ (and Ch. 1's with $r_3$) in negative feedback adapts $\hat{m}_{13,i}$ and $\hat{m}_{31,i}$ to zero correlation (~50M samples to converge), after which coupling is subtracted digitally.

![Figure 5](./figures/figure_05.png)

*Figure 5: Model of the memory errors in stage $i$ and the calibration technique to overcome their effect.*

### B. Sample-Time Error Calibration

- **Why [2] fails for 4 channels (Fig. 6–7):** Extending [2] directly by summing upsampled Ch. 1 and Ch. 2 ($y_{12}$), chopping by $(-1)^n$, delaying by $z^{-1}$, and multiplying $y_{12} \cdot y_{\text{d12}}$ fails because upsampling by 4 introduces image tones at $\omega_S/4 \pm \omega_0$ whose product yields a nonzero DC interference term.

![Figure 6](./figures/figure_06.png)

*Figure 6: Block diagram of the timing detector for channel 2 using a technique based on [2].*

![Figure 7](./figures/figure_07.png)

*Figure 7: Magnitude spectra with a sinusoidal input at $\omega_0$ and $\Delta t_2 \neq 0$ for (a) $y_{12}$ and (b) $y_{\text{d12}}$.*

![Figure 8](./figures/figure_08.png)

*Figure 8: (a) AM model of TI-ADC, (b) $V_m$ for $y_{12}$, (c) ideal $|y_{12}|$ / $|y_{23}|$ spectrum, (d) $V_m$ for $y_{23}$, and (e) phase spectrum change between $y_{23}$ and $y_{12}$.*

- **Image-Tone Cancellation via $y_{12}$ and $y_{23}$ (Fig. 8–10):** Adding Ch. 2 & 3 ($y_{23} = y_2' + y_3'$) produces a modulating envelope $V_m = \sqrt{2}/2 - \cos(\omega_S t / 4)$ whose $\omega_S/4$ component is shifted by $-90^\circ$ relative to $y_{12}$. After chopping and delaying, the image-tone DC product in $\sigma_{23}$ is equal in magnitude and opposite in sign to that in $\sigma_{12}$, canceling in $\sigma_2 = \sigma_{12} + \sigma_{23}$ while the timing-error DC terms reinforce.

![Figure 9](./figures/figure_09.png)

*Figure 9: Block diagram of sample-time error detector for channel 2.*

![Figure 10](./figures/figure_10.png)

*Figure 10: Magnitude spectra with $\Delta t_2 \neq 0$ for (a) $y_{23}$ and (b) $y_{\text{d23}}$.*

- **Four-Channel Staggered Detection (Fig. 11):** Ch. 3 is calibrated against Ch. 1 using [2] ($\Delta\hat{t}_3$, ~50k samples), then Ch. 2 against Ch. 1 & 3 using Fig. 9 ($\Delta\hat{t}_2$, ~25k samples), then Ch. 4 against Ch. 2 using [2] ($\Delta\hat{t}_4$, ~25k samples), totaling ~100k samples. Detection requires input bandwidth $< \omega_S/8$.
- **Full-Nyquist Multirate Reconstruction (Fig. 12):** Four upsampled FIR filters $F_1(z)$–$F_4(z)$ correct timing errors up to $\omega_S/2$ by satisfying:

$$\sum_{k=1}^{4} F_k(\omega_0) e^{j\omega_0((k-1)T + \Delta t_k)} = 4 \tag{1}$$

$$\sum_{k=1}^{4} F_k\left(\frac{\omega_S}{4} + \omega_0\right) e^{j\omega_0((k-1)T + \Delta t_k)} = 0 \tag{2}$$

$$\sum_{k=1}^{4} F_k\left(-\frac{\omega_S}{4} + \omega_0\right) e^{j\omega_0((k-1)T + \Delta t_k)} = 0 \tag{3}$$

$$\sum_{k=1}^{4} F_k\left(-\frac{\omega_S}{2} + \omega_0\right) e^{j\omega_0((k-1)T + \Delta t_k)} = 0 \tag{4}$$

with small-skew ($\Delta t_i \ll T$, $\Delta t_1 = 0$) closed-form approximations [21]:

$$F_1(\omega) \approx 1 - \frac{\pi}{4T}\left\{(\Delta t_2 - \Delta t_4) S_e(\omega) + j(\Delta t_2 + \Delta t_4) S_o(\omega) + j\Delta t_3 S_e(\omega) S_o(\omega)\right\} \tag{5}$$

$$F_2(\omega) \approx \left[1 - j\frac{\Delta t_2}{T}\Psi(\omega) - \frac{\pi}{4T}\left\{\Delta t_3 S_e(\omega) + j\Delta t_3 S_o(\omega) + j\Delta t_4 S_e(\omega) S_o(\omega)\right\}\right] e^{-j\omega T} \tag{6}$$

$$F_3(\omega) \approx \left[1 - j\frac{\Delta t_3}{T}\Psi(\omega) - \frac{\pi}{4T}\left\{-(\Delta t_2 - \Delta t_4) S_e(\omega) + j(\Delta t_2 + \Delta t_4) S_o(\omega)\right\}\right] e^{-2j\omega T} \tag{7}$$

$$F_4(\omega) \approx \left[1 - j\frac{\Delta t_4}{T}\Psi(\omega) - \frac{\pi}{4T}\left\{-\Delta t_3 S_e(\omega) + j\Delta t_3 S_o(\omega) + j\Delta t_2 S_e(\omega) S_o(\omega)\right\}\right] e^{-3j\omega T} \tag{8}$$

where:

$$S_e(\omega) = \begin{cases} -1, & 0 \le |\omega| < \omega_S/4 \\ 1, & \omega_S/4 \le |\omega| < \omega_S/2 \end{cases} \tag{9}$$

$$S_o(\omega) = \operatorname{sgn}(\omega), \quad -\omega_S/2 \le \omega < \omega_S/2 \tag{10}$$

$$\Psi(\omega) = \begin{cases} \omega T - \frac{\pi}{4}\operatorname{sgn}(\omega), & 0 \le |\omega| < \omega_S/4 \\ \omega T - \frac{3\pi}{4}\operatorname{sgn}(\omega), & \omega_S/4 \le |\omega| < \omega_S/2 \end{cases} \tag{11}$$

- Prototype uses 21-tap $H_2$–$H_4$ ($H_1(z) = z^{-10}$) and 61-tap $F_1$–$F_4$ with 14-bit coefficients, achieving 12-bit correction accuracy for $|\Delta t_i/T| < 0.15$ up to $90\%$ of $\omega_S/2$.

![Figure 11](./figures/figure_11.png)

*Figure 11: Sample-time detector block diagram for a four-channel ADC.*

![Figure 12](./figures/figure_12.png)

*Figure 12: Correction of sample-time errors and generation of the final ADC output with filters $F_1$–$F_4$.*

### C. Gain Calibration

- Gain mismatch $\Delta G_{12} = G_1 - G_2$ produces an error tone at $\omega_S/2 - \omega_0$ that is *in phase* with the input tone at $\omega_0$ (orthogonal to timing-error tones).
- The Ch. 2 gain detector (Fig. 14) reuses the Fig. 9 structure without the $z^{-1}$ delays after chopping, converging $\hat{G}_{12} = G_1/G_2$ and $\hat{G}_{13} = G_1/G_3$ in ~50k samples while averaging out coexisting timing errors. Both gain and timing schemes extend directly to $M=8$ or more channels.

![Figure 13](./figures/figure_13.png)

*Figure 13: Output spectrum of $y_{12}$ with gain mismatch.*

![Figure 14](./figures/figure_14.png)

*Figure 14: Block diagram of gain calibration for channel 2.*

## IV. Prototype Implementation

- **Technology & Pipeline (Fig. 15–16):** Fabricated in 0.35-μm n-well 2P4M CMOS ($5.2 \times 5.2\text{ mm}^2 = 27\text{ mm}^2$ total, ~13.9 $\text{mm}^2$ active in text / $13.3\text{ mm}^2$ in Table II). Each of the four channels has 13 1.5-bit/stage stages (truncated to 11 bits for testing), folded-cascode opamps [30], switched-capacitor comparators [31], [32], and bypassed input SHAs.
- **On-Chip RNG & Off-Chip Calibration:** Two 41-stage LFSR RNGs (~15 h period) inject dither into the first three stages of each channel pair. Offset subtraction (foreground mean subtraction) and all digital calibration are performed off-chip in software.
- **Area/Power Estimates (Table I):** On-chip digital calibration is estimated at $20.6\text{ mm}^2$ / 1320 mW in 0.35 μm (impractical, dominated by $F_1$–$F_4$), scaling to $2.9\text{ mm}^2$ / 170 mW in 0.13 μm.

![Figure 15](./figures/figure_15.png)

*Figure 15: Block diagram of the pipelined ADC in each channel.*

![Figure 16](./figures/figure_16.png)

*Figure 16: Double-sampled MDAC for channels 1 and 3.*

![Figure 17](./figures/figure_17.png)

*Figure 17: Die photograph.*

### Table I: Estimated Die Areas and Power Dissipations of Calibration Blocks

| Block | 0.35 μm Area ($\text{mm}^2$) | 0.35 μm Power (mW) | 0.13 μm Area ($\text{mm}^2$) | 0.13 μm Power (mW) |
|-------|-------------------------------|--------------------|-------------------------------|--------------------|
| Gain Cal. & Timing Detection | 5.0 | 320 | 0.7 | 42 |
| The $F$ filters | 14.4 | 920 | 2.0 | 120 |
| Memory Cal. | 1.2 | 80 | 0.17 | 10 |
| Calibration total | 20.6 | 1320 | 2.9 | 170 |

## V. Experimental Results

- **Test Conditions:** $f_S = 160\text{ MS/s}$, $V_{DD} = 3.3\text{ V}$, $25^\circ\text{C}$, $1.8\text{ V}_{\text{p-p}}$ differential sinusoid, $37\times$ output downsampling onto 8 multiplexed pins.
- **Spectra at $f_o = 43.309\text{ MHz}$ (Fig. 18):** Uncalibrated SNDR/SFDR is 31.2 / 32.3 dB; gain cal. only: 32.0 / 32.8 dB; + timing cal.: 50.0 / 56.1 dB; + interstage gain cal.: 51.1 / 57.1 dB; + interchannel memory cal.: 51.6 / 59.6 dB.
- **Frequency Sweep (Fig. 19):** Full calibration maintains $\ge 50\text{ dB}$ SNDR out to 50 MHz (limited by ~12 ps rms clock jitter). Converged values: 0.1%–0.2% gain mismatch, 300–800 ps timing skew, 0.1%–0.2% memory coupling.
- **Linearity at $f_o = 70\text{ kHz}$ (Fig. 20–21) & Summary (Table II):** Peak |INL| drops from 1.86 to 0.72 LSB; peak |DNL| drops from 0.83 to 0.39 LSB. At $f_o = 8.7\text{ MHz}$, SNDR improves from 44.8 to 61.6 dB and SFDR from 47.3 to 78.6 dB, with 540 mW analog / 594 mW total on-chip power.

![Figure 18](./figures/figure_18.png)

*Figure 18: ADC output spectra with $f_o = 43.309$ MHz across calibration stages (a)–(e).*

![Figure 19](./figures/figure_19.png)

*Figure 19: SNDR versus input frequency $f_o$ ($f_S = 160$ MSamples/s).*

![Figure 20](./figures/figure_20.png)

*Figure 20: INL versus code (a) without calibration and (b) with calibration ($f_S = 160$ MSamples/s, $f_o = 70$ kHz).*

![Figure 21](./figures/figure_21.png)

*Figure 21: DNL versus code (a) without calibration and (b) with calibration ($f_S = 160$ MSamples/s, $f_o = 70$ kHz).*

### Table II: Performance Summary (3.3 V, 25 °C)

| Parameter | Without Cal. | With Cal. |
|-----------|--------------|-----------|
| Process | 0.35 μm 2P4M CMOS | 0.35 μm 2P4M CMOS |
| Resolution | 11-bit | 11-bit |
| Sampling Rate $f_S$ | 160 Msamples/s | 160 Msamples/s |
| Active Area | $13.3\text{ mm}^2$ | $13.3\text{ mm}^2$ |
| Full-Scale Input | $1.8\text{ V}_{\text{p-p}}$ | $1.8\text{ V}_{\text{p-p}}$ |
| Power Diss. (Analog / Total) | 540 / 594 mW | 540 / 594 mW + External |
| Max. \|INL\| ($f_o = 8.7$ MHz) | 1.86 LSB | 0.72 LSB |
| Max. \|DNL\| ($f_o = 8.7$ MHz) | 0.83 LSB | 0.39 LSB |
| SNDR ($f_o = 8.7$ MHz) | 44.8 dB | 61.6 dB |
| SFDR ($f_o = 8.7$ MHz) | 47.3 dB | 78.6 dB |
| THD ($f_o = 8.7$ MHz) | $-57.9$ dB | $-77.8$ dB |
| PSRR ($f_{\text{supply}} = 0.05$ MHz) | 63.0 dB | 63.2 dB |
| CMRR ($f_o = 8.7$ MHz) | 69.1 dB | 68.9 dB |

## VI. Conclusion

- Demonstrates a 4-channel double-sampled TI-ADC with scalable gain/timing calibration (applied in the foreground due to the $\omega_S/8$ bandwidth limit) and background interchannel memory calibration.

## Appendix: Mathematical Analysis of Channel-2 Sample-Time Error Detector

- **Part A ($y_{12}$ processing):** For timing error $\Delta t_2$ in Ch. 2, $y_{12}[n]$ is modeled with a periodic $\{1,1,0,0\}$ window and first-order Taylor expansion around $nT$:

$$y_{12}[n] = \left(y(nT) + \Delta t_2 \left(\frac{1 - (-1)^n}{4} + \frac{\sin(n\pi/2)}{2}\right)\frac{dy(nT)}{dt}\right) \cdot \left(\frac{1 + \sin(n\pi/2) + \cos(n\pi/2)}{2}\right) \tag{A2}$$

Chopping by $(-1)^n$, delaying by one sample ($y_{\text{d12}}[n] = y_{\text{c12}}[n-1]$), and multiplying yields:

$$y_{12}[n] y_{\text{d12}}[n] = \left(y(nT) + \Delta t_2 \frac{dy(nT)}{dt}\right) \cdot y((n-1)T) \cdot \left(\frac{(\sin(n\pi/2))^2 + \sin(n\pi/2)}{2}\right) \tag{A4}$$

For inputs bandlimited to $f_S/8$, the DC component of $\sigma_{12} = \mu_t y_{12}[n]y_{\text{d12}}[n]$ is:

$$\overline{\sigma_{12}} = \frac{\mu_t}{4} \left(\overline{y(nT)y((n-1)T)} + \Delta t_2 \overline{\frac{dy(nT)}{dt} y((n-1)T)}\right) \tag{A5}$$

- **Part B ($y_{23}$ processing):** Similarly, $y_{23}[n]y_{\text{d23}}[n]$ has DC component:

$$\overline{\sigma_{23}} = -\frac{\mu_t}{4} \left(\overline{y(nT)y((n-1)T)} + \Delta t_2 \overline{\frac{dy((n-1)T)}{dt} y(nT)}\right) \tag{A7}$$

- **Part C (Accumulator input):** Summing $\sigma_{12}$ and $\sigma_{23}$ cancels the undesired $\overline{y(nT)y((n-1)T)}$ term, leaving a DC error strictly proportional to $\Delta t_2$:

$$\overline{\sigma_2} = \overline{\sigma_{12} + \sigma_{23}} = \mu_t \cdot \frac{\Delta t_2}{4} \left(\overline{\frac{dy(nT)}{dt} y((n-1)T)} - \overline{\frac{dy((n-1)T)}{dt} y(nT)}\right) \tag{A8}$$

## Author Affiliations & Manuscript Info

- Manuscript received Feb. 26, 2010; revised Jun. 20, 2010; accepted Jul. 09, 2010; published Sep. 24, 2010. Associate Editor: M. Flynn.
- Supported in part by Analog Devices, Broadcom, Linear Technology, Marvell, Northrop Grumman, UC MICRO Grant 08-052, and the Agilent Foundation.
- C. H. Law was with UC Davis and is now with Exar Corp., Fremont, CA. P. J. Hurst and S. H. Lewis are with the Solid-State Circuits Research Laboratory, Dept. of ECE, UC Davis, CA 95616 USA.

## References

[1] W. C. Black, Jr. and D. A. Hodges, *IEEE JSSC*, Dec. 1980. [2] S. M. Jamal et al., *IEEE JSSC*, Dec. 2002. [3] D. Fu et al., *IEEE JSSC*, Dec. 1998. [4] Y. C. Jenq, *IEEE Trans. Instrum. Meas.*, Jun. 1988. [5] C. S. G. Conroy et al., *IEEE JSSC*, Apr. 1993. [6] L. Sumanen et al., *IEEE JSSC*, Jul. 2001. [7] K. C. Dyer et al., *IEEE JSSC*, Dec. 1998. [8] H. Jin and E. K. F. Lee, *IEEE TCAS-II*, Jul. 2000. [9] K. Y. Kim et al., *IEEE JSSC*, Mar. 1997. [10] N. Kurosawa et al., *IEEE TCAS-I*, Mar. 2001. [11] S. Limotyrakis et al., *IEEE JSSC*, May 2005. [12] W. Bright, *ISSCC*, Feb. 1998. [13] L. Wu and W. C. Black, Jr., *ISSCC*, Feb. 2001. [14] C.-Y. Wang and J.-T. Wu, *IEEE TCAS-II*, Apr. 2006. [15] D. Camarero et al., *IEEE TCAS-I*, Dec. 2008. [16] J. Keane et al., *IEEE TCAS-I*, Mar. 2006. [17] D. Garrity et al., *IEEE JSSC*, Jun. 2008. [18] T. I. Laakso et al., *IEEE Signal Process. Mag.*, Jan. 1996. [19] R. S. Prendergast et al., *IEEE TCAS-I*, Aug. 2004. [20] S. M. Jamal et al., *IEEE TCAS-I*, Jan. 2004. [21] S. Huang and B. C. Levy, *IEEE TCAS-I*, Apr. 2007. [22] G. D. Cain et al., *ICASSP*, Apr. 1994. [23] C. S. Burrus et al., *IEEE Trans. Signal Process.*, Jun. 1992. [24] C. S. G. Conroy, Ph.D. dissertation, UC Berkeley, Feb. 1994. [25] G. Jusuf, UCB/ERL M90/69, Aug. 1990. [26] S. H. Lewis et al., *IEEE JSSC*, Mar. 1992. [27] B. Ginetti et al., *IEEE JSSC*, Jul. 1992. [28] T. B. Cho and P. R. Gray, *IEEE JSSC*, Mar. 1995. [29] D.-Y. Chang, *IEEE TCAS-I*, Nov. 2004. [30] T. C. Choi et al., *IEEE JSSC*, Dec. 1983. [31] X. Wang et al., *IEEE JSSC*, Nov. 2004. [32] K. Nagaraj et al., *IEEE JSSC*, Mar. 1997. [33] R. C. Dixon, *Spread Spectrum Systems*, Wiley, 1976. [34] J. Doernberg et al., *IEEE JSSC*, Dec. 1984. (Full citations in [analysis.md](./analysis.md#references).)
