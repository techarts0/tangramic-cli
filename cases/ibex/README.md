# Ibex: modern SystemVerilog compatibility, crossed mapping and timing diagnostics (2027-01-02)

**Exploratory Native experiment, not production qualification, full sequential equivalence, timing closure or physical signoff.** Official [lowRISC Ibex](https://github.com/lowRISC/ibex), commit `8dab66b514ab57f9705cfbaaf70d272fa27c58cc` (Apache-2.0), named `small` configuration, RV32I, fast M, Zca, flip-flop register file; cache, PMP and secure hardening disabled. [Structured evidence and receipt hashes](evidence.json).

## Modern SystemVerilog admission

The official generic FuseSoC configuration exports 155 SV files and 11 headers byte-identical to tracked upstream material. Standalone Slang elaborated the original with zero errors/warnings. Strict Yosys-slang refused a nonconstant declaration initializer at ibex_top.sv:732 even with its ignore-initial option. Native strict full-source admission refused inactive library memory-initialization syntax. The independently elaborated configured closure contains 33 files (including all 13 packages), with 122 inactive module files omitted; headers retained. Full versus configured Slang elaboration has an identical 2,422-entry normalized instance/body/package/port/parameter inventory. Both independently elaborate 39 actual instances after exact enum values are resolved.

Native generic compatibility work addressed narrowly scoped unused untyped package metadata strings, integral localparam fixed ASCII compares, and exact fixed one-dimensional packed-element aggregate parameter values forwarded between modules. All 21 targeted regressions passed, with independent positive/negative controls, including two SAT-proven aggregate expected outputs. Frozen PicoRV32 generic replay remained byte-identical. Hierarchical unpacked aggregate port cuts, general package-qualified enum overrides, and inactive library admissibility remain separate limitations.

Both strict configured Native and strict Yosys-slang refuse the same initialization. Independent typed AST identifies one unreferenced variable with only pure AND/OR/name reads, no consumer or side effect. In a **separate diagnostic copy only**, the unused initializer is removed, preserving the declaration and upstream checkout. Independent inventory again matches exactly. Native then reaches the real intentional clock-gate latch, which its current gate lowering does not support. We preserve this latch as one explicit opaque physical macro for **both** toolchains, not emulate it using a DFF or bypass its semantics.

## Common diagnostic synthesis and verification

| Metric | Chipgate Native | Yosys-slang |
|---|---:|---:|
| Generic synthesis observed wall time (s) | 4.740 | 8.140 |
| Generic logic cells, excluding clock macro | 24,563 | 17,927 |
| DFFs | 2,061 | 1,998 |
| Sampled concurrent process-tree peak working set (MiB) | 98.24 | 87.92 |

Exactly one macro, same four pin widths/directions and identical top port name/direction/width contract. No universal speed claim: these are observed single runs with different generic representation and explicit diagnostic assumptions.

Independent Verilator simulation of the **unchanged original RTL**, and independent Icarus replay of both diagnostic generic netlists restoring the original clock-gate model, all matched one directed RV32I arithmetic/load/store program with wait states: nine instruction fetch transactions, three data transactions, two stores of 12 and 15 at expected addresses, finishing cycle 14. All three mapped graphs below and both repaired graphs also reproduced the same trace with actual used Liberty functional models. Test enable held high; not a clock gating qualification, complete ISA test, four-state equivalence or unbounded proof.

## Controlled crossed mapping

Same pinned Nangate45 Liberty and common ABC 10,000ps target. Area excludes the unmodeled clock-gate macro. Native fixed baseline is the legacy one-to-one mapper, not the optimized compact function-derived mapper.

| Arm | Standard cells | Area (µm²) | OpenSTA ordinary Setup/Hold (ns) |
|---|---:|---:|---:|
| Yosys synthesis + ABC | 14,266 | 25,794.286 | +0.896606 / +0.095698 |
| Chipgate synthesis + common ABC | 16,636 | 27,878.130 | +2.646627 / +0.102102 |
| Chipgate synthesis + Native fixed baseline | 24,563 | 43,334.060 | +0.298722 / +0.114256 |

Same frozen input/technology mapping controls show generic count +37.02% becomes area +8.08% under the common ABC. Different state representation and lack of complete formal proof preclude broad QoR conclusions. The raw timing scenario has ideal 10ns root and gated-clock anchors, 30ps clock transition, 2fF output load, zero wire, same-domain data only and no external I/O arrival/required times. Strict Native STA checks very few complete ordinary paths in this raw scenario; it must not be presented as equivalent to independent OpenSTA.

## Bounded common repair and calibrated timing (separate scenario)

The same ordinary internal load-repair candidate on both ABC graphs reduced known cap violations 255→1 (Chipgate origin) and 213→1 (Yosys origin), with 670/715 added cells respectively and independently recoverable original connectivity. Both repaired graphs restored the actual clock macro for functional replay and reproduced the original directed trace.

Additional illustrative I/O arrival/required budget 0.1ns and input transition 30ps; zero-wire scope, ideal clock anchors, async relation not physical release qualification. Independent OpenSTA reports ordinary and async groups separately.

| Origin | OpenSTA Setup/Hold (ps) | Native strict Setup/Hold (ps) | Native checked/expected ordinary endpoints per direction | OpenSTA recovery/removal (ps) |
|---|---:|---:|---:|---:|
| Chipgate + ABC + repair | 3,822.3145 / 100.1970 | 3,953.9188 / 100.2388 | 2,112 / 2,524 | 9,950.8543 / -125.2011 |
| Yosys + ABC + repair | 6,888.0110 / 95.6989 | 6,909.4271 / 94.8967 | 2,067 / 2,461 | 9,950.8543 / -125.2011 |

Coverage improves substantially but remains incomplete (412/394 ordinary endpoints missing, including constant outputs and Liberty propagation outside model). Ordinary worst Setup ranking reverses under the distinct repaired/I/O scenario. The negative removal risk is real **under the illustrative constraint**, not physical signoff. Native checked 1,769/1,724 reset removal endpoints with negative slack; worst recovery/removal agrees with OpenSTA to less than 0.0001ps on these models. Ordinary Setup differs by 131.60/21.42ps and endpoint coverage differs; no full STA parity claimed.

Remaining priorities: verified aggregate parameter/port semantics, explicit clock gating representation, general unused-source admission, package-qualified overrides, complete formal/state proof, improved Native timing coverage and area/timing mapping under a common repair policy. Full source, tool logs, graphs, all internal receipts and hashes are retained privately; public report contains curated evidence, no redistributed third-party RTL or proprietary engine.

## Formal follow-up (F19)

[Structured Formal evidence](formal-evidence.json). All 2,061 physical state bits matched after explicitly calibrated source declaration ordering (123-bit independent shape test) and verified constant asynchronous reset representation. The same diagnostic clock macro remains opaque.

For the frozen Native generic graph and common-ABC Nangate45 mapped graph, Native strict CEC proved 4,230/6,359 goals structurally (2,129 timed out; no observed counterexample). Shared SAT experiments proved 4,418 distinct goals in total, with 1,941 still unchecked; the repeated isolated and shared reports are not added together. Independent alias-safe ABC CEC proved the complete 6,359-goal binary transition relation in 20.30s and detected the injected D-input inversion. Two independent ordinary Yosys SAT miter runs timed out. These results expose a real Native proof-performance gap rather than a mapping error.

The exact legacy fixed Native mapper separately passed 24,563/24,563 cell-instance connectivity plus independent local Liberty equivalence (8 primitive types; sampled digital async semantics). This is not the optimized compact mapper.

Independent source-preserving RTL-reference transition CEC remains incomplete: 4,231/6,359 Native goals structurally proved, 2,128 unchecked (1,664 timeout; 464 support budget). Zero observed counterexamples does not establish correctness of unproved goals. No full RTL, gated-clock, sequential, four-state or signoff qualification.
