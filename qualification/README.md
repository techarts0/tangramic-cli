# Qualification and technical evidence

This repository distinguishes actual current-candidate observations, historical evidence, unsupported or unchecked work, and physical signoff. Counts are bounded cohorts, not universal HDL/IP qualification.

## Command contract v2 — local Windows Native preview

[Exact artifact identity](current/release-pin.json) • [actual command replay](current/command-replay.json) • [V1/V2 comparison](current/v1-v2-comparison.json) • [engine/STA/formal/handoff comparisons](current/engine-route-comparison.json).

The engine, isolated JS worker, SV/UVM export helper and reference libraries are byte-identical to the previous local V1 preview. Command syntax changed, not the execution algorithms or typed JSON operation names. Actual comparison covered discovery, project creation, five public DSL projects (RTL/gate, including negative and unchecked controls), typed requests, pre-layout timing and local evidence handling. Legacy and conflicting syntax rejected. No real account or cloud project was accessed; only malformed argument controls were performed for those routes.

- [DSL observations](current/dsl-observations.json), [independent Icarus](current/icarus-oracle.json)
- [Actual V2 closeout controls](current/closeout-controls.json): eight DSL controls; seven generated SV packages independently executed with expected outcomes; strict package gate rejects unchecked scenarios. The positive local delivery remains NOT READY for complete handoff.
- [Standard RTL/SV/UVM byte comparison](current/standard-export-comparison.json): 140 selected standard files across seven exported V1/V2 packages identical. [UVM evidence scope](current/uvm-trace-controls.json): earlier separate trace-enabled independent UVM execution retained; not a new V2 direct UVM execution claim.
- [TWV observations](current/twv-observations.json), [cross-runtime negative/positive controls](current/twv-cross-runtime-controls.json).
- [Selected handoff standard assets](current/handoff-standard-assets.json) compared on the exact synthetic fixture. The [valid external SV log import](current/supplemental-external-comparison.json) passed its observed lane in both versions; overall local review remained NOT READY. The earlier invalid-log-path control correctly refused.

The complete bounded replay uses the exact local preview, with Deno-free operation observed under empty PATH. Public reproducible inputs and instructions are in [examples](../examples/README.md). The private full test harness/PDK and commercial source are not redistributed.

## Historical evidence

[Command-contract v1 archive](historical/command-v1/README.md) and [previous qualification summary](historical/README.md) retain original versions and observed results. They are not silently promoted to v2 or re-labelled as production results. Independent commercial physical signoff, broader HDL/IP qualification and other platforms remain separate.

## Additional source-candidate experiment (2027-01-01)

[Aquila timing-aware TechMap evidence](experiments/timing-techmap-2027.json)
and [case study](../cases/aquila-p24/README.md) document a distinct five-stage
Native experiment on a frozen generic graph. It is not a replacement of the
pinned current release's executable receipts or evidence of physical signoff.

[Arrival-aware synthesis experiment](experiments/timing-synth-2027.json) holds mapping policy, RTL, Liberty and SDC fixed and changes only the generic synthesis structure. Independent OpenSTA and gate simulation establish the bounded Aquila result; this source candidate does not replace the pinned release.

[OpenC906 external benchmark and STA calibration](../cases/openc906/README.md) records independent same-graph OpenSTA checks, Native selected-domain diagnostics and explicitly incomplete coverage; source-candidate evidence only. [RTL coding standard](../skill/references/tangramic_rtl_standard.md) documents stable review rules, not blanket executable rule qualification.
