# Qualification and technical evidence

This repository distinguishes **actual current-candidate results**, **historical results**, **unchecked or unsupported work**, and **physical signoff**. Counts describe bounded test cohorts, not all legal HDL or every library/template.

## Current local Windows preview (2026-12-31)

[Artifact identity](current/release-pin.json) • [public command replay](current/command-replay.json) • [DSL observations](current/dsl-observations.json) • [independent Icarus comparison](current/icarus-oracle.json) • [TWV replay](current/twv-observations.json).

All packaged member hashes and the complete archive SHA-256 were verified locally before this public example replay. No installable binary is included. All five synthetic DSL cases executed on RTL and netlist: two positives passed, an intentional wrong expected value failed, and both the unclassified seeded oracle and a mixed checked/unchecked suite remained unchecked. Two independent standard SV Icarus oracles returned seven matching values per lane. Four small AXI-Lite traces gave two no-violation observations and two protocol-violation results. Replay inputs are available under [examples](../examples/README.md).

Existing bounded Wave/Testbench closeout on this same candidate: eight public RTL/check/export controls met expected outcomes; seven generated SV packages were independently replayed with expected exits; four separate trace-enabled UVM positive/negative controls met their expected outcomes. Three TWV cross-runtime fixtures agreed and ambiguous legacy payload was rejected. These are local observations, not general UVM certification. See [closeout controls](current/closeout-controls.json), [separate trace-enabled UVM runs](current/uvm-trace-controls.json) and [cross-runtime TWV outcomes](current/twv-cross-runtime-controls.json).

## Historical evidence (not re-qualified by the small current cohort)

[Historical qualification summary](historical/README.md) retains scoped earlier Native/WASM, template, IP, SoC, STA and exploratory Agent observations. Their results are not silently copied to a new binary. Qualification gaps remain explicit.

## Reproduction and reporting

Download or obtain the exact candidate independently; use [replay instructions](../examples/README.md). Keep input hashes and actual version and result identity. Compare values, not just aggregate pass counts. Unsupported or unchecked results are not passes. No release-wide production qualification or tape-out/signoff is claimed.
