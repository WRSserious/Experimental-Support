"""Check selected registry values and content digests. Never follow paths in JSON."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def reject_duplicate_keys(items):
    result = {}
    for name, value in items:
        if name in result:
            raise ValueError("duplicate key")
        result[name] = value
    return result


def lookup(data, field):
    for part in field.split("."):
        if not isinstance(data, dict) or not part or part not in data:
            raise ValueError("unknown field")
        data = data[part]
    return data


def digest(path):
    path = Path(path)
    if not path.is_file():
        raise ValueError("not a file")
    result = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def matches_scalar(actual, raw):
    try:
        expected = json.loads(raw)
    except json.JSONDecodeError:
        expected = raw
    if type(expected) not in (type(None), str, bool, int, float):
        raise ValueError("expected scalar")
    return type(actual) is type(expected) and actual == expected


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("registry", type=Path)
    p.add_argument("--bind", nargs=2, action="append", default=[], metavar=("FIELD", "FILE"),
                   help="compare FIELD_sha256 with FILE bytes, not path identity")
    p.add_argument("--expect", nargs=2, action="append", default=[], metavar=("FIELD", "VALUE"),
                   help="compare a dotted path with a JSON scalar or a plain status name")
    args = p.parse_args()
    if not (args.bind or args.expect):
        p.error("choose --bind or --expect")
    field = "registry"
    ok = True
    try:
        if not args.registry.is_file():
            raise ValueError("not a registry file")
        data = json.loads(args.registry.read_text(encoding="utf-8-sig"),
                          object_pairs_hook=reject_duplicate_keys)
        for field, path in args.bind:
            if not isinstance(lookup(data, field), str) or not lookup(data, field).strip():
                raise ValueError("missing reference")
            expected = lookup(data, field + "_sha256")
            if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
                raise ValueError("invalid digest")
            same = digest(path) == expected.lower()
            print(field, "DIGEST_MATCH" if same else "DIGEST_MISMATCH")
            ok = ok and same
        for field, raw in args.expect:
            same = matches_scalar(lookup(data, field), raw)
            print(field, "VALUE_MATCH" if same else "VALUE_MISMATCH")
            ok = ok and same
    except (OSError, ValueError, RecursionError) as error:
        print("UNVERIFIED", field, type(error).__name__, file=sys.stderr)
        return 2
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
