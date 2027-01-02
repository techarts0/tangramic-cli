# PicoRV32: Verilog compatibility and crossed mapping benchmark (2027-01-02)

**Exploratory Native result, not production qualification, complete sequential equivalence, timing closure or physical signoff.** [Official PicoRV32 source](https://github.com/YosysHQ/picorv32), commit `ef203c2b0a3fb793280f5114941416c425c5b461` (ISC license), original default RV32I configuration, dual-port 32-register file and 64-bit counters, optional M/IRQ/compressed disabled. No source modifications or opaque macro cuts. [Structured evidence and receipt hashes](evidence.json). No third-party RTL, proprietary engine, raw graphs, libraries or binaries redistributed.

## Synthesis and compatibility

| Metric | Chipgate | Yosys |
|---|---:|---:|
| Generic synthesis wall time (s) | 1.097 | 1.496 |
| Generic cells | 11,067 | 8,077 |
| DFFs | 1,727 | 1,597 |
| Sampled concurrent process-tree peak working set (MiB) | 46.36 | 42.00 |

Yosys uses `-noabc -noshare -nofsm`; Native uses the explicit experimental hierarchy and synthesis assumptions profile. These are single observed runs with different primitive/state counts. No standalone universal speed or QoR ranking is implied.

Three source compatibility findings were addressed narrowly: packed ASCII literals assigned to fixed integral vectors (not runtime strings); exact static-parameter-gated zero-fill initialization whose inactive branch is elaborated away (true override or runtime guard still refused); and a bare explicit `full_case` attribute on an ordinary constant combinational case, **only in the opt-in synthesis profile**, never a default waiver of latch or RTL semantics. This last assumption has independent binary-domain evidence on the actual selector: 0/1/2 cannot transition to 3 in a single step for arbitrary defined state/inputs, and the reset/fetch sequence establishes this invariant (4 SAT queries UNSAT). It is not a four-state proof. 17/17 targeted Native regressions passed, including 768 defined case-arm values and rejection/preservation controls for missing, false and partial-write hints. Independent Icarus verified four packed-string literal vectors.

## Functional and formal evidence

Independent Icarus replay of a directed RV32I program with memory wait states produced exactly the same 42 cycles and 14 bus transactions across original RTL, Yosys generic, Chipgate generic, and all three physical maps below. Arithmetic, branch, load/store and EBREAK were exercised; two stores produced 12 and 15 at the expected addresses. Physical models were derived independently from the exact used Liberty cells. This is a directed smoke, not complete ISA testing.

The raw-port, defined-reference-output 6-step SAT miter found a counterexample: at step3 the reference had known low address bits `00` whereas Native had X when `mem_valid=0`. Retained, not dismissed as all-port equivalence. A second miter compared all control/valid/trap/eoi signals independently and qualified each interface's own payload by its validity. The 6-step bounded protocol-observable defined-output proof passed; 12 steps timed out at 90 seconds. No complete sequential/four-state proof claimed; future CEC/SEC should address state correspondence and inactive/undefined-output policy explicitly.

## Controlled crossed mapping

Same pinned ASAP7 Liberty as the C910 study, ABC target 1,000 ps. An identical common ABC mapping flow on both frozen generic graphs separates the effect of changing the generic input from mapper policy. The third arm uses Chipgate's compact function-derived mapping, AIG alias merge, cut/phase recovery and load repair. No same-repair claim for direct-vs-ABC: the ABC arms are raw mapped outputs.

| Mapping arm | Standard cells | Liberty area units | OpenSTA ordinary Setup worst (ps) | Hold worst (ps) |
|---|---:|---:|---:|---:|
| Yosys synthesis + ABC | 10,108 | 1,204.395 | -334.39496 | +69.38685 |
| Chipgate synthesis + common ABC | 8,890 | 1,183.152 | -566.31189 | +67.91416 |
| Chipgate synthesis + Native mapping/repair | 10,213 | 1,634.651 | -546.03955 | +70.80811 |

Under common ABC, Chipgate's generic graph gave 12.05% fewer mapped cells and 1.76% less area, but worse setup. The Native mapper remains an important area improvement opportunity on this workload. Different state counts and unresolved full equivalence preclude broad design-quality or timing-closure claims. Native exact mapping reported 153 strash alias removals, 105,334 independently replayed phase truth rows, zero known remaining cap violations and zero unknown sink pins. No macro area substitutions.

## Same-graph independent STA calibration

On the identical frozen Native physical graph, single ideal clock 1,000 ps/10 ps transition, 1 fF output loads, zero wiring:

| Scope | Chipgate diagnostic (ps) | OpenSTA 2.0.17 (ps) | Absolute difference (ps) |
|---|---:|---:|---:|
| Same-domain setup worst | -546.01310 | -546.03955 | 0.02645 |
| Same-domain hold worst | +70.808107 | +70.808110 | 0.000003 |

Both ordinary worst endpoints matched. Strict characterized-only Native checks covered 30 directions with 3,348 unchecked; separately labelled low/high-side linear extrapolation examined 3,378 directions (zero unchecked within that selected scope), 296 setup-risk directions and zero observed hold-risk directions. This is **not** full timing coverage, placement/signoff or timing closure; physical interconnect, clock-tree, I/O and broader timing modes are excluded. These are estimates, not certified frequency predictions.

## Formal follow-up (F19)

[Structured Formal evidence](formal-evidence.json). All 1,727 physical state bits matched between the frozen Native generic graph and its common-ABC ASAP7 physical map after independent Liberty normalization. Chipgate proved 3,761/3,761 cutpoint goals (2,107 structural, 1,654 SAT, zero counterexamples/timeouts) in 9.13s. Independent Yosys SAT and alias-safe ABC CEC also proved the binary transition relation; a one-bit D-input mutant failed both. ABC CEC took 3.99s (solver wall time). These are same-input mapping checks, not full RTL or Native compact-mapper qualification.

The **independent source-preserving RTL reference remains unresolved**: 2,216 structural and 1,372 SAT goals passed, while 173 arbitrary-state differences independently replayed as known-value mismatches across 12 state families. 139 witnesses contain multiple asserted instruction decode flags; their reachability has not been established. Neither these differences nor the earlier raw-port/BMC limitations are waived. No whole sequential/four-state equivalence claim.
