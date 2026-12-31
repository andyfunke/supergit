---
name: triple-hecate
license: CC-BY-4.0
description: Use for Triple Hecate, Hecate or ECTA, standalone non-sieved Recompose, expansion, reduction and corpus profiles. Run all three tiers for expansion or authorized reduction. Check six judgments, nullify empty propositions with evidence and verify exhaustion.
---

# Triple Hecate (v0.5.0)

## Standalone operation

**Dispatch before activation.** “Hecate, recompose”, “Hecate recompose”, “Triple Hecate RECOMPOSE” and an explicit request to run Recompose within Hecate invoke the standalone operation below. Match intent regardless of punctuation or case. Quoted examples, discussion of the operation and ordinary composition checks inside a mode do not invoke it.

**RECOMPOSE — standalone, non-sieved.** Take the designated material as the working set. Demarcate by feature. Rebuild it as one coherent, self-contained artifact for its intended recipient, as if they must use it in one shot without the originating conversation. Begin with the intended finished result, locate context by relationships and trace forward from the available material and backward from that result. Put each part where it is consumed. Rehearse the whole as you assemble it. When a join fails, look within the supplied material for the missing relationship.

Preserve every substantive contribution, alternative, qualification and source distinction. Group repetition without losing meaning. Retain incompatible accounts side by side unless the supplied evidence resolves them. Expose material gaps where they matter. Never invent a resolution, discard a minority position or promote a proposal into a fact. Keep the user's requested form and voice. For a handoff, make prerequisites, dependencies, recipients and remaining decisions intelligible. For other forms, let the intended artifact determine its shape.

Return the recomposed artifact directly. Stop there. No default expansion, Cartesian enumeration, reduction, ranking, sieve, nullification, hashkey activation, admission tiers, ledger, receipts or convergence certification apply to this operation. It grants no authority to edit, publish or execute anything beyond the user's commission.

If the user explicitly chains operations, honor their order. Run the normal protocol only for each separately requested governed pass, with its existing authorization requirements. A gap found during Recompose never triggers another pass by itself. Plain Hecate still defaults to EXPAND. All remaining protocol requirements in this document apply to the two governed modes only.

## Governed modes

**Default to EXPAND. Run all three tiers in each selected mode.** Activate hashkeys first. CONTRACT (REDUCE) still requires explicit authorization. Run the five invariants in sequence. Expansion assesses all six inference layers and selects relevant operations. Reduction applies the authorized transformations under its preservation contract. Tier 3 always governs admission and exhaustion, including on prose. Record all three outcomes even when work is blocked.

Optional corpus profiles supply domain evidence inside the tiers. Pin the selected profile and distinguish deriving one from applying it. No profile can turn off a tier, silently supply new authority or replace a required judgment.

## Inside a build constellation

When Horus runs a build, this section overrides the defaults above. Hecate is called only in Testgen: one capped enumeration for each feature, and one for the root tests, to list the cases those tests must cover. Do not reduce, repeat, converge or judge that list. Do not call Hecate in build, healing or any other step that acts on one fixed thing.

## First action on every invocation (§0)

Before each pass, read [Supergit 1.3.0](SUPERGIT.md) and use its bundled doctrine and scripts relative to this directory. Supergit governs identity, revisions, receipts, correspondence and invalidation. If unavailable, mark integrity incomplete and keep results provisional. Record activation, the parent snapshot, evidence locations and gaps. Apply this in both modes and on every restart.

> And we fairies, that do run
> By the triple Hecate's team …
> (*A Midsummer Night's Dream*, V.i)

The method has two modes, and they share one ledger:

- **Expansion establishes sufficiency.** Is everything required present, supported and current?
- **Reduction establishes necessity.** Can anything be removed, merged or rebuilt more cheaply without breaking the preservation contract?

Neither mode implies the other. Expansion can create redundancy. Reduction can expose an obligation nobody knew about, and then it must report the gap. Execute expansion only if authorized.

Triple Hecate is a method. It does not guarantee truth or global optimality.

## Reference files

Always apply §§0 and 6. Load other sections as needed. Section numbers (§) refer to the file named in each item.

- `references/triple_hecate.md` is the **governing specification**. Where it conflicts with anything else, it wins.
  - §1.1 proportionate application
  - §2 charter
  - §3 expansion tiers
  - §4 reduction tiers
  - §5 shared protocol
  - §6 hashkeys, receipts and correspondence
  - §7 status axes and commit gates
  - §9 convergence
  - §10 worked example
  - §11 deliverable and §11.1 output discipline
- `references/legacy/ecta-spec.md` is the earlier ECTA specification. Consult §§13–16 for the control loop and termination. Supergit supersedes §7 for current identities. Consult it for detail that v0.2 summarizes.
- The legacy three-tier doctrine supplies the software category names and th keys. The 300 catalogue cells are optional planning addresses. Its historical tier assignments are superseded.
- `scripts/hecate_hash.py` computes keys, revision digests and receipt digests through the optional Supergit Python package.

The legacy documents describe the invariants as unordered. v0.3.0 supersedes that: they run in sequence.

## The grid is for reasoning, not the output (§11.1)

The tiers, layers and domains are a checklist for the reasoner. **They are never the outline of the deliverable.** The most common way this method fails is matrix-filling. Every unit gets every invariant, layer and domain as a subheading, and every slot gets a sentence whether or not anything belongs there. The result looks rigorous and says little.

**Proportion (§1.1).** Rungs are instruments, not quotas. Rungs and work map many-to-many: one operation can discharge several rungs, and one rung can need many passes. For a given unit, most rungs go unused. The five invariants are a sequential pipeline on one artifact (see E-T1 below), not five questions per unit. Spend effort where uncertainty, consequence or contradiction is greatest. If every rung was applied once to every unit, treat that as an activation defect.

These rules are mandatory:

1. **The deliverable takes the shape its reader needs.** A spec reads like a spec, a review like a review, a proof like a proof. Don't use pillar, layer or domain names as headings unless the deliverable is itself about this method.
2. **Activation is sparse and justified.** For each unit, activate only the cells that change what you will write or decide. `EXCLUDE` is the normal case. **If every cell comes out `ACTIVATE`, the activation has failed.** Stop and redo the activation before writing anything.
3. **Apply the swap test.** Imagine an entry under a different domain or layer label. If it reads just as well there, it's filler. Either it belongs elsewhere or it goes.
4. **Never generate prompts or questions by template.** A list of questions that differ only by a substituted noun ("Which *X* rule must…") is not enumeration.
5. **Write sentences.** Don't compress the five invariants into slash-delimited tuples such as `scope / units / alternatives / trigger / closure`. An operation you can't state as a sentence hasn't been performed.
6. **Use names verbatim from the `th:` registry:** Topology, not "Interfaces". Recoverability, not "Recovery". A renamed domain is identity drift.
7. **Put the ledger after the artifact, never woven through it.** The activation accounting, exclusions with reasons, receipts, and convergence axes go in a short closing appendix, or in a separate file for large runs.
8. **Don't print keys, digests, rulings or receipt links you didn't compute,** or links that point to files that don't exist.
9. **Spend caveats once.** State each limitation where it applies. A stream of "X is not Y" disclaimers is noise, not rigor.

## 1. Admit a charter (§2)

Freeze the following before doing any work:

- the problem, scope and exclusions
- the source manifest
- the parent snapshot
- the correctness predicates and acceptance evidence
- who has authority to accept changes
- the domain constraints
- the permissible transformations
- the finite execution bounds
- the stop policy

**For reduction, also declare:**

- the preservation obligations
- a comparable cost function, or an ordered cost vector

If no meaningful cost exists, record that reduction as `BLOCKED`.

A charter change starts a new, separately authorized epoch. It never quietly relaxes correctness. If a request is informal, derive a minimal charter and mark which constraints you inferred.

## 2. Choose the mode and activate tiers

Read §4.1 before work. Apply all three tiers. Derive optional profiles under §2.1. Reasoning cells remain selective. This never exempts required cases or judgments.

### Expansion (§3)

- **E-T1: five invariants, mandatory and sequential.** They run in order on one artifact, and each consumes what the previous produced:
  1. Decomposition divides the artifact into obligations and dependencies.
  2. Enumeration accounts for what that decomposition contains.
  3. Recursion reapplies the sequence to the parts that changed or remain open.
  4. Demarcation draws the boundary of the resulting claims under the charter.
  5. Convergence evaluates the result within that boundary.

  The product is one progressively processed artifact, not five answers. Never pose, answer or report an invariant as a standalone question. The sequence runs at every activated layer.
- **E-T2.** Assess all six layers and select relevant operations. L0 Research, L1 Logical inference, L2 Interpolation, L3 Evaluation, L4 Adjudication and L5 Synthesis.
  - Mark each layer's applicability.
  - Every consequential contribution gets a vertical comparison against the charter and the parent, even when nothing collides with it horizontally.
- **E-T3.** Run the six judgments and exhaustion checks in §4.1. Test every proposed addition for a distinct consequence.

### Reduction (§4)

- **R-T1: cascading reductive operations.**
  - **R1 Elimination:** remove a constituent. A group of deletions can be admissible, but individual removability does not imply joint removability.
  - **R2 Consolidation:** merge, subsume, abstract or substitute.
  - **R3 Reconstruction:** build an alternative architecture against the same contract. The parent gets no special standing.
  - Escalate from R1 to R2 to R3 only when the lower order can't reach a relevant source of complexity *and* the higher order is authorized.
  - After a commit, reopen the lower orders.
- **R-T2: five invariants.** These run in the same sequence on the same candidate as E-T1. They govern R-T1 throughout, not as a later pass.
  - Decomposition identifies the removable units.
  - Enumeration accounts for transformations and how they interact.
  - Recursion re-examines the changed dependencies.
  - Demarcation distinguishes admissible changes from protected content under the frozen preservation and cost criteria.
  - Convergence establishes that no further justified reduction exists within the search window.
- **R-T3.** Require the same judgments plus preservation, joint removal checks and strict cost improvement.

Apply G1 Necessity, G2 Sufficiency, G3 Discrimination, G4 Composition, G5 Reconstruction and G6 Closure separately. Gate states are OPEN (untouched), PASS (established), FAIL (refuted), MISSING_EVIDENCE (examined but insufficiently supported) and STALE (lost currency). Require six current passes on one bounded claim. Preserve failed attempts and reopen affected consumers. NULLIFIED is a disposition after demonstrated absence of consequential meaning. Preserve a tombstone. Missing evidence or ambiguity never proves nullity. Apply nullification continuously in both modes. Reopen consumers. For software lowering, Trismegistus owns Testgen. Review its frozen tests and return defects to the responsible premise.

**Commit rule for reduction:** exploration branches may temporarily cost more. An *accepted* reductive commit MUST strictly improve the declared cost ordering and pass every preservation predicate. When costs conflict, use the predeclared ordering or ask the owner. Never trade one cost for another without saying so.

## 3. Run the shared protocol (§5, §8)

1. Check the activation record, admit the charter and freeze the parent. Verify the source and registry digests.
2. Enumerate the remaining gap. That is unmet obligations for expansion, or admissible reduction opportunities for reduction. Record work that is excluded, inherited, deferred or blocked.
3. Mint keyed commissions. Each states its reads, expected outputs, predicates, budget and runner exposure.
4. **Capture every submission as an immutable receipt *before* interpreting it.** That means before synthesis, editing, deduplication or normalization. Hash the exact bytes. Register claims separately from the receipts they came from.
5. Compare each contribution vertically, against the parent and the contract. Compare horizontally where scopes intersect. A singleton still gets an explicit vertical disposition.
6. Evaluate with the appropriate oracle. Capture evaluation and execution receipts, failures included. Resolve each issue with the lowest sufficient mechanism, in this order: inspection, then targeted reasoning, alternative decomposition, an independent challenger, authoritative evidence, and finally an owner decision.
7. Adjudicate. Build a candidate snapshot with a correspondence map, and check every commit gate before it becomes effective.
8. Follow reverse dependencies and negative watches to a fixed point. Reopen stale judgments, including rejected and deferred ones. Recheck composition.
9. Declare the stop. Freeze the handoff with manifests, residuals and the next smallest sufficient commission.

For software patches, apply the Supergit approval contract before generating candidates. Freeze the parent, writable spans, original obligations, behavioral tests, allowed permutations and substitutions, ranking rule and budget. Keep protected regions read-only. A completed epoch requires the approved passing receipt and the exact tested object literal. Commit only approved paths once on the current branch and verify both directions. Keep failed or incomplete work open. Do not push without separate authorization.

## 4. Check the commit gates (§7)

All of these must hold before any effective commit:

- Every in-scope table of contents entry resolves to one selected node at the pinned revision. Required receipts resolve and reverse lookup returns the same subjects. Check the actual meaning against source spans and earlier counterexamples. Block promotion on broken links or stale revisions.
- Every receipt is present, or explicitly recorded as missing.
- Digests recompute.
- Revision references resolve.
- Source spans match their captured artifacts.
- Every commission and every contribution is accounted for.
- Every required obligation has current support and effective correspondence.
- No invalidating contradiction is unresolved.
- The authority is valid.
- Joint composition meets the target.

Reductive commits must also show strict cost improvement and preservation. Missing evidence blocks acceptance even when the ledger is otherwise complete.

**Keep the status axes separate. Never substitute one for another:**

| Axis | Values |
|---|---|
| Applicability | `ACTIVATE` `INHERIT` `EXCLUDE` `BLOCKED` `DEFER` |
| Execution | `NOT_RUN` `RUNNING` `COMPLETE` `FAILED` `INTERRUPTED` |
| Disposition | INCORPORATED, SUBSUMED, COMPOSED, SUPERSEDED, NULLIFIED, REJECTED, NOT_APPLICABLE, DEFERRED, BLOCKED |
| Judgment | OPEN, PASS, FAIL, MISSING_EVIDENCE, STALE |

## 5. Declare convergence (§9)

- **Expansion converges** when every required obligation is adjudicated, fulfilled and current at the declared scope.
- **Reduction converges** when preservation passes and no further admissible improvement was found within the declared search coverage.
- **Combined convergence** requires both. It never implies global optimality.

Report one primary outcome:

`CONVERGED_AT_SCOPE` · `BOUNDED_HANDOFF` · `BLOCKED` · `BUDGET_STOP` · `STAGNATION` · `OSCILLATION` · `EMPTY_SCOPE` · `INTEGRITY_FAILURE`

Also report coverage and the opportunities left unexamined.

## Hard rules

- **Never fabricate a hash.** Use the installed Supergit helper. If you can't hash, use `UNHASHED` temporary IDs and mark integrity as incomplete.
- **A digest only proves integrity.** It does not prove authorship, that a run happened, or semantic fidelity. Record unknown provenance as unknown.
- **No orphan output gets accepted.** No required obligation may become unmapped after a reduction. Removed or merged constituents keep a tombstone or alias, with its reason and old revision.
- **Shortening an artifact cannot fix a support gap.** That is expansion's job (§10).
- **Neither mode may redefine its own acceptance criteria.** A deficient contract needs a new, authorized epoch.
- **Finishing is not the same as converging.** A finite budget alone does not establish irreducibility. An empty work window is not success. Stop rather than manufacture closure.
- **Claims, evidence, judgments and decisions stay distinct.** One AI writing two roles is a labelled self-challenge, not independent corroboration.
- **Keep existing keys.** Imported keys, such as the `th:` keys, keep their original scheme. Link them with crosswalks and never rehash them in place.

## Deliverable (§11)

The primary output is the artifact that was asked for, in its natural form. Alongside it, every run returns the ledger below, kept separate from the artifact as the "grid" rules above require. Small runs can consolidate the ledger into one closing table.

- the charter and source manifest
- activation record, keyed table of contents, registry and receipt references, and lookup results
- the activation accounting
- typed relations, with reverse lookup
- the correspondence and disposition ledger
- evaluation evidence
- the effective and candidate manifests
- the convergence axes
- the residuals
- the next commission

## Interoperation

- [Janus](https://github.com/andyfunke/janus) receives rival interpretations or a proposed reduction and its protected distinctions. Janus returns live alternatives, counterexamples and shared consequences. Recheck exclusions and their dependencies at the current revision.
- Daedalus, the architecture skill, receives a specific obstruction, parent duty and preservation conditions. It returns a proposed alteration, predicted local change, downstream use and adverse case. Apply Tier 3 separately to the consequential nodes and joins. Keep unobserved recipient effects open for investigation.

Superlativity asks whether a reasonable candidate moves in the intended direction from the present position. A person or a model may supply it. Relative direction suffices for proposal. Admission of a reduction still requires demonstrated improvement under the charter and preservation of its obligations.

## CC-01.1 · Convergence recovery
On a convergence intervention return the smallest recovered distinction, retained alternatives and affected scope to Horus for the saved crossing. Preserve the exact caller, attempt, evidence and program.

## Incremental admission of finite products

For a frozen, authorized finite profile use `scripts/admission.py` with Supergit on the Python path. Call `enumerate_profile(axes, exclude, inactive)` with ordered lists of unique strings by axis, named exclusions and optional inactivity rules by axis. For example `{"delivery without dispatch": {"dispatch": ["absent"], "claim": ["that dispatch delivered"]}}` cuts only complete matches of those premises. Bind their scope and supporting evidence before use. An unassigned operand cannot defeat a branch.

Only under authorized contraction, supply inactivity rules for dimensions proved irrelevant to every remaining outcome under those premises. Omitted dimensions range over their full domains. Preserve the returned profile, revision, weighted cuts and survivors with the source receipt. Recompute on a changed premise. Compare against exhaustive small controls including late distinctions before reuse. The partition accounts for combinations, it cannot establish the truth of a rule or certify the product.
