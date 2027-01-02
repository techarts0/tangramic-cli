# OpenC910: compact-graph stress benchmark (2027-01-02)

**Exploratory Native candidate; not release qualification, whole-design functional equivalence, timing closure, or physical signoff.** Original [OpenC910](https://github.com/XUANTIE-RV/openc910) commit `b91c90914c19f114d35c8f6b73408eb241ed847c`, 485 ordered sources, unmodified RTL. Both arms preserve explicit outer boundaries for 82 SRAM and seven clock macros (89 instances, 15,421 macro pin bits and 1,336 top port bits). Macro interior functionality, area and real timing are excluded. [Structured evidence and receipt digests](evidence.json). No third-party design files, cell libraries, internal logs or engine implementation are redistributed.

## Architecture and synthesis

The Native hierarchy experiment compiles 509 unique parameter-specialized modules across 14,981 logical instances, then flattens a compact integer-indexed graph. A targeted semantic dependency-index optimization reduced its observed complete synthesis from 1,804.810 to 267.448 seconds (6.75x); the 204,405,946-byte generic graph, state and macro receipts were identical. The complete semantic-check stage fell from 1,530.591 seconds to 1.134 seconds; this is a specific workload measurement, not a general performance claim.

| Observed result | Chipgate private exploratory Native | Yosys hierarchical, no FSM/resource sharing |
|---|---:|---:|
| Generic synthesis wall time (s) | 267.448 | 350.41 |
| DFF bits retained in mapped graph | 253,491 | 247,380 |
| Explicit opaque macros | 89 | 89 |

Different optimization strategies and state counts mean this is not identical-netlist benchmarking. Single observations are not statistically robust speed rankings. The Yosys ABC mapping stage additionally took 141.86 seconds. Chipgate compact mapping and timing stages measured separately use different graph interfaces; do not add selected kernel timings to claim full-flow speedup.

## ASAP7 mapping and load feedback

The initial fixed physical recipe area was 591,008.844 library area units. Function-derived direct mapping, shared temporary logic, four-input cut covering, exact global AIG alias merging and phase recovery reduced area substantially. The final experimental candidate removed 314,363 generic duplicate/alias cells, preserved protected boundaries, replayed 28,665,654 phase truth rows and traced 1,328,603 repaired sink connections. Small function-derived mapping regressions on Nangate45 and Sky130 passed; these are not full cross-PDK qualification.

Both arms use the same pinned ASAP7 Liberty input, opaque macros, and explicit load repair/compact timing diagnostic. Area is reported in the Liberty library's area units, excluding macro area. The following timing results use a 1,000 ps period, same ideal physical clock edge, zero wire delay, 10 ps clock slew and 1 fF output load. Low- and high-side linear extrapolation is explicitly counted; these estimates are not characterized or signoff WNS.

| Metric | Chipgate | Yosys + ABC |
|---|---:|---:|
| Repaired mapped cells (including 89 macros) | 2,767,018 | 2,543,019 |
| Standard-cell library area | 367,895.274 | 277,856.382 |
| Known capacitance envelope violations | 345 | 293 |
| Partial-load lower-bound violations | 0 | 24 |
| Assessed same-domain directional checks | 501,928 | 489,932 |
| Unchecked same-domain directional checks | 1,746 | 1,542 |
| Estimated setup-risk directions | 253,360 | 180,457 |
| Worst estimated setup bound (ps) | -13,123.701 | -10,244.371 |
| Worst estimated hold bound (ps) | +43.131 | +46.774 |

The Chipgate candidate remains 32.4% larger in standard-cell area. The negative setup estimates and differing endpoint sets preclude any timing-closure or general superiority claim; zero observed hold risks is not full hold qualification. This is an area-oriented mapping experiment, not a timing-converged design. A separate hypothetical SRAM timing-model experiment was run on both earlier graphs; synthetic SRAM numbers are not actual process data and are not mixed into this table. An earlier hierarchical external OpenSTA export encountered a 600 s link timeout; the final same-graph independent check below completed. Small independent OpenSTA controls calibrated the numeric interpolation path to within 0.00002 ps; that does not prove full-graph STA equivalence.

## Area attribution: synthesis versus mapped cell composition

| Observed count/area | Chipgate | Yosys / ABC | Chipgate delta |
|---|---:|---:|---:|
| Generic cells before mapping, excluding 89 opaque macros | 3,757,461 | 3,890,041 | -3.41% |
| Non-DFF generic cells | 3,503,970 | 3,642,661 | -3.81% |
| Final mapped standard cells (after the same repair algorithm) | 2,766,929 | 2,542,930 | +8.81% |
| Mean area per mapped standard cell | 0.13296 | 0.10927 | +21.69% |
| Final library area (macros excluded) | 367,895.274 | 277,856.382 | +32.40% |

Generic counts are X45 (exact frozen Native graph) and X9 (separate, same-source hierarchical Yosys noabc/noshare/nofsm run, 338.18 s). The separately measured X12 generic timing of 350.41 s above is not attributed to X9. Gate primitive sets and state counts differ, so this does not establish equivalent synthesized Boolean function, area, or a standalone synthesis QoR ranking.

The final area difference of 90,038.892 decomposes arithmetically into **27,129.395 (30.1%)** due to mapped count and **62,909.497 (69.9%)** due to average mapped-cell area, using symmetric averages: `DeltaN * mean(A) + DeltaA * mean(N)`. DFF area difference is only 2,315.071 (2.6% of the total gap). AO22x1 appears 1,187,844 times in final Chipgate vs 11,449 before ABC load repair, contributing +154,366.55 in absolute area difference before offsets from other cell types; ABC chooses many more compact inverted and multi-input compound cells. ABC repair contributes a separately accounted 936.94 area units. Those findings prioritize polarity/Boolean cut composition in TechMap; they do not causally separate synthesis and mapping effects, which would require crossed mapping with controlled function/state and constraints.

## Final same-graph Chipgate / OpenSTA timing cross-check

The final 2,767,018-cell compact graph was streamed to a 283,236,945-byte Verilog file whose cell-type histogram exactly matches the graph receipt. Both engines processed the same mapped graph, pinned ASAP7 and identical **hypothetical** SRAM interface library (82 memory instances, no real SRAM characterization). OpenSTA 2.0.17 linked the whole graph, resolved eight explicit ideal 1,000 ps clock roots, and reported ordinary same-rising-edge setup/hold in the four nonempty domains. Four other roots had no FF paths under this scope. The no-arc opaque BUFGCE leaf used by OpenSTA had zero input capacitance; Native treats these inputs as unknown. The preceding empty hierarchical macro representation missed the downstream domains and was retained as a failed-coverage attempt, then corrected using an independent two-FF control.

| Clock domain | DFFs | Chipgate worst setup bound (ps) | OpenSTA worst setup (ps) | Chipgate worst hold bound (ps) | OpenSTA worst hold (ps) |
|---|---:|---:|---:|---:|---:|
| c0 | 70,599 | -3728.15795 | -3728.00684 | 43.13148 | 43.13148 |
| c1 | 3,837 | -2044.29623 | -2044.29944 | 46.77394 | 46.77394 |
| c6 | 89,488 | -13123.70053 | -13080.73145 | 50.62949 | 50.62949 |
| c7 | 89,488 | -13123.70053 | -13080.73145 | 50.62949 | 50.62949 |

Worst Setup summaries differ by at most 42.969 ps (0.328% relative to the magnitude of the OpenSTA worst result); worst Hold summaries differ by at most 0.000004 ps. Setup endpoints match in c0 and c1, but differ in c6/c7; Hold endpoint ties can also differ. Thus this is a comparison of worst-domain summaries, **not** pointwise equivalence or signoff. Native assessed 504,364 FF directional checks with 798 unchecked, and 12,308 hypothetical SRAM input directions with 0 unchecked. Its worst synthetic SRAM setup bound in c6/c7 was -11,308.927 ps. OpenSTA ordinary worst paths ended at FFs, not SRAM; separate worst SRAM paths were not independently reported. A separate OpenSTA async recovery path had -354,977.219 ps estimated slack; asynchronous recovery/removal are outside Native's compared scope and this risk remains unresolved. The large extrapolated negative margins are not physical frequency predictions.

Observed Native harness wall time 90.12 s includes regeneration, export and multiple diagnostics; the synthetic timing kernel alone was 24.10 s. OpenSTA full load/link/report took 287.30 s (WSL peak RSS 5.26 GiB). These are different boundaries and environments, not a fair certified speedup. Raw large netlists, logs and PDK are not redistributed; the structured evidence gives measured summaries and SHA-256 digests. Timing closure and full functional qualification remain false.

## Independent functional evidence

An independent Yosys SAT check selected 24 size-spaced combinational leaves from 44 budget-eligible pairs (93 matched leaf definitions), using the exact original-source elaborated model and matching instance path and port signature. Eighteen strict checks proved; six strict counterexamples were retained and separately classified. All six proved under explicitly defined-reference-output refinement (`miter -ignore_gold_x`, `sat -enable_undef`, defined binary inputs), meaning no mismatch was found where the reference specified a defined output. The original strict results remain recorded: this is not two-valued equivalence for every output or four-state equivalence. The earlier independent eight-cycle reset miter covered only one small subhierarchy and 17 outputs. No whole-RTL sequential or physical macro equivalence claim is made.

## Remaining work

Prioritize full functional coverage and timed paths over any marketing ranking. General phase-aware AIG cut mapping (including five- and six-input cells where justified), STA-driven area recovery and timing optimization are opportunities. Real memory/clock macro models, complete clock/I/O/reset constraints and full independent sequential/STA qualification remain necessary. The experimental implementation is opt-in; the released CLI is not promoted by this evidence.
