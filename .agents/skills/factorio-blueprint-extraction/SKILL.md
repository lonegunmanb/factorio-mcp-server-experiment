---
name: factorio-blueprint-extraction
description: Extract and decode blueprint strings from Factorio Prints or Factorio School links, preserving the original import string and verifying the blueprint or book before gameplay use.
---

# Extract Factorio Prints blueprints

Use for a user-supplied `/view/<id>` link. This is read-only retrieval and local artifact creation; it does not authorize placement in a game or resuming a paused goal.

## Verified method

The site is a JavaScript application: fetching its HTML may return only an app shell. On 2026-11-27, its own published JavaScript configured `https://facorio-blueprints.firebaseio.com` (the hostname really is **facorio**) and loaded public records under `/blueprints/<id>`. Retrieve that record through Firebase's public REST representation:

`https://facorio-blueprints.firebaseio.com/blueprints/<id>.json`

Read `blueprintString` from the JSON response. Preserve that exact string. For format version `0`, remove only the first character, Base64-decode, zlib-decompress, then parse JSON. Expect `blueprint` or `blueprint_book`; books can contain nested books and nonconsecutive entry indexes. Preserve entity settings, wires, schedules, filters, book indexes and all other fields.

Use the bundled script:

```powershell
python .agents/skills/factorio-blueprint-extraction/scripts/extract.py 'https://factorioprints.com/view/<id>' --out-dir blueprints --name chosen-name
```

It writes an importable `.txt`, decoded `.json`, and `.source.json` with provenance, SHA-256 and recursive contents. `--record <file>` supports reprocessing an already retrieved public record without another request.

## Recovery and verification

- A web reader returned inaccessible/JavaScript-only content for a live blueprint. Fetching the site's published assets revealed the real data path; the public record worked without login or credentials.
- Direct HTTP initially returned 403, while the public `www` URL and ordinary user-agent retrieved the app. A later asset request had a transient TLS EOF; one retry against the site's canonical/public www host succeeded. Do not disable TLS verification or bypass an access restriction. If public record access fails, report it and inspect the current site's published loading code before assuming an endpoint is still valid.
- On success, report the actual title, string length and number of children from decoded data. A decoded JSON alone is not an import string; deliver both when useful. Do not paste thousands of characters into chat when a complete file is clearer.
- Decoding verifies structure, not game compatibility. Inspect prototype names, recipes and mod requirements against the live save before importing or constructing. Never silently replace mod entities or omit unknown settings.

Verified example: `-P3cMatV6l4vLr4HpWw5` yielded Carlos's `Sushi Train Stations` book, 5,609 characters, 8 child blueprints (139 entities total), SHA-256 `98560633e580cab8c041994101b21a77a3a5175a1ce5e295847e54f5ed2176e2`. It contains both Angels warehouse variants and steel-chest variants.
