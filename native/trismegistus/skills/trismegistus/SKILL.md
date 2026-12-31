---
name: trismegistus
description: Use for Megistus or Trismegistus, calibrate a one-line-per-node patch plan, Testgen, test-first lowering and bidirectional repair of software requirements, tests, pseudocode, implementation and joins.
---

# Trismegistus 0.7.1

Read `references/trismegistus.md`. Begin from a software obligation. A prior implementation is optional.

## Megistus calibrate

On `Megistus calibrate` or `Trismegistus calibrate`, return an executable patch plan. Start from the intended recipient outcome. Inspect the current implementation and evidence forward through its consumers, then trace the required outcome backward to the first missing or defective handoff. Reconcile both paths before proposing work.

Discharge satisfied obligations, merge duplicates, and distinguish confirmed gaps from missing evidence. Where evidence is missing, specify the smallest check that could settle it. Preserve permissions, consequential exclusions and verification at the real consumer.

Group the remaining work by dependency-ordered epoch. Use **one line per affected feature or node** in the form **Subject — literal transformation → observable outcome**. Use the actual count. If no change is justified, say so and give the deciding evidence. For example:

- Receipt reader — match the caller and revision before resuming → a stale receipt leaves the caller waiting.

For `calibrate to convergence`, challenge each line against the existing implementation and the assembled outcome, then repeat the reduction until stable or report the unresolved evidence. Calibration alone authorizes no edits, execution of the plan or publication. Stop at the plan unless separately commissioned to execute it.

For software patches, apply the Supergit approval contract before generating candidates. Freeze the parent, writable spans, original obligations, behavioral tests, allowed permutations and substitutions, ranking rule and budget. Keep protected regions read-only. A completed epoch requires the approved passing receipt and the exact tested object literal. Commit only approved paths once on the current branch and verify both directions. Keep failed or incomplete work open. Do not push without separate authorization.

1. Before each pass, read [Supergit 1.3.0](SUPERGIT.md) and use its bundled doctrine and scripts relative to this directory. Supergit governs identity, revisions, receipts, correspondence and invalidation. If unavailable, mark integrity incomplete and keep results provisional.
2. Establish the requested endpoint, root promise, target, permissions, examples, adverse cases and finite shared allowance. Respect design-only and review-only requests.
3. Run Testgen (§3.1). Derive discriminating executable expectations, permutations, exclusions, counterexamples and lawful variants from intended behavior. Return ambiguities upward. Freeze the test inventory and independent oracle before candidate pseudocode or code. Preserve retrospective status for existing implementations.
4. Lower to the requested endpoint. Retain the parent join. Observe actual consumption and trace results backward. For test-only requests stop with tests and coverage. Triple Hecate's only part here is listing, once, the cases Testgen must cover.
5. Return evidence or a counterexample upward. Try to satisfy every child while violating the parent. When that succeeds, repair the decomposition. Distinguish a defective test, crossing, implementation, assignment and ambiguous goal. Never silently redefine the user's requirement.
6. Send the smallest permitted correction down. Reopen affected readers, watched absences, joins and alternatives. Preserve supported results and each caller's continuation. Recheck the assembled root on current revisions.
7. Apply G1 Necessity, G2 Sufficiency, G3 Discrimination, G4 Composition, G5 Reconstruction and G6 Closure separately. A judge is read-only: it reports and changes nothing, and any repair goes to a different worker. Where the host compiles a code-first build, judge once, at the end. Gate states are OPEN (untouched), PASS (established), FAIL (refuted), MISSING_EVIDENCE (examined but insufficiently supported) and STALE (lost currency). Require six current passes on one bounded claim. Preserve failed attempts and reopen affected consumers. NULLIFIED is a disposition after demonstrated absence of consequential meaning. Preserve a tombstone. Missing evidence or ambiguity never proves nullity. Return evidence, bounded coverage and stop reason. Follow §3 for all six judgments. A Testgen pass cannot qualify a product.

## TestGen release obligation

In Chiron and Horus, preserve every retained feature case and every root integration
case with its writer, test, matching witness, revision and actual execution evidence.
Include all concrete input IDs under oracle reduction. Horus reruns the Born checks
and requires false-battery before delivery. A writer cannot supply a release PASS.
Missing evidence keeps release open.

## CC-01.1 · Recover convergence
Continue ordinary productive correction locally. At a confirmed cycle or settled loss of progress, emit convergence_frame with the original promise, protected controls, current claim and evidence revisions, exact caller and attempt, failed approaches, predictions, counterexamples, pending judgments, resources and obstruction ancestry. Keep the obligation open. Preserve independent defect evidence for diagnosis. In the constellation Horus obtains Ada's program and returns the actual effect. Standalone, perform the same authorized handoff when bound, otherwise return the frame to the caller as unqualified. Do not invent a recovery.

Consume a matching result once. Reopen changed premises through old and new readers, alternatives and joins, retain supported siblings, re-lower and test again. A resumed attempt still requires G1 through G6. Return the same obstruction on equivalent premises to its active parent decision instead of commissioning that review recursively. Exhaustion is a hold.
