# Engineering workflow and evidence

1. Define requirements, architecture, interfaces, clock/reset assumptions, latency, timing and PPA targets. Select a project PDK/corner and explicit SDC; record the source baseline.
2. Edit RTL, lint, analyze clock/reset domains where supported, design independent acceptance oracles, and execute RTL / JS-DSL checks.
3. Synthesize the identical RTL snapshot. Preserve the generic netlist hash; compare corresponding RTL and gate results with a shared stimulus and qualified observations.
4. Run applicable formal properties/equivalence checks. A bounded proof and an incomplete result have different meaning. Export standard SV/UVM for downstream tools; actually execute independent simulators where required.
5. Map using the selected library; run pre-layout STA/PPA. Review setup, hold, electrical checks, asynchronous release, coverage and constraints. Record unchecked and unsupported cases.
6. Use structured wave diagnostics to minimize trace inspection; verify data semantics independently. Fix RTL, architecture, tests, synthesis or mapping as indicated, and repeat all invalidated lanes.
7. Bind reports to source, testbench, tool version, seed, netlist, mapping and PDK/SDC identities. Separate technical observation, defect closure, independent qualification and human approval. Only deliver when the agreed scope is satisfied; disclose unmeasured items.

The cycle is not a linear one-pass checklist. An apparent PASS is never permission to change constraints or ignore unknowns. A newly synthesized netlist invalidates dependent timing and gate evidence; a changed requirement invalidates the relevant acceptance tests and approvals.

## Evidence contract

Use actual [CLI report schema](../spec/cli/report-schema.json) and stage-specific schema/results. Include input identity, operation, backend, run status/exit, known observations, diagnostics, negative controls and coverage gaps. Preserve failing traces. Human Web review and source-bound reports are separate from physical signoff. Do not upload unapproved RTL, raw waveforms, PDKs or credentials. Delivered assets should default to standard RTL and standard SV/UVM verification, not merely private DSL files.
