# Tangramic CLI

**Engineering infrastructure for AI-assisted digital IC design.**

Tangramic combines an agent-oriented command-line interface, the Chipgate digital design engine, reusable engineering assets and human review in the Tangramic Web workspace. Our focus is RISC-V ecosystem digital front ends for precision sensors and edge intelligence.

The command is `tangramic`. Current command contract v2 uses `run`, `project`, `list`, `auth`; no legacy aliases. Discover `list command --all` and group help such as `run --help`. This repository publishes developer contracts, example projects and engineering evidence; it does **not** contain the proprietary Chipgate implementation, commercial IP library or a licensed production installer.

## Start here

- [Getting started](docs/getting-started.md) and [command reference](docs/commands.md)
- [Agent skill](skill/SKILL.md) and [iterative engineering workflow](docs/engineering-loop.md)
- [JS-DSL specification](spec/dsl/SPEC.md), [TWV format](spec/twv/SPEC.md), [machine-readable contracts](spec/README.md)
- [MCP integration status](mcp/README.md)
- [Reproducible examples](examples/README.md), [qualification and limitations](qualification/README.md)
- [Aquila-P24 case study](cases/aquila-p24/README.md)
- [OpenE906 external stress benchmark](cases/opene906/README.md)
- [OpenC906 external stress benchmark and STA calibration](cases/openc906/README.md)
- [OpenC910 compact-graph ASAP7 stress benchmark](cases/openc910/README.md)
- [PicoRV32 compatibility and crossed-mapping benchmark](cases/picorv32/README.md)
- [Ibex modern SystemVerilog compatibility and timing diagnostics](cases/ibex/README.md)
- [Tangramic RTL Coding Standard](skill/references/tangramic_rtl_standard.md)

## Engineering loop

```mermaid
flowchart LR
    S[Requirements and architecture] --> RTL[RTL and lint/CDC]
    RTL --> SIM[DSL and RTL simulation]
    SIM --> SYN[Synthesis]
    SYN --> G[Gate-level checks]
    SYN --> STA[Pre-layout STA/PPA]
    SYN --> F[Formal checks]
    G --> R{Evidence review}
    STA --> R
    F --> R
    R -->|Refine| RTL
    R -->|Accepted scope| D[Standard RTL and SV/UVM delivery]
```

CLI users can work offline with the qualified local Windows Native development candidate; Web users can review bound project versions and evidence in supported workflows. JS-DSL runs in a restricted bundled runtime and can generate standard SV/UVM assets. TWV is designed for compact digital waveform exchange and structured protocol observations.

## Version and trust

The current documented artifact is a **bounded Windows x64 local development preview**, not a published production release. The exact candidate identity, scope and observations are in [qualification](qualification/README.md). Earlier results are clearly versioned as historical; successful syntax, simulation, synthesis or pre-layout timing alone do not establish delivery approval or physical signoff.

Issues concerning the public contracts, examples or reproducible evidence are welcome. Please do not attach confidential chip designs, credentials, PDKs or customer waveforms.

## License

Original public documentation and evidence: CC BY 4.0. Original example code and fixture inputs: MIT. See [licensing and scope](LICENSE.md). The proprietary engine and commercial assets are not licensed by this repository.

## Recent engineering evidence

[Timing-aware TechMap on Aquila](cases/aquila-p24/README.md#2027-01-01-closed-loop-timing-aware-techmap-same-frozen-generic):
same input and constraints, all admitted Setup/Hold endpoints covered,
zero observed violations, and lower cell area than the initial fixed map.
The candidate remains experimental and explicitly outside physical signoff.
