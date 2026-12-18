"""Compatibility command. Hashing is maintained by Supergit."""
try:
    from supergit.hashing import main
except ModuleNotFoundError:
    raise SystemExit("Install Supergit with python3 -m pip install -r requirements.txt")


if __name__ == "__main__":
    main(serialization="trismegistus-json-v1")
