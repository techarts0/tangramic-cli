# Command and result reference — v2

The public CLI has four groups: **run** (engineering operations), **project** (workspace, delivery and sync), **list** (read-only discovery), **auth** (account/session). Older spellings are not accepted by v2. Use the [actual help](../spec/cli/help.txt), [command catalog](../spec/cli/agent-list.json), [version](../spec/cli/version.json) and [qualification info](../spec/cli/qualification-info.json).

## Run

| Command | Scope |
|---|---|
| `run all --out NEW.zip` | Applicable local checks, scoped evidence bundle |
| `run lint` | Current local project lint |
| `run lint --request FILE.json` | Typed engine lint |
| `run domain-analysis --request FILE.json` | Bounded domain diagnostics |
| `run ppa --request FILE.json` | Bounded PPA estimate |
| `run testbench --check FILE.js` | Syntax-only validation |
| `run testbench --tb NAME --flow rtl\|netlist` | RTL or paired gate verification |
| `run synth --out NEW.json` | Generic project synthesis |
| `run synth --request FILE.json` | Typed synthesis |
| `run replay --request FILE.json` | Typed RTL/gate replay |
| `run formal-equiv --request FILE.json` | Formal equivalence |
| `run formal-cover --request FILE.json` | Bounded cover |
| `run formal-induct --request FILE.json` | Bounded induction |
| `run bmc --request FILE.json` | Bounded model checking |
| `run bmc-assuming --request FILE.json` | BMC with assumptions |
| `run formal-cover-assuming --request FILE.json` | Cover with assumptions |
| `run sta --map ...` / `run sta --analyze ...` | Explicit technology mapping and pre-layout STA |
| `run wave --file FILE.twv --binding FILE.json` | Sampled protocol observation |
| `run handoff --timing ...` / `--formal ...` / `--external-log ...` / `--check ...` | Observe/import/check bound local evidence |

Use project-local working directory. The supported solution selection is the current project (`--solution .` or applicable manifest). Typed requests preserve the engine operation strings (`formalEquiv`, `domainAnalysis`, `estimatePpa`, etc.) and typed JSON schema; CLI vocabulary is kebab-case. Do not mix `--request` with project options. Mode flags are exclusive and immediately follow the action; for example `run testbench --check FILE.js` has no execution options.

## Project

| Command | Scope |
|---|---|
| `project new --out-dir NEW_CHILD [--template NAME]` | Create project |
| `project package --tb NAME --out NEW.zip` | Strict scoped package and fresh checks |
| `project package --generated-only --out NEW.zip` | Standard verification assets, no execution |
| `project pdk --status` / `--inspect` / `--select` / `--check` | Explicit PDK identity |
| `project pull ...` / `project push ...` | Authorized synchronization |
| `project baseline ...` / `project intent ...` | Bound baseline and accepted-plan receipt |
| `project evidence --submit ...` / `project handoff --submit ...` | Explicit authorized evidence submission |

`run all` and full `project package` both perform the existing checked local flow with a scoped ZIP output; neither represents human approval or final physical signoff. Generated-only is explicitly separate. Use new output file names; the candidate refuses unsafe paths/overwrites. Cloud operations remain governed by exact identity, workspace, project and explicit authorized intent.

## List and auth

| Command | Scope |
|---|---|
| `list template --all` / `list template NAME` | Template catalog/detail |
| `list library --all [--query TEXT]` | Component catalog entries |
| `list library --modules [--query TEXT]` | Unique module catalog |
| `list library --module NAME` | Module detail |
| `list command --all` | Versioned canonical command catalog |
| `list capability --all` | Actual engine capability metadata |
| `list schema component\|manifest\|report\|quality\|pdk\|sta` | Machine-readable contracts |
| `auth login --server ORIGIN --email EMAIL --password-stdin` | Explicit authentication |
| `auth status` / `auth logout` | Identity/session operations |

Global `--help`, `--version`, `--qualification-info`, and group help such as `run --help` are available. Native MCP stdio is not supported. Discover actual installed capabilities, not assumptions from historical documents.

## Result contract

The CLI grammar version is separate from the underlying JSON report schema. The operation/result fields retain existing semantic tags and scopes even where the command vocabulary changed. Read top-level status and process exit; applicable nested report shapes differ.

| Status | Typical exit | Meaning |
|---|---:|---|
| passed | 0 | Scoped check passed |
| completed | 0 | Operation completed, not necessarily verification |
| failed | 1 | Observed failure |
| error | 2 | Invalid request or execution error; old syntax and conflicting modes reject |
| unchecked | 3 | Unsupported or unresolved check |
| timeout | 124 or route-specific | Deadline exceeded; inspect actual status |

Abnormal child/route exits may differ. Use stage-specific diagnostics, observed comparison counts, coverage and qualification. Never infer pass solely from exit or generated assets.

## PDK and timing

Use `project pdk --status` first. If user provides Liberty, inspect with `project pdk --inspect --lib pdk/CELL.lib`, then explicitly select corner with `project pdk --select --lib pdk/CELL.lib --corner LABEL`. Otherwise ask which of nangate45, sky130, asap7 to select using `project pdk --select --reference NAME`. Preserve project-bound PDK/config and SDC hashes. Bound project map/analyze routes do not silently override libraries. Pre-layout estimates with zero RC and ideal clock are not physical signoff.

See [actual help](../spec/cli/help.txt) for arguments and profile limits, [MCP status](../mcp/README.md), and [qualification](../qualification/README.md). [Archived v1 evidence](../qualification/historical/command-v1/README.md) is not a compatible command surface.

### Experimental timing-aware mapping (new source candidate)

Only when the installed Native CLI advertises this option:

    tangramic run sta --map --netlist GENERIC.json --top TOP --lib LIB.lib --sdc TIMING.sdc --mapping-policy timing-aware-experiment-v1 --out MAPPED.json

For an explicitly PDK-selected project, omit --lib and use its selection.
Single Nangate45 Liberty only; fixed mapping remains the default.
A candidate stage may roll back, and its candidate statistics do not represent
the selected graph. Inspect final bound metrics and unchecked items and rerun
independent functional and timing evidence. The prior pinned version in
[spec/cli](../spec/cli/) is not changed by this source-candidate experiment.
No physical signoff or release approval is implied.
