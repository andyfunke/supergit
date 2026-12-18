# Three-tier enumerative inference framework

Standalone extract of the original three-tier doctrine. The five pillars are mandatory; higher tiers are selectively activated. The ten-domain computational profile is provisional and domain-specific, not a universal requirement. Original conceptual hashkeys are retained. This extract removes instance-specific references and does not introduce new mechanisms.

## 1. Tier 1 — invariant reasoning operations `th:0357a54a2d956dc9d373`

These five pillars are mandatory at the scope activated for a task. They are operations, not optional review labels. A pillar may return a justified non-applicability finding for a particular sub-obligation, but the pillar itself must be applied; do not skip it. Their ordering in prose is not a prescribed runtime sequence; they interact recursively.

### 1.1 Decomposition `th:b9a6550e2baee5556cc3`

Separate compound intent, problem, claim or operation into independently accountable units. Demarcate meaningful decision, observable I/O, permission, failure and acceptance boundaries. Do not split merely to increase node counts. Preserve the parent obligation and relationships. A decomposition is valid only if its children and retained parent constraints jointly preserve the source obligations; finer granularity can introduce regression. Record dropped clauses, substitutions and missing constraints. For software, decomposition yields modularity, containment and composability, not necessarily one function per clause.

### 1.2 Enumeration `th:eefa51622e34f7bf84d5`

Enumerate the declared universe of entities, alternatives, dependencies, assumptions, inputs, outputs, failures, predicates, and unknowns. Establish an explicit coverage rule, membership conditions, and evidence of traversal. Distinguish exhaustively enumerated bounded sets from sampled/open-ended domains. Record missing and inapplicable entities; never equate a count of generated items with semantic completeness. For software this yields registries, indexes, traversal, topology and state coverage.

### 1.3 Recursion `th:a22ae639179aeaaa62cc`

Reapply the operations to descendants, revisions, evaluations and adjudications. When a claim or predicate changes, identify and invalidate its dependent judgments, then re-evaluate within the affected scope. Use a typed dependency graph and reverse index, not indiscriminate global regeneration. Define recursion depth, work budget, visited/version identity, permitted back edges and stop/escalation conditions. Preserve unaffected work. For software this yields regression, recovery, dependency propagation, and bounded fixed-point attempts; no general fixed-point existence or termination proof is asserted.

### 1.4 Demarcation `th:a0ce6132aade28cbb511`

Establish identity, scope, ownership, version, type, authority, provenance, and separation of concerns. Hash-address each consequential entity so it can be retrieved and independently revised. Distinguish source text, inferred propositions, evidence, tests, verdicts, amendments and effective views. Distinguish proposals from approvals, data from evidence, and structural fidelity from semantic correctness. For software this yields types, interfaces, namespaces, access boundaries and immutability policies.

### 1.5 Convergence `th:30da4fd0164d65cacaa3`

Declare target-specific acceptance predicates before claiming success. Track independent axes, including coverage, consistency, composition, factual support, design entry/exit, execution eligibility and empirical validity as applicable. A passing local predicate does not establish system-level convergence. Separate actual satisfaction from budget termination, blocked evidence, deferred execution, stagnation, heuristic saturation, certified bounded exhaustion and unknown status. Explicitly representing unresolved obligations allows a bounded handoff; it does not prove those obligations satisfied.

## 2. Tier 2 — six-layer inference hierarchy `th:7a2fdca27516798af330`

Tier 2 determines the object and transformation of inference. At each activated layer apply all five pillars. Full activation yields 30 layer–pillar intersections. The hierarchy is a versioned inference graph with a default forward path, not a strictly linear one-way pipeline. Later discoveries may invalidate earlier claims. Each layer produces addressable artifacts that can themselves become inputs to the hierarchy. A task may be scoped to a smaller transformation when warranted.

### 2.1 L0 Research `th:1cef9336bcae577de14f`

Enumerate knowledge, candidate mechanisms and source constraints. For a self-referential task, the research object is the preceding proposal itself. Preserve provenance and distinguish observed facts, user directives, model proposals, analogies and assumptions. Exit: explicit input baseline, source inventory, scope and knowledge gaps.

### 2.2 L1 Logical inference `th:432c3ef3ed3e8dfa4bc7`

Derive operational obligations from research. Map source clauses to predicates, input/output requirements, candidate operations, alternatives and dependencies. Expose prohibitions, implicit assumptions and terminal branches. Exit: traceable candidate logical contract inventory, with omissions/ambiguities registered.

### 2.3 L2 Interpolation `th:5fc9a27c77cfdc397a1b`

Resolve collisions between independent logical enumerations. Align entities using stable anchors; distinguish exact duplicate content, conditional equivalence, complementarity, competing mechanisms, incompatibility and unrelated/unique contributions. Keep source variants and provenance. Interpolation can produce a proposed merge without asserting substantive validity. Exit: explicit dispositions and unresolved conflicts, no silent information loss.

### 2.4 L3 Evaluation `th:a31f44594d5e5f21e896`

Judge validity and completeness of interpolated logic using scoped predicates and evidence. Separate structural, logical, empirical and authority tests. Identify missing predicates and proxy metrics, not just failed instances. Independent inference is not guaranteed by multiple runs of the same lineage. Exit: attributable verdicts with predicate, evidence, scope, failure cause and correction proposal. Do not claim execution tests occurred if they did not.

### 2.5 L4 Adjudication `th:bdb938329ff090db8069`

Judge the evaluation's predicates, evidence and verdicts. Compare counterjudgments, check authority, resolve what can be justified, and retain what cannot. A defective parent predicate can invalidate many verdicts at once: predicate-level healing. Revisions may require new research or owner decisions. Exit: accepted/amended/rejected/deferred/blocked rulings with reasons, affected dependencies and bounded regression obligations.

### 2.6 L5 Synthesis `th:d7a8664cb244ff53fbe8`

Promote adjudicated findings into an effective governing specification. Do not promote unresolved findings as certified. Preserve original material, exact provenance and historical verdicts, add effective overlays and explicit supersession mappings. Compose the accepted parts, validate joint invariants, and issue a scoped handoff. Exit: declared convergence status, residual register, next target and artifact manifest.

## 3. Tier 3 — domain-specific macro-enforcement profile `th:86752cd4b5a14f39a26d`

Tier 3 specializes the generic engine. For software, the objective is to prevent globally incoherent but locally competent implementations. Do not re-teach basic syntax, variable naming or routine framework usage; enforce macro invariants such as hashkey demarcation, typed producer closure, and authority boundaries. The ten-domain candidate profile is not proven exhaustive or irreducible. Alternative profiles may be developed for mathematical or historical research. It is a derived specialization, not necessarily an independent primitive of the theory.

### 3.1 Identity `th:7cf53f6d0ccec5086c86`

Stable identities for consequential entities, immutable revision digests and explicit aliases. Check uniqueness, reference resolution, revision lineage, and identity collision handling. Distinguish identifier equality, content equality and semantic equivalence. Hash tables and indexes implement identity and enumeration jointly.

### 3.2 Topology `th:20dd580aae15ee18c98c`

Typed, directed relationships and scoped dependencies. Every required input binds to a compatible authorized producer or declared external source; merely having one incoming edge is insufficient. Separate hard prerequisites, optional relations, references, feedback, test edges and dynamic edges. Detect cycles at the appropriate phase and scope; independently acyclic projections can conflict when composed.

### 3.3 Contracts `th:edd8d702d7be854cb54c`

At meaningful observable/executable boundaries define input/output/parameter types, preconditions, postconditions, assumptions, permitted side effects, failure paths and acceptance predicates. Preserve hierarchical contracts and inherited obligations. Choose child granularity by independent testability, mutation, fault isolation or authority—not by counting prose steps. Item identity is not a requirement for monolithic scheduling.

### 3.4 State `th:1230bf3b135bc2d67dcb`

Enumerate entity lifecycles, legal transitions, terminal outcomes and prerequisites. Distinguish proposed, accepted, superseded, rejected, invalidated, blocked, deferred and other scoped states. An empty local obligation list cannot waive inherited obligations. Make repeated events idempotent where required; distinguish event history from effective state.

### 3.5 Authority `th:a8653f9d419cdff417d5`

Specify who may propose, verify, adjudicate, approve, revise, execute and publish. External search and model output are candidate evidence, not decision authorities. Source permissions, holdout isolation, write capabilities and owner decisions must be explicit. Parent revisions require declared authority; a runner cannot silently rewrite its own governing contract.

### 3.6 Persistence `th:fc61cb87311acc25fe6a`

Record durable artifacts, versions, content hashes, provenance and retention policies. Preserve source and historical verdicts, allow reproducible effective views, and verify referential integrity. Prevent silent mutation of accepted records. Keep rejected and deferred findings recoverable. Distinguish immutable archival records from mutable operational caches.

### 3.7 Resources `th:13114e10183aea1b55d4`

Declare compute, time, token/context, concurrency, retrieval and escalation budgets. Dense generation is permitted when economically justified; do not confuse feasibility with demonstrated economics. Bound recursion and give exhaustion a typed status. Record actual consumption separately from estimates. Control side effects and resource contention, not only inference cost.

### 3.8 Recoverability `th:17428b80e72afec62ba0`

Contain faults within demarcated units. Support checkpoint/resume, retry policies, versioned rollback or supersession, partial-output preservation and safe failure. Failed admission must not corrupt the accepted architecture. Invalidation should reopen affected descendants without discarding unaffected work. Recovery itself has acceptance and escalation criteria.

### 3.9 Verification `th:3a105bd4ea4b544f6422`

Prefer deterministic checks, proofs and reproducible experiments where applicable; use attributable judgments where not. State test assumptions, domain, oracle, thresholds, uncertainty, falsifiers and failure actions. Model agreement is not proof. Small-space tests can falsify a universal pruning bound but generally cannot prove it. Separate instrument qualification, scientific fit, identifiability and attribution. Do not require successful qualification before authorizing the isolated qualification run.

### 3.10 Composition `th:3ea114c3566dc3d1f245`

Test compatibility of independently accepted contributions, interfaces, authority boundaries, states and inherited invariants. Joint acceptance is not implied by component acceptance. Ensure every contribution receives architectural placement or an explicit non-admission disposition. Re-evaluate composition on revisions, including parent-level obligations. Cross-component and global constraints must survive decomposition.

## 4. Selective activation

### 4.1 Tier selection `th:493e71d839eee14472ed`

T1 is mandatory for every task. T2 adds the hierarchy when transformations, competing interpretations or a substantial specification warrant it. T3 adds relevant macro-enforcements when the workload concerns a computational system or another domain with a declared profile. Record the reason for activating or narrowing a tier. Selectivity never permits skipping a pillar. At each activated hierarchy layer all five pillars apply. In a selected computational domain, evaluate applicable intersections and record scoped exclusions rather than quietly dropping work.

### 4.2 Dense versus sparse execution `th:2328d2de26dbd3412273`

Five pillars × six layers × ten domains yields 300 possible cells for the candidate full computational profile. Full activation may deliberately run all 300, with multiple independent runners per cell; this is an available strategy, not a mandatory fixed cost for every task. Adaptive tier selection determines scope; exhaustive enumeration determines coverage within that scope. Dense generation and sparse/delta reconciliation are compatible. Enumerate the planned cells, execution instances, dependencies and dispositions. Do not claim 300 independent inferences from a 30-row summary. Respect inference dependencies and required input versions.

## 5. Hashkey discipline

### Identity discipline `th:c638be5b6e1b7990593e`

Each heading with a `th:` key is a stable conceptual node. Its identity is derived from a stable slug, not paragraph position or mutable body content. Full text digests identify revisions separately. Preserve previous keys; split by retaining the parent and minting children, merge by explicit aliases, retire by tombstone. A hash match is not evidence of semantic correctness. Use typed edges, reverse lookup, and explicit provenance; never infer a hard producer dependency from a citation alone. Registry key scheme: `th:` + first 20 hex characters of SHA-256(`three-tier|` + stable slug). New candidate namespaces must not silently reuse historical namespaces for different concepts.
