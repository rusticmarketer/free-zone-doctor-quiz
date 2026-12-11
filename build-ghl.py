#!/usr/bin/env python3
"""Builds the three GoHighLevel custom-code blocks (ghl/*.html) from index.html.
Paste each file into the Custom Code element of the matching funnel step."""
import pathlib, re, sys
root = pathlib.Path(__file__).parent
CDN = "https://cdn.jsdelivr.net/gh/rusticmarketer/free-zone-doctor-quiz@main/"
URLS = {"quiz": "/diagnosis-page", "qualified": "/qualified-page", "not-qualified": "/not-qualified-page"}  # funnel step paths
src = (root / "index.html").read_text()
lines = src.split("\n")
head = "\n".join(l for l in lines[9:30])                       # font links + first <style>
body = src.split("<body>", 1)[1].split("</body>", 1)[0]
def rep(s, old, new, n=1):
    assert s.count(old) == n, (old, s.count(old)); return s.replace(old, new)
body = rep(body, 'src="habitat-logo.png"', f'src="{CDN}habitat-logo.png"')
body = rep(body, 'src="zones/${z}.png"', f'src="{CDN}zones/${{z}}.png"')
body = rep(body, """const PAGE = (document.querySelector('meta[name="fzd-page"]')||{}).content || "quiz";""",
           'const PAGE = window.FZD_PAGE || "quiz";')
body = rep(body, 'location.href = "./"', 'location.href = window.FZD_URLS.quiz')
body = rep(body, 'location.replace("./")', 'location.replace(window.FZD_URLS.quiz)')
body = rep(body, 'location.href = result.qualified ? "qualified/" : "not-qualified/"',
           'location.href = result.qualified ? window.FZD_URLS.qualified : window.FZD_URLS.notQualified')
out = root / "ghl"; out.mkdir(exist_ok=True)
GHL_RESET = ('<style>.c-section:has(#fzd-app),.c-section:has(#fzd-app) .c-row,.c-section:has(#fzd-app) .c-column'
             '{padding:0!important;margin:0!important}.c-section:has(#fzd-app) .inner{max-width:none!important;width:100%!important}</style>')
app = GHL_RESET + "\n" + "\n".join(l.strip() for l in (head + "\n" + body.strip()).split("\n") if l.strip())
(out / "app.html").write_text(app + "\n")
print("app", len(app), "chars")
SHA = sys.argv[1] if len(sys.argv) > 1 else "main"
for page in ["quiz", "qualified", "not-qualified"]:
    loader = (f'<div id="fzd-app"></div>\n<script>\nwindow.FZD_PAGE="{page}";\n'
      f'window.FZD_URLS={{quiz:"{URLS["quiz"]}",qualified:"{URLS["qualified"]}",notQualified:"{URLS["not-qualified"]}"}};\n'
      f'fetch("https://cdn.jsdelivr.net/gh/rusticmarketer/free-zone-doctor-quiz@{SHA}/ghl/app.html").then(function(r){{if(!r.ok)throw 0;return r.text()}}).then(function(h){{\n'
      'var el=document.getElementById("fzd-app");el.innerHTML=h;\n'
      'el.querySelectorAll("script").forEach(function(o){var s=document.createElement("script");s.textContent=o.textContent;o.replaceWith(s)})\n'
      '}).catch(function(){document.getElementById("fzd-app").innerHTML="<p style=\'padding:40px;font-family:sans-serif\'>The diagnosis did not load. Please refresh the page.</p>"});\n</script>\n')
    (out / f"loader-{page}.html").write_text(loader)
for page in ["quiz", "qualified", "not-qualified"]:
    cfg = (f'<script>window.FZD_PAGE="{page}";window.FZD_URLS={{quiz:"{URLS["quiz"]}",'
           f'qualified:"{URLS["qualified"]}",notQualified:"{URLS["not-qualified"]}"}};</script>\n')
    (out / f"{page}.html").write_text(cfg + head + "\n" + body.strip() + "\n")
    print(page, len((out / f"{page}.html").read_text()), "chars")
