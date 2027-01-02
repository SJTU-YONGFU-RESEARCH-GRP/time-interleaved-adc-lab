# A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors

## Bibliographic information

| Field | Value |
|-------|-------|
| Authors | Chi Ho Law, Paul J. Hurst, Stephen H. Lewis |
| Affiliations | Solid-State Circuits Research Laboratory, Dept. of Electrical and Computer Engineering, University of California, Davis, CA 95616 USA (C. H. Law now with Exar Corporation, Fremont, CA 94538 USA) |
| Venue | IEEE Journal of Solid-State Circuits (JSSC) |
| Venue type | journal |
| Year | 2010 |
| Volume / issue / pages | Vol. 45, No. 10, pp. 2091–2103 (Oct. 2010) |
| Paper DOI | https://doi.org/10.1109/JSSC.2010.2061630 |
| arXiv | N/A |
| URL | https://ieeexplore.ieee.org/document/5584969 |
| Keywords | Analog-to-digital conversion, CMOS analog integrated circuits, digital background calibration |
| Open access | No |

**PDF:** [paper.pdf](./paper.pdf)

## TL;DR

- Presents an 11-bit, 160-MS/s, four-channel time-interleaved double-sampled pipelined ADC in 0.35-μm 2P4M CMOS.
- Introduces a digital background calibration for interchannel memory errors caused by opamp sharing in double-sampled stages (converging in ~50M samples).
- Extends correlation-based gain and sample-time error calibration from two channels ([2]) to four (and $M$) channels by summing adjacent channel pairs ($y_{12}$ and $y_{23}$) to cancel image-tone interference at $\omega_S/4 \pm \omega_0$.
- Combines 21-tap fractional-delay detection filters ($H_2$–$H_4$) with 61-tap reconstruction filters ($F_1$–$F_4$) to correct timing skew across the full Nyquist band (up to 90% of $f_S/2$).
- At $f_o = 8.7$ MHz, calibration improves SNDR from 44.8 dB to 61.6 dB and SFDR from 47.3 dB to 78.6 dB (peak |INL| from 1.86 to 0.72 LSB; peak |DNL| from 0.83 to 0.39 LSB).

## Problem statement

Time-interleaving $M$ parallel pipelined ADCs multiplies aggregate sampling rate by $M$, but multiplies analog area and power by $M$ and exposes performance to interchannel offset, gain, and sample-time mismatches. Double sampling (sharing each opamp between two $180^\circ$-out-of-phase channels) halves opamp count, area, and power, yet leaves no time to reset opamp summing-node parasitics between phases. Finite opamp gain and nonzero input parasitic capacitance therefore couple residue voltages between paired channels, creating nonlinear interchannel memory errors. Meanwhile, prior correlation-based digital gain and timing calibration [2] only works for two channels because image tones at $\omega_S/4 \pm \omega_0$ in a four-channel array corrupt the timing/gain error detector's DC output.

## Motivation

High-speed communication and instrumentation systems demand wide-bandwidth, high-resolution ADCs without prohibitive power or area overhead. Analog/mixed-signal skew-adjustment circuits ([13]–[15]) risk adding clock jitter, whereas digital calibration avoids clock-path jitter and scales favorably with CMOS technology (Table I estimates calibration power dropping from 1320 mW in 0.35 μm to 170 mW in 0.13 μm). Solving both multi-channel timing/gain detection and double-sampled opamp memory coupling in the digital domain enables area- and power-efficient $M$-channel time-interleaved pipelined ADCs.

## Prior art

- **Time-interleaved ADCs & mismatch analysis:** Black and Hodges [1] introduced TI-ADC arrays; Jenq [4] and Kurosawa et al. [10] analyzed nonuniform sampling spectra and explicit mismatch tones; Conroy et al. [5], Kim et al. [9], Sumanen et al. [6], and Limotyrakis et al. [11] demonstrated high-speed parallel pipelined ADCs.
- **Two-channel digital background calibration:** Fu et al. [3] and Jamal et al. [2], [20] used random-chopper offset calibration and correlation-based gain/timing calibration with adaptive fractional-delay FIR filters, but their gain/timing detectors are restricted to two channels.
- **Analog/mixed-signal skew calibration:** Dyer et al. [7], Wu and Black [13], Wang and Wu [14], and Camarero et al. [15] adjusted sampling instants or analog paths directly, requiring low-jitter analog delay cells.
- **Double sampling & memory errors:** Bright [12] applied double sampling to two-channel pipelined ADCs; Garrity et al. [17] mitigated memory effects via high-gain opamps; Keane et al. [16] analyzed and calibrated single-channel pipeline memory errors, which this work extends across paired double-sampled channels.
- **Multirate filter-bank reconstruction:** Prendergast et al. [19] and Huang & Levy [21] formulated multirate FIR reconstruction filters $F_1$–$F_4$ for four-channel periodic nonuniformly sampled signals.

## Category of work

Primary: `ti-adc`  
Secondary: `calibration-algorithm`  
Note: Four-channel double-sampled pipelined TI-ADC with digital background interchannel memory calibration and multi-channel gain/timing calibration.

## Method / approach

### Architecture Overview
Four parallel 13-stage, 1.5-bit/stage pipelined ADCs operate at $f_S/4 = 40$ MS/s each (aggregate $f_S = 160$ MS/s) with $90^\circ$ clock phase spacing. Channels 1 & 3 and channels 2 & 4 operate $180^\circ$ out of phase and share folded-cascode opamps via double-sampled MDACs (Fig. 16). Digital calibration (executed off-chip in software on truncated 11-bit outputs) proceeds in sequence: (1) interchannel memory calibration, (2) foreground offset subtraction, (3) gain-mismatch calibration, and (4) sample-time error detection and multirate reconstruction.

### Interchannel Memory Error Calibration (Section III-A)
- Uncorrelated 41-stage LFSR pseudo-random sequences $r_1$ and $r_3$ (peak-to-peak amplitude $1/8$ full scale, period $\sim 15$ h) are injected into the DASC outputs of the first three stages in each channel pair.
- Finite opamp gain and summing-node parasitic capacitance couple stage-$i$ residue between channels 1 and 3 with cross-coupling coefficients $m_{13,i}$ and $m_{31,i}$.
- Correlating the digital output of channel 3 with $r_1$ (and channel 1 with $r_3$) in negative feedback adapts estimates $\hat{m}_{13,i}$ and $\hat{m}_{31,i}$ to zero correlation (~50 million samples to converge), after which the memory coupling is subtracted digitally.

### Four-Channel Sample-Time Error Detection & Correction (Section III-B)
- **Detection (bandlimited to $\omega_S/8$):** Channel 3 is calibrated against channel 1 ($\Delta\hat{t}_3$, ~50k samples) using the two-channel detector of [2]. Channel 2 is calibrated using a new detector (Fig. 9) that sums channel 2 with channel 1 ($y_{12} = y_1' + y_2'$) and separately with channel 3 ($y_{23} = y_2' + y_3'$), chops each by $(-1)^n$, delays by $z^{-1}$, multiplies with the unchopped signal, and sums $\sigma_{12} + \sigma_{23}$.
- Because the modulating envelope for $y_{23}$ is shifted by $-90^\circ$ relative to $y_{12}$ at $\omega_S/4$, the unwanted DC products from image tones at $\omega_S/4 \pm \omega_0$ have equal magnitude and opposite sign and cancel in $\sigma_2 = \sigma_{12} + \sigma_{23}$, leaving:

$$\overline{\sigma_2} = \mu_t \cdot \frac{\Delta t_2}{4} \left( \overline{\frac{dy(nT)}{dt} y((n-1)T)} - \overline{\frac{dy((n-1)T)}{dt} y(nT)} \right) \tag{A8}$$

- Channel 4 is then calibrated against channel 2 ($\Delta\hat{t}_4$, ~25k samples after $\Delta\hat{t}_2$, total ~100k samples). Fractional-delay filters $H_2$–$H_4$ use 21-tap causal FIR approximations ($H_1(z) = z^{-10}$).
- **Full-Nyquist Reconstruction (up to $\omega_S/2$):** Using $\Delta\hat{t}_2, \Delta\hat{t}_3, \Delta\hat{t}_4$, four 61-tap upsampled FIR filters $F_1(z)$–$F_4(z)$ satisfy:

$$\sum_{k=1}^{4} F_k(\omega_0) e^{j\omega_0 ((k-1)T + \Delta t_k)} = 4, \quad \sum_{k=1}^{4} F_k\left(\omega_{\text{img}} + \omega_0\right) e^{j\omega_0 ((k-1)T + \Delta t_k)} = 0 \tag{1–4}$$

for $\omega_{\text{img}} \in \{\omega_S/4, -\omega_S/4, -\omega_S/2\}$ (with $\Delta t_1 = 0$), canceling all mismatch images up to $90\%$ of $\omega_S/2$ for $|\Delta t_i / T| < 0.15$.

### Gain Mismatch Calibration (Section III-C)
- Uses the same $y_{12}$ and $y_{23}$ structure as Fig. 9, but removes the $z^{-1}$ delays after chopping because gain-mismatch error tones at $\omega_S/2 - \omega_0$ are in phase with the input tone (orthogonal to timing-error tones). Gain ratios $\hat{G}_{12} = G_1/G_2$ and $\hat{G}_{13} = G_1/G_3$ converge in ~50,000 samples.

## Experimental setup

- **Process & Prototype:** 0.35-μm 2P4M n-well CMOS; die size $5.2 \times 5.2\text{ mm}^2$ ($27\text{ mm}^2$ total, $13.9\text{ mm}^2$ active in Section IV / $13.3\text{ mm}^2$ active in Table II).
- **ADC Configuration:** 4 interleaved channels (two double-sampled pipelined ADCs), 13 stages of 1.5-bit/stage per channel, truncated to 11 bits; on-chip input SHAs bypassed during tests.
- **Test Conditions:** $f_S = 160\text{ MS/s}$ ($40\text{ MS/s}$ per channel), $V_{DD} = 3.3\text{ V}$, $25^\circ\text{C}$, $1.8\text{ V}_{\text{p-p}}$ fully differential sinusoidal input. Outputs downsampled by $37\times$ on-chip to time-multiplex onto 8 output pins; all digital calibration performed off-chip in software (21-tap $H_2$–$H_4$, 61-tap $F_1$–$F_4$, 14-bit coefficients).

## Results summary

- **Low-frequency ($f_o = 8.7\text{ MHz}$, Table II):** Without calibration, SNDR = 44.8 dB, SFDR = 47.3 dB, THD = $-57.9$ dB, max |INL| = 1.86 LSB, max |DNL| = 0.83 LSB. With full calibration, SNDR = 61.6 dB (+16.8 dB), SFDR = 78.6 dB (+31.3 dB), THD = $-77.8$ dB, max |INL| = 0.72 LSB, max |DNL| = 0.39 LSB, PSRR = 63.2 dB ($f_{\text{supply}} = 0.05\text{ MHz}$), CMRR = 68.9 dB.
- **High-frequency ($f_o = 43.309\text{ MHz}$, Fig. 18):** Without calibration, SNDR = 31.2 dB, SFDR = 32.3 dB. Gain calibration alone yields 32.0 / 32.8 dB; adding timing calibration jumps to 50.0 / 56.1 dB; adding interstage gain calibration reaches 51.1 / 57.1 dB; adding interchannel memory calibration reaches 51.6 dB SNDR and 59.6 dB SFDR.
- **Bandwidth sweep (Fig. 19):** SNDR stays $\ge 50\text{ dB}$ out to 50 MHz, limited by ~12 ps rms sampling clock jitter. Converged mismatches: 0.1%–0.2% gain, 300–800 ps timing skew, 0.1%–0.2% memory coupling.
- **Power:** 540 mW analog / 594 mW total on-chip (plus external software calibration; Table I estimates on-chip calibration would add 1320 mW / $20.6\text{ mm}^2$ in 0.35 μm or 170 mW / $2.9\text{ mm}^2$ in 0.13 μm).

## Contributions

- Extended correlation-based digital gain and sample-time error calibration from 2 channels ([2]) to 4 channels (and general $M$ channels) by canceling image-tone DC interference using adjacent channel pairs.
- Introduced digital background calibration for interchannel memory errors caused by opamp sharing in double-sampled pipelined ADCs, without requiring opamp reset switches or ultra-high-gain opamps.
- Demonstrated full-Nyquist timing correction using 61-tap multirate FIR filters $F_1$–$F_4$ driven by the detected timing estimates.
- Fabricated and measured a 0.35-μm CMOS 11-bit 160-MS/s 4-channel prototype achieving +16.8 dB SNDR and +31.3 dB SFDR improvement at 8.7 MHz.

## Innovations

- **Pairwise image-tone cancellation for $M$-channel timing/gain detection:** Combining $y_{12}$ and $y_{23}$ exploits the $-90^\circ$ phase shift of the $\omega_S/4$ modulation envelope between adjacent pairs so image-tone DC terms cancel while timing/gain error DC terms add constructively.
- **Background interchannel memory calibration:** Injecting uncorrelated 41-stage LFSR dither into DASC outputs of paired double-sampled stages allows continuous digital estimation and cancellation of opamp-sharing cross-coupling ($m_{13,i}, m_{31,i}$).
- **Analysis:** Combining staggered pairwise detection (bandlimited to $\omega_S/8$) with multirate reconstruction filters $F_1$–$F_4$ decouples detection complexity from full-Nyquist correction, though at high digital filter area/power cost in older nodes.

## Novelty assessment

| Field | Value |
|-------|-------|
| Novelty score | 4 / 5 |
| Closest priors | [2] (Jamal et al., JSSC 2002), [16] (Keane et al., TCAS-I 2006), [21] (Huang & Levy, TCAS-I 2007) |
| Delta vs priors | Analysis: First silicon demonstration of digital background interchannel memory calibration for double-sampled opamp sharing, paired with a structural extension of [2]'s two-channel correlation detector to 4+ channels via $y_{12}/y_{23}$ image-tone cancellation. |
| Corpus peers used | none |
| Confidence | high |

### Relative to cited references

- vs [2]: [2] introduced random-chopper offset and correlation-based gain/timing calibration for 2-channel TI-ADCs; this work solves the $\omega_S/4 \pm \omega_0$ image-tone blocker that prevented [2] from scaling beyond 2 channels.
- vs [16]: [16] calibrated intra-channel memory errors along a single pipeline; this work extends memory calibration *across* interleaved channels sharing double-sampled opamps.
- vs [21]: [21] derived the approximate 4-channel reconstruction filters $F_1$–$F_4$ theoretically; this work integrates them with a practical correlation-based timing detector and demonstrates them on fabricated silicon.

### Score rationale

Analysis: Scores 4/5 because it introduces two genuine, non-trivial structural advances—(1) pairwise $y_{12}+y_{23}$ image-tone cancellation enabling scalable $M$-channel correlation timing/gain calibration and (2) background cross-channel memory calibration for double-sampled opamp sharing—validated on fabricated 4-channel silicon. It stops short of 5/5 because the underlying correlation/filter-bank building blocks build directly on [2], [16], and [21], and the gain/timing calibration remains foreground-only due to the $\omega_S/8$ input-bandwidth constraint during calibration.

## Limitations and future work

- **Foreground-only gain/timing calibration:** Timing and gain detection require input signals bandlimited below $\omega_S/8$ ($20\text{ MHz}$), so they are applied in the foreground in this prototype rather than continuously in the background.
- **Off-chip software calibration & downsampling:** All digital calibration is executed off-chip in software on $37\times$-downsampled outputs; on-chip digital implementation in 0.35 μm would consume 1320 mW and $20.6\text{ mm}^2$ (dominated by the 61-tap $F_1$–$F_4$ filters), requiring 0.13 μm or finer CMOS (170 mW, $2.9\text{ mm}^2$) to be practical.
- **Clock jitter ceiling:** High-frequency SNDR is capped at $\ge 50\text{ dB}$ up to 50 MHz by ~12 ps rms sampling clock jitter, which digital skew calibration cannot remove.
- **Long memory convergence:** Interchannel memory calibration requires ~50 million samples (~0.31 s at 160 MS/s) to converge.

## Research opportunity

- **Analysis:** Replace the $\omega_S/8$-bandlimited foreground timing/gain detector with a Nyquist-capable background detector (e.g., derivative-free or reference-ADC-assisted correlation) so PVT-induced skew drift can be tracked continuously.
- **Analysis:** Combine double-sampled opamp sharing with lower-power 61-tap reconstruction filter architectures (e.g., Farrow-structure polynomial filters or time-varying polyphase structures) in FinFET/28-nm CMOS to slash the $F$-filter overhead identified in Table I.
- **Analysis:** Investigate faster convergence schemes (e.g., LMS step-size scheduling or sign-sign LMS) to reduce the 50M-sample memory calibration convergence time.

## Pros and cons

### Pros

- Cleanly solves the two-channel ceiling of [2] using an elegant $y_{12}+y_{23}$ phase-cancellation trick with rigorous mathematical proof (Appendix).
- Enables double sampling (halving opamp area and power) without sacrificing linearity to opamp-sharing memory coupling.
- Comprehensive silicon verification across frequency (up to 50 MHz), code-density INL/DNL, and ablation of each calibration stage (Fig. 18, Fig. 19).

### Cons

- Digital calibration is off-chip in software; on-chip realization in the prototype's 0.35-μm node is impractical (1320 mW vs 594 mW analog/chip total).
- Gain and timing calibration are effectively foreground because they require input bandwidth $< f_S/8$ during adaptation.
- Minor internal discrepancy in reported active area ($13.9\text{ mm}^2$ in Section IV text vs $13.3\text{ mm}^2$ in Table II) and SNDR at 8.7 MHz (62 dB in Abstract vs 61.6 dB in Table II).

## Benchmarks and tables

### Table I: Estimated Die Areas and Power Dissipations of Calibration Blocks

Source page 9.  
Asset: [table_01.png](./tables/table_01.png)

| Block | 0.35 μm Area ($\text{mm}^2$) | 0.35 μm Power (mW) | 0.13 μm Area ($\text{mm}^2$) | 0.13 μm Power (mW) |
|-------|-------------------------------|--------------------|-------------------------------|--------------------|
| Gain Cal. & Timing Detection | 5.0 | 320 | 0.7 | 42 |
| The $F$ filters | 14.4 | 920 | 2.0 | 120 |
| Memory Cal. | 1.2 | 80 | 0.17 | 10 |
| Calibration total | 20.6 | 1320 | 2.9 | 170 |

### Table II: Performance Summary (3.3 V, 25 °C)

Source page 11.  
Asset: [table_02.png](./tables/table_02.png)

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

## Figures

### Figure 1: Block diagram of time-interleaved ADC architecture

![Figure 1](./figures/figure_01.png)

*Page 1. Interpretation: $M$-channel time-interleaved ADC with input analog demultiplexer, $M$ parallel sub-ADCs operating at $f_S/M$, and output digital multiplexer.*

### Figure 2: Block diagram of a two-channel pipelined ADC with double sampling

![Figure 2](./figures/figure_02.png)

*Page 2. Interpretation: Two $180^\circ$-out-of-phase channels sharing opamps across corresponding pipeline stages during $\Phi_1$ and $\Phi_2$.*

### Figure 3: Block diagram of the adaptive calibration system

![Figure 3](./figures/figure_03.png)

*Page 2. Interpretation: Four-channel double-sampled pipelined ADC followed by per-channel memory, offset (OS), gain, and sample-time calibration blocks.*

### Figure 4: Operation of the double-sampled multiplying DAC architecture

![Figure 4](./figures/figure_04.png)

*Page 2. Interpretation: Complementary sampling and amplification phases ($\Phi_1, \Phi_2$) of a single shared opamp between channels 1 and 3.*

### Figure 5: Model of the memory errors in stage $i$ and the calibration technique to overcome their effect

![Figure 5](./figures/figure_05.png)

*Page 3. Interpretation: Cross-coupled memory coefficients $m_{13,i}, m_{31,i}$ between channels 1 and 3, uncorrelated DASC dither $r_1, r_3$, and LMS-like correlation loops estimating $\hat{m}_{13,i}, \hat{m}_{31,i}$.*

### Figure 6: Block diagram of the timing detector for channel 2 using a technique based on [2]

![Figure 6](./figures/figure_06.png)

*Page 3. Interpretation: Naive extension of [2] using only channels 1 and 2 ($y_{12}$), which fails due to image-tone DC interference.*

### Figure 7: Magnitude spectra with a sinusoidal input at $\omega_0$ and $\Delta t_2 \neq 0$ for (a) $y_{12}$ and (b) $y_{\text{d12}}$

![Figure 7](./figures/figure_07.png)

*Page 4. Interpretation: Shows input tone at $\omega_0$, timing-error tone at $\omega_S/2 - \omega_0$, and image tones at $\omega_S/4 \pm \omega_0$ before and after chopping/delaying.*

### Figure 8: Model of time-interleaved ADC and modulating signal $V_m$ for $y_{12}$ and $y_{23}$

![Figure 8](./figures/figure_08.png)

*Page 4. Interpretation: Conceptual AM model explaining the $-90^\circ$ phase shift at $\omega_S/4$ between $y_{12}$ and $y_{23}$ that enables image-tone DC cancellation.*

### Figure 9: Block diagram of sample-time error detector for channel 2

![Figure 9](./figures/figure_09.png)

*Page 5. Interpretation: Proposed channel-2 timing detector combining $y_{12} = y_1' + y_2'$ and $y_{23} = y_2' + y_3'$ paths to cancel image-tone DC interference.*

### Figure 10: Magnitude spectra with $\Delta t_2 \neq 0$ for (a) $y_{23}$ and (b) $y_{\text{d23}}$

![Figure 10](./figures/figure_10.png)

*Page 5. Interpretation: Spectra of $y_{23}$ and its chopped/delayed version $y_{\text{d23}}$, whose image-tone DC product cancels that of $y_{12} \cdot y_{\text{d12}}$.*

### Figure 11: Sample-time detector block diagram for a four-channel ADC

![Figure 11](./figures/figure_11.png)

*Page 6. Interpretation: Staggered four-channel timing detection: Ch. 3 vs Ch. 1 ([2]), Ch. 2 vs Ch. 1 & 3 (Fig. 9), and Ch. 4 vs Ch. 2 ([2]).*

### Figure 12: Correction of sample-time errors and generation of the final ADC output with filters $F_1$–$F_4$

![Figure 12](./figures/figure_12.png)

*Page 7. Interpretation: Upsample-by-4 multirate FIR filter bank $F_1(z)$–$F_4(z)$ parameterized by $\Delta\hat{t}_2, \Delta\hat{t}_3, \Delta\hat{t}_4$ for full-Nyquist reconstruction.*

### Figure 13: Output spectrum of $y_{12}$ with gain mismatch

![Figure 13](./figures/figure_13.png)

*Page 7. Interpretation: Gain-mismatch tone at $\omega_S/2 - \omega_0$ (in phase with input tone at $\omega_0$) alongside image tones at $\omega_S/4 \pm \omega_0$.*

### Figure 14: Block diagram of gain calibration for channel 2

![Figure 14](./figures/figure_14.png)

*Page 7. Interpretation: Gain-mismatch detector mirroring Fig. 9 without the $z^{-1}$ delays after chopping, adapting $\hat{G}_{12} = G_1/G_2$.*

### Figure 15: Block diagram of the pipelined ADC in each channel

![Figure 15](./figures/figure_15.png)

*Page 8. Interpretation: 13-stage 1.5-bit/stage pipelined ADC architecture used in each of the four interleaved channels.*

### Figure 16: Double-sampled MDAC for channels 1 and 3

![Figure 16](./figures/figure_16.png)

*Page 8. Interpretation: Single-ended equivalent of the double-sampled MDAC sharing one folded-cascode opamp between channels 1 and 3 without reset.*

### Figure 17: Die photograph

![Figure 17](./figures/figure_17.png)

*Page 9. Interpretation: $5.2 \times 5.2\text{ mm}^2$ 0.35-μm CMOS die showing ADCs 1&3, ADCs 2&4, RNGs, and clock buffers.*

### Figure 18: ADC output spectra with $f_o = 43.309$ MHz

![Figure 18](./figures/figure_18.png)

*Page 9. Interpretation: Progressive calibration ablation at $f_o = 43.309\text{ MHz}$: (a) 31.2/32.3 dB uncalibrated -> (e) 51.6/59.6 dB SNDR/SFDR with all calibrations.*

### Figure 19: SNDR versus input frequency $f_o$ ($f_S = 160$ MSamples/s)

![Figure 19](./figures/figure_19.png)

*Page 10. Interpretation: SNDR across 1–100 MHz for five calibration levels; full calibration maintains $\ge 50\text{ dB}$ SNDR up to 50 MHz.*

### Figure 20: INL versus code (a) without calibration and (b) with calibration ($f_S = 160$ MSamples/s, $f_o = 70$ kHz)

![Figure 20](./figures/figure_20.png)

*Page 10. Interpretation: Peak INL improves from $+1.86/-1.8$ LSB uncalibrated to $+0.674/-0.72$ LSB calibrated.*

### Figure 21: DNL versus code (a) without calibration and (b) with calibration ($f_S = 160$ MSamples/s, $f_o = 70$ kHz)

![Figure 21](./figures/figure_21.png)

*Page 10. Interpretation: Peak DNL improves from $+0.832/-0.468$ LSB uncalibrated to $+0.388/-0.356$ LSB calibrated.*

## Reproducibility

| Artifact | Link / status |
|----------|----------------|
| Code | Not reported (off-chip software calibration not released) |
| Data | Not reported |
| Supplement | Appendix (pp. 2101–2102) provides full mathematical derivation of channel-2 timing detector |

## References

1. W. C. Black, Jr. and D. A. Hodges, "Time interleaved converter arrays," *IEEE J. Solid-State Circuits*, vol. SC-15, no. 6, pp. 1022–1029, Dec. 1980.
2. S. M. Jamal, D. Fu, N. C. J. Chang, P. J. Hurst, and S. H. Lewis, "A 10-b 120-Msample/s time-interleaved analog-to-digital converter with digital background calibration," *IEEE J. Solid-State Circuits*, vol. 37, no. 12, pp. 1618–1627, Dec. 2002.
3. D. Fu, K. C. Dyer, S. H. Lewis, and P. J. Hurst, "A digital background calibration technique for time-interleaved analog-to-digital converters," *IEEE J. Solid-State Circuits*, vol. 33, no. 12, pp. 1904–1911, Dec. 1998.
4. Y. C. Jenq, "Digital spectra of nonuniformly sampled signals: Fundamentals and high-speed waveform digitizers," *IEEE Trans. Instrum. Meas.*, vol. 37, no. 2, pp. 245–251, Jun. 1988.
5. C. S. G. Conroy, D. W. Cline, and P. R. Gray, "An 8-b 85-MS/s parallel pipeline A/D converter in 1-μm CMOS," *IEEE J. Solid-State Circuits*, vol. 28, no. 4, pp. 447–454, Apr. 1993.
6. L. Sumanen, M. Waltari, and K. A. I. Halonen, "A 10-bit 200-MS/s CMOS parallel pipeline A/D converter," *IEEE J. Solid-State Circuits*, vol. 36, no. 7, pp. 1048–1055, Jul. 2001.
7. K. C. Dyer, D. Fu, S. H. Lewis, and P. J. Hurst, "An analog background calibration technique for time-interleaved analog-to-digital converters," *IEEE J. Solid-State Circuits*, vol. 33, no. 12, pp. 1912–1919, Dec. 1998.
8. H. Jin and E. K. F. Lee, "A digital-background calibration technique for minimizing timing-error effects in time-interleaved ADCs," *IEEE Trans. Circuits Syst. II, Analog Digit. Signal Process.*, vol. 47, no. 7, pp. 603–613, Jul. 2000.
9. K. Y. Kim, N. Kusayanagi, and A. A. Abidi, "A 10-b, 100-MS/s CMOS A/D converter," *IEEE J. Solid-State Circuits*, vol. 32, no. 3, pp. 302–311, Mar. 1997.
10. N. Kurosawa, H. Kobayashi, K. Maruyama, H. Sugawara, and K. Kobayashi, "Explicit analysis of channel mismatch effects in time-interleaved ADC systems," *IEEE Trans. Circuits Syst. I, Fundam. Theory Appl.*, vol. 48, no. 3, pp. 261–271, Mar. 2001.
11. S. Limotyrakis, S. D. Kulchycki, D. K. Su, and B. A. Wooley, "A 150-MS/s 8-b 71-mW CMOS time-interleaved ADC," *IEEE J. Solid-State Circuits*, vol. 40, no. 5, pp. 1057–1067, May 2005.
12. W. Bright, "8b 75 MSample/s 70 mW parallel pipelined ADC incorporating double sampling," in *ISSCC Dig. Tech. Papers*, Feb. 1998, pp. 146–147.
13. L. Wu and W. C. Black, Jr., "A low-jitter skew-calibrated multi-phase clock generator for time-interleaved applications," in *ISSCC Dig. Tech. Papers*, Feb. 2001, pp. 396–397.
14. C.-Y. Wang and J.-T. Wu, "A background timing-skew calibration technique for time-interleaved analog-to-digital converters," *IEEE Trans. Circuits Syst. II, Exp. Briefs*, vol. 53, no. 4, pp. 299–303, Apr. 2006.
15. D. Camarero, K. B. Kalaia, J.-F. Naviner, and P. Loumeau, "Mixed-signal clock-skew calibration technique for time-interleaved ADCs," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 55, no. 11, pp. 3676–3687, Dec. 2008.
16. J. Keane, P. J. Hurst, and S. H. Lewis, "Digital background calibration for memory effects in pipelined analog-to-digital converters," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 53, no. 3, pp. 511–525, Mar. 2006.
17. D. Garrity, D. LoCascio, C. Cavanagh, M. N. Kabir, and C. Guenther, "A single analog-to-digital converter that converts two separate channels (I and Q) in a broadband radio receiver," *IEEE J. Solid-State Circuits*, vol. 43, no. 6, pp. 1458–1469, Jun. 2008.
18. T. I. Laakso, V. Välimäki, M. Karjalainen, and U. K. Laine, "Splitting the unit delay—Tools for fractional delay filter design," *IEEE Signal Processing Mag.*, vol. 13, no. 1, pp. 30–60, Jan. 1996.
19. R. S. Prendergast, B. C. Levy, and P. J. Hurst, "Reconstruction of bandlimited periodic nonuniformly sampled signals through multirate filter banks," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 51, no. 8, pp. 1612–1622, Aug. 2004.
20. S. M. Jamal, D. Fu, M. P. Singh, P. J. Hurst, and S. H. Lewis, "Calibration of sample-time error in a two-channel time-interleaved analog-to-digital converter," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 51, no. 1, pp. 130–139, Jan. 2004.
21. S. Huang and B. C. Levy, "Blind calibration of timing offsets for four-channel time-interleaved ADCs," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 54, no. 4, pp. 863–876, Apr. 2007.
22. G. D. Cain, N. P. Murphy, and A. Tarczynski, "Evaluation of several variable FIR fractional-sample delay filters," in *Proc. IEEE Int. Conf. Acoust. Speech Signal Process.*, Apr. 1994, vol. 3, pp. 621–624.
23. C. S. Burrus, A. W. Soewito, and R. A. Gopinath, "Least squared error FIR filter design with transition bands," *IEEE Trans. Signal Process.*, vol. 40, no. 6, pp. 1327–1340, Jun. 1992.
24. C. S. G. Conroy, "A high-speed parallel pipeline A/D converter technique in CMOS," Ph.D. dissertation, Dept. EECS, Univ. California, Berkeley, Feb. 1994.
25. G. Jusuf, "A 1-bit/cycle algorithmic analog-to-digital converter without high-precision comparators," Univ. California, Berkeley, Memo. UCB/ERL M90/69, Aug. 1990.
26. S. H. Lewis, H. S. Fetterman, G. F. Gross, Jr., R. Ramachandran, and T. R. Viswanathan, "A 10-b 20-Msample/s analog-to-digital converter," *IEEE J. Solid-State Circuits*, vol. 27, no. 3, pp. 351–358, Mar. 1992.
27. B. Ginetti, P. G. A. Jespers, and A. Vandemeulebroecke, "A CMOS 13-b cyclic RSD A/D converter," *IEEE J. Solid-State Circuits*, vol. 27, no. 7, pp. 957–965, Jul. 1992.
28. T. B. Cho and P. R. Gray, "A 10 b, 20 Msample/s, 35 mW pipeline A/D converter," *IEEE J. Solid-State Circuits*, vol. 30, no. 3, pp. 166–172, Mar. 1995.
29. D.-Y. Chang, "Design techniques for a pipelined ADC without using a front-end sample-and-hold amplifier," *IEEE Trans. Circuits Syst. I, Reg. Papers*, vol. 51, no. 11, pp. 2123–2132, Nov. 2004.
30. T. C. Choi, R. T. Kaneshiro, R. W. Brodersen, P. R. Gray, W. B. Jett, and M. Wilcox, "High-frequency CMOS switched-capacitor filters for communications applications," *IEEE J. Solid-State Circuits*, vol. SC-18, no. 6, pp. 652–664, Dec. 1983.
31. X. Wang, P. J. Hurst, and S. H. Lewis, "A 12-Bit 20-Msample/s pipelined ADC with nested digital background calibration," *IEEE J. Solid-State Circuits*, vol. 39, no. 11, pp. 1799–1808, Nov. 2004.
32. K. Nagaraj, H. Fetterman, J. Anidjar, S. Lewis, and R. Renninger, "A 250-mW, 8-b, 52-Msamples/s parallel-pipelined A/D converter with reduced number of amplifiers," *IEEE J. Solid-State Circuits*, vol. 32, no. 3, pp. 312–320, Mar. 1997.
33. R. C. Dixon, *Spread Spectrum Systems*. New York: Wiley, 1976.
34. J. Doernberg, H.-S. Lee, and D. A. Hodges, "Full-speed testing of A/D converters," *IEEE J. Solid-State Circuits*, vol. SC-19, no. 6, pp. 820–827, Dec. 1984.

## Extraction notes

- Pass 0: scaffolded bundle by copying source PDF to `paper.pdf`; extracted 21 figures with `capture_figures.py`; initialized `tables/tables_manifest.json` to `[]` and cropped Table I and Table II manually at 3x via `fitz`; generated `audit_manifest.json` and 13 `audit_pages/` renders.
- Pass 1: initial UTF-8 draft of `analysis.md`, `paper.md`, `complexity.md`, and `rating.md`.

### Pass 2 audit log:

- Page 1: Verified title, authors, affiliations, JSSC Vol. 45 No. 10 (Oct. 2010) pp. 2091–2103, DOI `10.1109/JSSC.2010.2061630`, abstract metrics (11-bit, 160 MS/s, 0.35 μm, 45->62 dB SNDR, 47->79 dB SFDR at 8.7 MHz), Section I–II, and Fig. 1.
- Page 2: Verified double-sampling opamp-sharing overview (Fig. 2), adaptive calibration block diagram (Fig. 3), and double-sampled MDAC phase diagram (Fig. 4).
- Page 3: Verified Section III-A interchannel memory calibration model (Fig. 5), $1/8$-FS random sequences $r_1, r_3$, ~50M-sample convergence, and Section III-B naive Ch. 2 timing detector (Fig. 6).
- Page 4: Verified $y_{12}$ and $y_{\text{d12}}$ spectra (Fig. 7) and AM conceptual model $V_m$ (Fig. 8) explaining $\omega_S/4 \pm \omega_0$ image tones.
- Page 5: Verified $-90^\circ$ phase shift in $y_{23}$, proposed Ch. 2 sample-time error detector (Fig. 9), and $y_{23}/y_{\text{d23}}$ spectra (Fig. 10).
- Page 6: Verified 4-channel staggered timing detector (Fig. 11; 50k + 25k + 25k = 100k samples), $\omega_S/8$ detection bandwidth limit, and multirate filter-bank constraints Eqs. (1)–(4) and small-skew approximations Eqs. (5)–(8).
- Page 7: Verified $F_1$–$F_4$ reconstruction diagram (Fig. 12), Eqs. (9)–(11) ($S_e, S_o, \Psi$), 21-tap $H_2$–$H_4$ and 61-tap $F_1$–$F_4$ with 14-bit coefficients ($|\Delta t_i/T| < 0.15$ up to 90% of $\omega_S/2$), and Section III-C gain calibration (Fig. 13–14, ~50k samples).
- Page 8: Verified 8-channel extension note, Section IV prototype details (13 stages of 1.5-bit/stage, truncated to 11 bits, bypassed input SHA, Fig. 15–16, 41-stage LFSR RNG with ~15 h period, $5.2 \times 5.2\text{ mm}^2$ die, 0.35-μm 2P4M CMOS).
- Page 9: Verified Table I (0.35 μm vs 0.13 μm calibration area/power estimates), die photo (Fig. 17), and Section V 43.309-MHz spectra ($37\times$ downsampling, Fig. 18(a)–(e)).
- Page 10: Verified SNDR vs $f_o$ (Fig. 19; $\ge 50\text{ dB}$ out to 50 MHz, ~12 ps rms jitter, 0.1%–0.2% gain/memory, 300–800 ps skew), INL (Fig. 20; 1.86 -> 0.72 LSB), and DNL (Fig. 21; 0.83 -> 0.39 LSB).
- Page 11: Verified Table II performance summary (3.3 V, $25^\circ\text{C}$), Section VI conclusion, and Appendix Part A Eqs. (A1)–(A5).
- Page 12: Verified Appendix Parts B & C Eqs. (A6)–(A8), Acknowledgments, and References [1]–[21].
- Page 13: Verified References [22]–[34] and author biographies.

### Pass 3 accuracy audit:

- Verified: Author order (Law, Hurst, Lewis), JSSC journal metadata, all 21 figure captions and PNG pairings, Table I and Table II numeric cells against `table_01.png` and `table_02.png`, Eqs. (1)–(11) and (A1)–(A8) against `audit_pages/page06_render.png`, `page07_render.png`, `page11_render.png`, `page12_render.png`, and all 34 references.
- Corrected: Re-cropped Fig. 9 from page 5 (text-layer regex initially matched inline `Fig. 9.` on page 12); re-cropped Fig. 15, Fig. 16, Fig. 17, Fig. 18, and Fig. 20 at 3x via `fitz` to eliminate column bleed and page-inset fallback; manually cropped Table I and Table II at 3x via `fitz`.

### Pass 3: Figure selection

- Fig. 1–8, 10–14, 19, 21: Confirmed `capture_figures.py` selections via `select_figure.py`.
- Fig. 9, 15, 16, 17, 18, 20: Confirmed in manifest via `select_figure.py` and replaced with clean 3x `fitz` crops from `paper.pdf` to remove adjacent column/table bleed.
