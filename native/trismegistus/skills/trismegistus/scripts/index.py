"""Run the embedded CLI without installing a Python package."""
from supergit.__main__ import main

if __name__ == "__main__":
    raise SystemExit(main())
