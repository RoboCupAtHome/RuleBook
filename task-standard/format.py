#!/usr/bin/env python3
"""Rewrite task JSON files with one scoring line and one setup item per line.

Usage: python3 format.py tasks/*.json

Only the layout changes, never the content: the script reads the file again
after writing and stops if the data differ. Standard library only.
"""
import json, re, sys

def one(d):
    """A dict of simple values on one line."""
    return "{ " + ", ".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in d.items()) + " }"

def item(it, pad):
    base = {k: v for k, v in it.items() if k not in ("modifiers", "penalties")}
    subs = [(k, it[k]) for k in ("modifiers", "penalties") if it.get(k)]
    if not subs:
        return pad + one(base)
    head = one(base)[:-2]                      # without the closing " }"
    parts = []
    for k, lst in subs:
        rows = (",\n").join(pad + " " * 6 + one(s) for s in lst)
        parts.append(f'{pad}  {json.dumps(k)}: [\n{rows} ]')
    return pad + head + ",\n" + ",\n".join(parts) + " }"

def sections(secs, pad):
    out = []
    for s in secs:
        lines = ",\n".join(item(i, pad + " " * 12) for i in s["items"])
        kind = "".join(f'{pad}        {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)},\n'
                       for k, v in s.items() if k not in ("heading", "items"))
        head = f'{pad}        "heading": {json.dumps(s["heading"], ensure_ascii=False)},\n' if "heading" in s else ""
        out.append(f'{pad}    {{\n{head}{kind}'
                   f'{pad}        "items": [\n{lines}\n{pad}        ]\n{pad}    }}')
    return "[\n" + ",\n".join(out) + f"\n{pad}]"

def format_file(path):
    data = json.load(open(path, encoding="utf8"))
    secs = data["scoresheet"]["sections"]
    data["scoresheet"]["sections"] = "@@SECTIONS@@"
    text = json.dumps(data, indent=4, ensure_ascii=False)
    # setup items and other simple entries with a name: one per line
    text = re.sub(r'\{\n\s+"name": [^{}\[\]]*?\n\s+\}', lambda m: one(json.loads(m.group())), text)
    text = text.replace('"@@SECTIONS@@"', sections(secs, " " * 8))
    text += "\n"
    data["scoresheet"]["sections"] = secs
    if json.loads(text) != data:
        sys.exit(f"error: {path}: the data changed while formatting, file not written")
    open(path, "w", encoding="utf8").write(text)

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    for p in sys.argv[1:]: format_file(p)
