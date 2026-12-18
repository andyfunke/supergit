# Triple Hecate
## Bidirectional cascading enumeration and reduction
Version 0.5.0 — mandatory admission and exhaustion

### 0. Invocation and hashkey activation

**Default to EXPAND. Run all three tiers in each selected mode.** Activate hashkeys first. CONTRACT (REDUCE) still requires explicit authorization. Run the five invariants in sequence. Expansion assesses all six inference layers and selects relevant operations. Reduction applies the authorized transformations under its preservation contract. Tier 3 always governs admission and exhaustion, including on prose. Record all three outcomes even when work is blocked.

Optional corpus profiles supply domain evidence inside the tiers. Pin the selected profile and distinguish deriving one from applying it. No profile can turn off a tier, silently supply new authority or replace a required judgment.


Use the installed **Supergit v1** skill or read its [canonical doctrine](https://github.com/andyfunke/supergit/blob/main/skills/supergit/references/doctrine.md) before each pass. Supergit governs identity, revisions, receipts, correspondence and invalidation. If unavailable, mark integrity incomplete and keep results provisional. Record activation, the parent snapshot, evidence locations and gaps. Apply this in both modes and on every restart.

### 1. Purpose
Triple Hecate governs bounded reasoning through two complementary modes: expansion establishes sufficiency; reduction establishes necessity relative to a declared preservation contract and permitted transformations. Neither implies the other. The modes share a keyed ledger, immutable receipts, dependency graph, and explicit convergence predicates. This is a methodology, not a guarantee of truth or global optimality.

Normative terms: MUST denotes a mandatory obligation; SHOULD denotes a default requiring justification to depart; MAY denotes a permissible operation.

#### 1.1 Proportionate application
The tiers are instruments, not quotas. Work is driven by the obligations of the problem, and rungs are used where they bite. Coverage is measured against those obligations, never against the number of rungs exercised.
- **Many-to-many.** The relation between rungs and work is not one-to-one. A single operation MAY discharge several rungs at once. A single rung MAY require many operations or repeated passes. For a given unit, most rungs will legitimately go unused.
- **Invariants.** The five invariants are mandatory and sequential. Each one processes the output of the one before it, on the same artifact (§3, E-T1). They are not five separate questions to pose and answer per unit.
- **Uniformity is a defect.** Uniform traversal, meaning every rung applied once to every unit, is evidence of proceduralism, not rigor. Investigate it as a probable activation defect.
- **Proportion.** Effort concentrates where uncertainty, consequence or contradiction is greatest. Elsewhere it is thin or absent, with a recorded reason where an omission could be mistaken for an oversight.

### 2. Admission charter
Before work, freeze an epoch charter with: problem statement; scope and exclusions; source manifest; parent snapshot (if any); correctness predicates and acceptance evidence; authority to accept changes; applicable domain constraints; permissible transformations; finite execution bounds; and stop policy. For reduction also declare preservation obligations and a comparable cost function or ordered cost vector. If no meaningful cost criterion exists, record BLOCKED for that reduction. Do not optimize a proxy without authority. Changes to the charter create a separately authorized epoch, not a silent relaxation of correctness.

Distinguish target, evidence, hypothesis, implementation and judgment. Unknowns remain unknown. A complete account of a missing obligation is not its fulfillment. The output may be prose, a proof, a research corpus, a design, software or another artifact.

#### 2.1 Build a profile for your corpus

A profile supplies replaceable domain checks. It does not define Tier 3. Keep the original keys when importing established categories.

1. **Bound the corpus.** Pin a source manifest, intended use, unit of analysis and acceptance criteria. Reserve representative edge cases for checking the profile.
2. **EXPAND with all three tiers.** Enumerate distinctions the corpus actually requires. Split compound claims into independently checkable facts. Group them into categories. Link each fact to a source span and record exceptions, conflicts and unknowns.
3. **Explicitly CONTRACT with all three tiers.** Minimize duplicate checks while preserving coverage, counterexamples and source links. Merge only when the same evidence would decide both checks in every relevant case. Retain aliases and reasons. If contraction was not requested, hand off the expanded draft here.
4. **Validate and version.** Test the matrix against held-out cases where available. Identify missing distinctions and record limitations. Freeze the profile key, revision, corpus snapshot, supported modes and coverage map. A changed corpus reopens affected rows.
5. **Apply a profile by name** when requested. Pin the selected revision and preserve the current contract.

A useful row contains a stable fact key, category, atomic claim, source reference, applicability condition, check and counterexample. Keep a claim's truth status separate from the fact that a source asserted it.

| Example category | Atomic observation | Evidence to inspect | Distinction to preserve |
|---|---|---|---|
| Manuscript layout | A line begins at the left margin. | Folio image and line coordinates | An indented line |
| Manuscript layout | A line begins a paragraph. | Paragraph marker or documented annotation | A wrapped line at the margin |

These two rows may coincide frequently. A single wrapped line shows why merging them can corrupt a later analysis. Replace the software matrix entirely for this corpus.

### 3. Expansion: three tiers

#### E-T1 — Five invariants (mandatory, sequential)
- Decomposition: identify obligations, units, interfaces and dependencies at the granularity required for evaluation.
- Enumeration: account for relevant alternatives, work items, predicates and unresolved obligations inside the boundary; justify exclusions.
- Recursion: reopen affected obligations when findings, assumptions, evidence or dependencies change; inherit unaffected accepted work.
- Demarcation: use the recursive findings to distinguish what falls inside the charter from exclusions and unresolved boundaries.
- Convergence: evaluate explicitly declared acceptance predicates, stop conditions and residuals. Activity and agreement are not convergence.

The invariants run in this order on one artifact, and each consumes what the previous produced:
1. Decomposition divides the artifact into obligations and dependencies.
2. Enumeration accounts for what that decomposition contains.
3. Recursion reapplies the sequence to the parts that changed or remain open.
4. Demarcation draws the boundary of the resulting claims under the charter.
5. Convergence evaluates the result within that boundary.

The output is one progressively processed artifact, not five answers. Invariants MUST NOT be posed, answered or reported as independent questions. Recursion re-enters the sequence for the affected parts only; it does not restart it for the whole.

All five apply, in sequence, at each activated layer. A single track is valid; independent runners are conditional, not mandatory.

#### E-T2 — Six inference layers
| Layer | Operation | Output |
|---|---|---|
| L0 Research | Acquire and enumerate relevant knowledge and evidence | Source-pinned findings and alternatives |
| L1 Logical inference | Derive consequences and operational obligations | Inferences, predicates, dependency edges |
| L2 Interpolation | Resolve relationships and intersections between independently derived findings | Encounters, incompatibilities, proposed compositions |
| L3 Evaluation | Assess validity, completeness and target correspondence | Evidence-backed evaluations and counterexamples |
| L4 Adjudication | Decide the disposition of each consequential contribution | Authorized rulings and residuals |
| L5 Synthesis | Compose accepted work and check joint consistency | Candidate snapshot and next gap |

Account for applicability of each layer; execute selectively. A layer can inherit current evidence or be excluded with justification. No consequential contribution may escape evaluation and disposition merely because no horizontal collision exists. Vertical comparison to the charter and parent is mandatory; horizontal comparison is conditional upon intersecting tracks or constraints. Layers are not a rigid waterfall: an event can reopen the relevant preceding work.

#### E-T3 — Mandatory admission and exhaustion

Use §4.1 to test additions and retained distinctions. The optional software profile below supplies examples only.

The ten software categories are Identity, Topology, Contracts, State, Authority, Persistence, Resources, Recoverability, Verification and Composition. Enumerate applicability of units, interfaces/dependencies, contracts, state, authority, persistence, resources, recoverability, verification and composition. Use the established software profile to supply concrete checks; freeze intended behavior before bounded changes; distinguish actual production behavior from intended behavior; verify the actual execution path. Five pillars × six layers × ten domains gives 300 possible addresses, not 300 compulsory calls. Retain the original profile's identifiers if imported. This overview does not supersede a more precise existing software profile.

### 4. Reduction: three tiers

#### R-T1 — Cascading reductive operations
**R1 Elimination:** remove a constituent without substantive compensating changes to the architecture. Evaluate counterfactual absence against the preservation contract and the declared cost. Include admissible groups of deletions where justified; do not assume individual removability implies joint removability.

**R2 Consolidation:** merge, subsume, abstract, substitute or reorganize constituents and their relationships to achieve a net reduction. New constituents may be introduced if the committed result is less costly. Reinvoke R1 for affected constituents.

**R3 Reconstruction:** separate the correctness contract from its embodiment; enumerate alternative architectures, construct justified candidates, apply R1/R2 to them and adjudicate against the same contract and cost. The parent architecture is not privileged beyond its demonstrated properties.

Escalate selectively when a lower order cannot address a relevant source of complexity and the next order is authorized and justified. An exhausted lower order does not automatically justify higher-order search. After acceptance, reopen affected lower-order opportunities. Intermediate candidates may increase cost inside a bounded exploration branch; accepted reductive commits MUST strictly improve the declared cost ordering and satisfy all required preservation predicates. Preserve the previous effective snapshot until acceptance. Where several costs conflict, use a predeclared ordering or owner decision; do not silently exchange one for another.

#### R-T2 — Five invariants (mandatory)
Decomposition identifies removable units and dependencies. Enumeration accounts for admissible transformations and their interactions. Recursion reexamines changed dependencies and new opportunities. Demarcation distinguishes admissible changes from protected content under the frozen preservation and cost criteria. Convergence establishes that no further justified reduction remains in the declared search window. They run in that order on the same candidate, each consuming the previous one’s output, as in E-T1. These govern R-T1 throughout, not as a subsequent pass.

#### R-T3 — Mandatory admission and exhaustion

Apply §4.1 to preserved behavior, joint transformations and strict cost improvement. A corpus profile is optional.
The domain supplies preservation predicates, evaluation oracles, transformation permissions, cost units, escalation economics and evidence thresholds. The universal specification supplies no particular domain profile. If the domain is unspecified, only explicitly authorized general-purpose transformations with adequate evaluation may be accepted; otherwise return a blocker or bounded proposal.

#### 4.1 Tier 3 in both modes

Apply all six judgments to the declared artifact and its consequential units. At entry, identify which promises authorize the work. During transformation call out missing or contradictory meaning. At exit, accept only supported claims on the current artifact. The same six judgments apply throughout. Work timing, receipt status and exhaustion accounting cannot substitute for them.

#### Six judgments on one claim

Apply these separately to each consequential node and join at the same scope and compatible revisions. Use the original br keys below for lookup. The table adapts Bidirectional Recursion 02. Record the current rule revision separately. Each operator carries the same standalone contract.

| Gate and stable address | Required examination and retained evidence |
|---|---|
| G1 Necessity `br:3f75f9349022ce46d819` | Name the parent obligation, intended distinction, owner and what removal or substitution breaks. Challenge an unnecessary restriction. Apply the nullity rule below. |
| G2 Sufficiency `br:463521cb518d93d72098` | State assumptions. Demonstrate a reachable positive at the real consumer, expected and observed effects, forbidden effects and coverage. Always refusing fails. Universal claims require proof or exhaustive coverage. |
| G3 Discrimination `br:8cbdc4daf50098f03671` | Hold the easy proxy fixed while changing a decisive premise. Also change an irrelevant detail. Record the first divergence and require the correct effect in each direction. Check sibling assumptions. A crash for an unrelated reason cannot count. |
| G4 Composition `br:450701c74fdb1232d2aa` | Exercise producer and consumer together. Check actual identity, scope, revision, order, multiplicity, authority and effects. Try to pass local checks while violating the joint promise. Record what crossed and what was consumed. A leaf still has a caller or observable root. |
| G5 Reconstruction `br:6984bae22c6fcf5f0b5d` | Start with the observed effect. Recover parent, scope, original supporting and opposed inputs, rule, excluded alternatives and state change. Independently replay the decisive step. Remove or swap an indispensable premise. A label, hash or count cannot stand in for that premise. |
| G6 Closure `br:b339c86d355dc29e4b52` | Follow changed facts and watched absences through shared readers and rejected alternatives. Recheck affected results and an unaffected control. Compare incremental and fresh evaluation when possible. Repeat unchanged without duplicate effects. Account for residuals and exhaustion. |

**Exactly five gate states.** Initialize a genuinely untouched obligation at OPEN. After examination, use PASS for established fulfillment, FAIL for a demonstrated violation, or MISSING_EVIDENCE when a determination lacks required support. A decisive violation takes precedence over unrelated missing evidence. If the obligation itself requires delivery of a record and its omission is proved, that delivery fails even if the underlying factual claim lacks evidence. Use STALE when a previously examined judgment has lost currency through a material change. Preserve its history and reexamine before use. A fresh examination replaces STALE with a supported determination. OPEN never means pending repair, ambiguity after examination or a lost receipt. Missing ledger entries block admission until recovered or examined. Do not infer an untouched history.

Retain gate key and revision, node and parent revisions, bounded claim, actor, actual observation locator and byte receipt, comparison, verdict, residual and next action. Label self-challenge. A shared observation can support separate inferences but counts once for independence. Applicability, blocking, authority, execution and disposition are separate axes. Require six current PASS judgments per admitted claim and current support for every required dependency. No averaging or default passes. A partial commission may close only its declared deliverable. For test-only work judge the suite and keep the product separate. An unchanged dependency may inherit an observation only when its exact premise and consumer remain current. Grade the judgment independently. A changed premise invalidates prior FAIL and MISSING_EVIDENCE judgments as well as PASS.

**Nullity.** Across the authorized scope, test whether removing a proposition changes any permissible interpretation, observable behavior, constraint, provenance obligation or dependent judgment. Require a removal witness or a sound equivalence argument including interactions and negative dependencies. A tautology without a separate use fails G1 for retention. Triple Hecate records NULLIFIED as a disposition, preserves a tombstone, original bytes, justification and replacement links if any, and reopens readers. Trismegistus returns the witness to the responsible specification owner. Within standalone work use the same rule only under actual change authority. Protect the root intent. A false, vague, unsupported, disputed, forbidden or currently unreachable claim is not thereby null. Consolidate duplicates under a surviving representative. Never delete all interchangeable supports on separate removal proofs. Judge the revised artifact and the removal separately from the failed retention claim.

**Continuous nullification.** In expansion and contraction, test each proposed addition and retained proposition for a distinct contribution. Compare the authorized artifact with and without it, alone and alongside other proposed removals. Preserve safety constraints, exceptions, scope boundaries, provenance and deliberate repetition with an independent use. A restriction that changes behavior but lacks authority is an unsupported restriction to reject or escalate, not an empty proposition. A vague promise may require clarification. When nullity is established, remove the proposition from the effective candidate, preserve the former revision and reason under its key, recheck dependent and formerly excluded alternatives, then verify the revised whole. An audit-only commission records proposed removals without editing the source. This is mandatory even during expansion. Wider redesign or cost optimization still requires contraction authority.

**Exhaustion.** Reconcile expected and observed identities in both directions, including duplicates, missing items, exclusions and their proofs, unexamined alternatives, skipped or blocked work and stale joins. Recheck affected consumers until a complete pass changes no material obligation, result or dependency. A fully executed inventory can still contain failures. A bounded claim must name its domain and unproved remainder. A time limit, repeated bad state or empty queue alone cannot establish closure. Keep execution status and gate verdicts separate.

**Testgen boundary.** Trismegistus generates and freezes tests from intended behavior before candidate construction. Triple Hecate examines the proposed tests, their parent coverage, legal and adverse controls and subsequent evidence. It returns defects to Testgen. When operating alone, assess supplied evidence and identify missing observations. Do not require software tests for a prose commission. Do not create an implementation mandate or claim test readiness from design notes. A retrospective audit cannot earn test-first provenance.
### 5. Shared execution protocol
1. Verify §0 activation, admit the charter and freeze a parent snapshot. Verify the source and registry digests.
2. Enumerate the remaining gap: unmet expansion obligations or admissible reduction opportunities. Record scope and coverage, including excluded/inherited/deferred/blocked work.
3. Mint keyed commissions specifying reads, expected outputs, acceptance predicates, budget and runner exposure. Dispatch independent runners only when warranted; disclose shared sources and previous results.
4. Capture each submission as an immutable receipt BEFORE synthesis, editing, deduplication or normalization. Hash source bytes and record acquisition metadata. Register consequential claims and relationships separately from raw receipts.
5. Compare contributions vertically against the parent/contract and horizontally where their scopes intersect. Enumerate encounters; a singleton contribution receives an explicit vertical disposition even without a rival.
6. Evaluate candidates with the appropriate evidence/oracle. Capture evaluation and execution receipts including failures. Resolve collisions using the lowest sufficient mechanism: inspection, targeted reasoning, alternative decomposition, independent challenger, authoritative evidence or owner decision.
7. Adjudicate each contribution, preserving original receipts and exact revision references. Build a candidate snapshot with a correspondence map; verify all acceptance gates before making it effective.
8. Traverse reverse dependencies and negative search watches; reopen invalidated judgments. Recheck joint composition. Repeat only on the remaining justified gap, within bounds.
9. Declare the stop and freeze the handoff with manifests, residuals and next smallest sufficient commission.

The modes may alternate only as authorized in §0. Expansion may create redundancy; reduction may reveal a previously unknown obligation. A reduction that exposes a missing required predicate cannot be committed as successful reduction. If expansion is authorized, return to it. Otherwise report the gap and propose an expansion pass. A deficient contract requires a separately authorized epoch. Maintain distinct candidate and effective states. Do not allow either mode to redefine its own acceptance criteria.

### 6. Supergit integration

Use the installed **Supergit v1** skill or read its [canonical doctrine](https://github.com/andyfunke/supergit/blob/main/skills/supergit/references/doctrine.md) before each pass. Supergit governs identity, revisions, receipts, correspondence and invalidation. If unavailable, mark integrity incomplete and keep results provisional.

Apply the registry requirements to each commission, attempt, ruling and residual. For reduction, preserve the disposition of every removed constituent and test coverage against the original obligations. For expansion, trace every added claim back to evidence or explicit inference. The legacy ECTA text records historical conventions. Use Supergit for current registry operations.

#### Worked lookup across two passes

This is a slice of a ledger. Each reference below is a literal key followed by `@` and its full revision digest. Search for `demo:a3496f998d659bf8fd3e` to recover the rule and both relationships, even after the section title changes.

**Table of contents · snapshot S2**

| Subject | Selected revision |
|---|---|
| Expiry rule | `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` |
| Policy receipt | `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2` |
| Owner case | `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` |

**Nodes**

Each line below a reference is the exact canonical JSON payload, without a trailing newline. Mint each key with namespace `demo` and the indicated kind and slug.

- `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` · `obligation export/expired`

  `{"rule":"Reject expired links even for owners."}`
- `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2` · `receipt export/policy`

  `{"byte_length":37,"receipt_sha256":"08eef16c2b44d649ae8ed8f6e337b65c18222b0c9d475736698f93c40762a881"}`
- `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` · `test export/expired`

  `{"expected":"reject","expired":true,"owner":true}`

**Receipt and relation index**

- S1 · `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` extracted from `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2`, bytes [0, 37). Raw UTF-8 capture, no newline, is `Reject expired links even for owners.`
- S2 · `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` exercises `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308`. The test defines an expected result. Execution evidence would require its own receipt.

The first pass extracted the rule. The second lowered it to a test. A later proposal to merge all expiry tests into one non-owner case loses the only check for an owner exemption. Follow the test back to the rule and the original receipt before accepting that merge. Retain the rejected proposal and the uncovered case so the next pass knows what a cheaper replacement must demonstrate.

For software patches, apply the Supergit approval contract before generating candidates. Freeze the parent, writable spans, original obligations, behavioral tests, allowed permutations and substitutions, ranking rule and budget. Keep protected regions read-only. A completed epoch requires the approved passing receipt and the exact tested object literal. Commit only approved paths once on the current branch and verify both directions. Keep failed or incomplete work open. Do not push without separate authorization.

For an expansion or reduction, the acceptance unit is the literal successor and its approved receipt. Retain its relations to all surviving and removed obligations. Permute independent units and interpolate within declared domains. Evaluate hard preservation and composition constraints before scoring. A favorable score cannot excuse a lost exception. A bounded search reports the portion explored. For prose-only work preserve the pair in the ledger without making a Git commit.

### 7. Accounting and acceptance gates
Applicability: ACTIVATE, INHERIT, EXCLUDE, BLOCKED, DEFER. Execution status: NOT_RUN, RUNNING, COMPLETE, FAILED, INTERRUPTED. Contribution disposition: INCORPORATED, SUBSUMED, COMPOSED, SUPERSEDED, NULLIFIED, REJECTED, NOT_APPLICABLE, DEFERRED, BLOCKED. Do not substitute one status axis for another. Gate judgments use only the five states in §4.1.

**Lookup gate.** For every in-scope index entry, resolve exactly one selected record for its key and revision in that view. Recompute its digest. Follow required receipt links to verified captures and check that reverse lookup recovers the same subject revisions. Check affected obligations against source spans and prior counterexamples. A mismatched revision, ambiguous selection or broken required link blocks promotion. Retain the last verified snapshot and report the offending references. A passing lookup alone cannot certify semantic fidelity.

Before an effective commit, verify: all relevant receipts are present or explicitly missing; digests recompute; revision references resolve; source spans match captured artifacts; each commission and contribution is accounted for; all required obligations have current support and effective correspondence; no unresolved invalidating contradiction; adjudication authority is valid; joint composition meets target. Reductive commits additionally verify strict cost improvement and preservation. Missing necessary evidence blocks acceptance, even when the ledger is complete.

### 8. Reference pseudocode
```
ledger = open_named_parent_or_initialize_fresh(charter)
capture_inputs_before_interpretation(ledger, sources)
record_activation_and_verify_inherited_index(ledger)
plan = resolve_modes_with_all_three_tiers(charter, default='EXPAND')
parent = admit_and_freeze(charter, sources, ledger, plan)
# Run the loop for each authorized mode in order, with its selected profile only.
while budget_allows():
    gap = current_gap_including_unexamined_retained_claims(parent, mode, charter)
    evaluate_necessity_and_preserve_nullity_witnesses(gap, parent)
    if no_justified_work(gap): break
    commissions = enumerate_and_register(gap, parent)
    receipts = capture_before_interpretation(execute(commissions))
    claims = register_and_crosswalk(receipts, commissions)
    encounters = compare_to_parent_and_intersections(claims, parent)
    candidates = evaluate_and_adjudicate(encounters, charter)
    for candidate in authorized_order(candidates):
        invalidate_affected_dependencies(candidate)
        nullify_proved_empty_propositions_and_reopen_readers(candidate)
        reevaluate_currentness_and_composition(candidate)
        index_candidate_and_receipt_links(ledger, candidate)
        if six_current_passes(candidate) and lookup_gate_passes(ledger, candidate) and all_commit_gates_pass(candidate, mode, charter):
            if is_software_patch(candidate):
                require_approved_passing_receipt_for_exact_literal(candidate)
                commit_only_authorized_paths_and_verify_reverse_lookup(candidate)
            parent = freeze_effective_snapshot(candidate)
        else:
            retain_candidate_and_disposition(candidate)
    if stagnation_or_oscillation(): break
convergence_axes = assess_exhaustion_and_record_all_six_judgments_even_on_stop(parent, ledger)
return freeze_handoff(parent, ledger, residuals, convergence_axes, stop_reason)
```
This describes obligations, not a mandatory sequential scheduler. Parallel branches must be reconciled against a current common parent before commit; otherwise rebase and re-evaluate. Invalidation in an unaccepted branch does not mutate the effective parent.

### 9. Convergence and terminal control
Expansion: all required obligations are adjudicated, fulfilled and current at the declared scope. Reduction: preservation passes and no additional admissible improvement has been identified under the declared search coverage. Combined convergence requires both, and does not claim global optimality. A finite budget alone does not establish irreducibility. Record coverage and unexamined opportunities. Distinguish CONVERGED_AT_SCOPE, BOUNDED_HANDOFF, BLOCKED, BUDGET_STOP, STAGNATION, OSCILLATION, EMPTY_SCOPE, INTEGRITY_FAILURE. Use only §4.1 states for gate judgments. An empty work window is not automatic success.

Use finite action/retry/depth bounds. A semantic frontier fingerprint excludes cosmetic revisions and timestamps, but includes effective meanings, required obligations, unresolved rivals and relevant evidence. Detect recurring incompatible states and lack of meaningful progress; a fingerprint is not a complete semantic equivalence detector. Escalate only with a justified new mechanism, not repetition. Stop rather than manufacture closure.

### 10. Worked example (domain-neutral)
A contract requires propositions P and Q with traceable support. The parent artifact contains sections A, B and C; A supports P, B independently supports P, C supports Q. Each section and proposition has a stable key and pinned revision. R1 proposes removing B. Capture the candidate, evaluate whether A supplies the required support (including independence if required), and measure the declared cost. If B provides required independent corroboration, reject removal. Otherwise accept only after mapping P to A, Q to C, tombstoning B, preserving its source receipt, and reopening judgments that read B. Removing A and B together fails. R2 might combine A and C while preserving both propositions. R3 might reconstruct the artifact using a different organization. If Q is discovered to lack adequate support, expansion must address it; shortening the artifact cannot resolve that gap. No illustrative digest is presented as a real computed value.

### 11. Deliverable contract
The primary output is the requested artifact in the form its reader requires. Alongside it, every run returns the activation record, keyed table of contents, lookup results, charter, source manifest, registry and receipt references, activation accounting, typed relations and reverse lookup, correspondence/disposition ledger, evaluation evidence, effective and candidate manifests, convergence axes, residuals and next commission. Small runs can consolidate these in one table/file placed after the artifact; complex runs should use durable machine-readable stores. Never include raw credentials. A human or AI can operate the methodology; no model, provider or programming language is required.

#### 11.1 Output discipline
The invariants, layers, operations and domains are obligations on the reasoning, not the outline of the deliverable.
- **Shape.** The artifact MUST NOT be structured as per-invariant, per-layer or per-domain headings or slots unless the deliverable is itself about this methodology. The ledger MUST NOT be interleaved with the artifact.
- **Activation.** Activation MUST be sparse and justified. A cell is activated only if it changes what is written or decided; otherwise record EXCLUDE with a reason. An activation in which every cell is ACTIVATE is presumptively defective and MUST be redone before writing.
- **Swap test.** An entry that would read equally well under a different invariant, layer or domain label is filler. Remove it, or move it to the one place it belongs.
- **Templates.** Questions or prompts produced by substituting a noun into a fixed template are not enumeration.
- **Sentences.** An operation that cannot be stated as a sentence with a subject and a consequence has not been performed. Slash-delimited tuples do not discharge a cell.
- **Names.** Imported identifiers and domain names MUST be used verbatim (Topology, Recoverability). A renamed domain is identity drift.
- **Keys and links.** Keys, digests, rulings and receipt links MUST NOT appear unless they were computed or verified.
- **Caveats.** State each limitation once, where it applies.

### 11.2 Interoperate with Trismegistus

Pass the intended behavior, keyed premises, relevant evidence and unresolved distinctions to Trismegistus for Testgen or further lowering. Import the frozen suite or smallest failing observation under its original key. Repair the responsible specification unit within authority, re-evaluate the six judgments and return the revision to affected consumers. Keep independent reviewers blind to builder conclusions until reconstruction. Both operators remain standalone.

### 12. Provenance and unresolved design decisions
Expansion architecture and identity/revision conventions inherit the earlier Enumerative Cascading Tier Algorithm (especially sections 7, 13–16) and the established Triple Hecate discussion. Reduction architecture follows the author's correction: all three reductive orders in Tier 1; five invariants in Tier 2; the former domain-specific Tier 3 was superseded by mandatory admission and exhaustion. Mandatory raw receipt capture, explicit cross-mode correspondence, commit gates and cost comparison formalize the combined design and are proposed additions, not claims of verbatim recovery of an earlier receipt specification. The precise software profile catalogue should be imported from its existing authoritative artifact when needed; no new reductive domain profile is invented. This document is a usable proposed specification, not a verified implementation or proof of convergence. Version 0.2.1 adds §11.1 after an observed failure in which a run rendered every invariant, layer and domain as a filled slot in the deliverable: 168 of 168 cells activated, templated prompts, slash-tuples, renamed domains and method scaffolding in a product specification. Version 0.2.2 adds §1.1: the same failure also had an execution cause, namely treating each rung of each tier as a one-to-one obligation. Version 0.2.3 makes the order of the five invariants normative. They form a sequential pipeline on one artifact, each consuming the previous output (E-T1). This supersedes the earlier statements that their prose order is not a runtime sequence (three-tier doctrine §1; ECTA §4), which had let runs pose each invariant as an independent question. Those statements remain in their historical records and no longer govern. Its own next adjudication should test receipt loss, ambiguous identity, merged claims, stale judgments, jointly unsafe deletion, cost tradeoffs, unauthorized charter mutation and premature convergence.


Version 0.2.4 makes hashkey activation explicit at entry, resumption and handoff. It adds a round-trip lookup gate and an example of evidence preserved across lowering and reduction. The identity scheme is unchanged.

Version 0.3.0 introduced corpus customization. Version 0.3.1 supersedes its optional Tier 3. Profiles remain optional. The six gate addresses follow Bidirectional Recursion 02. On migration distinguish untouched OPEN from examined MISSING_EVIDENCE using original receipts. Preserve historical records.
