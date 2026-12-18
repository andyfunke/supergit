# Enumerative Cascading Tier Algorithm (ECTA)

Portable methodological specification | Draft 1.0

## 1. Purpose and scope

The algorithm transforms a bounded problem, existing knowledge state, or defective implementation into a progressively reconciled candidate through explicit enumeration, cascading resolution, evaluation, adjudication and recursive gap reduction. It is a method for organizing reasoning and evidence, not a guarantee that the reasoning is true. It is usable by one human, one AI, multiple independent workers, or an automated execution system. It assumes no particular model, application, repository, language, project phase, or computational substrate. A problem need not be software.

The five mandatory pillars, six inference layers, selective domain specialization, singleton-safe resolution, and hash-addressed demarcation are the governing method. The specific ten-domain profile is a reusable computational specialization. The lifecycle, policies and data representations below are operational defaults proposed for portable execution, not universal laws. A task charter may specialize them without weakening the five pillars or disguising incomplete work. No historical project or fixed sequence of application-development epochs is required.

**Core distinction:** the tiers specify what dimensions of reasoning must be considered; the cascade specifies how resolution workloads are ordered, executed, escalated and recursively reopened. The tiers are not three successive pipeline stages. A runner is an execution capability, not the authority that defines the task or its convergence.

The algorithm may produce a research synthesis, specification, corrected design, decision, implementation, evaluation, or bounded nonconvergence report. Do not infer authorization to implement, spend money, access external systems or publish from an inference commission alone.

## 2. Governing invariants

| ID | Invariant | Failure condition |
|---|---|---|
| I01 | All five pillars are applied at every activated inference layer. | A pillar is omitted, or represented only by a heading without an operation. |
| I02 | Higher-tier activation is selective, justified and scope-bound. | Dense execution is asserted without evidence, or necessary work is silently excluded. |
| I03 | Every commissioned workload and contribution has an accountable outcome. | Silence, missing work or failure is interpreted as negative evidence or success. |
| I04 | Every valid contribution faces its commission and its parent, including singletons. | A unique contribution bypasses evaluation, or conflict is fabricated to force a comparison. |
| I05 | Claims, evidence, judgments, decisions and implementation results remain distinct. | A proposal, model vote, hash or passing proxy is treated as substantive certification. |
| I06 | Consequential entities are hash-addressed, revisions immutable and relationships typed. | A key changes with prose edits, old evidence disappears, or dependency is inferred from citation alone. |
| I07 | Every changed premise, predicate or decision reopens its affected closure. | Stale results remain effective without justification. |
| I08 | Independent work is not blocked by unrelated dependencies. | Serial settlement is substituted for dependency-constrained cascading execution. |
| I09 | Promotion requires authority and joint acceptance at the declared scope. | A runner promotes its own proposal without authorization, or local tests stand in for composition. |
| I10 | Termination and convergence are separate. | Time, budget, apparent consensus or exhaustion of a generated list is reported as success. |
| I11 | History and effective state are distinct. | A revision erases historical records or an invalidated record still counts as current support. |
| I12 | The next workload is generated from the remaining gap. | The original task is unnecessarily regenerated, or a failed local repair is repeated indefinitely. |

## 3. Establish the commission

A commission is a scoped obligation to perform inference or execution. It is not simply a prompt. Before dispatch, record a charter: problem statement; declared scope and exclusions; intended deliverable; required and optional obligations; inputs and authoritative sources; desired target state; evidence policy; applicable domain profile; permitted resources and side effects; delegated decision capabilities; stopping and deferral rules. Unknowns are recorded as unknowns. A user can supply an informal request; derive a minimal charter from it, explicitly mark consequential inferred constraints, and proceed with reversible work. Seek owner adjudication when ambiguity changes material intent or authority and cannot be resolved from evidence.

Define a baseline snapshot: immutable source references and revisions, currently effective decisions, open residuals and the version of the charter. An empty starting parent is the charter plus an explicitly empty content set. A missing baseline is not an empty baseline. A changed charter changes the convergence target; create a new scoped commission with a reuse/invalidation map rather than retroactively changing the original test of success.

Declare a coverage universe for each enumeration. For a finite input, identify membership and reconcile all members. For an open-ended domain, specify search boundaries, method, sources, stopping rule and known blind spots. Exhaustiveness within a bounded corpus is not exhaustiveness of reality. If the task is trivial, this charter may fit in a few lines and be maintained inline. Scale artifacts to consequences rather than verbosity.

## 4. Tier 1 — invariant reasoning operations

All five apply even when a task uses only the basic tier. A specific operation may find that no split, recursion or change is warranted; record the finding and rationale rather than skipping the pillar. They interact, not necessarily in this order.

### 4.1 Decomposition

Split a compound problem into independently accountable contributions, duties, assumptions, claims, interfaces and constraints. Choose granularity by independent disposition, evidence, authority, testability, failure isolation or mutation. Preserve joint constraints at the parent. A split must account for every source clause and show which child or retained constraint carries it. Do not split merely to maximize parallelism or record counts. Recombine inseparable units or introduce an explicit composite constraint. Output: unit inventory, parent-child edges, clause coverage, lost/ambiguous requirements and proposed boundaries. Acceptance: each source obligation survives the split or has an explicit authorized disposition; the parts plus retained relations can express the parent.

### 4.2 Enumeration

Define the universe and traversal rule; enumerate members, alternatives, relevant relations, dependencies, inputs, outputs, failure cases, assumptions, and unknowns appropriate to the scope. Distinguish required, optional, conditional and excluded members. Record duplicates and negative search results with bounded evidence. Identify missing categories with a challenger pass when the stakes justify it. Output: keyed inventory, applicability/coverage ledger, unprocessed frontier and omission findings. Acceptance: every member of the declared finite universe is accounted for; open domains retain their coverage limitation. Counting generated records is never proof of semantic coverage.

### 4.3 Recursion

Apply the same operations to descendants, candidate amendments, evaluations, failed checks and adjudications. Version dependencies; when an upstream change affects a judgment, reopen that judgment and its consequential dependents. Include prior rejections, absence judgments, assumptions and exclusions. Detect cycles and repeated semantic states. Use a conservative broader scope when precise dependency discovery is not defensible. Output: invalidation closure, reopened frontier, regression obligations and bounded stop. Acceptance: no known affected required judgment is falsely current; the method can resume without rebuilding unaffected knowledge.

### 4.4 Demarcation

Separate identity, scope, ownership, version, data, evidence, inference, authority, execution and persistence boundaries. Hash-address consequential units and relationships. Distinguish source from interpretation, actual result from expected result, candidate from effective decision, local from global certification. Mark what is assumed or unavailable. Output: charter, stable identity table, version lineage, typed interfaces and authority map. Acceptance: a later worker can unambiguously retrieve and independently revise a unit without silently changing its parent or confusing two semantic entities.

### 4.5 Convergence

Declare a target with independently assessable predicates. Evaluate each required axis with appropriate evidence; no averaging or majority voting. Distinguish accounting, encounter coverage, fulfillment, currentness, consistency, composition, support, decision authority and target-specific outcomes. Separate eligibility to test from test success. Output: scoped verdicts, remaining gap, stop reason and next work. Acceptance: each claimed satisfied predicate is attributable to evidence at the exact scope/revision, and every unmet required predicate remains visible.

## 5. Tier 2 — inference hierarchy

The default forward path is L0 → L1 → L2 → L3 → L4 → L5. It is a dependency graph, not an irreversible waterfall. A later discovery can require reentry at any earlier layer. Each activated layer applies the five pillars. Full activation produces 30 pillar-layer intersections. A simple bounded task may collapse transformations into a single pass or use T1 alone; a complex task must explicitly account for necessary transformations, whether newly executed or validly inherited. Never claim a layer was executed merely because it was named.

| Layer | Input | Transformation | Exit artifact | Typical reason to reopen |
|---|---|---|---|---|
| L0 Research | Charter, corpus, observations | Inventory sources, mechanisms, evidence, assumptions and gaps | Scoped research inventory | New or invalidated evidence |
| L1 Logical inference | L0 findings, governing constraints | Derive operational propositions, obligations, alternatives, predicates and dependencies | Logical enumeration | Changed premise or missing implication |
| L2 Interpolation | Independent or intersecting enumerations, incumbent parent | Align, compare, compose or distinguish claims; resolve collisions provisionally | Reconciliation registry and candidate | Newly discovered interaction or alternative |
| L3 Evaluation | Candidate and declared predicates | Test validity, completeness, non-vacuity, support and joint behavior | Attributable verdicts | Changed candidate, evidence or predicate |
| L4 Adjudication | Evaluations, counterjudgments, authority | Judge evaluations themselves; settle rulings, amend predicates, route unresolved decisions | Authorized or proposed rulings | Conflict of evaluations, authority or oracle defect |
| L5 Synthesis | Adjudicated results and residuals | Compose and freeze candidate/effective view; derive next gap | Scoped result and handoff | New change, failed joint check or late evidence |

L0 does not authorize a factual assertion merely because a source was found. L1 distinguishes implication from speculation. L2 produces a reconciled candidate, not truth by merge. L3 evaluates the predicate as well as the observed behavior; a test that cannot fail the known defective case is not sufficient. L4 is second-order evaluation, not a synonym for L3 and not automatic owner approval. L5 cannot silently settle unresolved questions. A synthesized candidate can be frozen without being promoted to governing status.

See `tier-matrix.md` for all 30 explicit cell operations. This is a reusable instruction matrix, not evidence that the operations have run on a task.

## 6. Tier 3 — domain specialization

A domain profile supplies additional enforcement concerns for the activated pillar-layer intersections. Select it according to the actual problem. The following ten-domain computational profile is reusable for systems, specifications, workflows and software. It is not proven exhaustive or irreducible. Other tasks may define domain-specific profiles (e.g. source criticism, translation, experimental design); retain explicit coverage and avoid adding categories solely because new terminology appeared. Record why the selected profile covers the problem or where it does not.

| Domain | Key question | Typical enforcement and evidence |
|---|---|---|
| Identity | What exactly is this entity and revision? | Stable keys, aliases, lineage, semantic crosswalks, collision detection |
| Topology | What depends on what, and at which scope? | Typed edges, compatible producers, reverse closure, causal graph |
| Contracts | What must cross a boundary and be accepted? | Inputs/outputs, assumptions, constraints, pre/postconditions, acceptance tests |
| State | What is effective, pending or invalidated? | Lifecycle, legal transitions, event history, idempotence, eligibility |
| Authority | Who may do or decide what? | Explicit capabilities, scoped delegation, owner decisions, write permissions |
| Persistence | How is history preserved and reproduced? | Immutable records, manifests, revision digests, effective overlays |
| Resources | What limits execution? | Time, money, compute, context, concurrency, finite fuel, receipts |
| Recoverability | What happens on interruption or failure? | Isolation, retry, checkpoints, rollback/supersession, partial outputs |
| Verification | What is sufficient evidence? | Deterministic checks, proofs, tests, source support, counterexamples |
| Composition | Do accepted parts jointly work? | Global constraints, interface compatibility, multi-unit interactions |

With five pillars, six layers and ten domains the complete planning universe contains 300 intersections. These are possible workloads, not 300 mandatory runner calls. Enumerate the applicability of each cell in the chosen scope. Statuses: `ACTIVATE`, `INHERIT`, `EXCLUDE`, `BLOCKED`, `DEFER`. For each record identify the duty, rationale, dependencies, expected result, and when inherited, the precise evidence/revision; exclusions must be defensible. Execution status is a separate field (`NOT_RUN`, `RUNNING`, `COMPLETE`, `FAILED`, `INTERRUPTED`). A selected cell may expand into many distinct duties; multiple cells can share a single evidence acquisition or execution result without losing their obligations. Full dense operation is valid if warranted by the task and resources. Sparse operation must not become a mechanism for skipping invariants. `assets/cell-catalogue.tsv` enumerates all 300 generic addresses and review questions, not task-specific decisions.

## 7. The hashkey table doctrine

Hashkeys are the mechanism of demarcation, addressability, recursion and incremental reuse. They are not simply document headings and not a synonym for content hashes. Use them for consequential source clauses, units, commissions, alternatives, obligations, predicates, encounters, evidence, evaluations, decisions, residuals, execution attempts, cell activations, relationships and snapshots. Fine-grained prose can remain in referenced artifacts; the table indexes its location and identity. No claim of exhaustive coverage is justified merely by hashing a large text.

### 7.1 Stable identity and immutable revisions

Choose a stable namespace, record type and semantic slug at minting. Slugs encode the entity's durable meaning in its declared scope, not current wording, position or verdict. For the supplied reference convention:

```
identity_material = UTF8("ecta:v1|" + namespace + "|" + kind + "|" + slug)
identity_sha256 = SHA256(identity_material)
key = namespace + ":" + identity_sha256[0:20]
revision_sha256 = SHA256(canonical_payload_bytes)
```

Namespace and kind are lowercase ASCII identifiers; slugs are lowercase ASCII slash-separated tokens, no pipe, whitespace or ambiguous normalization. Slug assignment is a semantic act: two workers may use different slugs for the same idea. Reconcile using an explicit crosswalk; never infer semantic equivalence from key mismatch or key match alone. Store the full identity digest and minting tuple. Truncation is a display/lookup convenience, not a collision proof. If two distinct tuples collide on the prefix, stop minting under that short address, preserve prior keys, assign an unambiguous full-digest address to the newcomer and record a collision resolution; never overwrite. Existing imported keys retain their original namespace, identity rules and lineage; use a qualified external reference or crosswalk rather than rehashing them in place.

A content revision is separate. Store immutable canonical payload and its full SHA-256 digest; a reference to evidence or a decision must pin the relevant revision. Canonicalization in this package uses UTF-8 JSON, sorted keys, no extra whitespace, no NaN/Infinity, and no floating-point fields in hashed payloads (use integer units or decimal strings). Other runtimes may implement another declared canonicalization scheme; do not compare hashes across schemes as if equivalent. Content equality does not establish entity equality; a new revision of the same entity preserves its key and gains a new digest. Source bytes may be hashed independently of extracted or interpreted records.

### 7.2 Table and indices

Minimum node table:

| Field | Purpose |
|---|---|
| key, identity_sha256, namespace, kind, slug | Stable identity and collision verification |
| revision_sha256, previous_revision | Immutable revision and explicit lineage |
| scope, title, status, payload | Meaning, applicable context and lifecycle assertion |
| provenance | Source keys/revisions or external source locator with retrieval metadata |
| source locator | Artifact path and byte range/line range where useful |

Maintain a keyed revision store (JSONL or equivalent), key-to-revision/offset index, typed relation table, forward and reverse indexes, and an effective-view manifest. Store many historical revisions per key. A revision reference is `(key, revision_sha256)`; a floating key resolves only under a named snapshot. A lookup table must not silently select whichever record happened to arrive last. A new revision does not by itself change effective state. A snapshot explicitly names selected revisions. A source range should be verified against the source artifact digest; offsets from one revision cannot be reused blindly on another.

Edges are independently addressable records or equivalent immutable typed rows. Required endpoints: subject and object keys plus pinned revisions when the edge asserts a historical relation. Include edge kind, scope, basis, strength and direction. Suggested convention: `A REQUIRES B` means A depends on B, so a change to B can invalidate A; `A CITES B` is provenance only. Use `DECOMPOSES_INTO`, `REQUIRES`, `CITES`, `SUPPORTS`, `REFUTES`, `EVALUATES`, `ADJUDICATES`, `BINDS_TO`, `CONFLICTS_WITH`, `COVERS`, `SUPERSEDES`, `ALIAS_OF`, `WATCHES`, `COMPOSES_WITH` as applicable. Only declared invalidating relations drive selective closure. A negative watch is a keyed query/scope/version/trigger condition, not a fake node representing a nonexistent result.

### 7.3 Identity operations and integrity

- Split: retain the parent identity and original clauses; mint children and record decomposition edges and coverage mapping.
- Merge: preserve original keys and evidence. Mint a composite or select a canonical identity by explicit decision; record alias/coverage edges with direction and scope. No destructive deduplication.
- Rename: retain the minting slug and key; revise the display title. If the semantic scope changes fundamentally, create a new identity with supersession links.
- Retire: retain tombstone/revocation decision and historical retrieval; remove from the effective view only through authorized change.
- Replay: exact revision and evaluation configuration can reuse a prior verdict if all dependencies and authority are current. Changed evidence or predicates require new evaluation identity/revision.
- Validate: key recomputation, full digest, revision lineage, foreign keys, source range, snapshot binding, index round trip and reverse edge consistency. Structural integrity cannot certify truth, independence or exhaustive discovery.

Hash tables support targeted retrieval; a new worker should load the charter and active gap, look up related units by key, traverse their required closure, and retrieve only necessary source material. Context windows are not the authoritative database. Do not truncate essential evidence merely to fit a window; slice with explicit coverage and shared source references, or declare a blocker. No secret credentials or unnecessary personal information in exported tables. Respect source access and retention requirements; store restricted evidence references or authorized redactions instead of raw sensitive data where necessary.

## 8. Ontology and resolution obligation

A resolution obligation is the general unit of outstanding work: a typed scoped duty with subject, trigger, charter, required outcome, dependencies, authority, acceptance predicate and status. Distinguish commission accounting, contribution disposition, revalidation and joint composition duties. Admission is a typed positive operation, not the universal purpose. A refutation, rejected claim, negative observation or removal may be the legitimate outcome.

| Entity | Meaning |
|---|---|
| Parent | Versioned scoped structure of charter, target, constraints, vocabulary, admitted units/bindings, relations, authority, decisions, residuals and composition predicates |
| Commission | Authorized scoped work request, not a result |
| Contribution | A unit revision asserting, providing, requiring or requesting something |
| Encounter | An actual comparison or evaluation against commission, parent, peer, evidence or challenger |
| Judgment | A scoped assertion about an encounter and predicate |
| Decision | An authorized ruling with consequences for the effective view |
| Candidate | Staged proposed content, not yet governing |
| Effective view | Explicitly authorized selected revisions and decisions at a scope |
| Gap | Unmet, stale, blocked or unknown required predicates and unresolved duties |

Decompose contributions where different parts require different evidence, authority or disposition. Keep composites where joint meaning would be destroyed by splitting. Record raw submission and producer lineage even for duplicates. A commission attempt returns exactly one accounting outcome from `CONTRIBUTED`, `EMPTY`, `INAPPLICABLE`, `FAILED`, `NOT_RUN` (extend with explicit interrupted state if needed); required fulfillment is a separate predicate. Empty and inapplicable are scoped claims that require evidence. Failure and not-run do not establish absence. A partial return contributes valid units while the missing required deliverables remain open. Malformed material is retained or referenced with typed intake failure, not fabricated into a valid proposition.

## 9. Cascading resolution: peer, singleton and parent

Peer collision is conditional. Compare independently produced tracks wherever meaningful interaction exists, including against incumbent units. Classify agreement, exact duplicate, directional coverage, complement, refinement, omission, contradiction, dependency collision, composition failure, novelty, ambiguity or false convergence. Different wording is not necessarily disagreement. Agreement is not proof. Align by stable keys or an adjudicated semantic crosswalk; preserve both sources. Use actual counterparts and typed relations. Searches for no overlap record method, scope, blind spots and watch triggers.

**Singleton invariant:** every valid contribution revision must face an explicit commission encounter and an induced parent encounter even if it has no natural peer. Do not invent a rival. The parent and commission provide actual comparators. A pending hold can precede encounters, but no final discharge is justified without required encounter attempts and essential facet adjudication. A missing parent slot is a placement/extension issue; no matching peer is not proof of fit. A parent-facing comparison can expose a defective parent and generate a proposed amendment; it does not silently rewrite the parent.

Parent encounter facets (all considered, specific checks may be legitimately inapplicable):

| Facet | Question | Example failure |
|---|---|---|
| Placement | Where does it bind, or is an extension requested? | No compatible slot and no authorized extension |
| Consistency | Is it compatible with governing constraints and incumbents? | Conflicts with an inherited invariant |
| Binding | Are required inputs and provided outputs/claims accounted for? | Missing producer or unavailable evidence |
| Inheritance | Does it obey all applicable parent obligations? | Subunit silently relaxes a global requirement |
| Displacement | Is this addition, replacement, duplicate, coverage or removal? | Unacknowledged loss of an existing clause |
| Impact | Which previous judgments and dependencies change? | Stale certification survives revision |
| Authority | Who can approve this action and scope? | Self-authorization or scope overreach |
| Certification axis | What exactly would admission or disposition certify? | Placement is mistaken for factual truth |

Record `PASS`, `FAIL`, `BLOCKED`, `NOT_APPLICABLE` or `UNKNOWN` per facet with predicate revision, evidence and rationale. Predeclare conditions capable of rejecting a defective contribution: the induced encounter must be non-vacuous. If a contribution affects several parent scopes, resolve all inseparable scopes before shared promotion; independent portions may proceed if cross-scope constraints permit. No parent silently overrides another.

Interpolation decisions: retain candidate A/B, compose, derive alternative, demonstrate existing coverage, reject, defer, block. These are reasoning-level choices. Effective dispositions may include `ADMIT_IN_PLACE`, `ADMIT_BY_EXTENSION`, `ADMIT_BY_REVISION`, `ADMIT_AS_COMPOSITE`, `COVERED_BY`, `MERGE_DUPLICATE`, `SUPERSEDE`, `REVOKE`, `REJECT_REFUTED`, `PARK_OUT_OF_SCOPE`, `RETAIN_AS_RIVAL`, `HOLD_DEFERRED`, `HOLD_BLOCKED`, `NOT_APPLICABLE_VALIDATED`. Names are defaults; preserve the semantic distinctions. Coverage is directional and requires mapping obligations. Extension changes no existing judgment; if it changes one, it is revision. Contraction is removal through revision. An individually justified unit is not automatically jointly compatible. Stage the entire affected candidate and test constraints across three or more units when needed, not only pairwise.

## 10. Cascade scheduling and runner fungibility

Construct the current resolution frontier from unmet duties and typed prerequisites. Dispatch according to dependencies, not document order or the scope of a worker. A purely manual execution can apply the same rule sequentially; it must not claim parallel execution it did not perform. An automated system may use asynchronous dispatch with serial starting superpositions: define a stable order within the eligible dispatch group, initiate operations in that order, and allow them to overlap without waiting for unrelated completion. An ordered launch is not a global settlement barrier. Resource capacity, rate limits and policy constraints can delay execution; these are distinct from logical prerequisites. Any global barrier must name the governing predicate that requires it.

A runner executes a commission through a capability interface. Runner selection must not redefine the governing inference operation. Record available capabilities, allowed tools, context/input/output limits, cost, resource limits, response schema, timeout and failure behavior. Bind provider-specific mechanics inside adapters or explicitly authorized capability services. Keep verification, repair, retry, escalation and convergence as governed operations independent of particular providers. Multiple workers may share cached source evidence with recorded lineage; independent discovery must be separated from informed critique. A single AI cannot honestly claim it has produced independent cross-runner corroboration by writing two roles. It can run an explicit self-challenge and label it accordingly.

A runtime may implement queues, a DAG with conditional/back edges, work stealing or another scheduler. No specific architecture is mandated. Cyclic dependencies in the required prerequisite graph need a separately justified fixed-point or bootstrap contract; otherwise block the cyclic duties. Recursive reopening is versioned work, not an unbounded same-version self-dependency. Concurrent proposals against a mutable parent pin expected versions; use rebase/compare-and-swap or equivalent serialization at the promotion boundary, not at every inference operation. Arrival order is not evidence. For a fixed charter, evidence and inputs, compare effective outcomes under different orderings; equality may mean equivalent accepted content or explicit unresolved alternatives, not identical event histories. Universal confluence is not established.

## 11. Evaluation, evidence and second-order adjudication

Choose the evidence appropriate to the claim. Computable predicates use deterministic checks when possible. Universal mathematical claims require proofs or remain conjectural; a counterexample can refute, finite examples rarely prove. Historical/factual claims require source support and appropriate uncertainty. Empirical claims need a declared instrument, controlled observations and oracle. Design choices need constraint analysis and composition tests. Intent or policy requires the relevant decision authority. Model reasoning may support a conceptual candidate; it is not execution evidence. Do not claim tests were run if they were only specified or mentally traced.

An evaluation pins subject, exact predicate, scope, relevant versions, read set and negative watches, evidence, method, expected/observed result, verdict and limits. Use a counterexample search and test for vacuity, proxy leakage, omissions, and globally incompatible locally passing properties. The evaluator must assess whether its predicate actually tests the intended obligation. A failing verdict opens a resolution obligation at the earliest responsible layer (premise, inference, interpolation, predicate, design, execution or authority). Avoid downstream symptom repairs when the source is upstream.

Adjudication examines evaluations: was the oracle valid, evidence sufficient, scope correct, version current, authority adequate, and were competing judgments considered? Reconcile or retain competing verdicts, amend defective predicates with explicit lineage, and reopen affected conclusions. Do not choose a verdict by vote alone. Independence is a vector: worker/model identity and lineage, source exposure, prompts, methods, shared data, common tools, and deterministic evidence. Self-review, informed challenge and blind independent discovery are distinct. A deterministic check certifies only its predicate under its declared assumptions.

## 12. Authority and promotion

The charter defines the capabilities to propose, evaluate, adjudicate, approve, amend, execute, spend, access and publish. A user can delegate ordinary decisions to a worker; the worker must not infer unrestricted authority from a role label. A self-reviewed proposal may be effective if the authorized charter explicitly allows that kind of self-decision, but it must never be labeled independent. Protected changes to the target or governing invariants require appropriate explicit authorization. Missing authority blocks the relevant promotion, not unrelated reversible work.

Lifecycle and disposition are distinct. A unit can be received, unitized, petitioning, staged, effective, held, contested, suspended, superseded, revoked or archived. An event record describes what happened; the effective manifest states what currently governs. Promotion requires a staged candidate, relevant decisions by authorized capability, complete affected-scope revalidation, clause coverage, joint checks and an atomic transition relative to the expected parent revision. On failure retain the previous effective snapshot and mark any invalidated eligibility. A previous effective snapshot does not magically remain certified when its evidence is disproved. Freeze historical state; change current use through a new decision.

Late evidence policy is a charter parameter. A safe default: log all relevant new material, triage its credibility, mark challenged claims contested, suspend only dependent required axes where credible evidence undermines their support, and reevaluate. Do not mutate a frozen historical snapshot. Unsubstantiated challenges do not automatically freeze unrelated work; deduplicate and bound abusive repeats without suppressing new material. Record unresolved authority or publication consequences explicitly.

## 13. Recursive gap-directed control loop

Let C be the fixed charter, T its required target predicates, X the currently effective state, Y a staged candidate, and G the enumerated unmet/stale/unknown required predicates plus open resolution duties. G is the currently known gap relative to the declared scope, not an omniscient description of all possible defects.

```
initialize charter C, baseline X, resource budget, registry
repeat within authorized bounds:
    verify artifact integrity and effective-view bindings
    G := assess_target(X, C) + open_duties + discovered_defects
    if required predicates satisfied AND joint/current authority valid:
        freeze and report CONVERGED_AT_SCOPE; stop
    W := decompose_and_enumerate(G, C)
    plan := select_layers_and_domains(W, existing_evidence)
    apply all five pillars at each active layer; record results
    build typed prerequisites, eligible frontier, escalation routes
    dispatch eligible commissions under resource limits
    account for every attempt and unit; compare against commission/parent/peers
    Y := stage reconciled candidate; evaluate and adjudicate
    invalidate and reopen affected judgments (including negative ones)
    if authorized and promotion predicates hold: atomically update X
    otherwise preserve candidate and current effective view separately
    update residuals, semantic frontier history, fuel and stop causes
    if blocked, exhausted, stagnant, oscillating or integrity failed:
        freeze bounded result with typed outcome; stop or hand off
    derive next W from remaining gap, not the original prompt
```

Promotion of a useful partial improvement need not wait for every unrelated target predicate if the charter permits scoped promotion and its composition/safety conditions are met; it does not certify global convergence. Every loop action is bounded by available authorized resources. Finite fuel plus finite action deadlines bounds the number of orchestrated attempts only if enforcement exists; it does not prove semantic convergence. Use real cancellation/timeout controls in automated execution; a prose instruction cannot enforce a deadline. New discoveries can increase G. Do not assume monotone progress. Track resolved obligations, stronger evidence and new blockers separately; avoid counts as a quality metric.

### 13.1 Dependency invalidation

Every judgment declares positive reads and negative search watches, including predicates, source versions, authority and relevant scope. A change triggers reverse traversal of invalidating edges; a watch triggers when its query scope or qualifying inputs change. Reopen affected effective, rejected, parked, covered and rival judgments. Verify completeness by instrumented accesses when possible or independent coverage audit; conceptual reasoning has implicit dependencies, so broaden scope if precision cannot be justified. Unknown closure blocks selective certification, not all useful work. Re-evaluate compositions and joint constraints after any consequential change. An idempotence key includes subject/counterparty, predicate, evidence/read/watch versions, configuration and authority. A repeat with identical current inputs may reuse the verdict; new evidence is not a replay.

### 13.2 Escalation

Use the lowest sufficient mechanism: deterministic inspection/check, targeted reasoning, alternative decomposition, independent challenger, authoritative retrieval/proof/experiment, or owner decision. This is a menu with economical defaults, not a mandatory sequence. A factual dispute can require evidence immediately; an intent dispute can require owner adjudication immediately. Do not repeatedly ask more powerful models to resolve an architectural ambiguity or replace a deterministic test. A budget is not a mandate to spend it. Record consumed versus estimated resources and retain typed exhaustion outcomes.

### 13.3 Stagnation and oscillation

A canonical semantic frontier fingerprint excludes timestamps, random event IDs and cosmetic revisions but includes required obligations, effective meanings, unresolved rivals and relevant evidence. Detect recurring incompatible states and lack of substantive progress under the declared policy; avoid claiming this fingerprint detects all semantic equivalences. Repeated failure should trigger a higher-order investigation into the decomposition, predicate, dependencies, authority or mechanism. Do not alternate fixes endlessly. Configure finite action/retry/depth limits; if no more justified work is available, return a bounded handoff or blocker rather than force a conclusion.

## 14. Convergence and termination contract

Evaluate required axes separately: input integrity; coverage of declared universe; commission accounting; fulfillment; encounter/disposition coverage; currentness; support and independence grade; conflict closure; joint consistency/composition; decision authority; target-specific predicates. A complete record of rejected or deferred work does not satisfy a target that required that work. A residual is transferable only if it does not invalidate the current declared scope and has a successor contract with owner, required evidence, dependencies, acceptance criteria and failure handling. If the charter permits a design-only target, future implementation tests can be specified without being counted as passed.

| Outcome | Meaning |
|---|---|
| CONVERGED_AT_SCOPE | All required predicates at stated scope are justified and current |
| BOUNDED_HANDOFF | Useful frozen candidate or progress, remaining gap open |
| BLOCKED | Necessary evidence, capability, authority or prerequisite missing |
| BUDGET_STOP | Authorized execution bounds exhausted |
| STAGNATION | Declared progress rule not satisfied over bounded attempts |
| OSCILLATION | Repeated semantic frontier or incompatible recurring resolution |
| EMPTY_SCOPE | No applicable work found under declared search; independently assess target |
| INTEGRITY_FAILURE | Source, identity, revision or state cannot be trusted |

Use one primary stop and secondary causes plus axis-specific results (`PASS`, `FAIL`, `UNKNOWN`, `BLOCKED`, `NOT_APPLICABLE`, `NOT_RUN`), with supporting evidence. `EMPTY_SCOPE` denotes an empty scoped work window. An empty window is not automatic success. A candidate can be frozen with unknowns. No universal termination or correctness theorem is claimed.

## 15. Human and AI operating procedure

For a small task: formulate scope and target, apply five pillars, enumerate relevant evidence and alternatives, compare each contribution to the parent, evaluate, state the remaining gap. A compact inline hashkey table may suffice; if no hash capability is available, use explicit temporary IDs marked `UNHASHED` and require later deterministic minting. Never invent a digest. For a complex task: create durable registries and snapshots, use the cell catalogue, dispatch scoped workloads, reconcile and evaluate, maintain reverse dependencies, and produce a reproducible handoff. For a multi-worker task: freeze shared inputs, issue independent commissions, disclose source exposure, collect each output separately, interpolate and adjudicate. For a software task: independently enumerate intended and actual production behavior, freeze acceptance contracts before bounded changes, test the actual path, and widen qualification only as authorized. For research: preserve source limitations, alternative explanations, uncertainty, and distinguish conceptual inference from empirical verification.

At every pass ask: What is the target? What is the remaining gap? What can be inherited? What must be reopened? Which of the five operations did we perform? Which transformations and domains apply? What does each judgment actually certify? Who may make it effective? What is the next smallest sufficient work? If an answer is unavailable, record it as a residual.

## 16. Deliverable contract

Required semantic contents (consolidate physical files for small tasks): charter and source manifest; keyed inventory and revision table; typed relations and reverse lookup; activation ledger; contributions and encounter/disposition registry; evaluations and adjudications; candidate/effective view; convergence declaration; residuals and next commission; artifact manifest with full digests where tools permit. Retain prior immutable inputs or stable references with retrieval constraints. Do not include raw credentials. The `SKILL.md` and templates in this package are entry points, not replacements for these contents. Use the registry tooling to build and verify structural artifacts where Python is available. No tool or particular host is necessary to understand the methodology.

## 17. Non-goals and limitations

The algorithm does not solve every problem, prove arbitrary propositions, automatically discover every semantic dependency, guarantee independent model reasoning, establish exhaustive coverage of open domains, or guarantee order-independent convergence. It does not replace domain expertise or grant permission to act. The ten domains, taxonomy, escalation policy, key format and stop defaults can be refined with explicit versioned adjudication. The method's recursive self-application can reveal defects, but self-consistency is not external validation. The reference tooling validates registry mechanics, not inference quality, semantic equivalence, or a complete automated scheduler. A bounded review and adversarial catalogue accompany this specification; they do not establish universal correctness.
