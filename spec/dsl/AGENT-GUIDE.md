# Agent workflow: author, check, execute, replay

JS-DSL is a restricted JavaScript verification language executed by the bundled isolated helper; no independent UVM compiler/simulator or installed Deno is needed for the internal local validation route. Customer delivery is standards-based SV/UVM, not the internal DSL only; independently execute the generated HDL where applicable. See [SPEC](SPEC.md) for syntax and target-specific export boundaries.

1. Read exact top ports, resets, timing and acceptance requirements. Derive expected behavior independently, including failure/boundary cases.
2. Write a restricted bench with literal signal names and self-checks. Avoid untrusted arbitrary JS and unsupported host access.
3. Create an isolated project from a synthetic example as in [examples](../../examples/README.md), then run:
```text
tangramic check testbench --input testbench/smoke.js
tangramic run testbench --solution . --tb smoke --flow rtl
tangramic run testbench --solution . --tb smoke --flow netlist
```
   The first is syntax-only. RTL and gate executions are distinct and require appropriate support. No silent fallback. The same candidate, manifest seed and immutable source set must be used.
4. Inspect the returned status, actual checks, expected/observed data, failure messages and hashes. Unknown is not a passed check; a positive coverage count alone is not an assertion. Reproduce independently. Never tune expected values to match a faulty DUT.
5. Where wave export and analysis are supported, use exact capability/binding and refer to actual signal observations. Protocol checking is not a functional scoreboard. Prefer structured diagnostics before consuming lengthy traces.
6. Re-run invalidated lanes on changes, preserve original failure evidence, and export standard SV/UVM when creating a delivery. Generated but unexecuted HDL is not an independent execution pass.

No general JS-DSL Token superiority is established. The integrated standalone verification workflow and standard downstream delivery are the actual design goal.
