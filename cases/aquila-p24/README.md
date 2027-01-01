# Aquila-P24: precision-sensor digital SoC engineering case

Aquila-P24 is a reference workflow aligned with Tangramic's RISC-V precision-sensor and edge-intelligence focus. This is a case study of observed engineering work, **not** a ready-to-tape-out design or a public full source release.

## Engineering story

- Define sensor and digital interface requirements, architecture, timing targets and acceptance measurements.
- Assemble RTL and verification assets; execute lint, domain analysis where supported, RTL and JS-DSL checks, generic synthesis and gate checks.
- Generate standard SV/UVM assets and independently execute selected stimuli; keep report and source identity connected to project review.
- Detect timing problems with explicit Liberty and SDC. Investigate both RTL and synthesis/technology mapping. A successful functional simulation is not a timing guarantee.
- Approve a multi-cycle division architecture choice for the 100 MHz illustrative scenario, then rerun affected functional and timing evidence. Study independent mapping alternatives and area/timing tradeoffs rather than altering constraints to manufacture a PASS.

## Selected observed results

Earlier R2 sampled functional checks: matching 67/67 each RTL/DSL, gate simulation, independently executed standard SV and UVM. These samples did not prove full SoC formal correctness.

In the S11 specific Nangate45 typical, zero-wire-RC scenario (illustrative 10 ns SDC), a mapping experiment reduced estimated area from 192,149.090 μm² to 171,619.476 μm² (~10.684%); independent OpenSTA on the specific optimized graph gave worst setup +230.176 ps, hold +31.954 ps and zero selected setup/hold violations.

Actual separate Phase4 CLI exact-fixture mapping enabled that specific experiment under explicit input pins. In its selected analysis, 13,058 setup and 13,058 hold endpoints had no such violations. But 35,448 other checks were unchecked and the handoff gate remained **NOT READY**. The default fixed map was not silently replaced. This is pre-layout risk estimation, not actual silicon or physical-signoff PPA.

## Deliverable concept

Requirements and architecture, ordered RTL sources and manifest, SV/UVM verification, configuration/constraints, structured reports, netlist and timing evidence, provenance and reviewer decisions. Distinguish a generated bundle from an approved engineering delivery. Public reproducible micro-examples are available [here](../../examples/README.md). The full Aquila commercial/reference RTL, private raw reports and delivery archive are excluded from this initial documentation repository.

## 2027-01-01: closed-loop timing-aware TechMap (same frozen generic)

The later engineering experiment holds the generic netlist, Nangate45 typical
Liberty, illustrative 100 MHz SDC and zero-RC model fixed. The optimizer uses
actual Liberty load/Boolean semantics and measured STA feedback; each
candidate is evaluated and may roll back. No timing constraint, RTL or state
latency was changed.

| Stage | Cell area (um2) | Complete Chipgate Setup/Hold each | Independent Setup / Hold violations |
|---|---:|---:|---:|
| R44 fixed X1 | 171,667.090 | 617/13,058 | 1,667 / 223 |
| Load-aware buffer trees | 174,736.996 | 11,272/13,058 | 0 / 223 |
| Slack-aware area cuts | 172,550.476 | 11,272/13,058 | 0 / 223 |
| Adaptive output Hold padding | 173,074.762 | 11,272/13,058 | 0 / 0 |
| Shared-output load repair | 173,078.752 | 13,058/13,058 | 0 / 0 |
| Boolean/MUX support reduction | 169,651.342 | 13,058/13,058 | 0 / 0 |

Final estimated cell area is 1.17% below the original fixed mapping.
Independent OpenSTA worst Setup slack improved from -2,058.763 to +229.890 ps;
Hold from -51.040 to +20.579 ps. The 13,058 admitted Setup and Hold endpoints
each are completely evaluated under Chipgate's model. Final model/electrical
diagnostics: zero. The actual 384-sample independent gate oracle passed;
2,352 final local cut rewrites had 23,420 independent two-state truth checks.
The last overloaded output driver needed only five additional identity
buffers to restore 1,786 previously incomplete endpoints per check type.

Same-generic ABC quick map was smaller (150,281.222 um2) but had 1,253
Setup and 223 Hold violations in the same scenario; the full explicit
timing-target ABC attempt timed out. No general superiority claim.

**Boundary:** this is a versioned source-candidate experiment, separate from
the previously pinned release. 35,448 reset/pulse-width/other checks remain
outside the admitted profile; no signoff, no power measurement, and no
physical PPA guarantee. Default mapping remains fixed. See the
[structured experiment evidence](../../qualification/experiments/timing-techmap-2027.json).

Engineering decision: compare area and power among feasible candidates meeting the same constraints; the smaller timing-violating ABC quick map is a reference, not a qualified 100 MHz deliverable. Power was not measured.

The new Native source candidate was executed through the actual CLI opt-in policy; its selected module graph exactly matched the independently tested final graph. Both the default fixed graph and explicit fixed behavior were preserved. The standalone source candidate is not a replacement for the pinned release package.

## Arrival-aware synthesis (separate Native candidate, 2027-01-01)

With the same RTL, Nangate45 Liberty, 100 MHz SDC and T8 mapping policy,
an arrival-prioritized carry-save compressor tree reduced the maximum weighted
generic depth from 288 to 232. Independent OpenSTA confirmed worst Setup
slack +229.890 to +2,344.188 ps (+2,114.298 ps); Hold stayed +20.579 ps.
All 13,058 admitted Setup/Hold endpoints per check type were complete,
with zero violations and zero electrical or propagation diagnostics in Chipgate.
Liberty cell area increased 169,651.342 to 170,381.778 um2 (+0.431%);
12,834 sequential cells remained unchanged. Independent Icarus accepted
384 Aquila samples; 9,216 sampled arithmetic assertions and 4/5-bit Yosys SAT
controls passed. All 103 prior Native regression outcomes were unchanged
(96 passes, 5 expected explicit rejects, 2 existing failed/unchecked).
This is not full SoC formal equivalence or physical signoff. The 35,448
other checks remain unchecked; power is unmeasured. Default release and
Web/WASM remain unchanged. The candidate is explicitly build-feature scoped.

[Structured experiment evidence](../../qualification/experiments/timing-synth-2027.json).
