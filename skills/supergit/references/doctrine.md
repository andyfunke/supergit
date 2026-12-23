# Supergit 1.3 · Hashkeys and epochs

A run MUST open the registry before interpreting inputs. Capture raw submissions first. On continuation, load the named parent snapshot, validate its manifest and reuse its identities, decisions, residuals and evidence. Record unavailable history as a gap. Never silently restart a continuation.

Hashkeys serve two operational purposes.

- **Fidelity across transformations.** Preserve each source, extraction, derivation, reconstruction, comparison and ruling as a distinct record. A successor can test a proposed simplification against the original evidence and earlier counterexamples. Repeated summaries alone can gradually erase a constraint.
- **Exact retrieval.** Put the literal key in the table of contents, the node header and every relation or receipt entry referring to that node. Each receipt has its own identity. Its ledger entry also names the subjects it supports or contradicts. Keep raw bytes unchanged. Resolve a search hit by matching the complete key and pinned revision, never by title, proximity or latest arrival.

### Compatible identity scheme

Supergit owns this identity scheme. The literal prefix `ecta:v1` preserves existing addresses. Preserve imported keys and record explicit crosswalks.

```text
identity = SHA256(UTF8("ecta:v1|" + namespace + "|" + kind + "|" + slug))
key      = namespace + ":" + first 20 lowercase hex digits of identity
revision = SHA256(canonical JSON payload bytes)
receipt  = SHA256(exact captured bytes)
```

Use lowercase ASCII identifiers for namespace and kind and stable slash-separated lowercase semantic tokens for slug. Exclude position, current verdict and wording. Store the full identity digest and minting tuple. On a prefix collision retain the existing address, use the full digest for the newcomer and record the collision. For `trismegistus-json-v1` use compact UTF-8 JSON, recursively sorted object keys, unescaped Unicode without normalization, ordered arrays and no floats or nonfinite numbers. Keep the revision digest outside the payload.

A snapshot selects one revision per effective key. Every relationship pins both endpoints as `key@revision`. Retain previous revisions, aliases, tombstones, source spans, runner exposure, capture limits, reasons and forward and reverse links. Separate candidate and effective views. Hashes check captured bytes against a trusted digest. They cannot establish authorship, execution or meaning. If hashing is unavailable, mark temporary IDs `UNHASHED` and limit results to provisional findings.

### Serialization and provenance

The historical labels `hecate-json-v1` and `trismegistus-json-v1` use the same encoding for valid inputs. Preserve the source label. Reject duplicate fields and ambiguous numeric values. Capture transformed bytes separately. Record representation limits, including unavailable original bytes. Copies of one receipt count as one source.

## Registry requirements

The following registry and correspondence rules are adapted from [Triple Hecate §6 by andyfunke](https://github.com/andyfunke/triple-hecate/blob/572c2d050bdfd248e48e2e2c74af55ef74e07743/triple_hecate.md) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Section numbers are retained for historical lookup. The optional Python index implements a subset of this protocol.

### 6.2 Required registry objects
| Object | Required content |
|---|---|
| Node/revision | key, full identity digest, mint tuple, revision digest, previous revision, scope, type, status, payload, provenance |
| Receipt | key/revision, raw digest, byte length, media/encoding, capture representation, locator, commission, runner, input snapshot, capture metadata, execution status |
| Source extraction | exact receipt revision, verified source span or structured path, extracted claim, extraction method, limitations |
| Relation | typed source and target revision refs, justification, invalidation behavior, status |
| Commission | parent snapshot, scope, read set, expected outputs, predicates, runner exposure, budget |
| Evaluation | exact candidate and predicate revisions, evidence/receipt refs, positive reads, negative watches, outcome, limitations |
| Adjudication | subject revision, disposition, evaluations, authority, rationale, replacement/coverage refs |
| Snapshot | parent, charter, selected key-to-revision mapping, manifest, pending and effective state |
| Residual | obligation, reason, impact, successor owner/commission, evidence needed, acceptance/failure conditions |

Maintain an append-only revision store, raw receipt store, key/revision index, typed relation table, forward/reverse indexes, correspondence ledger and effective-view manifest. A revision reference is `(key, revision_sha256)`. A floating key resolves only under a named snapshot. Latest arrival does not establish effective state. A new revision is not automatically accepted. Store many historical revisions per identity.

### 6.3 Receipt capture and correspondence
Receipt capture is a prerequisite for accepting a consequential contribution, not a post hoc reporting operation. A runner submission may contain many claims. Each claim must correspond to a verified location in its captured receipt, or be explicitly identified as an inference with pinned premises. Each commission must correspond to all returned, failed, interrupted or missing attempts. Every consequential claim receives a disposition; no disappearing work during synthesis.

Maintain these directional correspondence mappings:
- commission → attempts → raw receipts → extracted claims;
- source/premise revisions → derived claims → evaluations → adjudications;
- parent constituents and obligations → transformation → successor constituents and obligations;
- accepted claims → effective artifact locations and snapshot;
- changed revisions → reverse-dependent judgments and reopened work.

Mappings may be one-to-one, one-to-many, many-to-one, or explicitly absent with reason. No orphan output may be accepted. No retained required obligation may become unmapped after reduction. No source locator may be reused across changed bytes without verification. For generated software or experimental output, additionally bind configuration, executable/input artifact digests, run outcome and output receipt; do not confuse matching fingerprints with proof of equivalent mechanisms.

Receipt fidelity has three independent dimensions: byte/representation integrity (does the captured object match its digest?); attribution and execution correspondence (does it belong to this commission and inputs?); semantic fidelity (does the extracted or synthesized claim accurately represent its source?). Hashes directly support only integrity; attribution requires trusted capture metadata, semantic fidelity requires evaluation. A digest does not authenticate an author or prove a run happened. Record unknown provenance rather than laundering it through hashing.

### 6.4 Reduction accounting
Every transformation has an explicit before/after snapshot, affected units, preserved obligations, candidate and parent costs, evaluation receipts, and adjudication. For each removed or merged constituent, retain a tombstone or alias/crosswalk with reason, old revision, surviving correspondence and affected dependencies. Elimination can have no successor constituent only when no required obligation loses coverage. Consolidation must map every preserved responsibility to its successor. Reconstruction must establish correspondence against the contract, not require one-to-one correspondence between architectures. Rejected candidates remain in the history but not the effective view.

### 6.5 Invalidation and reuse
Judgments declare positive reads and negative search watches (e.g., a claim that no alternative was found is invalidated by a newly qualifying alternative). On a consequential change, traverse reverse typed invalidating edges and affected watches to a fixed point. Mark dependent judgments stale; reopen affected accepted, rejected, deferred and competing judgments. Preserve unrelated accepted records. If dependency closure is uncertain, broaden review or block selective certification. Reuse verdicts only when subject, predicates, relevant evidence/read/watch versions, configuration and authority remain equivalent under the declared policy. Recheck compositions after change. Registry operations are mandatory for recursive execution; an unrecorded change cannot be safely inherited.

### Computing hashes

From the installed skill directory, run the standard-library helper.

```bash
python3 scripts/supergit/hashing.py key demo obligation export/expired
python3 scripts/supergit/hashing.py receipt source.txt
python3 scripts/supergit/hashing.py revision claim.json
```

The first command returns `demo:a3496f998d659bf8fd3e`. Use `-` to read standard input.

## Keyed pieces that travel apart

Use this whenever something will be reused, sent separately, joined with other text, or consumed by a different actor: specification and doctrine slices, scripts, operators and their inputs and outputs, and every value one step hands to the next.

**One entry, one key.** Each operator, grammar rule, input, output and link is its own node. A stored or transmitted line is `key@revision`, a separator, then the node. The revision covers the node alone, so any line checks by itself wherever it sits. Joining lines adds no identity and removes none.

**Link by reference.** A link names its producer output, consumer input and recipient as `key@revision`. A reader given one entry fetches the others by reference. A reference that does not resolve is reported as unresolved. It is never guessed or rebuilt from nearby text.

**The syntax tree is the record.** Every transformation is a node in it: the input references, the operator, the output references and the step. That includes a worker's reply, a repair, a change to a test and a ruling. History is read by walking references from an output back to its sources, so no second log repeats it. A walk that stops short of a source is a defect in whatever should have written the node. An event that transforms nothing, such as a worker going silent, stays on the open ticket.

**Code writes the hashes.** The step that moves the bytes computes and records the reference. Do not rely on a model to retype a hash. Judge a lookup by what was served.

## Patch convergence and the approval contract

A completed software patch has **two inseparable artifacts**. The first is the approved passing receipt, including the frozen suite, observed run and judgments. The second is the exact object literal supplied to that run. Here a literal is the actual bytes of every designated file in its parent context. A summary, reconstructed equivalent, latest checkout or test design cannot substitute for either artifact.

**Before generation**, pin the original design, parent Git commit, suite and oracle, authorized change zones, prohibited effects, affected readers, required predicates, ranking rule, approval authority and finite allowance. The generator may propose alternatives. It cannot approve itself, widen the zone, change the oracle or trade a failed predicate for a lower cost. A changed target requires a newly authorized contract. Keep the earlier counterexample.

**Prevent collateral edits.** Give the generator a read-only baseline and only the designated replacement slots. Materialize candidates separately. Reconstruct protected content from the original bytes. Check the whole assembled result, dependent behavior and relevant absences. An in-zone edit can break an out-of-zone consumer without altering its bytes. Isolate the runner and restrict permissions before executing code. A digest detects drift. It cannot prevent an unrestricted process from writing elsewhere.

**Search under constraints.** Permute only interchangeable units and interpolate only over declared values or bounds. Reject hard failures before ranking. Retain the object and observations for each attempt. Send a failing witness upward to its responsible obligation and lower the smallest authorized repair. Recheck affected readers and joins. The convergence target is contract fulfillment. An objective ranks feasible alternatives. Claim optimality only over a fully enumerated domain or a proven bound. An incomplete search yields a bounded result. No reliability theorem for arbitrary model outputs follows from this procedure.

**Close on Git.** For each completed patch epoch, commit exactly the approved paths once on the current branch. Preserve unrelated staged and unstaged edits. Use normal Git identity, signing and hooks. Leave pushes to separate authorization. The ordinary commit tree stores the literal. Its Supergit trailers carry the keyed dimensions and the passing receipt. From a receipt, recover the contract, candidate and exact file hashes. From the commit, recover the parent and blobs, recompute the candidate and compare the receipt with independently retained approval. The epoch remains open until both directions verify. Keep failed attempts and test-only scans in the evidence ledger. Never manufacture an empty commit for a scan.

### Finite Git adapter

This adapter supports existing regular files, one half-open byte interval per path and finite UTF-8 substitutions. It requires exhaustive coverage. Other workflows may use a different approved stopping rule and must state its bounds. Run from a repository root with the installed CLI or substitute `python3 /absolute/path/to/skill/scripts/index.py` for `supergit`.

1. Freeze a contract with exactly `epoch` (semantic slug), `parent` (full current commit), `design` and `suite` (SHA-256 receipts), `checks` (G1 through G6 plus named behavioral predicates), `objective` (nonnegative integer loss to minimize), `budget` (maximum assignments) and `files`. Each relative file maps to an object such as `{"start":6,"end":8,"parts":[["P"],["P","Q"]],"permute":true}`. Use opaque check IDs and paths suitable for commit history. Keep sensitive raw logs outside Git.
2. Use `supergit plan contract.json CONTRACT_PIN`. Each pin is the canonical JSON revision supplied by the trusted owner or verifier. The plan lists replacement text and full file hashes. Repeated assignments consume budget but identical literals share one evaluation. Exit 1 indicates unexplored alternatives. Plan never edits files.
3. Independently test the literal in the frozen parent environment. Retain exact raw observations, runner identity, configuration and all rejected results. Freeze evidence with `contract` (pin), `approved` (candidate ID), `results` keyed by every candidate and `passage`. Each result contains `checks` (explicit booleans), `loss` and `receipt` (revision of its receipt). The winner's passage contains exactly `contract`, `candidate`, `files` (whole-file SHA-256 map), `checks`, `suite` and `run` (raw observation digest). Break equal loss by lowest candidate digest. Require an independently trusted evidence revision. Anyone able to invent both the results and approval pin can fake an evaluation.
4. Materialize only the approved bytes in the worktree. Leave those paths unstaged. Run `supergit complete contract.json CONTRACT_PIN evidence.json APPROVAL_PIN -m "Describe the patch"`. This checks the parent, worktree and evidence before invoking `git commit --only`. The receipt is stored in the commit message. Keep the contract and approval files externally for replay. Use a single writer and trusted Git hooks. A hook or concurrent writer can still change a commit. A post-commit mismatch requires inspection of the actual HEAD before retrying. No history is rewritten.
5. Run `supergit verify-pair contract.json CONTRACT_PIN evidence.json APPROVAL_PIN COMMIT_ID`. This replays selection, checks the original receipt and reads Git blobs even if the working files have changed. It verifies correspondence. Execution truth, the sufficiency of the oracle and causal attribution still require a trustworthy test runner.

### Git-only replay

Use the following profile for self-contained Python unittest epochs. It requires a complete parent and child in Git, a working Python 3 and Git installation, and any runtime dependencies the historical tests require. Prefer standard-library tests. No external contract file is needed at replay time.

1. From the repository root run `supergit freeze-suite PARENT` before proposing changes. Copy its `runner` and `suite` fields into the contract before approval. The profile `python-unittest-v1` binds the harness and every tracked file under `tests/` by name, mode and blob ID. These files cannot be patch targets. All tracked paths must be regular files. Symlinks and submodules are unsupported.
2. Plan as usual. Run `supergit exercise contract.json CONTRACT_PIN CANDIDATE` on trusted alternatives. The adapter builds the candidate from the parent's raw blobs and the specified replacements in a temporary directory. Use the successful result's `run` digest for the passage. Keep independent review of all checks and the objective. The adapter cannot decide G1 through G6 for you.
3. For this profile, `complete` repeats the winning run and checks its digest before committing. The `Supergit-Replay` trailer archives the complete canonical contract, evidence and normalized report, including alternatives, paths, test IDs and judgments. The archive limit is 1 MiB. Never put secrets or restricted material in a replayable contract. Original JSON formatting, volatile timings, stdout and stderr are excluded. Contracts without the runner retain external evidence handling.
4. Use `supergit recover COMMIT` for inspection. Recovery verifies the full parent, contract, approval, admissible candidate, receipt, entire tracked tree and frozen suite. It does not execute the historical tests. Use `supergit replay COMMIT` only for trusted commits. Replay reads committed regular files with Git plumbing, avoiding checkout filters. It runs Python unittest discovery for `tests/test*.py` in a fresh temporary tree with a reduced environment and a 120-second timeout. It requires at least one test, all tests successful, and an identical sorted test ID list and image digest. A clean room for files does not isolate system calls or network access. Use an external sandbox for untrusted code.
5. A commit hash supplies integrity relative to that commit. For independent authorization, compare against a trusted commit or pass `--approval SHA256`. A recorded hash alone cannot recover missing evidence. Full history is required for old epochs and a shallow clone may need deepening. The replay verdict concerns the declared suite only. It does not repeat human judgments or other CI jobs.

## Ten layers per epoch

Each epoch freezes all ten layers. Git owns file history, branching and merges. Keep the exact inputs and each snapshot in Git or another durable store, and retain the expected digest independently. Use one lineage per project and source scope. Never resolve a pin by searching for the latest occurrence.

| Layer | Stored contract |
|---|---|
| 1 Capture | Exact byte lengths and SHA-256 receipts for design, enumeration and source |
| 2 Identity | Stable mint tuple and full identity digest for each node |
| 3 Revision | Canonical payload digest and complete address |
| 4 Original design | Frozen map from semantic ID to original clause, immutable across continuation |
| 5 Enumeration | One row per ID with verbatim clause, intended symbol and dependencies |
| 6 AST binding | Lexical name, source receipt, field path, span and structural digest |
| 7 Traversal | Pinned design → spec → symbol and prerequisite → reader edges, with inverse adjacency |
| 8 Comparison | Missing, duplicate, orphaned, changed, unresolved, ambiguous and failed items |
| 9 Repair | Changed items, affected readers, outstanding failures and pending rechecks |
| 10 Epoch | Format, ordinal, parent digest and externally retained digest of this snapshot |

## Run the delivery example

Python 3.8+ with the standard library. Run from the repository root. For independent use copy this directory as `supergit` onto the Python path. Its `hashing.py` also runs directly.

```bash
export PYTHONPATH=skills/supergit/scripts
python3 -m supergit scan examples/design.json examples/spec.json examples/delivery.py --genesis > e0.json 2> e0.sha
python3 -m supergit scan examples/design.json examples/spec.json examples/delivery.py --parent e0.json "$(cat e0.sha)" --failed resume > e1.json 2> e1.sha
# The second command intentionally returns 1. Inspect the counterexample.
python3 -c 'import json; e=json.load(open("e1.json")); print(e["issues"], e["recheck"])'
pin=$(python3 -c 'import json; print(json.load(open("e1.json"))["routes"]["resume"]["ast"])')
python3 -m supergit trace e1.json "$(cat e1.sha)" "$pin" up
```

Use a fresh output path each time. Scan writes JSON to stdout and the digest to stderr. Exit 0 means no structural issues or recorded failures, 1 retains an epoch with issues, 2 rejects invalid input or history. Only use digests from completed scans. The adjacent digest files here demonstrate transport. A party able to replace both files can forge history.

The simulated failure reopens resume and join. Trace upward from dispatch to both compute and resume. Inspect actual observations to localize the fault. If responsibility is uncertain, report every implicated ID. After an authorized repair, record the new observation separately, pass `--cleared resume` with e1 as parent, then rerun the affected checks. On a subsequent unchanged scan use repeated `--checked ID` for reviewed pending items. These are operator declarations. Keep the test receipts and six judgments separately. Pending starts with every item. A changed or blocked item and its transitive readers cannot be acknowledged in that scan. Traverse cycles with a visited set. A removed orphan remains visible in the parent.

## Input and trust boundaries

For example, a frozen design and corresponding enumeration may contain

```json
{"resume":"Resume each caller once."}
```

```json
[{"id":"resume","rule":"Resume each caller once.","symbol":"dispatch","requires":[]}]
```


Freeze design independently before deriving the spec. The example design is a retrospective decomposition of the delivery promise. The scanner checks the supplied inventory. Review against the actual raw submission is still necessary to detect an omitted original clause. Use unique semantic slugs within a lineage. Each row has exactly `id`, `rule`, `symbol` and `requires` (a list of prerequisite IDs). Separate authored elaboration from the verbatim rule. Changing even the raw design whitespace requires an explicit new genesis. Preserve the old terminal digest and reviewed crosswalk externally.

For this adapter, use one Python file and a consistent interpreter version and file spelling. Resolve dotted lexical class and function names without executing source. Follow path strings with getattr and integers with indexing from ast.parse with type_comments enabled. Lines start at one, UTF-8 byte columns at zero and ends are exclusive. A file edit refreshes every location pin. A changed subtree reopens its readers. Formatting alone can move a pin without changing the structural digest. Imports, globals, dynamic dispatch and runtime effects require separately declared dependencies or fresh checks. The index cannot prove behavior, completeness of dependencies or semantic equivalence.

The CLI verifies the immediate parent against the supplied digest. For audit, repeat verification back to genesis. Preserve failed inputs, observations and rulings outside the index. Malformed inputs and identity collisions stop scanning for explicit resolution. The scanner never rewrites code, promotes a candidate, issues a gate verdict or manages Git history.
