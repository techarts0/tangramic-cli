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
