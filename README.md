# CAIN-42 Policy Packs (Open Core)

**Drop-in, deny-by-default policy packs for AI agent tool calls.**

A community-editable library of safe starter policies for common agent tools (filesystem, shell, git, HTTP, payments). Designed for use with [cain42-mcpgate-core](https://github.com/cainstudio/cain42-mcpgate-core).

Open Core #6 in the CAIN-42 open-core series.

## Packs

| Pack | Purpose |
|---|---|
| `packs/filesystem.safe.json` | Workspace-only reads, deny secrets, approve writes |
| `packs/shell.safe.json` | Deny destructive commands, require approval for shell |
| `packs/git.safe.json` | Allow read-only git, approve commit/push, deny force push |
| `packs/http.safe.json` | Deny metadata endpoints/local, require approval for egress |
| `packs/payments.safe.json` | Require approval for charges/transfers/refunds |

## Usage

```bash
mcpgate check --policy packs/shell.safe.json --tool shell --args '{"command":"rm -rf /"}'
```

Combine/copy rules into your own policy file (v1 schema: top-to-bottom, first match wins).

## Contribute a pack

1. Add `packs/<name>.safe.json`
2. Follow `schemas/policy.schema.json`
3. Keep default `deny`
4. Add tests/examples

## License

Apache-2.0 © 2026 FIRME AI CORPORATION.
