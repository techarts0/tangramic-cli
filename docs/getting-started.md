# Getting started

Use the entire matching Windows x64 candidate directory, not a standalone EXE. The local development preview contains the CLI, Chipgate engine, isolated verification helper, export helper, package metadata and locally pinned reference Liberty files. It does not require Deno. See [release identity](../qualification/current/release-pin.json). No public installer is included in this repository; acquisition and redistribution are separate.

From a terminal where the candidate executable is on PATH:

```text
tangramic --version
tangramic --qualification-info
tangramic --help
tangramic list capability --all
tangramic list command --all
```

For a reproducible first circuit, copy [01-combinational](../examples/dsl/01-combinational/) into a fresh local writable project directory. From there:

```text
tangramic run testbench --check testbench/smoke.js
tangramic run lint --solution .
tangramic run testbench --solution . --tb smoke --flow rtl
tangramic run synth --solution . --out generic.json
tangramic run testbench --solution . --tb smoke --flow netlist
```

Syntax-only checks are not execution. Each RTL and netlist run is expected to observe four known comparisons for this particular project. See the [independently replayed results](../qualification/current/dsl-observations.json). Use the exact installed help for other routes.

To create a separate project:

```text
tangramic list template --all
tangramic list library --all
tangramic project new --template blank --out-dir work --name MyDesign --top top
```

Inspect generated project manifest, sources and testbenches before editing. Do not guess timing constraints or PDK. Select your project’s Liberty and SDC explicitly. Read [command reference](commands.md) and [workflow](engineering-loop.md).

Local supported operations do not require cloud login. Cloud synchronization needs the selected authorized server, identity and project; authorization to run a local analysis is not authorization to transmit files.
