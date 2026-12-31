# JS-DSL: actual scoped qualification

The [current Windows Native preview](../../qualification/current/release-pin.json) uses an isolated bundled JavaScript verification helper and Native Chipgate engine. Deno and an external UVM compiler are not required for the internal local execution route. Standard SV/UVM export and externally executed verification have separate scopes.

Five public synthetic projects were replayed on the exact candidate, with empty PATH. All five syntax checks passed. RTL and netlist outcomes matched expected status: XOR 4/4 and clock capture 3/3 passed; seeded mirror 8/8 observed but strict status unchecked; wrong expected value failed; mixed checked/unchecked suite remained unchecked. [Receipts](../../qualification/current/dsl-observations.json) distinguish executed checks and host-bound qualifying known constant output comparisons.

For the two positive projects, independent Icarus standard-SV benches produced the seven expected values also observed by both RTL and netlist. This is a bounded comparison, not proof of all HDL or all DSL constructs. See [replay](../../examples/README.md).

The candidate's broader bounded [qualification summary](../../qualification/README.md) describes independent generated SV and UVM trace controls. There is no general claim of arbitrary JavaScript runtime security, universal equivalence, UVM implementation or universal Token advantage.
