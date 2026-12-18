#!/usr/bin/env python3
"""Regenerate assets/cell-catalogue.tsv: all 5 x 6 x 10 = 300 cell addresses.

Supergit mints the catalogue addresses.
The file holds only addresses. It does not record activation decisions or review questions.
"""
try:
    from supergit.hashing import mint
except ModuleNotFoundError:
    raise SystemExit("Install Supergit with python3 -m pip install -r requirements.txt")
import sys
from pathlib import Path

PILLARS = ["decomposition", "enumeration", "recursion", "demarcation", "convergence"]
LAYERS = ["l0-research", "l1-logical-inference", "l2-interpolation",
          "l3-evaluation", "l4-adjudication", "l5-synthesis"]
DOMAINS = ["identity", "topology", "contracts", "state", "authority", "persistence",
           "resources", "recoverability", "verification", "composition"]


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets" / "cell-catalogue.tsv"
    rows = ["key\tidentity_sha256\tslug\tpillar\tlayer\tdomain\tactivation\texecution_status"]
    seen = set()
    for p in PILLARS:
        for l in LAYERS:
            for d in DOMAINS:
                slug = f"{p}/{l}/{d}"
                record = mint("cell", "cell", slug)
                key, full = record["key"], record["identity_sha256"]
                if key in seen:
                    raise SystemExit(f"prefix collision at {key}; see Supergit")
                seen.add(key)
                rows.append(f"{key}\t{full}\t{slug}\t{p}\t{l}\t{d}\t\tNOT_RUN")
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {len(rows) - 1} cells to {out}")


if __name__ == "__main__":
    main()
