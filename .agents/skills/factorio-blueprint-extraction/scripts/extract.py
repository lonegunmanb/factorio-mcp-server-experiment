"""Read a public Factorio Prints record and preserve its import string and JSON."""

import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import urllib.parse
import urllib.request
import zlib


def summarize(document):
    result = []

    def visit(node, indexes):
        if "blueprint" in node:
            blueprint = node["blueprint"]
            result.append({
                "indexes": indexes,
                "label": blueprint.get("label"),
                "entities": len(blueprint.get("entities", [])),
                "version": blueprint.get("version"),
            })
        elif "blueprint_book" in node:
            for child in node["blueprint_book"].get("blueprints", []):
                visit(child, indexes + [child.get("index")])
        else:
            raise ValueError("Decoded object is neither a blueprint nor a blueprint book")

    visit(document, [])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--out-dir", type=Path, default=Path("blueprints"))
    parser.add_argument("--name")
    parser.add_argument("--record", type=Path, help="Use a previously downloaded record")
    args = parser.parse_args()

    url = urllib.parse.urlparse(args.url)
    allowed = {"factorioprints.com", "www.factorioprints.com", "factorio.school", "www.factorio.school"}
    match = re.fullmatch(r"/view/([-_0-9A-Za-z]{20})/?", url.path)
    if url.scheme != "https" or url.hostname not in allowed or not match or url.username or url.password:
        parser.error("Expected an HTTPS Factorio Prints/School /view/<20-character-id> URL")
    blueprint_id = match.group(1)
    name = args.name or blueprint_id
    if not re.fullmatch(r"[-_0-9A-Za-z]+", name):
        parser.error("--name must contain only letters, digits, hyphens and underscores")
    data_url = f"https://facorio-blueprints.firebaseio.com/blueprints/{blueprint_id}.json"
    if args.record:
        record = json.loads(args.record.read_text(encoding="utf-8"))
    else:
        request = urllib.request.Request(data_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            record = json.load(response)
    if not isinstance(record, dict) or not isinstance(record.get("blueprintString"), str):
        raise ValueError("Public record missing or has no blueprintString")
    code = record["blueprintString"]
    if not code.startswith("0"):
        raise ValueError("Unsupported blueprint string format version")
    document = json.loads(zlib.decompress(base64.b64decode(code[1:], validate=True)))
    contents = summarize(document)
    metadata = {
        "source_url": args.url,
        "data_url": data_url,
        "id": blueprint_id,
        "title": record.get("title"),
        "author": record.get("author"),
        "created_date": record.get("createdDate"),
        "last_updated_date": record.get("lastUpdatedDate"),
        "tags": record.get("tags", []),
        "description": record.get("descriptionMarkdown"),
        "code_characters": len(code),
        "sha256": hashlib.sha256(code.encode("utf-8")).hexdigest(),
        "blueprints": contents,
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    prefix = args.out_dir / name
    prefix.with_suffix(".txt").write_text(code + "\n", encoding="utf-8")
    prefix.with_suffix(".json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    prefix.with_suffix(".source.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "title": metadata["title"],
        "characters": len(code),
        "blueprints": len(contents),
        "entities": sum(item["entities"] for item in contents),
        "sha256": metadata["sha256"],
        "output": str(prefix.resolve()),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
