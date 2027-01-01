# OpenC906: independent external RTL stress benchmark (2027-01-02)

**Exploratory source-candidate evidence, not production qualification or physical signoff.** The [official OpenC906](https://github.com/XUANTIE-RV/openc906) source is frozen at `b0c06eb1f8b3bae663bd8b87eac89ff48e68a57f`: 247 ordered source files, no RTL modifications. Both arms cut exactly 18 declared opaque SRAM/clock macro instances (2,854 pin bits); macro function, area, interior timing and physical signoff are excluded. The experiment does not replace the pinned public CLI release. No third-party RTL, raw graphs, binaries, PDK or internal logs are redistributed. [Structured evidence and receipt digests](evidence.json).

## Generic synthesis and neutral common mapping

| Metric | Chipgate | Yosys |
|---|---:|---:|
| Generic logic cells | 381,271 | 359,424 |
| Physical DFF bits | 29,806 | 29,070 |
| Observed synthesis seconds | 249.714 | 257.839 |
| Sampled concurrent process-tree peak working set | 1.34 GiB | 1.39 GiB |
| Common ABC mapped cells | 258,327 | 225,100 |
| Common ABC standard-cell area (um2) | 422,408.798 | 382,634.084 |
| Common ABC mapping seconds | 228.943 | 175.990 |

The same conventional generic graphs use the same Nangate45 and ABC mapping objective on one workstation. Single observations are not statistically robust speed rankings. Chipgate area is about 10.4% larger under common ABC; this is not a comparison of independent optimized mapping engines. An exact-output serialization change reduced the Chipgate sampled peak by 56.33%; the entire generic output and state receipt remained byte-identical. Actual default public release and broader platform qualification remain separate.

## Timing-driven electrical repair and independent STA

The same explicit experimental Chipgate load-repair rules were applied to both ABC-mapped graphs. The illustrative shared SDC uses 100 MHz core, 50 MHz APB and PLIC cut roots and zero-wire Nangate45 Liberty; no physical RC, generated-clock relationship or full macro timing. Original and repaired graphs passed independent structural checks; the reset candidate preserves original connections after removing audited identity buffers. Timing was independently checked by OpenSTA on exact Verilog roundtrips.

| Observed result | Chipgate+ABC | Yosys+ABC |
|---|---:|---:|
| Internal pin-capacitance exceedances (before / final) | 3,242 / 1 | 3,052 / 2 |
| Core ordinary Setup worst before (ns) | -7.550 | -5.531 |
| Core ordinary Setup worst after (ns) | +4.900 | +4.900 |
| Core ordinary Hold worst (ps, unchanged) | +59.782 | +59.782 |
| Core asynchronous Recovery worst before / after (ns) | -68.827 / +9.706 | -66.499 / +9.706 |
| Core asynchronous Removal worst before / after (ps) | -12,179 / -78.010 | -11,820 / -76.682 |
| Final standard-cell area (um2) | 434,783.916 | 394,592.912 |

A 15,188-sink reset/async-set tree required three buffer levels; a second 883-sink tree required two. The new candidate admits only exclusive Liberty-defined direct async FF leaves, never silently modifying mixed clock/data/port nets. It does not certify physical reset release, pulse width or skew. The remaining external/macro cut loads and removal violations are unresolved; neither graph is selected for production.

### Native STA cross-check on the same final graphs

| Core worst observed slack | Chipgate graph, Native | Same graph, OpenSTA | Yosys graph, Native | Same graph, OpenSTA |
|---|---:|---:|---:|---:|
| Setup (ns) | +4.900 | +4.900 | +4.900 | +4.900 |
| Hold (ps) | +59.782 | +59.782 | +59.782 | +59.782 |
| Recovery (ps) | +9705.841 | +9705.825 | +9705.841 | +9705.825 |
| Removal (ps) | -78.010 | -78.010 | -77.687 | -76.682 |

Selected-domain Native diagnostic computed 17,903/27,382 and 17,543/26,923 ordinary Setup/Hold endpoints, respectively, and 11,079/11,079 and 10,903/10,903 structural core recovery/removal endpoints (previously zero). Both observed four removal violations. The largest reported core metric difference is about 1.005 ps; this is **not** full-path numerical agreement or full STA equivalence. The remaining core ordinary endpoints are incomplete: 9,422/9,298 outside admitted Liberty propagation range, 43/68 constant paths, 14/14 only foreign-launch reachable. Unknown or unmodeled paths are not passes. Native STA intentionally refuses nonqualified table extrapolation. The overall qualification remains incomplete.

## Independent formal and functional scope

The separate source-preserving Yosys reference matches all 29,806 source-state bits. Of 78,297 bounded known-reference cutpoint goals, 74,093 (94.63%) are proved, zero counterexamples, 4,204 unchecked. No full sequential reachability, arbitrary four-state or macro proof claim. Original RTL Verilator-only smoke reached the integer self-check pass loop and logged 58,880 retired PCs, but the external test marker was not observed before timeout. This is partial original-RTL progress, not a full smoke PASS or gate simulation qualification.

This external cohort identifies real coverage, timing, and mapping improvement opportunities while preserving the complete scope of unqualified work. See [qualification](../../qualification/README.md).
