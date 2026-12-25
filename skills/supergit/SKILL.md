---
name: supergit
description: Use for Supergit, hashkeys, evidence registries, design-to-spec correspondence, reverse AST lookup, epoch verification and selective rechecks. Invoke before Trismegistus or Triple Hecate begins a pass.
---

# Supergit 1.3.0

Read [the doctrine](references/doctrine.md) before interpreting evidence. Use this skill's own directory to resolve scripts. Keep project inputs and results in the target workspace. Never write into the installed plugin.

For patch work, follow **Patch convergence and the approval contract** in the doctrine. Freeze the protected content, permitted substitutions, independent oracle and approval authority before generating. Permit only in-zone changes. Require both the approved passing receipt and the exact tested object literal. For every completed patch epoch use `scripts/index.py complete` where supported, otherwise use the same ledger on an ordinary scoped Git commit. Commit only the approved paths on the current branch, retain unrelated work and verify the pair from Git. Never push without separate authorization. A failed check, missing approval, failed commit or broken reverse lookup leaves the epoch open. A scan, test design or analysis alone creates no patch commit.

For a commit hash, use `scripts/index.py recover COMMIT` to inspect the archived contract and receipt. For a requested rerun of a trusted commit, use `scripts/index.py replay COMMIT`. Historical tests execute code. For self-contained Python patches use the Git-only replay profile in the doctrine before freezing the contract. Do not claim replay for earlier digest-only records.

1. Capture the original inputs and name the scope. For a continuation verify the parent against its independently retained digest. Stop inheritance on a gap.
2. Give each node its key and pin its revision. A key says where the node sits: read one with `python3 scripts/supergit/hashing.py position KEY` relative to this skill. Use `receipt FILE` for raw bytes and `revision FILE` for structured payloads. Report UNHASHED and provisional status when unavailable.
3. Compare every original obligation with the enumerated spec in both directions. Resolve intended symbols to the captured source. Preserve missing, duplicated, ambiguous and contradictory entries.
4. For a Python index run `python3 scripts/index.py scan DESIGN SPEC SOURCE --genesis` using absolute paths from the project. For subsequent scans replace --genesis with `--parent FILE DIGEST`. Save stdout and stderr separately to fresh paths. Use `trace FILE DIGEST PIN up` or `down` to inspect links. See the doctrine for input shapes and exit codes.
5. Return failures to the smallest responsible premise. Keep unresolved checks pending, reopen affected readers, and obtain fresh observations before recording a clearance. Keep the original design fixed. Leave edits, acceptance and authority to the invoking workflow.
6. Report epoch, parent, indexed scope, issues, pending work, evidence locations and limitations. Skip the AST adapter for non-Python work. Use the registry rules directly.

## CC-01.1 · Convergence recovery
Preserve the unfinished claim through convergence recovery. Link the exact stalled attempt, Ada program, Horus operation, observed effect and resumed reader in both directions. Invalidate changed assumptions across old and new readers and joins.
