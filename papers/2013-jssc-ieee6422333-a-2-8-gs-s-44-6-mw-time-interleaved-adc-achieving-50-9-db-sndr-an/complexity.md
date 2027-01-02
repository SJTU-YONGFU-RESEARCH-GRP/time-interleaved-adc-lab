# Complexity & Implementation-Ease Review: A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS

Agent assessment of how hard the circuits are to **re-implement**, plus an explicit **verification against the paper**. This file answers: "If our lab rebuilt this, how hard would it be, what would break, and do the numbers we are copying actually check out?"

See [`paper.md`](./paper.md) for the faithful extraction, [`analysis.md`](./analysis.md) for the consolidated digest, and [`rating.md`](./rating.md) for the innovation analysis.

## Summary

- **Implementation complexity score (1-100, higher = harder/more complex):** `68 / 100`
- **Ease label:** Hard
- **One-line verdict:** Individual SAR channels and synthesized LMS logic are straightforward, but 24-way multi-phase clock distribution, sub-50 aF parasitic-coupled CDAC layout, and wideband bootstrapped-switch linearity at 2.8 GS/s require careful EM/PEX-aware layout and mixed-signal verification.

## Block-by-block complexity

| Block | Function | Implementation effort | Primary risk | Key challenge |
|---|---|---|---|---|
| 11-bit Radix-1.85 CDAC | 50 aF LSB M4–M5 parallel-plate array ($C_{\text{DAC}} = 50\text{ fF}$) | med | Systematic parasitic capacitance ($C_p \approx C_{\text{DAC}}$) | Routing top/bottom-plate wires under M4–M5 plates without violating sub-radix-2 redundancy or $7\tau$ settling |
| Top-Plate Bootstrapped Switch | High-swing ($1.8\text{ V}_{\text{pp-diff}}$) wideband sampling ($>3\text{ GHz}$) | high | Charge leakage at low $f_s$ and HD3 distortion $>3/4$ FS | Sizing $M_0$, $C_1/C_2/C_B$, $V_{dd}$-tied bodies ($M_1$–$M_3$), and precharge $M_{13}$ for $>3\text{ GHz}$ BW |
| Sense-Amplifier Comparator | Dynamic latch ($v_{nc} \approx 0.4\text{ mV}_{\text{rms}}$) | low | Offset drift with $V_{dd}/T$ and kickback | Balancing input-pair $g_m/C$ vs reset speed ($M_{r1}$–$M_{r6}$) at $2.8\text{ GS/s} / 24 \approx 116.7\text{ MS/s}$ |
| Multi-Phase Clock & Delay Cells | 24-phase shift register + $C_{\text{D2T}}$ ($300\text{ fs}$ step, 31 MOS caps) | high | Inter-channel jitter ($320\text{ fs}_{\text{rms}}$) and supply coupling | Low-skew M7 distribution, pseudo-differential bottom-plate inverters, and monotonic thermometer delay |
| Reference & Dummy Channels | $\text{SAR0}$, $\text{SARt}$ ($\Delta R \approx 220\ \Omega$), and $2\times 2$ dummy samplers | med | Input impedance mismatch across phases | Matching $f_s/25$ sampling impedance and $\Delta R$ RC pole to $\text{SAR0}$ |
| Digital Calibration Engine | Weighted-sum datapath + sign/shift LMS ($0.23 \times 0.76\text{ mm}^2$) | low | Non-convergence on non-busy/low-$f_{\text{in}}$ signals | Verilog RTL + P&R is standard, but requires behavioral co-simulation of $\mu$, $\delta$, and 4-bit fractional quantization |

## Verification against the paper

Every quantitative claim we would carry into a re-implementation, checked against the source.

| Claim / number | Where in paper | Reproduced? | Note |
|---|---|---|---|
| $f_s = 2.8\text{ GS/s}$, $M = 24$ channels, ref at $f_s/25$ | Sec. III, Table I | yes | Channel rate $2.8\text{ GHz}/24 = 116.7\text{ MS/s}$; ref rate $112\text{ MS/s}$; 24 ref samples cycle through 24 TI channels |
| $C_{\text{LSB}} = 50\text{ aF}$, $C_{\text{DAC}} = 50\text{ fF}$, radix $1.85$, $N = 11$ | Abstract, Sec. III, VI-A | partial | $\sum_{i=0}^{10} 1.85^i \approx 1002 \Rightarrow 1002 \times 50\text{ aF} \approx 50.1\text{ fF}$, consistent with $C_{\text{DAC}} \approx 50\text{ fF}$ |
| Thermal noise SNR $\approx 56\text{ dB}$ ($kT/C \approx 60\text{ dB}$, comp $\approx 59\text{ dB}$) | Sec. VI-A, Eq. (7) | yes | With $V_{\text{pp-diff}} = 2\text{ V}$ ($P_{\text{sig}} = 0.5\text{ V}^2$), $C_p = C_{\text{DAC}} = 50\text{ fF}$, $v_{nc} = 0.4\text{ mV}$, Eq. (7) gives $\sim 56\text{ dB}$ |
| Delay step $\Delta t_{\text{step}} = 300\text{ fs}$, range $\pm 4.8\text{ ps}$, 31 MOS caps | Sec. VI-B, Fig. 15 | yes | $31 \times 300\text{ fs} = 9.3\text{ ps}$ total ($\pm 4.65\text{ ps} \approx \pm 4.8\text{ ps}$); $\Delta t_{\text{rms}} = 300/\sqrt{6} \approx 122.5\text{ fs} \Rightarrow \text{SNR}(1.4\text{ GHz}) \approx -20\log_{10}(2\pi \cdot 1.4\text{ GHz} \cdot 122.5\text{ fs}) \approx 59.3\text{ dB}$ |
| Power $44.6\text{ mW}$, $E_c = 16\text{ pJ}$, FoM $76\text{–}78\text{ fJ/conv-step}$ | Abstract, Sec. VII, Table I | partial | $44.6\text{ mW}/2.8\text{ GS/s} = 15.93\text{ pJ} \approx 16\text{ pJ}$. Using $\text{SNDR}_{\min} = 48.2\text{ dB}$ ($\text{ENOB} = 7.71\text{ b}$): $15.93\text{ pJ}/2^{7.71} = 76.0\text{ fJ/c-s}$ (matches Abstract 76 fJ; Sec. VII states 78 fJ) |
| Peak SNDR $50.9\text{ dB}$, $\text{SNDR}_{\min} > 48.2\text{ dB}$ (Nyquist), ERBW $1.5\text{ GHz}$ | Abstract, Sec. VII, Fig. 21, Table I | yes | Consistent across Abstract, Fig. 21, and Table I ($>48\text{ dB}$ up to 1.5 GHz) |

## Implementation risk register

| Risk | Severity (low/med/high) | Why it matters | Mitigation |
|---|---|---|---|
| Sub-50 aF CDAC missing codes | high | If systematic routing parasitics push local radix $>2$, digital weight calibration cannot recover missing decision levels | Keep nominal radix at $1.85$ with sufficient redundancy margin; extract full RC PEX on M4–M5 plate array + under-plate routing |
| Top-plate bootstrapped switch distortion/leakage | high | Limits SNDR above $3/4$ FS and causes roll-off at lower $f_s$ (Fig. 22, 23) | Use $V_{dd}$-tied bodies on $M_1$–$M_3$, gate precharge $M_{13}$, and simulate THD across PVT corners at $1.8\text{ V}_{\text{pp-diff}}$ |
| Clock-buffer supply coupling & jitter | med | Digital activity couples into shared clock buffers ($320\text{ fs}_{\text{rms}}$ vs $110\text{ fs}_{\text{rms}}$ near $k f_s/2$, Fig. 21) | Separate analog/clock/digital supplies and decoupling; use thick M7 differential/pseudo-differential routing |
| Calibration non-convergence on sparse/low-freq inputs | med | Violating Eq. (6) or $2N+1$ rank condition stalls LMS or corrupts $\text{sgn}(D)$ | Enforce dead zone $\delta$ on $D$; provide foreground training mode when ambient signal lacks high-frequency content |
| PVT drift of frozen coefficients | med | Comparator offset and delay cells drift with $V_{dd}$ and temperature | Run LMS periodically or continuously in background when input is busy |

## PVT / portability sensitivity

- **Process node/portability:** Porting from ST 65 nm 7M1P CMOS to finer FinFET/FD-SOI nodes is favorable for digital SAR logic (43% of power) and synthesized LMS (23%), but lower $V_{dd}$ ($<1.0\text{ V}$) tightens bootstrapped-switch overdrive and comparator $kT/C$ vs $v_{nc}$ noise headroom.
- **Voltage/temperature corners:** Authors explicitly note comparator offsets are highly sensitive to $V_{dd}$ and temperature, requiring recalibration upon significant environmental shifts; delay cells ($C_{\text{D2T}}$) also drift at high $f_{\text{in}}$.
- **Parasitic/layout sensitivities:** High sensitivity in M4–M5 CDAC routing ($C_p \approx C_{\text{DAC}}$), 24-way input/reference bus impedance matching (mitigated by $2\times 2$ dummy channels and $2\times 0.8\text{ nF}$ decoupling), and pseudo-differential bottom-plate clock symmetry.

## Verdict

Analysis: Rebuilding this ADC in a university or lab tapeout is **moderately hard to hard (`68 / 100`)**: the digital LMS RTL and standard-cell SAR logic are low-risk and reusable, while the primary engineering effort lies in parasitic-aware layout of the 24-channel unbuffered front-end, bootstrapped switch, and low-jitter multi-phase clock distribution. All key equations and performance numbers in the paper check out internally (with a minor 76 vs 78 fJ/conv-step rounding difference between the Abstract and Section VII).
