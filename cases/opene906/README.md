# OpenE906: external digital logic stress benchmark (2027-01-01)

**Exploratory engineering evidence, not production qualification or physical signoff.** Open-source upstream [OpenE906](https://github.com/XUANTIE-RV/opene906), commit `c5b878958e73e0b8f324a8132943f184a7831c07`, all 242 official source files in their original order, no RTL edit. Both arms use the same 11 explicitly opaque SRAM/clock-buffer macro instances (1,007 pin bits) and 1,214 external port bits. Macro function, area, and timing are outside the logic-only mapped comparison. No third-party source code, original netlists, binaries or raw internal logs are redistributed.

## Fresh rerun: generic synthesis

Chipgate is an explicitly enabled native experimental synthesis profile, not the current default public CLI package. Yosys runs `synth -top openE906 -flatten -noabc -noshare` (default SAT sharing previously timed out). Sequential runs on the same Windows workstation; one observed wall time per arm, includes process/serialization overhead, not a statistically robust performance ranking. Parent process peak working set (not full descendant tree). Both resulting generic netlists reproduce their previously measured byte-identical hashes; Chipgate also reproduces state receipt identity.

| Arm | Generic logic cells | Physical DFF bits | Seconds | Parent peak GiB |
|---|---:|---:|---:|---:|
| chipgate | 173,438 | 12,292 | 115.613 | 1.449 |
| yosys | 153,852 | 12,084 | 108.434 | 0.737 |

## Fresh Nangate45 mapping

Exactly the same typical Liberty (SHA-256 `8d540a4d4cf6d09d27c87ad067857a9c0c2eeb023ab7a56e058cd3113db4e9b1`). Both generic graphs are cut at the same opaque macro boundaries. A pinned Chipgate fixed map is reported separately; the neutral mapping lane applies exactly the same Yosys/ABC `dfflibmap; abc -liberty ... -D 10000` to both generic graphs. This is **not** a comparison of two complete standalone optimized mapping engines. Area excludes macros, and is cell area, not placed die area; no power comparison.

| Mapping arm | Standard cells | Cell area (um2) | Mapping seconds |
|---|---:|---:|---:|
| chipgate-fixed | 173,438 | 273,816.144 | 3.330 |
| chipgate-abc | 111,250 | 174,976.396 | 132.464 |
| yosys-abc | 97,602 | 160,187.594 | 96.080 |

All three rejoined graphs passed independent Yosys structural checks. Chipgate generic + common ABC area is +9.23% relative to Yosys generic + common ABC. Chipgate fixed mapping is faster in this single observed run but much larger; it is **not** a competitive area result. This identifies the mapper and synthesis state/logic optimizations as real follow-up opportunities.

The same isolated experimental internal electrical repair was applied to both ABC graphs, protecting clock/reset/cut pins. It reduced observed electrical violations but did not eliminate them.

| Arm | Repaired cell area (um2) | Observed electrical violations | Buffers added | Resized cells |
|---|---:|---:|---:|---:|
| chipgate-abc | 178,486.798 | 1,401 -> 11 | 4,098 | 433 |
| yosys-abc | 163,719.010 | 1,381 -> 6 | 4,203 | 306 |

## Fresh independent pre-layout timing

OpenSTA direct serializer independently round-tripped all cell pin connections and top ports. Ideal clocks: core 10 ns, APB 20 ns, CLIC cut 10 ns; zero wire RC, no real placed interconnect/macro/IO/cross-domain closure. Each entry is worst observed slack in the selected group, not endpoint coverage for the entire design. Negative means violation; setup and recovery are separate, as are hold and removal.

| Arm | Core setup ns | Core hold ns | Core recovery ns | Core removal ns | APB setup ns | APB hold ns | APB removal ns | CLIC setup ns | CLIC hold ns |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| chipgate-abc-x11-input | -2.028 | +0.059 | -22.794 | -5.100 | +18.418 | +0.085 | -0.371 | +7.715 | +0.086 |
| yosys-abc-x11-input | +2.377 | +0.059 | -22.137 | -4.998 | +18.775 | +0.085 | -0.370 | +6.154 | +0.102 |
| chipgate-abc-x11-repaired | +7.111 | +0.059 | -22.794 | -5.100 | +18.917 | +0.085 | -0.371 | +8.398 | +0.086 |
| yosys-abc-x11-repaired | +5.887 | +0.059 | -22.137 | -4.998 | +18.791 | +0.085 | -0.370 | +8.345 | +0.102 |

Both repaired graphs have positive observed normal data margins in these three domains, but both retain asynchronous reset violations and other unmodeled/unconstrained checks. The separate X16 reset-only candidate substantially improved recovery and reduced removal deficit, but did not attain signoff; it is not part of this fresh main comparison. Chipgate is not the winner of every metric.

## Independent correctness

Fresh simulations: original RTL, Chipgate and Yosys generic graphs, and both electrically repaired ABC graphs. Each exact previously compiled Icarus image is hash-linked to the byte-identical graph, with fresh execution of the same program (not a new compile benchmark). Ten of ten actual runs report TEST PASS and exact retirement traces: 25 integer and 39 floating-point instructions for each of five arms. This is a bounded smoke comparison, not full ISA/SoC qualification.

Formal X21 separately uses independent source-state-preserving Yosys (no FSM or DFF optimization; `opt_expr -keepdc`), not the standard optimized Yosys PPA reference. Exact bijection of 12,292 physical states (12,069 exact names and 223 explicit source slices) and 1,275 top/cut outputs. Arbitrary common two-state current Q/cut inputs, reference-known data comparison, strict known/equal clock and reset. 320 actual independent four-state gate truth-table controls pass. All 13,567 comparison goals proved (1,440 structural, 8,623 native SAT, 3,504 independent solver supplemental); zero known-value counterexamples or unchecked in this precise scope. The 60 final earlier residual BTB multihit witnesses all reproduced original RTL X, not a blanket X exemption. The standard optimized reference has recoded/merged state, and its earlier conditional relation proof does not cover every optimized state. No full sequential reachability, macro equivalence or four-state arbitrary input equivalence claim.

## Reproducibility / identity

- Source commit and file hashes, macro contract, feature profile, exact tool executable and graph hashes are frozen in local evidence.
- Chipgate generic SHA-256: `43d2421bbc6882f1b49e717e139be01269fb02de8cf5f85efd6e4d7a11e57db7`; Yosys generic SHA-256: `6e48022b30e2ebf18f542b20aaf9a502c397b43bdaeb992750efac61c1ac54e8`.
- Chipgate experimental engine SHA-256: `697af97605517fd053816edccdedd5f2be21732a1b14435f104239658c6962a2`; Yosys executable SHA-256: `c5e15f3fbb122dbea30a0b7d5bfb2dc2ec726d3e3d86068f7cbb46c2190da062`.
- CEC miter graph SHA-256: `e0e5437463caa2d8fd79009a5d30439440a923dc52d0a95d5a45806ee6a32ad6`; goal tree digest: `15c7335c9541841b7a2e0ec284554a031fabac42f1b10fed44dca33b5f26606a`.
- Integer retirement trace SHA-256: `e91f9ce47c24f58987466199be1dd01261619d275de0d431cba3949504f5f8a8`; floating-point trace SHA-256: `7154969ad504a8a312535d455cec80948dd7daf2d8fc33c964e4cfe64f67edcc`.

This public report is a summary with bounded evidence, not an automatically reproducible full build kit. Proprietary tools and the PDK are not distributed here. External Yosys/ABC/Icarus/OpenSTA remain independent qualification references. No release readiness or tape-out claim.

The engineering conclusion is to preserve exact state correspondence at synthesis time (witness), use cutpoint CEC before localized BMC/induction for state transforms, and improve generic optimization, technology mapping, and scalable proof performance incrementally. External C906 is the next generalization test. 

The [machine-readable evidence summary](evidence.json) records the frozen numeric observations and hashes for Agent consumption.
