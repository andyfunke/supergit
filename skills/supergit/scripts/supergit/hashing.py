"""Compute Supergit evidence identifiers using only Python's standard library."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def reject_number(value):
    raise ValueError(f"Use integer units or a quoted decimal instead of {value}")


def unique_fields(pairs):
    result = {}
    for field, value in pairs:
        if field in result:
            raise ValueError(f"Duplicate field: {field}")
        result[field] = value
    return result


def identifier(args):
    return mint(args.namespace, args.kind, args.slug)


def mint(namespace, kind, slug):
    for token in (namespace, kind):
        if not re.fullmatch(r"[a-z][a-z0-9_-]*", token):
            raise ValueError("Invalid namespace or kind")
    if not all(re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", part)
               for part in slug.split("/")):
        raise ValueError("Invalid slug")
    mint = dict(scheme="ecta:v1", namespace=namespace, kind=kind, slug=slug)
    material = "|".join(mint.values()).encode("ascii")
    digest = hashlib.sha256(material).hexdigest()
    return dict(key=namespace + ":" + digest[:20], identity_sha256=digest, mint=mint)


def evidence(args):
    data = sys.stdin.buffer.read() if args.path == "-" else Path(args.path).read_bytes()
    if args.operation == "receipt":
        return dict(byte_length=len(data), capture_representation="exact-bytes",
                    receipt_sha256=hashlib.sha256(data).hexdigest())
    return dict(serialization="trismegistus-json-v1", revision_sha256=revision(parse(data)))


def parse(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_fields,
                      parse_float=reject_number, parse_constant=reject_number)


def revision(value):
    canonical = json.dumps(value, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def main(serialization="trismegistus-json-v1"):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    key = commands.add_parser("key", help="Mint a stable identity")
    for field in ("namespace", "kind", "slug"):
        key.add_argument(field)
    for operation in ("revision", "receipt"):
        commands.add_parser(operation).add_argument("path", help="File or - for stdin")
    args = parser.parse_args()
    try:
        result = identifier(args) if args.operation == "key" else evidence(args)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.operation == "revision":
        result["serialization"] = serialization
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
