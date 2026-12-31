# JS-DSL: actual scoped qualification

The [current Windows Native v2 preview](../../qualification/current/release-pin.json) uses the same pinned isolated JavaScript helper and Native engine as V1. Deno and an external UVM compiler are not required for the internal bounded local execution route. Standard SV/UVM export and independent simulator execution are separate.

All five public synthetic projects passed syntax checks through `run testbench --check FILE.js`. Actual V1 versus V2 RTL/netlist comparison matched: XOR 4/4, clock capture 3/3 passed; seeded mirror 8/8 matching observations but strict unchecked, wrong oracle failed, mixed checked/unchecked suite remained unchecked. [Current receipts](../../qualification/current/dsl-observations.json) distinguish observed assertions from host-bound known constant output checks.

Independent Icarus standard-SV oracles for the two positive designs returned seven exact values per lane. [Replay](../../examples/README.md) is bounded, not proof of all HDL or DSL constructs. Eight further DSL controls and seven generated SV packages were rerun via V2. Standard generated RTL/SV/UVM assets matched V1 bytes; prior separate UVM runtime evidence remains [historical](../../qualification/historical/command-v1/README.md), not a new V2 independent UVM execution claim.
