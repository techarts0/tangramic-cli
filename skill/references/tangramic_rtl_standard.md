# Tangramic RTL Coding Standard

**tangramic_rtl_standard · v0.2 · Candidate standard · 2027-01-01**

Applies to new synthesizable SystemVerilog written by engineers or agents. IEEE 1800-2023 is the language baseline; each project must separately declare its verified tool subset. The severity levels, naming conventions, and delivery requirements below are Tangramic engineering policies, not IEEE naming requirements or claims of tool support. Version 0.2 retains the 21 rule IDs from v0.1 and adds five MUX rules. Review functional risk first when incorporating existing IP; preserve existing names and external interfaces.

## 1. Agent workflow

1. Read the interface contract. Identify clock domains, resets, legal parameter ranges, data formats, latency, handshakes, and invalid-input behavior. Mark missing semantic requirements for clarification. Never change a protocol merely to eliminate a warning.
2. Identify register boundaries and the selection, arithmetic, priority, and shared-resource logic on combinational paths. Elaborate widths, instance counts, and memory sizes for the target configuration.
3. Write RTL and review it against the rule catalog. Run available project lint, CDC, simulation, synthesis, and equivalence checks; record tool versions and parameters. Include STA for critical paths.
4. Report the checks actually executed, coverage gaps, and waivers. For each fix, retain the triggering case and the expected behavior after correction. Calibrate new lessons with minimal failing and legal controls before promoting them to executable rules.

## 2. Rule catalog

ERROR blocks delivery of a new design; WARNING requires review; STYLE follows project conventions; ADVICE is informational. When static analysis cannot establish a result, report UNKNOWN and explain the limitation. Do not count an analysis timeout as either a defect or a pass. The severity in this standard is the project policy, not necessarily the diagnostic severity of the current checker. Keep language semantics, project policy, tool support, and observed execution status separate. The repository implementation and calibration map is `docs/2027/rtl-rule-map.json`. Never claim a rule is verified when its checks are partial, unsupported, or unexecuted.

| ID | Severity | Practice and trigger | Check |
|---|---|---|---|
| RTL-NAME-001 | STYLE | Use lower_snake_case for modules and signals, UPPER_SNAKE_CASE for constants, `_i`, `_o`, `_io` for ports, `rst_ni` for an active-low reset, `_q` for registers, `_d` for next-state values, `_e` for enum types, and `_t` for other types. | Syntax tree and port table |
| RTL-DECL-001 | ERROR | Disallow implicit nets. Use `` `default_nettype none `` in owned source files where appropriate, and restore the compilation environment at file boundaries. | Name resolution |
| RTL-DECL-002 | STYLE | Group signals shared across processes by purpose. Limit temporaries to the smallest useful scope. Separate procedural declarations from computational assignments. | Scope and initialization checks |
| RTL-PARAM-001 | WARNING | Use `parameter` for externally configurable values and explicitly typed `localparam` for internal derived values. Evaluate constraints in constants wide enough to avoid overflow. Flag independently overridable parameters that could violate declared constraints. | Parameter dependency graph and contract |
| RTL-PARAM-002 | ERROR | Block legal configurations that elaborate to invalid depth, division by zero, or unintended ranges. Do not interpret `[-1:0]` as a zero-width vector. | Per-configuration elaboration |
| RTL-DRV-001 | ERROR | Ordinary internal variables must not have multiple processes writing the same bit. Analyze statically disjoint slices at bit granularity. Review approved tri-state nets and memory templates separately. | Driver relationships |
| RTL-COMB-001 | ERROR | Flag any bit of a persistent combinational target that must retain its previous value on a reachable binary path. Report the signal, bit range, and input witness. Model whole-signal assignments, static slice unions/intersections, branching, and loop bounds separately. Review intentional latches separately; return UNKNOWN when proof is insufficient. | Control-flow and bit-level assignment analysis |
| RTL-COMB-002 | WARNING | Flag a read of a value that the same combinational process subsequently writes, when the value has not been defined on every path reaching the read. | Sequential data-flow analysis |
| RTL-COMB-003 | ERROR | Use blocking assignments in combinational processes; prohibit nonblocking assignments. Prefer `assign` for simple expressions and `always_comb` for complex control. Do not rewrite all complex combinational logic as nested ternaries. | Process and assignment kinds |
| RTL-SEQ-001 | ERROR | Use nonblocking assignments for registers in `always_ff`. Distinguish local computational temporaries from persistent state. An enable without an `else` is permitted. | Write targets and process kinds |
| RTL-CASE-001 | WARNING | Prefer an explicit `default` for ordinary decoding. Report a missing fallback when input behavior is undefined. If the binary input space is exhaustive, review X/Z behavior separately. | Pattern coverage and preceding assignments |
| RTL-CASE-002 | WARNING | For complete enum decoding, check each named member explicitly; `default` is not explicit member coverage. Declare which members may be grouped for partial decoding. | Enum type and branch set |
| RTL-CASE-003 | ERROR | Prohibit `casex`. Use `casez` only for explicitly intended masked matching; review Z behavior and overlapping patterns. | Syntax tree and pattern intersection |
| RTL-CASE-004 | WARNING | `unique`, `unique0`, and `priority` must match the allowed number of matches and intended precedence. Do not add qualifiers solely to obtain optimization. | Pattern intersections, no-match cases, and design contract |
| RTL-WIDTH-001 | WARNING | Report unexplained narrowing, discarded shift bits, and lost carry bits. Even explicit slices must comply with the truncation policy. | Context-dependent expression width |
| RTL-SIGN-001 | WARNING | Check actual signedness in mixed-signedness arithmetic and when concatenations or slices participate in signed comparisons or arithmetic right shifts. | Type inference and boundary tests |
| RTL-FSM-001 | WARNING | Declare state using `typedef enum logic`. Specify reset state, unused encodings, and recovery requirements. If hardware self-recovery is required, verify the synthesized netlist. | Design review and fault injection |
| RTL-RESET-001 | WARNING | Ensure deterministic startup of control state. Prove that unreset data is not consumed before it becomes valid. Check asynchronous resets and cross-domain reset release separately. Do not change polarity, synchronization, or cycle semantics without authorization. | Reset analysis and assertions |
| RTL-CLK-001 | WARNING | Identify clocks generated by ordinary logic. Prefer register enables; use a verified clock-gating cell where necessary. | Clock-network tracing |
| RTL-CDC-001 | WARNING | Classify crossings as level, pulse, bus, or asynchronous FIFO; review reset-domain crossings separately. Independent bit synchronizers do not guarantee multi-bit coherence. Specify memory read/write collisions, read latency, initialization, and physical CDC constraints in the project. | Dedicated CDC review |
| RTL-PPA-001 | ADVICE | Report elaborated widths, storage bits, operators, and selection structures for key configurations; identify the estimation stage. | Elaboration and synthesis comparison |
| RTL-MUX-001 | STYLE | Prefer clear `case` or table-based descriptions for ordinary mutually exclusive selections. Preserve priority, fallback policy, widths, and four-state semantics. | Syntax tree and binary/four-state comparisons |
| RTL-MUX-002 | ADVICE | Identify dependent or serial selection chains and report expression depth and source locations. Do not equate syntax depth with physical gate depth. | AST and data dependencies; post-mapping review |
| RTL-MUX-003 | WARNING | Record ordinary decoding, encoded priority, one-hot assumptions, overlapping conditions, and no-match behavior. Do not transform nonexclusive selection into a construct that assumes exclusivity. | Legal input domain, exclusivity, and coverage review |
| RTL-MUX-004 | ADVICE | Compare selection paths, cells and levels, fanout, and measured slack under fixed mapping settings, SDC, and Liberty. Report UNKNOWN if evidence is incomplete. | Two synthesis routes, mapping, and common STA |
| RTL-MUX-005 | WARNING | Prohibit unproven removal of priority or parallelization. Establish protocol legality, old/new RTL equivalence, and X/Z behavior before comparing timing and area. Do not integrate a change unless the evidence satisfies its contract. | Independent equivalence, counterexamples, tests, and STA |

## 3. Combinational logic

Answer four separate questions: Is every bit assigned? Is every legal operation covered? Can invalid inputs be detected? Does the implementation rely on unreachable-state assumptions?

The following examples assume `sel_i` is two bits, `a_i`, `b_i`, and `y_o` have the same width, and a high `valid_i` permits only selections 0 and 1.

```systemverilog
// Counterexample A: y_o retains its previous value when sel_i == 2.
always_comb begin
    case (sel_i)
        2'd0: y_o = a_i;
        2'd1: y_o = b_i;
    endcase
end

// Counterexample B: default is present, but branch 1 omits err_o.
always_comb begin
    case (sel_i)
        2'd0:    begin y_o = a_i; err_o = 1'b0; end
        2'd1:    begin y_o = b_i; end
        default: begin y_o = '0;  err_o = valid_i; end
    endcase
end
```

The recommended example assumes invalid requests return zero and assert an error, and the selector is ignored while idle. The interface contract determines the actual behavior.

```systemverilog
always_comb begin
    y_o   = '0;
    err_o = 1'b0;
    if (valid_i) begin
        case (sel_i)
            2'd0:    y_o = a_i;
            2'd1:    y_o = b_i;
            default: err_o = 1'b1;
        endcase
    end
end
```

A trailing `else` is unnecessary because the assignments at the start of the block cover the idle path. If an invalid request violates the protocol, add the following checks on the verification side. If the design is required to receive and reject invalid requests, instead check the error response so a legal negative test is not treated as a failure.

```systemverilog
assert property (@(posedge clk_i) disable iff (!rst_ni)
    !$isunknown(valid_i));
assert property (@(posedge clk_i) disable iff (!rst_ni)
    valid_i |-> (!$isunknown(sel_i) && (sel_i inside {2'd0, 2'd1})));
```

Ordinary `case` matches X/Z exactly. Exhaustive binary patterns can still have no match in four-state simulation. `unique case` with a `default` still checks multiple explicit matches but suppresses the no-match warning. `unique0` permits zero matches. `priority` allows overlapping matches and selects in order. With no `default`, synthesis may exploit the promise that unlisted combinations do not occur in `unique` or `priority` constructs. Assigning defaults at the start of the block does not remove that promise.

### Combinational execution order

```systemverilog
// Counterexample: reads the previous tmp; do not rely on self-retriggering.
always_comb begin
    y_o = tmp;
    tmp = a_i & b_i;
end

// Correct: define tmp before reading it.
always_comb begin
    tmp = a_i & b_i;
    y_o = tmp;
end
```

If `tmp` exists only for one expression, use `assign y_o = a_i & b_i;` directly. Complex decoding may retain its branch structure. Preserve priority, width, signedness, and X/Z semantics when comparing alternative implementations.

### Selection networks: describe semantics, not textual MUX count

- `case`, `if/else if`, and nested `?:` can all generate selection networks; synthesis may reconstruct them into identical mapped hardware under equivalent constraints. Ordinary exact-match `case` selects the first matching item. Exploit exclusivity and encoding only within a defined legal input domain.
- Preserve arbitration precedence and the zero-request response. Multiple simultaneously asserted requests provide an important negative control. Do not replace priority MUX logic with one-hot OR logic where overlapping requests are legal. Any one-hot assumption requires an independent assertion and negative boundary tests.
- Binary equivalence does not establish four-state equivalence. Ordinary `case` matches X/Z exactly, `if` handles unknown conditions according to procedural conditional semantics, and ternary expressions merge branch values bit by bit for unknown conditions. Test unknown selectors, wildcard patterns, out-of-range selects, and unknown branch data. State the project's X/Z contract explicitly.
- Long paths can also result from arithmetic, comparisons, decoding, high fanout, reset networks, and mapping drive strengths. Record RTL selection depth, synthesized MUX/other cell counts, and mapped critical paths. Establish timing claims using the same actual constraints and independent STA.
- For setup risk, prioritize logic depth, loading, drive strength, and architecture. For hold risk, inspect minimum-delay paths, clock relationships, and I/O constraints. Do not relax SDC or insert simulation delays in RTL merely to pass a check. Changes to external interfaces, pipeline latency, or reset contracts require separate approval.

## 4. Resource estimation from RTL

Consider a FIFO of depth `DEPTH` and word width `DATA_WIDTH`. Both must be positive; define project-specific upper bounds and prevent constant-expression overflow.

```systemverilog
localparam int unsigned ADDR_WIDTH =
    (DEPTH > 1) ? $clog2(DEPTH) : 1;
localparam int unsigned COUNT_WIDTH = $clog2(DEPTH + 1);
logic [ADDR_WIDTH-1:0]  wr_ptr_q;
logic [COUNT_WIDTH-1:0] used_q;
logic [DATA_WIDTH-1:0]  mem [0:DEPTH-1];
```

| DEPTH | DATA_WIDTH | Declared address width | Occupancy count width | Data storage bits |
|---:|---:|---:|---:|---:|
| 1 | 32 | 1 | 1 | 32 |
| 16 | 32 | 4 | 5 | 512 |
| 17 | 32 | 5 | 5 | 544 |
| 256 | 32 | 8 | 9 | 8192 |

For depth 1, fix the address to zero. For depth 17, handle wraparound from address 16 to 0. Storage bits do not equal DFF count. `[-1:0]` is a legal but potentially unintended two-bit range, not a zero-bit vector. `$clog2(1)=0`; explicitly clamp a depth-one address width. Do not infer actual cell area from a resource table. Read/write ports, read latency, reset, and the target memory macro all affect mapping. Retain derived constant expressions and their evaluated values per instance.

When comparing `assign` and `always_comb`, establish functional equivalence first. Hold top-level parameters, tool versions, cell library, constraints, and optimization policy constant, then compare mapped area and worst timing paths. Power comparisons additionally require consistent activity data and operating conditions. Without a power model, report only observable resources or switching data.

## 5. Regression acceptance cases

These tables specify expected behavior, not a blanket claim that every rule is implemented or every check is qualified. Compile each case independently. A checker should report the rule ID, instance path, source location, parameter configuration, triggering condition, affected signal, and bit range. Consult the linked calibration results for actual observations and tool limitations.

| Case | Input or change | Expected result |
|---|---|---|
| C01 | Counterexample A, `sel_i=2` | COMB-001 identifies `y_o`. |
| C02 | Counterexample B, `sel_i=1` | COMB-001 identifies only `err_o`. |
| C03 | Recommended decoder, `valid_i=0`, `sel_i=X` | All-zero outputs; selector-validity assertion does not fire. |
| C04 | Recommended decoder, `valid_i=1`, `sel_i=2` | Zero output and error; assertion fails if protocol forbids the request. |
| C05 | Add enum member `ST_ERROR`, handled only by `default` | Complete-decoding policy triggers CASE-002, not an inferred-latch warning. |
| C06 | `always_ff` with `if (en_i) q <= d;` and no `else` | Register retention is valid; no COMB-001 finding. |
| C07 | Read `tmp` before its assignment; reverse the two statements | First triggers COMB-002, corrected order passes. |
| C08 | All four binary alternatives of a two-bit selector assign the output; no `default` | No binary latch finding; evaluate X/Z separately. |
| C09 | FIFO depths 1, 16, 17, 256 | Elaborated widths match the table and boundary wraparound is correct. |
| C10 | Assign `y_o='0` before a partial ordinary `case` without `default` | No COMB-001 finding; review invalid-input behavior separately. |

### MUX calibration

| Case | Test target | Independent acceptance |
|---|---|---|
| M01 | Eight-way `case`, `if`, or conditional-expression selection | All binary selectors with random/boundary data agree; record X/Z behavior and matched mapping separately. |
| M02 | Priority request versus mutually exclusive OR-based selection | Exercise zero and multiple active requests; expose unproven equivalence assumptions. |
| M03 | Nested conditional selection | Compare unknown/out-of-range selectors, width, and four-state behavior. |
| M04 | Mapped selection path | Measure actual path counts, mapped area, and timing; do not presume a winner. |
| M05 | Enabled register versus feedback selection | Compare reset, retention, update, and unknown-enable boundaries; record state and combinational logic without changing cycle behavior. |

## 6. Evidence and incremental maintenance

Keep this reference as the single normative source. The main Skill links to it only for RTL authoring and review. Preserve rule IDs after publication. For each proposed addition or revision, record:

- Rule ID, version, technical rationale, and the exact scope where it applies.
- The triggering design and reproducible positive, negative, and UNKNOWN controls.
- Relevant source and tool/profile identities, the observed outcomes, and limitations.
- Whether the lesson is a manual review rule, a calibrated audit-only candidate, or an independently qualified product check. Do not silently promote it.

Limit waivers to the instance and rule, with rationale, verification evidence, and expiry/invalidation conditions. Use the standard version and IDs in agent instructions and reports instead of maintaining incompatible copies.

**Calibration reference (2027-01-01):** the repository records actual P0–P6 evidence in `validation/tangramic-2027-rtl-audit/`, with rule-to-check mapping in `docs/2027/rtl-rule-map.json`. The first round shows why MUX coding style, actual mapped depth, and electrical loading must be distinguished. The balanced four-channel MUX was promoted to the canonical standard library and versioned R22 CLI catalog after the scoped integration gate (see `validation/tangramic-2027-rtl-audit/R22-MERGE.md`). This is not a blanket rewrite rule, general timing result, or public release claim. Independently observed four-state semantics do not imply four-state support in every native or WASM execution route.

### External RTL pressure-test evidence (2027-01-01, scoped candidate)

The frozen E906 cohort confirms that legacy explicit combinational sensitivity
lists are common in industrial RTL. For new code, prefer always_comb or @*;
when importing legacy code, validate every observable read-bit dependency and
admit only elaboration-static signal selections. Do not silently replace an
incomplete list, latch or nonblocking event process with combinational logic.

Use exact binary-pattern disjointness and default semantics to justify parallel
case selection, never a presumed one-hot encoding. A casez selector containing
Z can match two patterns that are disjoint for binary inputs; preserve
first-match priority and qualify four-state behavior separately from binary
generic gates. Measure the same RTL and constraints through synthesis and
mapping; scalar generic MUX counts are not equivalent to mapped area.

Preserve physical SRAM and clock-gate macro pins and identities. Formal free
values are not physical macro instances, and a simple AND is not equivalent
to a low-level-latched clock gate. Unknown macro models and constant data-path
timing checks must remain explicitly incomplete.

Later scoped external evidence (OpenE906 and OpenC906, 2027-01-02) confirms the importance of preserving the original source and precise macro interfaces. E906 closes 13,567 known-reference cutpoint goals in its stated non-sequential scope; C906 proves 74,093 of 78,297 with 4,204 unchecked. Do not translate these bounded observations into full-core sequential equivalence or delivery qualification.

When timing is incomplete, separate ordinary data setup/hold from asynchronous recovery/removal and multi-clock paths. Do not blindly insert buffers on a shared reset, clock or macro boundary. Re-measure load after resizing; for validated exclusive asynchronous reset-leaf trees, require exact structural preservation and separate recovery/removal and assertion/release review. An out-of-characterization load must be reported explicitly, not silently extrapolated or waived. C906 demonstrates that a small set of load-model roots can explain thousands of uncovered endpoints. These are evidence-backed review practices, not universal executable rule promotion.

## 7. References

- [Accellera IEEE GET 2023 availability notice](https://www.accellera.org/news/newsletters/2024-may). Tangramic policy is not a specification of IEEE synthesis behavior.
- [IEEE 1800-2023](https://doi.org/10.1109/IEEESTD.2024.10458102), clauses 6, 9, 11, 12, and 16, for type, process, expression, branch, and assertion semantics.
- [lowRISC Verilog Coding Style Guide](https://github.com/lowRISC/style-guides/blob/master/VerilogCodingStyle.md), for engineering style comparison.
- [Verilator Warnings](https://verilator.org/guide/latest/warnings.html), for diagnostics such as ALWCOMBORDER, LATCH, and CASEINCOMPLETE.
- [VerilogPro combinational processes](https://www.verilogpro.com/systemverilog-always_comb-always_ff/) and [decision qualifiers](https://www.verilogpro.com/systemverilog-unique-priority/), for semantic examples.
