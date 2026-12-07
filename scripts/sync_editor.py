#!/usr/bin/env python3
"""Copy the live site (index.html + vercel.json) into the visual editor (editor/index.html).

Run after any change to index.html, so the editor's built-in version
(what its Reset button returns to) matches the live site.
Usage: python3 scripts/sync_editor.py
"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
site = (root / "index.html").read_text(encoding="utf-8")
ed_path = root / "editor" / "index.html"
ed = ed_path.read_text(encoding="utf-8")

def grab(pattern, text, what):
    m = re.search(pattern, text, re.S)
    if not m:
        sys.exit(f"Could not find the {what} in index.html")
    return m.group(1).strip("\n")

head = grab(r"<head>\n(.*?)\n<style>", site, "head")
css = grab(r"<style>\n?(.*?)</style>", site, "styles")
body = grab(r"<body>\n(.*?)\n<script>", site, "page body")
js = grab(r"<script>\n?(.*?)</script>\s*</body>", site, "page script")
# the live page marks the current nav link; the editor works that out itself
body = re.sub(r'(<a href="#[a-z]+") class="(?:on)?"', r"\1", body)

def put(pattern, new, text, what):
    out, n = re.subn(pattern, lambda m: m.group(1) + new + m.group(2), text, count=1, flags=re.S)
    if n != 1:
        sys.exit(f"Could not find the {what} slot in editor/index.html")
    return out

ed = put(r'(<script type="text/plain" id="site-head">\n).*?(\n</script>)', head, ed, "head")
ed = put(r'(<style id="site-css">\n).*?(\n</style>)', css.strip("\n"), ed, "styles")
ed = put(r'(<div id="site">\n\n).*?(\n\n</div>\n\n<div id="ed-help")', body, ed, "page body")
ed = put(r'(<script id="site-js">\n).*?(\n</script>)', js.strip("\n"), ed, "page script")

vercel = json.dumps(json.loads((root / "vercel.json").read_text()), indent=2) + "\n"
ed, n = re.subn(r"zip\.file\('vercel\.json', .*?\);", lambda m: "zip.file('vercel.json', " + json.dumps(vercel) + ");", ed, count=1)
if n != 1:
    sys.exit("Could not find the vercel.json export line in editor/index.html")

ed_path.write_text(ed, encoding="utf-8")
print("editor/index.html now matches index.html")
