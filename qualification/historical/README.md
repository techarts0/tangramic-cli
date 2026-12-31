# Historical qualification summary

The table summarizes actual previous local runs (December 2026) of separate pinned development candidates. These observations are **not** full qualification of the current Windows release preview. This public summary is derived from preserved engineering receipts; the private full raw source/PDK/verification archive is not redistributed.

| Scope / candidate | Observed result | Boundary |
| --- | --- | --- |
| S11 Native/WASM historical direct regression | 103 controls on each: 96 bounded passes, 5 expected explicit rejects, 2 historically unsupported; frames/errors matched | Same selected cohort, not all IEEE 1800 |
| S11 catalog checks, Phase4 package | 142 catalog entries / 112 unique modules: 90 bounded passes, 22 restricted/unknown/not tested; 25,536 known comparisons matched, 56 selected unknown values | Presence is not qualification; no full-library claim |
| S11 12 templates | 249/249 known selected observations matched previous trajectories | Bounded template execution |
| Phase4 same-host catalog replay | 100/100 structured responses matched previous observations | Input scopes retained |
| Aquila R2 earlier package | RTL/DSL 67/67 and gates 67/67; separate standard SV and UVM 67/67, zero UVM ERROR/FATAL | Sampled functional agreement, not full formal/STA or physical signoff |
| Human handoff R5 | Bounded positive synthetic known-input fixture completed independent checks and explicit review; stale/altered evidence rejected | Not unrestricted production trusted execution |
| S11 Aquila pre-layout mapping research | Area estimate 171,619.476 μm² vs 192,149.090 μm², same specific model; OpenSTA worst setup +230.176 ps, hold +31.954 ps; zero selected setup/hold violations | Nangate45 typical, illustrative 10 ns SDC, zero RC; exact research profile only |
| Phase4 Aquila profile | Local CLI 13,058/13,058 setup and hold endpoints evaluated, zero such violations, +237.493/+31.954 ps; 35,448 other checks unchecked | **NOT READY**; no general mapping/timing qualification |

Earlier versions: `phase4-preview-win-x64` archive SHA-256 `9b7c33a081accba076ebb7496f3004cd579770375feaf712627db7917a14b3d8`, CLI SHA-256 `9a22ed624180fb79d6ed0bbc13a08ca1ee426ca8b39bb25e2ed23f1d081bf975`; S11 earlier CLI SHA-256 `c63cc550e46603c6f5ceac949efaec333ed31e9626815f87688b19df900acf56`. [Aquila case study](../../cases/aquila-p24/README.md) explains the context.

## Exploratory Agent experiments

JS-DSL vs self-checking SV: one of three valid DSL submissions passed the clean design versus zero of three SV submissions. No stable Token advantage, no full UVM or autonomous multi-round comparison. The design goal is a lightweight integrated runtime and interoperable standard verification delivery.

TWV structured analysis against cycle-state CSV on three matched AXI-Lite protocol diagnosis scenarios: exact supported protocol diagnoses 3/3 vs 2/3; total model tokens 39,297 vs 57,788 (~32% reduction). A fourth unmatched call is excluded from the paired comparison; the sample is not population-level evidence. Protocol observations do not establish data-scoreboard correctness or RTL root cause.

Historical source-report integrity anchors (not public raw reproduction): [evidence index](evidence-index.json).

[Exact frozen command-contract v1 receipts and CLI snapshots](command-v1/README.md).
