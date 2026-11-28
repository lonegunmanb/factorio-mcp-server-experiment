#!/usr/bin/env python3
"""Verify preserved Wiki imports and decoded JSON; never run or modify Factorio."""

import argparse
import base64
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import zlib


def version_parts(value):
    return [(value >> shift) & 65535 for shift in (48, 32, 16, 0)]


def verify(directory, source_html=None):
    directory = Path(directory)
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    entries = manifest["blueprints"]
    if len(entries) != manifest["expected_unique_blueprints"]:
        raise ValueError("Manifest blueprint count mismatch")
    ids, codes = set(), set()
    total = 0
    for entry in entries:
        ident = entry["id"]
        if ident in ids:
            raise ValueError(f"Duplicate blueprint id: {ident}")
        ids.add(ident)
        text = (directory / entry["import_file"]).read_text(encoding="utf-8").strip()
        if text in codes:
            raise ValueError(f"Duplicate import string: {ident}")
        codes.add(text)
        if not re.fullmatch(r"0[A-Za-z0-9+/]+={0,2}", text):
            raise ValueError(f"Invalid format-0 import: {ident}")
        if len(text) != entry["string_length"]:
            raise ValueError(f"Import length mismatch: {ident}")
        if hashlib.sha256(text.encode("ascii")).hexdigest() != entry["sha256"]:
            raise ValueError(f"Import SHA-256 mismatch: {ident}")
        compressed = base64.b64decode(text[1:], validate=True)
        inflater = zlib.decompressobj()
        raw = inflater.decompress(compressed) + inflater.flush()
        if not inflater.eof or inflater.unused_data or inflater.unconsumed_tail:
            raise ValueError(f"Incomplete or trailing zlib data: {ident}")
        decoded = json.loads(raw)
        saved = json.loads((directory / entry["decoded_file"]).read_text(encoding="utf-8"))
        if decoded != saved:
            raise ValueError(f"Decoded JSON differs from original import: {ident}")
        if set(decoded) != {"blueprint"}:
            raise ValueError(f"Unexpected blueprint container: {ident}")
        blueprint = decoded["blueprint"]
        entities = blueprint["entities"]
        counts = dict(Counter(entity["name"] for entity in entities))
        numbers = [entity["entity_number"] for entity in entities]
        if len(set(numbers)) != len(numbers):
            raise ValueError(f"Duplicate entity numbers: {ident}")
        for entity in entities:
            position = entity["position"]
            if not all(isinstance(position[axis], (int, float)) for axis in ("x", "y")):
                raise ValueError(f"Invalid entity position: {ident}")
        priorities = [
            {"entity_number": entity["entity_number"], **settings}
            for entity in entities
            if (settings := {key: entity[key] for key in ("input_priority", "output_priority") if key in entity})
        ]
        checks = {
            "version_encoded": blueprint["version"],
            "version_parts": version_parts(blueprint["version"]),
            "label": blueprint.get("label"),
            "entity_count": len(entities),
            "entity_counts": counts,
            "splitter_priority_settings": priorities,
        }
        for key, value in checks.items():
            if value != entry[key]:
                raise ValueError(f"Manifest {key} mismatch: {ident}")
        total += len(entities)
    imports_on_disk = {path.name for path in directory.glob("*.txt")}
    if imports_on_disk != {entry["import_file"] for entry in entries}:
        raise ValueError("Unlisted or missing import files")
    if source_html:
        snapshot = Path(source_html).read_bytes()
        source_codes = set(re.findall(r"0eN[A-Za-z0-9+/=]+", snapshot.decode("utf-8")))
        if source_codes != codes:
            raise ValueError("Imports differ from the unique strings in source HTML")
        if hashlib.sha256(snapshot).hexdigest() != manifest["source_snapshot_sha256"]:
            raise ValueError("Source HTML snapshot hash differs from extraction snapshot")
    return {
        "status": "passed",
        "blueprints": len(entries),
        "entities": total,
        "source_html_compared": bool(source_html),
        "checks": ["SHA-256", "strict Base64", "zlib stream", "JSON equality", "manifest metadata"],
        "scope": "offline file integrity only; no game import or throughput validation",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "blueprints")
    parser.add_argument("--source-html", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.directory, args.source_html)
    except (ValueError, KeyError, TypeError, OSError, zlib.error) as error:
        print(json.dumps({"status": "failed", "error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
