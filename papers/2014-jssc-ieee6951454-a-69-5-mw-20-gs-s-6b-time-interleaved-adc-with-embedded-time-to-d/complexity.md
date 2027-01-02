# Complexity & Implementation-Ease Review: A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI

Agent assessment of how hard the circuits are to **re-implement**, plus an explicit
**verification against the paper**.

See [`paper.md`](./paper.md) for the faithful extraction and [`rating.md`](./rating.md) for
the innovation analysis.

## Summary

- **Implementation complexity score (1-100, higher = harder/more complex):** `76 / 100`
- **Ease label:** Hard
- **One-line verdict:** While the digital calibration logic is lightweight, achieving 20 GS/s with minimum-sized 32 nm SOI transistors, 100 fs programmable delay steps, and intentional statistical offset/delay spreading makes transistor-level porting and layout-parasitic closure demanding.

## Block-by-block complexity

| Block | Function | Implementation effort | Primary risk | Key challenge |
|-------|----------|-----------------------|--------------|---------------|
| Distributed bottom-plate T/H (Fig. 14) | 2.5 GS/s sampling per slice ($C_H = 100\text{ fF}$) | high | High-frequency linearity & bandwidth roll-off | Fast-tracking bootstrapped switch at 0.9 V requires careful body-source diode clamping and low-parasitic layout |
| Combinatorial flash comparator array (Fig. 16) | 63 comparators/slice with 12 selectable diff pairs | high | Insufficient $\sigma_{V_T}$ or $\Delta C_p$ coverage | Balancing intentional $M_5\text{–}M_{10}$ ratioing vs. random spread so all 63 levels fall within $\pm 1/4\text{ LSB}$ |
| Wallace-tree encoder (Fig. 13) | 63-to-6 thermometer-to-binary ones counter | med | Critical-path timing at 2.5 GHz | 9 full-adder stages must meet 400 ps cycle time without excessive power |
| 2.5 GHz DLL + aligning buffers (Fig. 17, Fig. 9) | 8-phase generation + 6-of-12 skew tuning | high | Jitter ($0.3\text{ ps}_{\text{rms}}$) and delay-spread coverage | Ensuring 6-of-12 buffer mismatch spans $\ge$ DLL phase error with $<100\text{ fs}$ resolution |
| 8b calibration DAC + 12b delay line (Fig. 18, Fig. 6) | $\pm 1/4\text{ LSB}$ window + 100 fs edge sweep | med | 100 fs fine-step monotonicity & settling | 5b coarse + 7b fine capacitor-loaded delay line must be monotonic across PVT |
| Digital calibration FSM & LUT (Fig. 19) | Offset/skew search + $\text{ADC}_{\text{REF}}$ muxing | low | Search convergence time | Simple accumulators and registers; 129x decimation used in testbench |

## Verification against the paper

| Claim / number | Where in paper | Reproduced? | Note |
|----------------|----------------|-------------|------|
| $\binom{12}{6} = 924$ combinatorial subsets | Sec. III-A (p. 2892) | yes | $\frac{12!}{6!6!} = 924$ exact |
| $>99.7\%$ probability of meeting 100 fs skew | Sec. III-B2, Fig. 10 (p. 2894–2895) | partial | Reported from author MATLAB Monte Carlo; depends on assumed unit-buffer $\sigma_t$ (not given) |
| $\text{FoM} = 123.9\text{ fJ/conv-step}$ at Nyquist | Sec. V, Eq. (1) (p. 2900) | yes | $69.5\text{ mW} / (2^{4.81} \times 20\text{ GHz}) = 123.9\text{ fJ/conv-step}$ (exact match; $30.7\text{ dB} \to 4.81\text{ ENOB}$) |
| $\text{FoM} = 77.3\text{ fJ/conv-step}$ at low $f_{\text{in}}$ | Sec. V (p. 2899–2900) | yes | $69.5\text{ mW} / (2^{5.49} \times 20\text{ GHz}) = 77.3\text{ fJ/conv-step}$ (exact match; $34.8\text{ dB} \to 5.49\text{ ENOB}$) |
| Core power $69.5\text{ mW}$ = $57.6 + 11.9\text{ mW}$ | Sec. V (p. 2899) | yes | $57.6 + 11.9 = 69.5\text{ mW}$ |
| Calibration power $10.9\text{ mW}$ (13.5% of total) | Sec. IV-D, V (p. 2898–2900) | yes | $7.2 + 3.2 + 0.5 = 10.9\text{ mW}$; $10.9 / (69.5 + 10.9) = 13.56\%$ |
| $\text{CLK}_{\text{REF}}$ period $9T_s \approx 2.2\text{ GHz}$ | Sec. III-B1, Fig. 5 (p. 2893) | yes | $20\text{ GHz} / 9 = 2.222\text{ GHz}$ |
| DAC period $144T_s \approx 139\text{ MHz}$ | Fig. 6 (p. 2894) | yes | $20\text{ GHz} / 144 = 138.89\text{ MHz}$ |

## Implementation risk register

| Risk | Severity (low/med/high) | Why it matters | Mitigation |
|------|-------------------------|----------------|------------|
| Insufficient process mismatch for 6-of-12 tuning | high | Too little $\sigma_{V_T}$ or $\sigma_t$ shrinks the tuning range below actual systematic offset/skew | Characterize target PDK $\sigma_{V_T}$ early; adjust $N$-of-$M$ array size or add coarse trim |
| $10\text{ dB}$ SNDR thermal drift ($0^\circ\text{C}\text{–}70^\circ\text{C}$) | high | Uncalibrated intentional-offset comparators collapse to ~3b resolution | Keep background recalibration active ($\ge 2\text{ Hz}$) or add $V_{\text{th}}$-tracking bias |
| Supply/ground bounce at 20 GS/s | med | 8+1 flash slices switching simultaneously corrupts 6b trip points | Heavy on-chip decoupling, separated analog/digital supplies, differential signaling |
| 100 fs programmable delay-line non-monotonicity | med | Non-monotonic steps can mis-bracket $\text{CLK}_{\text{REF}}$ edges | Thermometer-coded fine delay bank + post-layout RC extraction |

## PVT / portability sensitivity

- **Process node/portability:** Tied to 32 nm CMOS SOI ($0.9\text{ V}$, low parasitic $C_p$, SOI history-effect reset, and specific $\sigma_{V_T}$); porting to bulk CMOS or FinFET requires re-centering the 63 intentional $M_5\text{–}M_{10}$ ratios and verifying 6-of-12 coverage.
- **Voltage/temperature corners:** Measured $10\text{ dB}$ SNDR degradation over $0^\circ\text{C}\text{–}70^\circ\text{C}$ without recalibration; $0.9\text{ V}$ headroom leaves tight margin for cascoded DAC and bootstrapped switch.
- **Parasitic/layout sensitivities:** Very high—dynamic comparator offset ($\Delta C_p$) and 50 ps DLL/buffer phase spacing are dominated by wiring/extraction parasitics.

## Verdict

Analysis: Re-implementing this ADC is **Hard (76/100)**. While the digital calibration FSM is simple and the FoM/power math checks out cleanly, the analog/mixed-signal core relies on tight statistical mismatch engineering, 30+ GHz preamps at 0.9 V, and 100 fs delay-step precision that require deep post-layout Monte Carlo verification in the target PDK.
