# Supergit

Follow a requirement to the code that implements it, then trace a failed check back to the original promise. Supergit provides the [hash key scheme](skills/supergit/references/doctrine.md) used by [Trismegistus](https://github.com/andyfunke/trismegistus) and [Triple Hecate](https://github.com/andyfunke/triple-hecate). Git stores project history. Supergit records evidence and the work each change reopens.

## Git-only recovery and replay

For a replayable patch, the commit message carries the canonical approval contract, evidence, passing receipt and deterministic run report. The parent freezes the test suite. The commit tree supplies the exact tested bytes. An ordinary full clone retains everything needed to replay this Python test profile. No Git notes, server, lockfile outside Git or original working directory are required.

```sh
python3 -B skills/supergit/scripts/index.py recover COMMIT
python3 -B skills/supergit/scripts/index.py replay COMMIT
```

Use the full commit hash from the repository root. **Only replay code you trust.** Recovery checks the archive without executing tests. Replay also runs the historical tests, so review the commit or use a disposable sandbox. A temporary tree is not a security boundary. Both commands accept `--approval SHA256` to check a separately trusted evidence digest. Without that pin the result establishes internal consistency. It cannot establish who authorized the patch.

A successful replay prints `PASS`, the recovered contract and receipt, the Git tree ID, the ordered test inventory and the fresh result. Any failed, skipped or missing test, changed archive, extra path, divergent object or mismatched run blocks success. Earlier commits that only recorded hashes cannot supply the missing originals. See [how to freeze a replayable epoch](skills/supergit/references/doctrine.md#git-only-replay).

### Replay Supergit’s own patch

[This ledger-reader commit](https://github.com/andyfunke/supergit/commit/5dface28386c550c3021d66f35be4057deb986bd) was made by `supergit complete`. Run this in a full clone.

```sh
python3 -B skills/supergit/scripts/index.py replay 5dface28386c550c3021d66f35be4057deb986bd
```

The expected outcome is 33 successful Python tests. The rejected alternative read commit headers instead of the message and failed four tests. This is a self-reviewed demonstration. The archived approval digest is `a8800538a8c747a443bce82df4563b63e4b2eb5ba13322c00fcc00bb5828f218`. The five Node installer checks run separately in CI.

## What closes a patch epoch?

A passing test receipt and the exact object literal it tested must agree in both directions. Freeze the design, Git parent, write zones, tests, allowed variations and objective before generation. A candidate cannot compensate for a failed check with a better score.

- `supergit plan` constructs a bounded set of replacements inside authorized byte ranges.
- `supergit complete` validates the independently approved result and commits only the designated paths on the current branch. The tree holds the literal and the commit trailers carry the receipt. Nothing is pushed.
- `supergit verify-pair` reconstructs the pairing from Git, the contract and the approval, even after the checkout changes.

Run `python3 examples/patch_epoch.py` for a [temporary Git demonstration](examples/patch_epoch.py). The [contract format and trust boundaries](skills/supergit/references/doctrine.md#patch-convergence-and-the-approval-contract) explain why an independent runner and protected workspace still matter.

## Native marketplace

Install either or both skills from `andyfunke/supergit`. The marketplace packages include the latest compatible stable Supergit instructions, doctrine and scripts available at build time. Each consumer uses its own packaged files. You can update through the native client without running an npm updater.

### Claude Code

```sh
claude plugin install trismegistus --marketplace andyfunke/supergit
claude plugin install triple-hecate --marketplace andyfunke/supergit
```

For automatic updates, open `/plugin`, choose **Marketplaces → supergit**, and enable **Auto-update** once. Claude checks installed plugins in the background. Restart or reload plugins to pick up updates. Your client or organization may disable automatic updates.

For an immediate manual update, refresh the catalog and update whichever plugins you use.

```sh
claude plugin marketplace update supergit
claude plugin update trismegistus@supergit
claude plugin update triple-hecate@supergit
```

A catalog refresh alone leaves installed Claude plugins unchanged. The standalone `supergit@supergit` entry can show an older version until it updates separately. The consumer loads its own compatible copy even in that case.

### Codex

```sh
codex plugin marketplace add andyfunke/supergit
codex plugin add trismegistus@supergit
codex plugin add triple-hecate@supergit
```

To refresh the marketplace and its installed plugins, run the native command.

```sh
codex plugin marketplace upgrade supergit
```

Restart Codex to use the refreshed skills. Use `codex plugin list` to check the installed versions.

## Update a dependent skill

If you already use `trismegistus@supergit` or `triple-hecate@supergit`, follow the native steps above. The first refresh switches from separate source repositories to the generated packages. The plugin version can advance when only Supergit changes. See [package provenance](native/README.md).

For a legacy Claude installation such as `trismegistus@trismegistus`, install the corresponding `@supergit` plugin once at the same scope and disable the old entry to avoid duplicate invocations. For a Codex project with files under `.agents/skills`, a marketplace upgrade cannot replace those files. Choose either the profile plugin or the project-local path below. Review any local edits before retiring project copies.

### Optional project-local Codex installation

Use this path for projects that check skills and `skills-lock.json` into Git. Run from the project root with Node 20+ and Git. Append `--update` to refresh an existing project copy.

```sh
npx --yes github:andyfunke/supergit trismegistus
npx --yes github:andyfunke/supergit triple-hecate
```

## Install Supergit alone

**Claude Code** · Run from a software project to enable the skill for that project.

```sh
claude plugin marketplace add andyfunke/supergit --scope project
claude plugin install supergit@supergit --scope project
```

**Codex** · Install for the current Codex profile.

```sh
codex plugin marketplace add andyfunke/supergit
codex plugin add supergit@supergit
```

For a project-only Codex installation with Git and the skills CLI, run `npx skills add andyfunke/supergit --skill supergit --agent codex` from the project. Keep the generated lockfile. Run `npx skills update` to refresh installed project skills.

**Other skill loaders** · Install the entire [skills/supergit](skills/supergit) directory. The skill includes its reference and Python scripts. No pip installation is needed for marketplace use.

## Start a pass

> Use Supergit to freeze the original design, map each spec item to its Python symbol and show any missing or duplicated obligations. Keep the results in this project. Leave the code unchanged.

> Continue from the verified epoch. Trace the failed check upward and show which readers need fresh evidence.

For a runnable example see [the delivery walkthrough](skills/supergit/references/doctrine.md#run-the-delivery-example). Indexing cannot establish that a program satisfies its contract.

## Optional Python CLI

In a virtual environment install the tagged package for CI or the legacy consumer scripts.

```sh
python3 -m pip install 'git+https://github.com/andyfunke/supergit.git@v1.3.0'
supergit-hash position postmark:e00350097004a0010000
supergit --help
```

## Maintain the marketplace

Edit the doctrine once in this repository. Run `python3 -m unittest discover -s tests`. Keep both plugin manifests, the skill and Python package at one version. Run `npm install` and `node --test tests/update.test.cjs`. Publish both `supergit--vX.Y.Z` and `vX.Y.Z` on the same release commit. Claude and Codex resolve the prefixed tags. Keep each consumer’s supergit.json and Claude manifests in sync with this catalogue. See the [native build procedure](native/README.md).
