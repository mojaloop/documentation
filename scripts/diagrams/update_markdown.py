"""Point Markdown image references at the redrawn SVGs.

Usage: python3 scripts/diagrams/update_markdown.py rows.json
rows.json: list of [row, idx, md_path, heading, image_ref, line, ...] (exported from the images_analysis sheet).
Only references whose .svg sibling exists are changed; everything else is reported.
"""
import json, os, re, sys, urllib.parse

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
rows = json.load(open(sys.argv[1]))
changed, skipped = {}, []
for r in rows:
    row, md, ref = r[0], r[2], r[4]
    if not ref:
        continue
    if ref.startswith("/"):
        img = os.path.join(ROOT, "docs/.vuepress/public", urllib.parse.unquote(ref).lstrip("/"))
    else:
        img = os.path.normpath(os.path.join(ROOT, os.path.dirname(md), urllib.parse.unquote(ref)))
    svg = os.path.splitext(img)[0] + ".svg"
    mdp = os.path.join(ROOT, md)
    if not os.path.exists(svg):
        skipped.append((row, md, ref, "no svg (image missing)" if not os.path.exists(img) else "no svg"))
        continue
    new = re.sub(r"\.(png|jpe?g)$", ".svg", ref, flags=re.I)
    text = open(mdp, encoding="utf-8").read()
    n = text.count(ref)
    if n == 0:
        skipped.append((row, md, ref, "already updated" if new in text else "ref not found in md"))
        continue
    open(mdp, "w", encoding="utf-8").write(text.replace(ref, new))
    changed.setdefault(md, 0)
    changed[md] += n
print(f"updated {sum(changed.values())} references in {len(changed)} files")
for m, c in sorted(changed.items()):
    print(f"  {c:3d}  {m}")
print("not changed:")
for s in skipped:
    print("  row %s  %s  %s  -> %s" % s)
