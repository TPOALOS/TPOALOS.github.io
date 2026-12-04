#!/usr/bin/env python3
"""Generate index.html, sitemap.xml and robots.txt for https://tpoalos.github.io from tools.json.

    python3 build.py            # reads tools.json; writes the files next to this script

No dependencies, no JavaScript on the page, no external requests.
"""
import datetime
import html
import json
import os

OWNER = "TPOALOS"
SITE = "https://tpoalos.github.io/"
HERE = os.path.dirname(os.path.abspath(__file__))

def load():
    with open(os.path.join(HERE, "tools.json"), encoding="utf-8") as fh:
        return json.load(fh)


def language(t):
    return t.get("language", "Python")


def row(t):
    n = html.escape(t["name"])
    icon = '<img src="%s" width="44" height="44" alt="">' % html.escape(t["icon"]) if t.get("icon") else ""
    return '<li id="%s"%s><a href="%s">%s%s</a><span>%s</span></li>' % (
        n, ' class="app"' if icon else "", html.escape(t["url"]), icon, n, html.escape(t["description"]))


def build(groups):
    tools = [t for g in groups for t in g["tools"]]
    total = sum(1 for t in tools if language(t) == "Python")
    apps = len(tools) - total                       # the macOS apps are Swift and counted apart
    sections = []
    for g in groups:
        rows = "\n".join(row(t) for t in g["tools"])
        sections.append('<section id="%s"><h2>%s%s</h2><ul>\n%s\n</ul></section>'
                        % (g["id"], html.escape(g["title"].split(",")[0]),
                           "<small>%s</small>" % html.escape(g["note"]) if g.get("note") else "", rows))
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Tools and apps by %s" % OWNER,
          "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "item": {
                  "@type": "SoftwareSourceCode", "name": t["name"], "description": t["description"],
                  "codeRepository": t["url"], "programmingLanguage": language(t),
                  "license": "https://opensource.org/licenses/MIT", "author": {"@type": "Person", "name": OWNER}}}
              for i, t in enumerate(tools)]}
    ld_json = json.dumps(ld, indent=1).replace("</", "<\\/")
    desc = ("%d small command-line tools in pure Python with zero dependencies: AI agent safety, backups, privacy, "
            "security audits, personal finance, physics labs. Plus %d macOS apps in Swift. Open source, MIT licensed." % (total, apps))
    return TEMPLATE.format(desc=html.escape(desc, True), sections="\n".join(sections),
                           ld=ld_json, owner=OWNER, site=SITE)


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>TPOALOS</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}">
<meta property="og:type" content="website">
<meta property="og:title" content="TPOALOS">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="TPOALOS">
<meta name="twitter:description" content="{desc}">
<meta name="color-scheme" content="light dark">
<script type="application/ld+json">
{ld}
</script>
<style>
:root{{--bg:#fcfcfb;--ink:#161616;--soft:#6b6b69;--line:#e6e6e3;color-scheme:light dark}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0e0e0f;--ink:#ededeb;--soft:#8f8f8c;--line:#262627}}}}
*{{box-sizing:border-box}}
html{{scroll-padding-top:40px;-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 ui-sans-serif,-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.page{{max-width:1000px;margin:0 auto;padding:0 28px}}
a{{color:inherit;text-decoration:none}}
a:hover{{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}}
a:focus-visible{{outline:2px solid currentColor;outline-offset:4px;border-radius:2px}}
header{{padding:clamp(72px,14vw,150px) 0 clamp(56px,10vw,104px)}}
h1{{margin:0 0 18px;font:400 clamp(44px,8vw,80px)/1 ui-serif,"New York","Iowan Old Style",Palatino,Georgia,serif;letter-spacing:-.025em}}
header p{{margin:0;max-width:34em;color:var(--soft);font-size:18px;text-wrap:pretty}}
section{{display:grid;grid-template-columns:190px minmax(0,1fr);gap:0 40px;padding:26px 0 44px;border-top:1px solid var(--line)}}
h2{{margin:0;padding-top:9px;font-size:14px;font-weight:400;line-height:1.5;color:var(--soft)}}
h2 small{{display:block;font-size:13px;opacity:.85}}
ul{{list-style:none;margin:0;padding:0}}
li{{display:grid;grid-template-columns:190px minmax(0,1fr);gap:0 28px;padding:8px 0}}
li a{{font-weight:500;overflow-wrap:anywhere}}
li span{{color:var(--soft);font-size:15px;line-height:1.5;text-wrap:pretty}}
li:target{{box-shadow:-16px 0 0 var(--bg),-18px 0 0 var(--ink)}}
#main a{{font:400 23px/1.25 ui-serif,"New York","Iowan Old Style",Palatino,Georgia,serif;letter-spacing:-.01em}}
#main li{{padding:12px 0;align-items:baseline}}
#main h2{{padding-top:17px}}
.app{{align-items:center;padding:6px 0}}
.app a{{display:flex;align-items:center;gap:10px}}
.app img{{flex:none;margin:-2px 0 -2px -4px}}
footer{{display:flex;flex-wrap:wrap;gap:8px 28px;padding:30px 0 72px;border-top:1px solid var(--line);color:var(--soft);font-size:14px}}
footer p{{margin:0;flex:1 1 24em}}
@media (max-width:760px){{section{{grid-template-columns:minmax(0,1fr);padding:22px 0 30px}}h2,#main h2{{padding:0 0 10px}}}}
@media (max-width:520px){{.page{{padding:0 20px}}li,#main li{{grid-template-columns:minmax(0,1fr);gap:2px;padding:10px 0}}li:target{{box-shadow:-10px 0 0 var(--bg),-12px 0 0 var(--ink)}}}}
</style>
</head>
<body>
<div class="page">
<header>
<h1>{owner}</h1>
<p>Security and quant tools in plain Python, macOS apps in plain Swift. No dependencies, no telemetry.</p>
</header>
<main>
{sections}
</main>
<footer id="principles">
<p>The tools check, warn and report. A clean result means nothing was found, never that something is safe.</p>
<a href="https://github.com/{owner}">GitHub</a>
<span>MIT</span>
</footer>
</div>
</body>
</html>
"""


def main():
    groups = load()
    page = build(groups)
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)
    today = datetime.date.today().isoformat()
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>\n' % (SITE, today))
    with open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE)
    lines = ["# %s" % OWNER, "", "> Small command-line tools in pure Python with zero dependencies, defensive and protective only, and a few macOS apps in Swift. MIT licensed.", ""]
    for g in groups:
        lines += ["## %s" % g["title"], ""]
        lines += ["- [%s](%s): %s" % (t["name"], t["url"], t["description"]) for t in g["tools"]]
        lines.append("")
    with open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("wrote index.html (%d KB), sitemap.xml, robots.txt, llms.txt" % (len(page) // 1024))


if __name__ == "__main__":
    main()
