# A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture

## Bibliographic information

| Field | Value |
|---|---|
| Authors | Sandeep K. Gupta, Michael A. Inerfield, Jingbo Wang |
| Affiliations | Teranetics Inc., Santa Clara, CA 95054 USA |
| Venue | IEEE Journal of Solid-State Circuits |
| Venue type | journal |
| Year | 2006 |
| Volume / issue / pages | Vol. 41, No. 12, pp. 2650-2657 |
| Paper DOI | 10.1109/JSSC.2006.884331 |
| arXiv | Not applicable |
| URL | https://doi.org/10.1109/JSSC.2006.884331 |
| Keywords | Analog-to-digital conversion, double-sampling, ENOB, figure of merit (FOM), high-accuracy ADC, high-speed ADC, offset and gain error, phase skew correction, pipeline ADC, sampling networks, switched-capacitor circuits, time-interleaving, timing |
| Open access | No (IEEE Xplore) |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents a 1-GS/s, 11-bit time-interleaved (TI) ADC in 0.13-um dual-gate (1.2 V/2.5 V) digital CMOS targeting 10GBASE-T Ethernet receivers.
- Uses a single Nyquist-rate ($F_s = 1\text{ GS/s}$) bootstrapped main sampling switch followed by $N/2 = 4$ double-sampled, subsampled TI S/H stages ($N = 8$ effective channels) with $< 1/N$ duty-cycle subsampling clocks, eliminating sub-ADC phase-skew distortion while keeping front-end capacitive loading independent of $N$.
- Deliberately opens the main $F_s$ switch before the summing-junction switches (violating bottom-plate sampling) and recovers linearity via switch bootstrapping and a source-follower pre-driver.
- Each physical sub-ADC is a 3-stage double-sampled pipelined ADC (`3.5 b + 3.5 b + 5 b`) at 125 MHz (250 MS/s effective), yielding 58.6 dB peak SNR, 55 dB peak SNDR, 58.5 dB SFDR (5 MHz), $> 53\text{ dB}$ IM3 (470/471 MHz), 250 mW core power, and $3.5\text{ mm}^2$ core area ($\text{FOM} = 0.5\text{ pJ/conv-step}$).

## Problem statement

Realizing $> 8$-bit resolution at $\ge 1\text{ GS/s}$ in 0.13-um CMOS for 10GBASE-T Ethernet (800 Msymbols/s per UTP pair, 1 GS/s with margin) is impractical with single-channel pipelined, SAR, or folding-interpolating ADCs, while flash ADCs become power- and area-prohibitive above 8 bits. Conventional TI ADCs face a trade-off between two bottlenecks:
1. A full-rate ($F_s$) front-end S/H eliminates sub-ADC phase skew [2], [3], but $N/2$ sub-ADCs simultaneously load the S/H during tracking, preventing scaling to large interleaving factors $N$.
2. Removing the front-end S/H improves bandwidth scalability, but sub-S/H clock phase skew directly degrades SNR and requires complex broadband DSP or hardware timing calibration [6], [8].

## Motivation

- **Impairment-budgeted wireline ADC specs:** Designing a 10GBASE-T ADC to a flat ENOB target over-specifies nonlinearity and jitter (e.g., $\sim 100\text{ fs}$ for 11-bit ENOB or $\sim 500\text{ fs}$ for 9-bit ENOB at 1 GS/s [1]). Because UTP channel insertion loss (IL) attenuates high-frequency signal power, lower-order nonlinearity products and jitter noise roll off with the signal spectrum, whereas flat quantization/device noise limits high-frequency capacity. Budgeting separately gives $\text{SNR} \ge 58\text{ dB}$ and $\text{THD} \ge 53\text{ dB}$ (low frequency, relaxing toward $\sim 40\text{ dB}$ at high frequency), with 11-bit resolution chosen to make quantization noise negligible.
- **Scalable TI front-end:** A TI architecture is needed that preserves the skew-immunity of a single $F_s$ sampler while keeping its capacitive load constant ($1\times$ sub-sampler) regardless of $N$, and enabling double-sampling to maximize opamp utilization.

## Prior art

- **TI arrays & parallel pipelines ([2], [3]):** Black and Hodges [2] introduced TI ADC arrays; Conroy et al. [3] demonstrated parallel pipelined ADCs. Conventional front-end S/H topologies suffer from $N/2$ capacitive loading during tracking.
- **Channel mismatch analysis & calibration ([4]–[9]):** Kurosawa et al. [4] and Vogel/Kubin [5] analyzed offset, gain, timing, bandwidth, and nonlinearity mismatches. Analog/digital background calibration [6], [7], [9] and timing calibration (e.g., Poulton et al. [8] at 20 GS/s, 8 bits) add hardware complexity, test-signal generation, or broadband limitations.
- **Author's prior disclosures ([10]–[12]):** ISSCC 2006 conference paper [10] and U.S. Patents 7,015,842 [11] and 7,075,471 [12] by Gupta et al. cover the scalable $< 1/N$ duty-cycle sampling and double-sampled TI architecture.
- **Multi-bit pipelined stages & opamp compensation ([13]–[20]):** Bootstrapped switches [13], [14], 3.5-bit/stage pipelining [15]–[18], and Ahuja/Ribner-Copeland wide-bandwidth opamp compensation [19], [20] inform the sub-ADC and front-end switch design.

## Category of work

Primary: `ti-adc`  
Secondary: `pipelined-adc`, `circuit-design`  
Note: Scalable Nyquist-switch-front-end time-interleaved architecture with double-sampled 3.5-bit/stage pipelined sub-ADCs.

## Method / approach

- **Scalable $< 1/N$ duty-cycle TI S/H (Fig. 4, Fig. 6, Fig. 7):**
  - A single main sampling switch operates at $F_s = 1\text{ GS/s}$, followed by $N/2 = 4$ double-sampled switched-capacitor S/H channels ($N = 8$ effective paths at $F_s/N = 125\text{ MHz}$).
  - Nonoverlapping ~50% clocks `p1e[i]`, `p2e[i]` fall earlier than `p1[i]`, `p2[i]`. Short-duty-cycle clocks `p1_s[i]`, `p2_s[i]` have duty cycle $< 1/N$ ($< 12.5\%$).
  - Each ping-pong capacitor ($C_{\text{ping}}, C_{\text{pong}}$) loads the main $F_s$ switch only when both `pxe[i]` and `px_s[i]` are high, so at most **one** sub-sampler loads the main switch at any time (independent of $N$).
  - The $F_s$ switch turns off **first**, followed by summing-junction clocks `pxe[i]` ($x=1,2$), and finally `px_s[i]`. Because the sampling instant is defined by the single $F_s$ switch (while sub-clocks turn off during $F_s$ off-time), sub-ADC phase skew does not degrade SNDR.
  - Charge transfer to the virtual-ground opamp produces a true S/H waveform with equally spaced transitions for double-sampling.
- **Linearization under bottom-plate violation:**
  - Opening the signal-conducting $F_s$ switch before the summing-junction switch violates standard bottom-plate sampling. Linearity is maintained via a bootstrapped main $F_s$ switch (constant $V_{gs}$) [13], [14] preceded by a source-follower driver that lowers the common-mode voltage (reducing $R_{\text{on}}$) and isolates the sampling network.
- **Double-sampled 11-bit pipelined sub-ADC (Fig. 8, Fig. 9, Fig. 10):**
  - Each of the 4 physical sub-ADCs runs at 125 MHz (250 MS/s double-sampled) with 3 stages: `3.5 b` (8$\times$ gain) + `3.5 b` (8$\times$ gain) + `5-bit flash` = 13 raw bits, digitally corrected to 11 bits.
  - Using 3.5 bits/stage instead of 2.5 bits/stage gives a net 3 dB matching margin (6 dB looser requirement vs. 3 dB worse $C$ to $C/8$ ratio), halves next-stage load $C_{L1}$ ($C_{L1}+C/8$ vs. $>2C_{L1}+C/4$), and relaxes stage-1 opamp settling from 9 to 8 bits ($\ge 11\%$ opamp power savings).
  - Opamp is a two-stage folded-cascode with gain-boosting in stage 1 (high DC gain for $1/8$ feedback factor), two-stage output for maximum swing, and wide-bandwidth compensation [19], [20]. Sub-ADC targets $> 62\text{ dB}$ SNR and $> 65\text{ dB}$ SFDR; noise is split roughly equally between the TI S/H and sub-ADC.
- **Offset and gain calibration:**
  - Only per-channel offset (mean subtraction) and gain (RMS normalization) across the 8 effective sub-ADCs are required; no phase-skew calibration is used.

## Experimental setup

- Fabricated in a dual-gate 1.2 V / 2.5 V, 0.13-um digital CMOS process; core area $3.5\text{ mm}^2$ (including reference buffers and clock generator).
- Raw digital outputs from the 8 effective sub-ADCs were captured directly during testing, and offset/gain calibration plus phase-ordered interleaving were applied in software (emulating an on-chip DSP engine).
- Characterized at $F_s = 1\text{ GS/s}$ using 5-MHz single-tone FFTs (with/without calibration), 470/471-MHz two-tone IMD3 FFT, code-density DNL/INL, frequency sweeps (SNR/SNDR up to 400 MHz, Signal/IMD from 100–500 MHz), and input-power sweeps at 5 MHz.

## Results summary

- **Dynamic performance (5 MHz):** Uncalibrated SNDR $\approx 41\text{ dB}$, SFDR $\approx 43\text{ dB}$; after offset/gain calibration, SNDR = 55 dB (55.2 dB peak) and SFDR = 58.5 dB. Peak SNR = 58.6 dB; dynamic range $\approx 60\text{ dB}$.
- **High-frequency performance:** SNDR degrades gradually to 52 dB near 400 MHz (limited by residual charge injection and track-mode distortion in the front-end S/H). Two-tone IM3 at 470/471 MHz is $-53.1\text{ dB}$ ($> 53\text{ dB}$ SFDR); Signal/IMD spans 58 dB (100 MHz) to 53 dB (~500 MHz).
- **Static linearity:** $\text{DNL} = \pm 0.7\text{ LSB}$, $\text{INL} \approx \pm 2\text{ LSB}$ (dominated by front-end sampling network distortion).
- **Power, area, FOM:** 250 mW core power, $3.5\text{ mm}^2$ core area, $\text{FOM} = \text{Power}/(2^{\text{ENOB}} \cdot 2 \cdot \text{ERBW}) = 0.5\text{ pJ/conversion step}$ at $\text{ERBW} = 500\text{ MHz}$.

## Contributions

- A scalable TI ADC architecture using a single $F_s$ main sampling switch and $< 1/N$ duty-cycle subsampled double-sampled S/Hs, eliminating phase-skew calibration while keeping capacitive loading independent of $N$.
- Demonstration that bootstrapping and source-follower driving of the main $F_s$ switch sustain $> 58\text{ dB}$ low-frequency linearity and $> 53\text{ dB}$ high-frequency IM3 despite deliberately violating bottom-plate sampling order.
- Power-optimized 3.5-bit/stage double-sampled 11-bit pipelined sub-ADC with gain-boosted two-stage folded-cascode opamps, achieving 55 dB SNDR and 58.6 dB SNR at 1 GS/s in 250 mW (`0.5 pJ/conv-step`) in 0.13-um digital CMOS.
- Impairment-separated specification methodology for high-IL wireline channels (budgeting noise, nonlinearity, and jitter independently rather than targeting a flat ENOB).

## Innovations

- **Constant-load skew-immune TI front-end:** Combines the skew immunity of a single $F_s$ sampler [2] with $N$-independent capacitive loading by gating each sub-sampler's connection to the main switch with $< 1/N$ duty-cycle pulses (`px_s[i]`), and converts the resulting T/H concept into a virtual-ground double-sampled S/H.
- **Controlled bottom-plate violation:** Analysis: Trading strict bottom-plate sampling order (opening $F_s$ before summing-junction switches `pxe[i]`) for architectural simplicity and skew immunity, relying on $V_{gs}$ bootstrapping [13], [14] and source-follower isolation to keep charge-injection distortion below the 10GBASE-T target.
- **3.5-bit/stage double-sampled pipeline optimization:** Extends multi-bit stage scaling arguments [16]–[18] to a 3.5 b + 3.5 b + 5 b double-sampled sub-ADC in 0.13-um CMOS.

## Novelty assessment

| Field | Value |
|---|---|
| Novelty score | 4 / 5 |
| Closest priors | [2], [6], [8], [10], [16] |
| Delta vs priors | Analysis: Eliminates sub-ADC phase-skew calibration (unlike [6], [8]) while reducing front-end S/H capacitive loading by $N/2\times$ compared to conventional full-rate S/H TI arrays [2], [3], and integrates double-sampling directly into the virtual-ground sub-S/H. |
| Corpus peers used | none (no matching peer digests in corpus) |
| Confidence | high |

### Relative to cited references

- vs [2], [3]: Conventional front-end S/H TI ADCs load the main S/H with $N/2$ sub-ADCs simultaneously; this work reduces loading to 1 sub-sampler at any instant via $< 1/N$ duty-cycle `px_s[i]` clocks and adds double-sampling.
- vs [6], [8]: Prior calibrated TI ADCs eliminate the front-end S/H and rely on broadband-limited DSP [6] or complex hardware timing calibration [8]; this work avoids phase-skew calibration entirely via a single bootstrapped $F_s$ switch.
- vs [10]–[12]: Same authors' ISSCC 2006 paper [10] and patents [11], [12]; this JSSC paper provides the full architectural derivation, bottom-plate violation trade-off, 3.5-bit/stage opamp/matching analysis, and complete silicon characterization.
- vs [16]–[18]: Applies established multi-bit stage scaling and power optimization to a 3.5-bit/stage double-sampled 250-MS/s sub-ADC.

### Score rationale

Analysis: Strong architectural innovation (`4 / 5`) that cleanly resolves the classic loading-vs-skew dilemma in high-speed TI ADCs without requiring timing calibration, backed by full 0.13-um silicon measurements at 1 GS/s and 0.5 pJ/conv-step. Not scored 5/5 because the core concept was previously disclosed by the same authors in [10]–[12] and relies on standard gain/offset calibration and known bootstrapping/pipelined techniques.

## Limitations and future work

- **Bottom-plate sampling violation:** Opening the main $F_s$ switch before `pxe[i]` introduces signal-dependent charge injection and track-mode distortion, limiting high-frequency SNDR (55.2 dB at 5 MHz to 52 dB near 400 MHz) and INL ($\pm 2\text{ LSB}$).
- **Off-chip calibration in test:** Gain and offset calibration were performed in software on captured raw sub-ADC data rather than demonstrated with an active on-chip DSP engine.
- **No explicit future work listed by authors**, though Analysis: reducing front-end switch charge injection and integrating on-chip background gain/offset calibration would further improve Nyquist SNDR and system completeness.

## Research opportunity

- Analysis: Investigate dummy-switch or differential charge-cancellation schemes on the main $F_s$ switch to mitigate the bottom-plate violation distortion and push Nyquist SNDR above 55 dB.
- Analysis: Replace the power-hungry 3.5-bit/stage gain-boosted pipelined sub-ADCs (250 mW total) with modern SAR or pipelined-SAR sub-ADCs behind the same $< 1/N$ duty-cycle front-end switch to scale FOM below 50 fJ/conv-step.
- Analysis: Formalize the maximum $N$ limit imposed by multi-phase `< 1/N` clock generation jitter and routing parasitics at $> 10\text{ GS/s}$.

## Pros and cons

### Pros

- Eliminates sub-ADC phase-skew calibration while keeping main-switch capacitive load independent of $N$.
- Achieves 58.6 dB SNR, 55 dB peak SNDR, and $> 53\text{ dB}$ two-tone IM3 at 1 GS/s in 0.13-um digital CMOS with a competitive 0.5 pJ/conv-step FOM.
- Clear impairment-budgeted design methodology tailored to high-insertion-loss wireline channels.

### Cons

- Deliberate violation of bottom-plate sampling limits high-frequency SNDR (52 dB at 400 MHz) and INL ($\pm 2\text{ LSB}$).
- Requires generating $N$ nonoverlapping, short-duty-cycle ($< 1/N$) clock phases (`px_s[i]`) at 125 MHz with tight edge placement relative to the 1-GHz $F_s$ clock.
- Gain and offset calibration were executed in software during measurement rather than on-chip.

## Benchmarks and tables

### Table 1: ADC PERFORMANCE SUMMARY

Source page 7.  
Asset: [table_01.png](./tables/table_01.png)

| Parameter | Value |
|---|---|
| Sample rate | 1 GS/s |
| Effective Resolution BW | 500MHz |
| Resolution | 11 bits |
| Peak SNR | 58.6 dB |
| Peak SNDR | 55 dB |
| SFDR @ 5MHz | 58.5 dB |
| 2-tone IM3 @ 470 MHz | 53 dB |
| ADC core power | 250 mW |
| ADC core area | 3.5 mm^2 |
| Technology | 0.13 um digital CMOS |
| Core/IO voltage | 1.2V/2.5V |
| FOM (Power/2^ENOB*2*ERBW) | 0.5pJ/conversion step |

## Figures

### Figure 1: ADC impairments in a communication system.

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: Conceptual spectrum showing received signal rolling off with channel insertion loss, flat signal-independent quantization/device noise, and nonlinearity noise tracking the signal roll-off.*

### Figure 2: First conventional architecture.

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Conventional TI ADC with a full-rate $F_s$ front-end S/H and $N=4$ sub-ADCs; $N/2$ channels load the S/H simultaneously during tracking.*

### Figure 3: Second conventional architecture.

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Conventional TI ADC without a front-end S/H; each sub-ADC has its own sub-S/H at $F_s/N$, making it sensitive to clock phase skew.*

### Figure 4: Development of new architecture.

![Figure 4](./figures/figure_04.png)

*Page 3. Interpretation: Conceptual front-end $F_s$ switch followed by $N$ subsamplers with $< 1/N$ duty-cycle clocks `p[1]..p[N]` so only one subsampler loads the main switch at a time.*

### Figure 5: Track and hold nature of the circuit in Fig. 4.

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Timing waveform showing the track ($T_1$) and hold ($T_2$) intervals of the conceptual Fig. 4 circuit, motivating conversion to a true S/H.*

### Figure 6: Proposed double-sampled, time-interleaved ADC circuit architecture.

![Figure 6](./figures/figure_06.png)

*Page 4. Interpretation: Full architecture with source-follower-driven bootstrapped main $F_s$ switch, $N/2$ double-sampled $C_{\text{ping}}/C_{\text{pong}}$ S/H networks, virtual-ground opamp, and 3-stage pipelined sub-ADCs.*

### Figure 7: Clocks showing Sub-SH clocks and 1 GS/s Fs clock.

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Timing diagram for the 1-GS/s $F_s$ clock, `p2e[1]`, `p1e[1]`, `p1[1]`, `p2[1]`, and $< 1/N$ duty-cycle `p1_s[1]`, `p2_s[1]` plus `p2_s[2..4]`.*

### Figure 8: Block diagram of the 11-bit pipelined Sub-ADC.

![Figure 8](./figures/figure_08.png)

*Page 5. Interpretation: Three-stage 11-bit pipelined sub-ADC (`4-bit stage 8X gain` + `4-bit stage 8X gain` + `5-bit flash`, 13 raw bits reduced to 11-bit output).*

### Figure 9: Comparison of 3.5 bits/stage to 2.5 bits/stage in a pipelined ADC.

![Figure 9](./figures/figure_09.png)

*Page 5. Interpretation: Switched-capacitor MDAC comparison showing $(C, C/8, C_{L1})$ for 3.5 b/stage (8X) versus $(>C, >C/4, 2 C_{L1})$ for 2.5 b/stage (4X).*

### Figure 10: Amplifier topology used in the Sub-ADC.

![Figure 10](./figures/figure_10.png)

*Page 5. Interpretation: Two-stage folded-cascode opamp with gain-boosting in stage 1, wide-bandwidth Miller/cascode compensation, and CMFB.*

### Figure 11: FFT at 5 MHz input with and without gain and offset correction.

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: Measured 1-GS/s FFT at 5 MHz before (top, SNDR ~41 dB, SFDR ~43 dB) and after (bottom, SNDR 55 dB, SFDR 58.5 dB) software gain/offset correction.*

### Figure 12: FFT for two-tone inputs at 470 and 471 MHz, IMD3 < -53 dB.

![Figure 12](./figures/figure_12.png)

*Page 6. Interpretation: Measured two-tone FFT at 470 and 471 MHz with zoomed inset showing $\text{SFDR}(\text{Signal/IM3}) = 53.1\text{ dB}$.*

### Figure 13: DNL and INL.

![Figure 13](./figures/figure_13.png)

*Page 6. Interpretation: Measured static linearity showing $\text{DNL} = \pm 0.7\text{ LSB}$ and $\text{INL} \approx \pm 2\text{ LSB}$ (plotted over 2048 codes).*

### Figure 14: SNR and SNDR versus input frequency.

![Figure 14](./figures/figure_14.png)

*Page 6. Interpretation: Measured SNR (~58.6 dB peak, ~57.6 dB at 400 MHz) and SNDR (55.2 dB peak, ~52 dB at 400 MHz) versus input frequency.*

### Figure 15: Signal to IMD versus frequency.

![Figure 15](./figures/figure_15.png)

*Page 6. Interpretation: Measured two-tone Signal/IMD versus highest input tone frequency, from 58 dB at 100 MHz to ~53 dB near 470-500 MHz.*

### Figure 16: SNDR versus input power.

![Figure 16](./figures/figure_16.png)

*Page 6. Interpretation: Measured SNDR at 5 MHz versus input power (dBm), showing ~60 dB dynamic range.*

### Figure 17: Zoomed in micrograph of the chip showing 1 GS/s ADC.

![Figure 17](./figures/figure_17.png)

*Page 7. Interpretation: Die micrograph highlighting the High Speed SH and 4 sub-SH block on the left and the 4 Sub-ADCs on the right ($3.5\text{ mm}^2$ core).*

## Reproducibility

| Artifact | Link / status |
|---|---|
| Code | Not reported |
| Data | Not reported |
| Supplement | Not reported |

## References

1. R. Spencer, "Analog front ends for Ethernet on copper," July 2003 Plenary Week 10GBASE-T Study Group Meeting [Online]. Available: http://www.ieee802.org/3/10GBT/public/jul03/spencer_1_0703.pdf
2. W. C. Black, Jr. and D. A. Hodges, "Time interleaved converter arrays," IEEE J. Solid-State Circuits, vol. SC-15, no. 6, pp. 1022-1029, Dec. 1980.
3. C. S. G. Conroy, D. W. Cline, and P. R. Gray, "An 8-b 85-MS/s parallel pipeline A/D converter in 1-um CMOS," IEEE J. Solid-State Circuits, vol. 28, no. 4, pp. 447-454, Apr. 1993.
4. N. Kurosawa, H. Kobayashi, K. Maruyama, H. Sugawara, and K. Kobayashi, "Explicit analysis of channel mismatch effects in time-interleaved ADC systems," IEEE Trans. Circuits Syst. I, Fundam. Theory Appl., vol. 48, no. 3, pp. 261-271, Mar. 2001.
5. C. Vogel and G. Kubin, "Analysis and compensation of nonlinearity mismatches in time-interleaved ADC arrays," in Proc. IEEE Int. Symp. Circuits and Systems, May 2004, vol. 1, pp. I-593-I-596.
6. S. M. Jamal, D. Fu, N. C.-J. Chang, P. J. Hurst, and S. H. Lewis, "A 10-bit 120-Msample/s time-interleaved analog-to-digital converter with digital background calibration," IEEE J. Solid-State Circuits, vol. 37, no. 12, pp. 1618-1627, Dec. 2002.
7. K. C. Dyer, D. Fu, S. H. Lewis, and P. J. Hurst, "An analog background calibration technique for time-interleaved analog-to-digital converters," IEEE J. Solid-State Circuits, vol. 33, no. 12, pp. 1912-1919, Dec. 1998.
8. K. Poulton, R. Neff, B. Setterberg, B. Wuppermann, T. Kopley, R. Jewett, J. Pernillo, C. Tan, and A. Montijo, "A 20 GS/s 8b ADC with a 1 MB memory in 0.18 um CMOS," in IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers, Feb. 2003, pp. 318-319.
9. D. Fu, K. C. Dyer, S. H. Lewis, and P. J. Hurst, "A digital background calibration technique for time-interleaved analog-to-digital converters," IEEE J. Solid-State Circuits, vol. 33, no. 12, pp. 1904-1911, Dec. 1998.
10. S. Gupta, M. Choi, M. Inerfield, and J. Wang, "A 1 GS/s 11b time-interleaved ADC in 0.13-um CMOS," in IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers, Feb. 2006, pp. 576-577.
11. S. Gupta and O. Zabroda, "High-speed sampling architectures," U.S. Patent 7,015,842, Mar. 21, 2006.
12. S. Gupta, "Double-sampled, time-interleaved analog to digital converter," U.S. Patent 7,075,471, Jul. 11, 2006.
13. S. Gupta and V. Fong, "A 64-MHz clock-rate SD ADC with 88 dB SNDR and -105-dB IM3 distortion at a 1.5-MHz signal frequency," IEEE J. Solid-State Circuits, vol. 37, no. 12, pp. 1653-1661, Dec. 2002.
14. H. Pan, M. Segami, M. Choi, J. Cao, and A. Abidi, "A 3.3-V 12-b 50-MS/s A/D converter in 0.6 um CMOS with over 80-dB SFDR," IEEE J. Solid-State Circuits, vol. 35, no. 12, pp. 1769-1780, Dec. 2000.
15. P. Bogner, F. Kuttner, C. Kropf, T. Hartig, M. Burian, and H. Eul, "A 14b 100 MS/s digitally self-calibrated pipelined ADC in 0.13-um CMOS," in IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers, Feb. 2006, pp. 224-225.
16. W. Yang, D. Kelly, I. Mehr, M. T. Sayuk, and L. Singer, "A 3-V 340-mW 14-b 75-MSample/s CMOS ADC with 85-dB SFDR at Nyquist input," IEEE J. Solid-State Circuits, vol. 36, no. 12, pp. 1931-1936, Dec. 2001.
17. L. Singer, S. Ho, M. Timko, and D. Kelly, "A 12-b 65-Msample/s CMOS ADC with 82-dB SFDR at 120 MHz," in IEEE Int. Solid-State Circuits Conf. Dig. Tech. Papers, Feb. 2000, pp. 38-39.
18. D. Cline and P. R. Gray, "A power optimized 13-b 5-Msample/s pipelined analog-to-digital converter in 1.2-um CMOS," IEEE J. Solid-State Circuits, vol. 31, no. 3, pp. 294-303, Mar. 1996.
19. B. K. Ahuja, "An improved frequency response compensation technique for CMOS operational amplifiers," IEEE J. Solid-State Circuits, vol. SC-18, no. 6, pp. 629-633, Dec. 1983.
20. D. B. Ribner and M. A. Copeland, "Design technique for cascoded CMOS op amps, with improved PSRR and common-mode input range," IEEE J. Solid-State Circuits, vol. SC-19, no. 6, pp. 919-925, Dec. 1984.

## Extraction notes

- Pass 0: copied `paper.pdf` to bundle; captured 17 figures via `capture_figures.py`; initialized `tables/tables_manifest.json` to `[]` and cropped Table I at 3x via `fitz` into `tables/table_01.png`; generated `audit_manifest.json` and `paper.md` draft.
- Pass 1: drafted `analysis.md` (UTF-8), `paper.md`, `complexity.md`, and `rating.md`.

### Pass 2 audit log:

- Page 1: Verified title, authors (Sandeep K. Gupta, Michael A. Inerfield, Jingbo Wang), Teranetics Inc. affiliation, DOI `10.1109/JSSC.2006.884331`, JSSC Vol. 41 No. 12 pp. 2650-2657 Dec. 2006, Abstract, Section I (10GBASE-T 800 Msymbols/s, 1 GS/s target), Section II start, and Fig. 1.
- Page 2: Verified Section II completion (100 fs / 500 fs jitter, 58 dB SNR, 53 dB -> 40 dB THD, 11-bit choice), Section III (conventional TI architectures), Fig. 2, and Fig. 3.
- Page 3: Verified Section IV start (conceptual `< 1/N` duty-cycle architecture, T/H limitations, double-sampling motivation, `N = 8` / 4 physical sub-ADCs), Fig. 4, and Fig. 5.
- Page 4: Verified Section IV completion (Fig. 6 double-sampled TI schematic, Fig. 7 clock diagram, `Fs` off before `pxe[i]` before `px_s[i]`, bootstrapped switch + source follower).
- Page 5: Verified Section V (250 MS/s / 125 MHz sub-ADC, 3.5b + 3.5b + 5b, matching/load/settling comparison vs 2.5b/stage, two-stage gain-boosted folded-cascode opamp, >62 dB SNR / >65 dB SFDR), Fig. 8, Fig. 9, and Fig. 10.
- Page 6: Verified Section VI start (software offset/gain calibration across 8 effective channels) and Figs. 11-16.
- Page 7: Verified Section VI completion (uncalibrated/calibrated FFTs, 470/471 MHz IM3, DNL/INL, SNR/SNDR/IMD/DR, 250 mW, 3.5 mm^2), Fig. 17, Table I (`ADC PERFORMANCE SUMMARY`), Section VII Conclusion, and Reference [1].
- Page 8: Verified References [2]-[20] (complete 20-entry bibliography) and author biographies.

### Pass 3 accuracy audit:

- Verified: All 17 figure captions and visual crops match `audit_pages/page01_render.png`..`page08_render.png`; Table I all 12 rows verified cell-by-cell against `tables/table_01.png`; all 20 references verified against pages 7-8; all key metrics (`1 GS/s`, `11 bits`, `58.6 dB` SNR, `55 dB` peak SNDR, `58.5 dB` SFDR, `53 dB` IM3, `250 mW`, `3.5 mm^2`, `0.5 pJ/conv-step`, `±0.7 LSB` DNL, `±2 LSB` INL) cross-checked against rendered pages.
- Corrected: Restored math/symbol characters missing from the PDF text layer (`0.13-um`, `~100 fs`, `~500 fs`, `N`, `F_s`, `kT/C`, `±0.7 LSB`, `±2 LSB`, `-53 dB`); re-cropped `figure_12.png` at 3x via `fitz` so the `Frequency (MHz)` x-axis label is not clipped.

### Pass 3: Figure selection

- Fig. 1: `c_column_raster` — tight column raster, excludes title and header.
- Fig. 2: `c_column_raster` — tight column raster, excludes body text above.
- Fig. 3: `c_column_raster` — tight column raster, excludes Fig. 2 caption.
- Fig. 4: `c_column_raster` — tight column raster, excludes page header.
- Fig. 5: `c_column_raster` — tight column raster, excludes page header.
- Fig. 6: `d_full_width_raster` — full-width raster, excludes page header.
- Fig. 7: `c_column_raster` — tight column raster, excludes Fig. 6 caption.
- Fig. 8: `c_column_raster` — tight column raster, excludes page header.
- Fig. 9: `c_column_raster` — tight column raster, excludes Fig. 8 caption.
- Fig. 10: `c_column_raster` — tight column raster, excludes page header.
- Fig. 11: `c_column_raster` — tight column raster, excludes page header.
- Fig. 12: `a_column_vector` — selected via `select_figure.py`, then manually re-cropped at 3x via `fitz` to include `Frequency (MHz)` x-axis label.
- Fig. 13: `c_column_raster` — tight column raster, excludes Fig. 12 caption.
- Fig. 14: `c_column_raster` — tight column raster, excludes page header.
- Fig. 15: `c_column_raster` — tight column raster, excludes Fig. 14 caption.
- Fig. 16: `c_column_raster` — tight column raster, excludes Fig. 15 caption.
- Fig. 17: `d_full_width_raster` — full-width raster, excludes page header.
