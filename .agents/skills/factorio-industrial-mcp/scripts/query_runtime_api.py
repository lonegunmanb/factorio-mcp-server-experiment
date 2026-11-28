"""Read exact symbols from the active installation's official runtime API JSON."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--api", required=True, type=Path)
parser.add_argument("symbol", help="LuaEntity or LuaEntity.get_fluid_filter")
args = parser.parse_args()
data = json.loads(args.api.read_text(encoding="utf-8"))
class_name, _, member = args.symbol.partition(".")
cls = next((c for c in data.get("classes", []) if c["name"] == class_name), None)
if cls is None:
    raise SystemExit(f"Class not found: {class_name}")
result = {"version": data.get("application_version"), "symbol": args.symbol}
if member:
    match = next((m for kind in ("methods", "attributes")
                  for m in cls.get(kind, []) if m["name"] == member), None)
    if match is None:
        raise SystemExit(f"Member not found: {args.symbol}")
    result["definition"] = match
else:
    result["methods"] = [m["name"] for m in cls.get("methods", [])]
    result["attributes"] = [a["name"] for a in cls.get("attributes", [])]
print(json.dumps(result, ensure_ascii=False, indent=2))
