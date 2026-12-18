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

**Codex project** · Run from the project root with Node 20+. Each command installs missing project skills using the skills CLI. Keep `skills-lock.json` and use `npx skills update` for upgrades. Existing project skills are preserved. Profile installations are separate so a checkout stays portable. Direct single-skill copies bypass dependency resolution.

```sh
npx --yes https://github.com/andyfunke/supergit/archive/refs/heads/main.tar.gz trismegistus
npx --yes https://github.com/andyfunke/supergit/archive/refs/heads/main.tar.gz triple-hecate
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
python3 -m pip install 'git+https://github.com/andyfunke/supergit.git@v1.0.0'
supergit-hash key demo obligation export/expired
supergit --help
```

## Maintain the marketplace

Edit the doctrine once in this repository. Run `python3 -m unittest discover -s tests`. Keep both plugin manifests, the skill and Python package at one version. Tag releases and keep the v1 links compatible. Update Claude with `claude plugin marketplace update supergit` then `claude plugin update supergit@supergit --scope project`. In Codex run `codex plugin marketplace upgrade supergit` then `codex plugin add supergit@supergit`. Restart the client after updating.
