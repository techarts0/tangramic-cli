# Public specifications and machine-readable contracts

- [JS-DSL draft v1](dsl/SPEC.md), [agent authoring guide](dsl/AGENT-GUIDE.md) and [current example qualification](dsl/QUALIFICATION.md)
- [TWV v1/v2 interoperability profile](twv/SPEC.md)
- CLI command-contract v2 discovery captured from the exact current local Windows Native executable:
  - [help](cli/help.txt), [version](cli/version.json), [qualification info](cli/qualification-info.json)
  - [canonical command catalog](cli/agent-list.json), [capabilities](cli/capabilities.json)
  - [project manifest](cli/manifest-schema.json), [component](cli/component-schema.json), [engineering report](cli/report-schema.json), [quality](cli/quality-schema.json), [PDK](cli/pdk-schema.json), [STA](cli/sta-schema.json)

JSON schema responses are the actual command envelopes; the nested `schema` is the schema where emitted. These snapshots are scoped to the identity in [release pin](../qualification/current/release-pin.json). A schema describes structure and not the qualification of every value.
