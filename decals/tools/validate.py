"""Validates decal JSON files against decal.schema.json and the repo rules (stdlib only).

  python validate.py [file.json ...]      (default: every design JSON + reference calib JSON)

Checks: the schema (types, required keys, no extra keys, color 0..255), max 30 layers (game limit; the
schema itself allows 200), and that every decalKey exists in reference/decal_catalog/catalog.json.
Exit code 0 = all valid, 1 = errors (printed per file).
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
SCHEMA = json.load(open(os.path.join(ROOT, "decal.schema.json"), encoding="utf-8"))
CATALOG = json.load(open(os.path.join(ROOT, "decals", "reference", "decal_catalog", "catalog.json"), encoding="utf-8"))
KEYS = {k for cat, ks in CATALOG.items() if not cat.startswith("__") and isinstance(ks, list) for k in ks}
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float)}
MAX_LAYERS = 30


def check(node, sch, path, errs):
    """Minimal JSON-schema subset: type, required, properties, additionalProperties, items, min/max, maxItems."""
    t = sch.get("type")
    if t:
        ok = isinstance(node, TYPES[t]) and not (t in ("integer", "number") and isinstance(node, bool))
        if not ok:
            errs.append(f"{path}: expected {t}, got {type(node).__name__}")
            return
    if t == "object":
        for k in sch.get("required", []):
            if k not in node:
                errs.append(f"{path}: missing '{k}'")
        props = sch.get("properties", {})
        for k, v in node.items():
            if k in props:
                check(v, props[k], f"{path}.{k}", errs)
            elif sch.get("additionalProperties") is False:
                errs.append(f"{path}: unexpected key '{k}'")
    if t == "array":
        if "maxItems" in sch and len(node) > sch["maxItems"]:
            errs.append(f"{path}: {len(node)} items > maxItems {sch['maxItems']}")
        for i, v in enumerate(node):
            check(v, sch.get("items", {}), f"{path}[{i}]", errs)
    if t in ("integer", "number"):
        if "minimum" in sch and node < sch["minimum"]:
            errs.append(f"{path}: {node} < {sch['minimum']}")
        if "maximum" in sch and node > sch["maximum"]:
            errs.append(f"{path}: {node} > {sch['maximum']}")


def validate(path):
    errs = []
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"invalid JSON: {e}"], 0
    check(data, SCHEMA, "$", errs)
    layers = data.get("decal", {}).get("decalLayers", []) if isinstance(data, dict) else []
    if "vehicleKey" not in data:
        errs.append("$: missing 'vehicleKey' (required by repo convention)")
    if len(layers) > MAX_LAYERS:
        errs.append(f"{len(layers)} layers > {MAX_LAYERS} (game limit)")
    for i, layer in enumerate(layers):
        k = layer.get("decalKey") if isinstance(layer, dict) else None
        if k is not None and k not in KEYS:
            errs.append(f"layer {i}: decalKey '{k}' not in catalog.json")
    return errs, len(layers)


def main():
    files = sys.argv[1:] or sorted(
        glob.glob(os.path.join(ROOT, "decals", "*", "*.json"))
        + glob.glob(os.path.join(ROOT, "decals", "reference", "*", "calib", "*.json")))
    files = [f for f in files if os.sep + "tools" + os.sep not in f and "decal_catalog" not in f]
    bad = 0
    for f in files:
        errs, n = validate(f)
        rel = os.path.relpath(f, ROOT)
        if errs:
            bad += 1
            print(f"FAIL {rel} ({n} layers)")
            for e in errs[:20]:
                print(f"     {e}")
        else:
            print(f"OK   {rel} ({n} layers)")
    print(f"\n{len(files) - bad}/{len(files)} valid")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
