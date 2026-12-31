# Command and result reference

The canonical discovery entry points for the documented Windows Native candidate are:

- [Actual help](../spec/cli/help.txt), [version](../spec/cli/version.json), [qualification info](../spec/cli/qualification-info.json)
- [Agent list](../spec/cli/agent-list.json), [capabilities](../spec/cli/capabilities.json), [schemas](../spec/README.md)

| Route | Scope |
| --- | --- |
| `project --new --out-dir NEW_CHILD [--template ID]` | Create project |
| `templates list`, `templates show --template ID` | Catalog discovery |
| `library components`, `library show --module NAME` | Component discovery |
| `check testbench --input FILE.js` | DSL syntax only |
| `run lint --solution DIR` | Local checks; domain analysis via supported capability |
| `run testbench --solution DIR --tb NAME --flow rtl` | JS-DSL RTL execution |
| `run synth --solution DIR --out NEW.json` | Generic synthesis |
| `run testbench --solution DIR --tb NAME --flow netlist` | Supported paired gate checks |
| `chipgate formalEquiv --request FILE.json` | Bounded formal equivalence diagnostic |
| `run package --generated-only --out NEW.zip` | Generate standard verification assets; no execution claim |
| `run all --solution DIR --tb NAME --out NEW.zip` | Multiple observed lanes; not all qualification |
| `wave analyze --wave FILE.twv --binding FILE.json` | Supported sampled protocol observations |
| `pdk inspect`, `pdk select`, `pdk status`, `pdk check` | Explicit local PDK identity and checks |
| `sta map`, `sta analyze` | Bounded map and pre-layout timing |
| `handoff timing/formal/external-log/check` | Separate observed evidence lanes and gate |
| `login`, `project --push/--pull`, `evidence submit` | Explicit authorized synchronization; preview |

See exact help for required arguments and selected profile. A command advertised in help is not automatically qualified for every input.

Native JSON includes top-level `schemaVersion` and `status` for structured responses. Applicable reports have distinct shapes; nested reports are not universal.

| Status | Typical exit | Meaning |
|---|---:|---|
| passed | 0 | Scoped verification passed |
| completed | 0 | Operation completed, not necessarily a verification pass |
| failed | 1 | Failed observed check |
| error | 2 | Invalid input or execution error |
| unchecked | 3 | Unsupported, unresolved or not checked |
| timeout | 124 | Deadline exceeded |

Abnormal exits or internal child statuses may differ. Read diagnostics, scope, comparisons, unknowns, coverage and qualification instead of inferring pass from exit code alone.

### PDK and timing

Use `pdk status` first. If a local project has Liberty data, inspect it and select the intended corner. Otherwise ask which pinned reference library to use: nangate45, sky130 or asap7. Use `pdk select --reference NAME` or `pdk select --lib pdk/CELL.lib --corner LABEL` as applicable. Catalog selection does not imply all libraries have complete mapping and timing support. Preserve explicit SDC and PDK hashes, map profile, timing coverage and unsupported checks. Pre-layout estimates with ideal clock and zero RC do not replace extracted physical STA.

### MCP

Native stdio MCP does not currently qualify: see [MCP status](../mcp/README.md). Use the direct structured CLI instead.
