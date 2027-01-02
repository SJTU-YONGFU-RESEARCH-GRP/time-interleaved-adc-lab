# A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture

**Authors:** Sandeep K. Gupta, Michael A. Inerfield, and Jingbo Wang  
**Publication:** *IEEE Journal of Solid-State Circuits*, Vol. 41, No. 12, pp. 2650–2657, December 2006 (DOI: `10.1109/JSSC.2006.884331`)  
**Links:** [paper.pdf](./paper.pdf) | [analysis.md](./analysis.md) | [complexity.md](./complexity.md) | [rating.md](./rating.md)

---

## Abstract

- **Core problem:** Conventional time-interleaved (TI) ADCs either suffer from phase-skew mismatch across sub-ADCs or from heavy capacitive loading on a front-end Nyquist-rate sample-and-hold (S/H) as the interleaving factor $N$ grows.
- **Proposed solution:** A Nyquist-rate main sampling switch followed by $N/2 = 4$ double-sampled, subsampled TI S/H stages ($N = 8$ effective channels) using short-duty-cycle ($< 1/N$) subsampling clocks so that at most one sub-S/H loads the main switch at any instant.
- **Sub-ADC & process:** Each of the 4 physical sub-ADCs is a 3-stage, double-sampled 11-bit pipelined ADC (3.5 b + 3.5 b + 5 b) clocked at 125 MHz (250 MS/s effective per sub-ADC) in a dual-gate 1.2 V / 2.5 V, $0.13\text{-}\mu\text{m}$ digital CMOS process.
- **Measured performance:** At $F_s = 1\text{ GS/s}$, the ADC achieves 58.6 dB peak SNR, 55 dB peak SNDR (55.2 dB at low frequency, 52 dB at high frequency), 58.5 dB SFDR at 5 MHz, and $> 53\text{ dB}$ two-tone IM3 at 470/471 MHz, consuming 250 mW core power and $3.5\text{ mm}^2$ core area ($\text{FOM} = 0.5\text{ pJ/conv-step}$).

## I. Introduction

- **Application context:** 10GBASE-T Ethernet over unshielded twisted pair (UTP) copper delivers 10 Gb/s net throughput across 4 pairs ($2.5\text{ Gb/s}$ per pair) at a symbol rate of 800 Msymbols/s.
- **Sampling rate target:** The ADC targets $F_s = 1\text{ GS/s}$ to provide margin above the 800 Msymbols/s symbol rate.
- **Paper organization:** Section II derives impairment-specific ADC specs rather than an ENOB target; Section III reviews conventional TI architectures; Section IV presents the proposed scalable TI architecture; Section V details the 3.5-bit/stage pipelined sub-ADC; Section VI reports silicon measurements; Section VII concludes.

## II. ADC Specifications and Concept of ENOB

- **Critique of ENOB-driven design:** Designing an $N$-bit wireline ADC to a flat ENOB target in $(N-1, N)$ over-constrains nonlinearity and clock jitter, wasting power and area. Instead, noise, nonlinearity, and jitter should be budgeted independently, leaving ENOB as a resulting metric.
- **Channel insertion loss (IL) effect:** UTP channels exhibit strong high-frequency IL (Fig. 1). Device and quantization noise are signal-independent and flat across frequency, directly limiting high-frequency capacity. By contrast, lower-order (2nd, 3rd, 4th) nonlinearity products track the attenuated signal spectrum and contribute less SNR loss at high frequencies.
- **Jitter relaxation:** Sinusoidal jitter noise scales with input amplitude and frequency; because high-frequency received components are attenuated by channel IL, the required clock jitter is substantially relaxed compared to a flat-ENOB calculation (which would demand $\sim 100\text{ fs}$ for 11-bit ENOB or $\sim 500\text{ fs}$ for 9-bit ENOB at 1 GS/s [1]).
- **Target specifications:**
  - Quantization + device noise: $\text{SNR} \ge 58\text{ dB}$.
  - Nonlinearity: $\text{THD} \ge 53\text{ dB}$ at low frequency, gracefully degrading toward $\sim 40\text{ dB}$ at high frequency.
  - Resolution: $11\text{ bits}$ selected so quantization noise is negligible relative to device noise, assuming power is thermal-noise-limited rather than bit-count-limited.

![Figure 1](./figures/figure_01.png)

*Figure 1: ADC impairments in a communication system.*

## III. Conventional Time-Interleaved Architectures

- **Need for time-interleaving:** Flash ADCs are suboptimal above 8 bits at $> 1\text{ GS/s}$, while single-channel pipelined, SAR, or folding-interpolating ADCs cannot reach 1 GS/s at $> 8\text{ bits}$ in $0.13\text{-}\mu\text{m}$ CMOS. Time-interleaving concentrates the high-accuracy, high-speed problem into the front-end S/H while relaxing sub-ADC rates [2], [3].
- **TI impairments:** Offset, gain, and phase-skew mismatches dominate; bandwidth and nonlinearity mismatches [4], [5] are second-order here. Gain and offset are straightforward to calibrate [6]–[9], whereas phase skew is much harder.
- **First conventional architecture (Fig. 2):** A single front-end S/H operates at full rate $F_s$ and holds the input during its off-time so sub-ADC clock skew causes no SNDR loss.
  - *Drawbacks:* For $N$ sub-ADCs, at least $N/2$ sub-ADCs simultaneously load the S/H during tracking (e.g., `p[1]` and `p[2]` are both high when $F_s$ is high for $N=4$), limiting bandwidth and scalability with $N$. Moreover, the short hold window complicates the sub-ADC input sampling network.
- **Second conventional architecture (Fig. 3):** Eliminates the full-rate S/H; each sub-ADC uses its own subsampled S/H (Sub-S/H) at $F_s/N$.
  - *Drawbacks:* Phase skew between Sub-S/H clocks directly degrades SNR. DSP skew correction [6] struggles with broadband signals, and timing calibration [8] adds test-signal generation, hardware complexity, and residual misalignment. A high-power pre-driver is still needed to drive the Sub-S/H array.

![Figure 2](./figures/figure_02.png)

*Figure 2: First conventional architecture.*

![Figure 3](./figures/figure_03.png)

*Figure 3: Second conventional architecture.*

## IV. High-Bandwidth Scalable Time-Interleaved Architecture

- **Conceptual step (Fig. 4):** A front-end sampler operates at $F_s$, followed by $N$ subsamplers at $F_s/N$ whose duty cycle is strictly $< 1/N$ [10], [11].
  - *Key benefit:* Only **one** subsampler loads the first sampler at any time, making capacitive loading independent of $N$ (a $N/2\times$ reduction vs. Fig. 2) and enabling large $N$ without sacrificing front-end bandwidth.
  - *Skew immunity:* Subsampling clocks turn off while the $F_s$ switch is off, so sub-ADC phase skew does not degrade SNDR.
- **Limitations of the Fig. 4 concept:**
  1. Produces a track-and-hold (T/H) waveform (Fig. 5) rather than a pure S/H waveform.
  2. Transitions are not equally spaced at the subsampled period, preventing direct use of double-sampling [12] (which maximizes active opamp utilization and shares the same gain/offset/skew correction overhead as TI).
  3. The buffer sees full-swing input/output signals, hurting linearity compared to a virtual-ground opamp.

![Figure 4](./figures/figure_04.png)

*Figure 4: Development of new architecture.*

![Figure 5](./figures/figure_05.png)

*Figure 5: Track and hold nature of the circuit in Fig. 4.*

- **Final double-sampled TI architecture (Fig. 6 & Fig. 7):** Uses $N/2 = 4$ physical double-sampled Sub-S/Hs and Sub-ADCs ($N = 8$ effective channels).
  - *Clocking:* For each double-sampled channel $i \in \{1,2,3,4\}$, `p1e[i]` and `p2e[i]` are ~50% duty-cycle nonoverlapping clocks falling slightly earlier than `p1[i]` and `p2[i]`. Short-duty-cycle clocks `p1_s[i]` and `p2_s[i]` have duty cycle $< 1/N$.
  - *Operation:* Each ping-pong capacitor ($C_{\text{ping}}, C_{\text{pong}}$) loads the main $F_s$ switch only when both `pxe[i]` and `px_s[i]` are high ($< 1/N$ of the subsampled period). The $F_s$ clock turns off **first**, followed by the summing-junction clocks `pxe[i]` ($x=1,2$), and finally `px_s[i]`.
  - *Equally spaced S/H output:* Charge transferred to the opamp feedback forms a sampled-and-held waveform with equally spaced transitions at the subsampled rate, ideal for double-sampling.
- **Deliberate bottom-plate rule violation & linearization:** Because the signal-conducting $F_s$ switch opens before the summing-junction switch `pxe[i]`, the circuit violates standard bottom-plate sampling, introducing potential signal-dependent charge injection and track-mode distortion.
  - *Mitigation:* The main $F_s$ switch is bootstrapped [13], [14] to keep $V_{gs}$ nearly constant, and is driven by a source follower that lowers the common-mode voltage (reducing switch $R_{\text{on}}$) and provides a low-impedance drive isolating the sampling network from the preceding stage.

![Figure 6](./figures/figure_06.png)

*Figure 6: Proposed double-sampled, time-interleaved ADC circuit architecture.*

![Figure 7](./figures/figure_07.png)

*Figure 7: Clocks showing Sub-SH clocks and 1 GS/s $F_s$ clock.*

## V. Pipelined Sub-ADC Implementation

- **Sub-ADC architecture (Fig. 8):** Each of the 4 physical sub-ADCs delivers 11 bits at 250 MS/s using a double-sampled 125-MHz clock across 3 stages: `3.5 bits` (stage 1, 8$\times$ gain) + `3.5 bits` (stage 2, 8$\times$ gain) + `5-bit flash` (stage 3), resolving 13 raw bits combined to 11 bits by digital correction logic [15].
- **3.5 bits/stage vs. 2.5 bits/stage trade-off (Fig. 9):**
  - Signal swing is maximized to relax $kT/C$ noise, making capacitor matching important.
  - For fixed sampling cap $C$, feedback cap is $C/8$ (3.5b) vs. $C/4$ (2.5b): raw cap-ratio matching is 3 dB worse, but the matching requirement is 6 dB looser, yielding a net **3 dB matching margin** (up to 50% cap reduction if matching-limited, or slightly less when $kT/C$ noise co-dominates) [16], [17].
  - Next-stage capacitive load $C_{L1}$ drops by $\ge 50\%$ per extra bit resolved in stage 1 (opamp load is $C_{L1} + C/8$ vs. $> 2 C_{L1} + C/4$), offsetting the lower feedback factor.
  - Stage-1 opamp settling accuracy relaxes from 9 bits to 8 bits, cutting required opamp bandwidth and power by $\ge 11\%$ [16]–[18].
  - Optimum is 3.5 bits/stage where flash power remains much smaller than opamp power and opamp offset fits within redundancy.
- **Opamp topology (Fig. 10):** Two-stage folded-cascode amplifier with gain-boosting in the first stage (to suppress finite-gain error under the $1/8$ feedback factor), two-stage output for maximum swing, and wide-bandwidth compensation [19], [20] for high UGF and phase margin.
- **Noise & linearity budget:** Sub-ADC targets $> 62\text{ dB}$ SNR and $> 65\text{ dB}$ SFDR so overall linearity is governed by the front-end TI S/H; total noise is split roughly equally between the TI S/H and the Sub-ADC.

![Figure 8](./figures/figure_08.png)

*Figure 8: Block diagram of the 11-bit pipelined Sub-ADC.*

![Figure 9](./figures/figure_09.png)

*Figure 9: Comparison of 3.5 bits/stage to 2.5 bits/stage in a pipelined ADC.*

![Figure 10](./figures/figure_10.png)

*Figure 10: Amplifier topology used in the Sub-ADC.*

## VI. Measurement Results

- **Calibration setup:** No phase-skew correction is used. Only offset (mean subtraction) and gain (RMS normalization) are calibrated individually across the 8 effective Sub-ADC channels (4 physical $\times$ 2 double-sampled phases), performed in software on captured raw Sub-ADC outputs for testing (intended for an on-chip DSP engine).
- **Dynamic linearity & spectrum:**
  - *5-MHz FFT (Fig. 11):* Before gain/offset calibration, $\text{SNDR} \approx 41\text{ dB}$, $\text{SFDR} \approx 43\text{ dB}$; after calibration, $\text{SNDR} = 55\text{ dB}$ and $\text{SFDR} = 58.5\text{ dB}$.
  - *Two-tone 470 & 471 MHz FFT (Fig. 12):* $\text{IM3} = -53.1\text{ dB}$ ($\text{IMD3} < -53\text{ dB}$).
  - *SNR & SNDR vs. $f_{\text{in}}$ (Fig. 14):* Peak SNR is 58.6 dB; peak SNDR is 55.2 dB at low frequency, degrading gradually to 52 dB near Nyquist due to residual charge injection and track-mode distortion in the front-end TI S/H.
  - *Signal/IMD vs. $f_{\text{in}}$ (Fig. 15):* 58 dB at 100 MHz to 53 dB near 500 MHz.
  - *SNDR vs. input power (Fig. 16):* $\sim 60\text{ dB}$ dynamic range at 5 MHz.
- **Static linearity (Fig. 13):** $\text{DNL} = \pm 0.7\text{ LSB}$, $\text{INL} \approx \pm 2\text{ LSB}$ (dominated by front-end sampling network distortion, consistent with $\sim 58\text{ dB}$ SFDR).
- **Die & summary (Fig. 17, Table I):** $0.13\text{-}\mu\text{m}$ dual-gate (1.2 V / 2.5 V) digital CMOS; core power $250\text{ mW}$ and core area $3.5\text{ mm}^2$ (inclusive of reference buffers and clock generator).

![Figure 11](./figures/figure_11.png)

*Figure 11: FFT at 5 MHz input with and without gain and offset correction.*

![Figure 12](./figures/figure_12.png)

*Figure 12: FFT for two-tone inputs at 470 and 471 MHz, $\text{IMD3} < -53\text{ dB}$.*

![Figure 13](./figures/figure_13.png)

*Figure 13: DNL and INL.*

![Figure 14](./figures/figure_14.png)

*Figure 14: SNR and SNDR versus input frequency.*

![Figure 15](./figures/figure_15.png)

*Figure 15: Signal to IMD versus frequency.*

![Figure 16](./figures/figure_16.png)

*Figure 16: SNDR versus input power.*

![Figure 17](./figures/figure_17.png)

*Figure 17: Zoomed in micrograph of the chip showing 1 GS/s ADC.*

### Table I: ADC Performance Summary

| Parameter | Value |
|---|---|
| Sample rate | 1 GS/s |
| Effective Resolution BW | 500 MHz |
| Resolution | 11 bits |
| Peak SNR | 58.6 dB |
| Peak SNDR | 55 dB |
| SFDR @ 5 MHz | 58.5 dB |
| 2-tone IM3 @ 470 MHz | 53 dB |
| ADC core power | 250 mW |
| ADC core area | $3.5\text{ mm}^2$ |
| Technology | $0.13\text{ }\mu\text{m}$ digital CMOS |
| Core/IO voltage | 1.2 V / 2.5 V |
| FOM ($\text{Power}/(2^{\text{ENOB}} \cdot 2 \cdot \text{ERBW})$) | $0.5\text{ pJ/conversion step}$ |

## VII. Conclusion

- Demonstrates a scalable 1-GS/s 11-bit TI ADC architecture in $0.13\text{-}\mu\text{m}$ digital CMOS that eliminates phase-skew correction while keeping front-end capacitive loading independent of the interleaving factor $N$.
- Combines double-sampling and 3.5-bit/stage pipelined sub-ADCs to achieve 250 mW core power, 58.6 dB SNR, and 55 dB peak SNDR.

## Author Affiliations & Manuscript Info

- **Manuscript history:** Received March 30, 2006; revised August 7, 2006.
- **Affiliation:** All three authors (Sandeep K. Gupta, Michael A. Inerfield, Jingbo Wang) are with Teranetics Inc., Santa Clara, CA 95054 USA (`sgupta@teranetics.com`).

## References

[1] R. Spencer, "Analog front ends for Ethernet on copper," July 2003 Plenary Week 10GBASE-T Study Group Meeting [Online]. Available: http://www.ieee802.org/3/10GBT/public/jul03/spencer_1_0703.pdf  
[2] W. C. Black, Jr. and D. A. Hodges, "Time interleaved converter arrays," *IEEE J. Solid-State Circuits*, vol. SC-15, no. 6, pp. 1022–1029, Dec. 1980.  
[3] C. S. G. Conroy, D. W. Cline, and P. R. Gray, "An 8-b 85-MS/s parallel pipeline A/D converter in $1\text{-}\mu\text{m}$ CMOS," *IEEE J. Solid-State Circuits*, vol. 28, no. 4, pp. 447–454, Apr. 1993.  
[4] N. Kurosawa, H. Kobayashi, K. Maruyama, H. Sugawara, and K. Kobayashi, "Explicit analysis of channel mismatch effects in time-interleaved ADC systems," *IEEE Trans. Circuits Syst. I, Fundam. Theory Appl.*, vol. 48, no. 3, pp. 261–271, Mar. 2001.  
[5] C. Vogel and G. Kubin, "Analysis and compensation of nonlinearity mismatches in time-interleaved ADC arrays," in *Proc. IEEE Int. Symp. Circuits and Systems*, May 2004, vol. 1, pp. I-593–I-596.  
[6] S. M. Jamal, D. Fu, N. C.-J. Chang, P. J. Hurst, and S. H. Lewis, "A 10-bit 120-Msample/s time-interleaved analog-to-digital converter with digital background calibration," *IEEE J. Solid-State Circuits*, vol. 37, no. 12, pp. 1618–1627, Dec. 2002.  
[7] K. C. Dyer, D. Fu, S. H. Lewis, and P. J. Hurst, "An analog background calibration technique for time-interleaved analog-to-digital converters," *IEEE J. Solid-State Circuits*, vol. 33, no. 12, pp. 1912–1919, Dec. 1998.  
[8] K. Poulton, R. Neff, B. Setterberg, B. Wuppermann, T. Kopley, R. Jewett, J. Pernillo, C. Tan, and A. Montijo, "A 20 GS/s 8b ADC with a 1 MB memory in 0.18 um CMOS," in *IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers*, Feb. 2003, pp. 318–319.  
[9] D. Fu, K. C. Dyer, S. H. Lewis, and P. J. Hurst, "A digital background calibration technique for time-interleaved analog-to-digital converters," *IEEE J. Solid-State Circuits*, vol. 33, no. 12, pp. 1904–1911, Dec. 1998.  
[10] S. Gupta, M. Choi, M. Inerfield, and J. Wang, "A 1 GS/s 11b time-interleaved ADC in $0.13\text{-}\mu\text{m}$ CMOS," in *IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers*, Feb. 2006, pp. 576–577.  
[11] S. Gupta and O. Zabroda, "High-speed sampling architectures," U.S. Patent 7,015,842, Mar. 21, 2006.  
[12] S. Gupta, "Double-sampled, time-interleaved analog to digital converter," U.S. Patent 7,075,471, Jul. 11, 2006.  
[13] S. Gupta and V. Fong, "A 64-MHz clock-rate SD ADC with 88 dB SNDR and $-105$-dB IM3 distortion at a 1.5-MHz signal frequency," *IEEE J. Solid-State Circuits*, vol. 37, no. 12, pp. 1653–1661, Dec. 2002.  
[14] H. Pan, M. Segami, M. Choi, J. Cao, and A. Abidi, "A 3.3-V 12-b 50-MS/s A/D converter in $0.6\text{ }\mu\text{m}$ CMOS with over 80-dB SFDR," *IEEE J. Solid-State Circuits*, vol. 35, no. 12, pp. 1769–1780, Dec. 2000.  
[15] P. Bogner, F. Kuttner, C. Kropf, T. Hartig, M. Burian, and H. Eul, "A 14b 100 MS/s digitally self-calibrated pipelined ADC in $0.13\text{-}\mu\text{m}$ CMOS," in *IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers*, Feb. 2006, pp. 224–225.  
[16] W. Yang, D. Kelly, I. Mehr, M. T. Sayuk, and L. Singer, "A 3-V 340-mW 14-b 75-MSample/s CMOS ADC with 85-dB SFDR at Nyquist input," *IEEE J. Solid-State Circuits*, vol. 36, no. 12, pp. 1931–1936, Dec. 2001.  
[17] L. Singer, S. Ho, M. Timko, and D. Kelly, "A 12-b 65-Msample/s CMOS ADC with 82-dB SFDR at 120 MHz," in *IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers*, Feb. 2000, pp. 38–39.  
[18] D. Cline and P. R. Gray, "A power optimized 13-b 5-Msample/s pipelined analog-to-digital converter in $1.2\text{-}\mu\text{m}$ CMOS," *IEEE J. Solid-State Circuits*, vol. 31, no. 3, pp. 294–303, Mar. 1996.  
[19] B. K. Ahuja, "An improved frequency response compensation technique for CMOS operational amplifiers," *IEEE J. Solid-State Circuits*, vol. SC-18, no. 6, pp. 629–633, Dec. 1983.  
[20] D. B. Ribner and M. A. Copeland, "Design technique for cascoded CMOS op amps, with improved PSRR and common-mode input range," *IEEE J. Solid-State Circuits*, vol. SC-19, no. 6, pp. 919–925, Dec. 1984.  
