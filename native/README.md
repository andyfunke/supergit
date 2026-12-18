# Generated native plugins

Edit the upstream skill or Supergit and rebuild with `node tools/native.cjs` from the repository root. The command expects both consumer repositories alongside this one, or a parent directory as its first argument. Fetch Supergit tags and install the npm dependencies first.

Each package contains one user-facing skill. The builder adds Supergit's instructions as SUPERGIT.md, its reference and its Python scripts from the highest stable tag satisfying both consumers. It rewrites the activation instruction to use these local files. The original skill tree ID, Supergit commit and assembled content hash are in build.json. The marketplace version advances even for a dependency-only change.

The release workflow runs on Supergit release tags and checks the two upstream main branches daily. A conflict stops publication and keeps the previous packages available. For an immediate refresh after a consumer release, run the **Refresh native marketplace packages** workflow.
