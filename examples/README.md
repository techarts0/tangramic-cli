# Reproducible public examples

All inputs here are small demonstration designs or synthetic traces, not commercial IP or customer material.

| Project | Expected RTL and netlist status |
|---|---|
| [01-combinational](dsl/01-combinational/) | passed, four known checks |
| [02-capture](dsl/02-capture/) | passed, three known checks |
| [03-seeded-coverage](dsl/03-seeded-coverage/) | unchecked, eight matching observed values but unclassified expected-value expression |
| [04-negative-control](dsl/04-negative-control/) | failed, deliberately wrong oracle |
| [05-unchecked-suite](dsl/05-unchecked-suite/) | unchecked, incomplete assertion suite |

Use Python 3 (standard library) and an independently obtained matching Tangramic Windows Native candidate. The script copies fixtures into a temporary workspace rather than modifying the repository, compares actual outcomes and exits nonzero on mismatch.

```text
python examples/replay.py --cli C:/path/to/tangramic.exe
```

For independent Icarus SV comparison, optionally supply `--iverilog` and `--vvp` paths (ensure their toolchain directories are on PATH). Or run the two `oracle.sv` benches manually, from a copied local fixture:

```text
iverilog -g2012 -s tb -o oracle.vvp rtl/design.sv oracle.sv
vvp oracle.vvp
```

The two positive oracles compare exact known values with Chipgate RTL and netlist, seven comparisons per lane. The [TWV examples](twv/README.md) demonstrate protocol observations. Check [current evidence](../qualification/README.md) for the exact version and boundaries.
