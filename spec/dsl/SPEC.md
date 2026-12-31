# Tangramic JavaScript verification DSL

**DSL contract draft v1, reviewed for Windows Native command-contract v2.** This describes the implemented restricted verification language, not arbitrary JavaScript/TypeScript, a complete SystemVerilog simulator or a guarantee that all RTL or all backends support every operation. Use the shipped host and its capability information. Examples use the public command `tangramic` and v2 grammar; historical command spellings are not accepted.

## Structure and syntax

A UTF-8 `.js` file is a testbench. The host supplies `sim`, `test`, `assert`, and `rand`; no Node.js, browser, file or network APIs are part of the DSL contract. This is a validated JS subset with a shared front end, not a program that should be run directly with Node. Optional DSL imports are restricted to unaliased supported names from `@tb` or `@tangram/testbench`; omit imports in portable benches.

```js
sim.setTimeScale('ns', 'ns');
test('one case', async (sim) => {
  sim.drive('a', 1);
  await sim.delay(1);
  sim.expect('q', 1, 'expected high output');
});
```

Use literal unique test names, optional `sim.suite(name, callback)`, initialized `let` and `const`, blocks, typed expressions, assignments, block if/else, counter-based for and watchdog-bounded while. Supported arrays, class fields and console logging are limited by the compiler. Prefer simple typed expressions, strict equality and explicit numeric/Boolean predicates. Do not use dynamically computed API or signal names, general imports, arbitrary callbacks, inner helper closures, destructuring, spread, for-of, exceptions, break/return, coercive equality or general object literals. Reserved `__tb_` names are unavailable. A top-level registered task uses `sim.registerTask('name', async (sim, arg) => {...})`, invoked with `await sim.callTask('name', value)`; arities must match. Use this in preference to general helper functions. The compiler is the authority for the accepted subset.

## Values and ports

Literal DUT port strings are the portable interface; use names from the exact elaborated top. Drive only inputs. Invalid/missing/unsupported ports or widths must not be interpreted as zero. Scalar clock/reset and edge conditions require single-bit signals. Local engine metadata may offer other paths, but do not assume internal/net names are portable.

- `sim.drive(name, value)`, `sim.expect(name, expected, message?)`: values may be safe integer Number, supported BigInt or logic strings such as `'0x2a'`, `'0b00101010'`, `'X'`, `'Z'`. Use exact destination-width strings to avoid normalization surprises. A valid value is normalized to the signal width (this is not an overflow checker). Never use a rounded JS Number to represent a wide word.
- `sim.read(name)`: unsigned numeric value, exact only up to Number.MAX_SAFE_INTEGER (2^53−1), rejects X/Z. It is not signed interpretation of the HDL type.
- `sim.readBigInt(name)`: exact unsigned known bits in the local runner, rejects X/Z. BigInt literals in the current DSL compiler are bounded to 64 bits; the local runner's wider read is not the same as HDL export support. Read wide values with `readBits`, drive/expect exact bit strings; avoid unbounded BigInt arithmetic and mixed Number/BigInt. Do not assume native v1 input supports X/Z.
- `sim.readBits(name)`: raw adapter logic bits, potentially with a binary prefix; do not assume an identical formatting convention across adapters. X is unknown, Z high impedance, neither equals 0; unavailable/null is not necessarily X. Four-state representation and width limits depend on the selected route; unsupported is not pass. Current typed Native v1 rejects X/Z input, whereas separate experimental typed-four-state RTL data mode is not a general gate/formal/DSL promotion.

The source compiler rejects unsafe Number literals and unsupported expression types. Numeric reads of X/Z and unsafe wide Numbers fail. HDL export limits BigInt reads/literals to 64 bits and rejects local-only raw readBits. Do not apply these HDL restrictions as a claim that a tested local wide-path read is impossible.

## Lifecycle and exact time

Tests run sequentially on a single continuous timeline and share DUT state. No implicit reset between tests. Configure `sim.setTimeScale(unit, precision)` once before stimulation (default ns/ns; allowed s, ms, us, ns, ps, fs, precision cannot be coarser than unit). Times convert exactly to safe integer precision ticks; no rounding of fractional times. Maximum timestamp is 2^53−1 ticks. Use explicit resets before independently intended tests.

| Operation | Semantics |
|---|---|
| setBackgroundClock('clk', period) | Full period, at least two precision ticks; begins low; low/high duration floor/ceil(periodTicks/2). |
| setResetPulse('rst', {activeLevel: 1, duration: 4}) | Assert from configuration to release; zero duration means inactive. Use explicit active level. |
| drive | Stage input write; one atomic transaction for consecutive writes. |
| await delay(t) | Settle staged changes, then wait t configured units; delay(0) commits an explicit same-time boundary. |
| await posedge/negedge('clk') | Observe an actual edge then resume after settling; not a request to toggle clock. |
| await driveSync('d', v, {edge: 'clk', negedge: false}) | Wait for selected edge then delay 1 **configured time unit**, queue drive. Not data setup before that edge. |
| await waitUntil('ready', 1, {timeoutCycles: 5, clk: 'clk'}) | Observe condition, deadline counted in selected clock edges, matching value at final allowed edge succeeds after same-time reactions. Positive integer limit required. |

Manual drives of a background-generated port are rejected. Observations (read, expect, coverage sampling) flush pending writes. Last write to the same canonical input before commit wins, not multiple edges. Invalid batch entries must not partially drive a clock. For capturing data on a manual edge, stage clock and data together, use delay(0) to separate deliberate pulse transitions. On simultaneous background reset/clock changes the settled epoch samples the active/released level as appropriate. Reactions after an edge cannot alter the data already captured at that edge. A settled step never itself toggles the clock.

The zero-delay model batches inputs, settles combinational logic, samples sequential events from the same state epoch, commits NBA writes, settles derived events to bounded quiescence, and then resolves waiters. Race-dependent concurrent writes/read-write races have no order-independent guarantee. This is not analog timing, metastability, physical propagation delay or complete IEEE event-region equivalence.

## Assertions and results

`sim.expect` compares normalized expected/observed values and records a check. `assert(condition, message?)` evaluates a supported Boolean assertion. Write independent expected results from the DUT specification, not values copied back from the same DUT output. Strict local verification requires every registered case to complete with meaningful executed checks and qualifying host-bound known constant output comparisons. A test with no meaningful assertion is unchecked even if its callback completes; a mixed checked/unchecked suite remains unchecked. Constant-only, unclassified and DUT-dependent oracles are not accepted as strict delivery evidence. Unknown comparisons are not known passes. Failure stops further scenarios; preserve check location/message, observed outputs, test count, backend and all diagnostics. A syntax preflight never establishes DUT correctness.

## Parallel tasks, randomness and coverage

`await sim.fork([async (sim) => {...}, async (sim) => {...}])` waits for concurrent child callbacks on one shared simulation time. Use disjoint input writers, no shared mutable races, and bounded waits.

`rand(min, max)` uses inclusive uint32 bounds (0 through 2^32−1); min ≤ max. The host seeds the same local deterministic generator via `--seed N` (default 1). Replay identical input, bench, seed, backend/artifact and parameters; do not assume other HDL solvers produce identical sequences. Verification class fields use the approved syntax:
```js
class Packet {
  data = rand(0, 7);
  fixed = 3;
  constraint_data() { return this.data >= 2; }
}
test('packet', async (sim) => {
  const packet = new Packet();
  sim.randomize(packet);
  sim.drive('a', packet.data);
  await sim.delay(1);
  sim.expect('q', packet.data);
});
```
The runner resamples declared random fields only; fixed fields stay fixed. Unsatisfied constraints after 1,000 attempts restore fields and fail. This is bounded rejection sampling, not proof of unsatisfiability.

Functional coverage is explicit local sampling:
```js
const cg = sim.covergroup('observations', {
  coverpoint: () => sim.read('q'),
  bins: { zero: [0], one: [1] }
});
cg.sample();
```
Use inside test, named bins with nonempty safe-integer arrays; coverage records hits and is not a correctness assertion. Toggle coverage differs from functional bins. HDL export rejects these local-only functional covergroups; never count collected observations as checked passes.

## Limits, diagnostics and route boundaries

- Default local time watchdog 1,000,000 configured time units; instrumented loop operation budget 1,000,000; same-time reaction and RTL event/delta budgets (including 1024 delta bounds) are independent. Cancellation stops pending waits; use explicit CLI wall timeout as well, not merely a simulation time bound.
- `run testbench --check FILE.js` accepts .js up to 2 MiB, reports scope dsl-syntax-only, diagnostic codes such as DSL_SYNTAX, DSL_UNSUPPORTED_HELPER, DSL_NO_TEST or DSL_CONTRACT. Run-time and backend errors remain independent (invalid input, missing port, failed assert, timeout, unsupported capability, nonconvergence). Never fix a test to hide a diagnostic, fallback silently, or treat exit without executed assertions as correctness.
- The documented local Windows candidate uses Native Rust orchestration and a bundled isolated QuickJS/WASM helper; the Deno TypeScript worker is historical development/reference scope. Native direct RTL and netlist are separate support lanes. Waveform/stimulus support depends on actual route; do not assume export from a Native route merely because wave analyze is available. ROM init via Native requires filelist and explicit valid image binding; runtime DSL loadMemory is different, requires a writeMemory adapter and literal nonnegative safe integer words under dut.memory path. Current WASM adapter does not implement it. Do not infer tri-state/inout, memory, all wide-port support or physical sign-off from a simple passing scenario.
- Behavioral SV/UVM exporters use a shared validated frontend but have target-specific capability checks. Unsupported features reject. UVM collector samples observations; it is not a fabricated checker. External UVM execution is separate; Historical S11 bounded independent standard SV/UVM examples passed; see current qualification for latest controls. This does not certify every exporter construct or downstream simulator.
- QuickJS-in-WASM Guest qualification is bounded, using restricted source and typed host session, no ambient guest access. It does not confer arbitrary model-authored script execution rights, general sandbox/security equivalence, production certification or universal backend equivalence. See [qualification](QUALIFICATION.md). A bench accepted by today's compiler is not automatically eligible for that experimental path.
