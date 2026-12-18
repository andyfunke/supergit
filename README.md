# Supergit

Follow a requirement to the code that implements it, then trace a failed check back to the original promise. Supergit owns the [hashkey doctrine](skills/supergit/references/doctrine.md) shared by [Trismegistus](https://github.com/andyfunke/trismegistus) and [Triple Hecate](https://github.com/andyfunke/triple-hecate). Git stores project history. Supergit records evidence and the work each change reopens.

## Install a dependent skill

Choose either command in each pair. The first installation brings in Supergit. The other reuses it within the same scope.

**Claude Code** · The shared marketplace resolves both plugins from their own repositories.

```sh
claude plugin install trismegistus --marketplace andyfunke/supergit
claude plugin install triple-hecate --marketplace andyfunke/supergit
```

For a team project, run `claude plugin marketplace add andyfunke/supergit --scope project` once and install `trismegistus@supergit` or `triple-hecate@supergit` with `claude plugin install` and `--scope project`.

**Codex project** · Run from the project root with Node 20+. Each command installs missing project skills using the skills CLI. Keep `skills-lock.json`. Use the paired update commands below to resolve compatible releases. Profile installations are separate so a checkout stays portable. Direct single-skill copies bypass dependency resolution.

```sh
npx --yes github:andyfunke/supergit trismegistus
npx --yes github:andyfunke/supergit triple-hecate
```

## Update a dependent skill

For a Codex project, choose the consumer to refresh.

```sh
npx --yes github:andyfunke/supergit trismegistus --update
npx --yes github:andyfunke/supergit triple-hecate --update
```

The installer stages the requested consumer and selects the newest stable Supergit tag satisfying its range and that of the other installed consumer. Both currently require `^1.1.0` (at least 1.1.0, below 2.0.0). Earlier consumer copies without range metadata accept 1.x. Resolve local edits before updating. The command preserves unrelated skills and refuses untracked replacements. A generic skills update does not coordinate these dependencies.

For Claude Code, use the same command with `--claude`. This refreshes the marketplace, updates the consumer in its installed scope, updates Supergit if necessary and verifies the enabled pair. Claude performs the updates sequentially. If interrupted, rerun the command. A native consumer-only update may leave an existing dependency at its previous version.

```sh
npx --yes github:andyfunke/supergit trismegistus --update --claude
npx --yes github:andyfunke/supergit triple-hecate --update --claude
```

Restart Claude Code after updates. For the original separate marketplaces, register `andyfunke/supergit` once before using this command.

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
python3 -m pip install 'git+https://github.com/andyfunke/supergit.git@v1.1.1'
supergit-hash key demo obligation export/expired
supergit --help
```

## Maintain the marketplace

Edit the doctrine once in this repository. Run `python3 -m unittest discover -s tests`. Keep both plugin manifests, the skill and Python package at one version. Run `npm install` and `node --test tests/update.test.cjs`. Publish both `supergit--vX.Y.Z` and `vX.Y.Z` on the same release commit. Claude and Codex resolve the prefixed tags. Keep each consumer’s supergit.json and Claude manifests in sync with this catalogue. Update Claude with `claude plugin marketplace update supergit` then `claude plugin update supergit@supergit --scope project`. In Codex run `codex plugin marketplace upgrade supergit` then `codex plugin add supergit@supergit`. Restart the client after updating.
