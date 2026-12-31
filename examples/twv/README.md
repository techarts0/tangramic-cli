# TWV protocol observation examples

These are four small synthetic AXI4-Lite register-bank traces with explicit before-edge signal binding. The stored TWV files are the same inputs replayed in the current qualification; matching VCD traces provide an independent exchange representation. The underlying commercial/reference implementation is not included. Use the trace inputs to reproduce the analyzer, not to establish full DUT correctness.

```text
tangramic wave analyze --wave case03.twv --binding binding.json
```

| Trace | Expected result | Meaning |
|---|---|---|
| case01 | completed, 0 errors | Deliberate data-only defect; a protocol monitor does not prove data correctness |
| case02 | completed, 0 errors | Clean sampled scenario |
| case03 | failed, 1 error | Response valid drop |
| case04 | failed, 2 errors | Response payload instability |

[Actual current replay](../../qualification/current/twv-observations.json). [Format contract](../../spec/twv/SPEC.md). The analyzer detects sampled observations under the selected binding, not exhaustive protocol compliance, data semantics or a proven RTL root cause. Unknowns and unrecorded events are not silently promoted.
