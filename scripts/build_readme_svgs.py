# Builds the profile README images in the style of gvndsxnkr.in, from the site's own content and fonts.
# Usage: python3 scripts/build_readme_svgs.py <path-to-site-repo> assets
# The site must have been built (`next build` or `next dev`) so .next/ holds its font files.
# GitHub serves README SVGs as <img>, which can't load web fonts or follow links, so fonts are inlined
# and each clickable thing is its own image wrapped in a link in README.md.
import base64, hashlib, json, re, sys, textwrap
from html import escape
from pathlib import Path

site, out = Path(sys.argv[1]), Path(sys.argv[2])
data = json.loads((site / "src/app/portfolio.json").read_text())
profile, projects, notes, skills = data["profile"], data["projects"], data["notes"], data["skills"]

# next/font emits one @font-face per subset; the basic-latin one has `unicode-range:U+??`.
css = "".join(p.read_text() for p in (site / ".next/static").rglob("*.css"))
FONTS = {}
for rule in css.split("}"):
    if "@font-face" in rule and "U+??," in rule:
        fam = re.search(r"font-family:([^;]+);", rule).group(1).strip("'\"")
        FONTS[fam] = site / ".next/static/media" / re.search(r"url\(\.\./media/([^)]+)\)", rule).group(1)
assert {"Space Grotesk", "IBM Plex Sans", "JetBrains Mono"} <= FONTS.keys(), f"fonts not found in .next: {FONTS}"

BG, FG, ACCENT, PANEL = "#0b0c0a", "#e9ebe4", "#c5f24a", "#121410"
LINE = "rgba(233,235,228,0.1)"
W = 1000

def svg(h, label, body, fonts=("Space Grotesk", "IBM Plex Sans", "JetBrains Mono"), w=W, bg=True, extra_css=""):
    faces = "".join(
        f"@font-face{{font-family:'{f}';src:url(data:font/woff2;base64,{base64.b64encode(FONTS[f].read_bytes()).decode()}) format('woff2');font-weight:100 900}}"
        for f in fonts
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<style>{faces}
.mono{{font-family:'JetBrains Mono',ui-monospace,monospace}}
.display{{font-family:'Space Grotesk',ui-sans-serif,sans-serif}}
.sans{{font-family:'IBM Plex Sans',ui-sans-serif,sans-serif}}
.up{{animation:up .7s cubic-bezier(.2,.7,.2,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
{extra_css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
{f'<rect width="{w}" height="{h}" rx="12" fill="{BG}"/>' if bg else ""}
{body}
</svg>'''

def t(x, y, s, cls, size, op=1, fill=FG, extra=""):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" fill-opacity="{op}" {extra}>{escape(s)}</text>'

# Lucide icons the site uses (lucide-react, 24x24 grid, stroke 2).
ICONS = {"arrow-right": ["M5 12h14", "m12 5 7 7-7 7"], "arrow-up-right": ["M7 7h10v10", "M7 17 17 7"]}

def icon(name, x, y, size, op=1, color=FG):
    paths = "".join(f'<path d="{d}"/>' for d in ICONS[name])
    return (f'<g transform="translate({x} {y}) scale({size / 24})" fill="none" stroke="{color}" stroke-opacity="{op}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{paths}</g>')

def heading(label, title, more=None):
    """The site's Section heading: `// label` in accent mono, title in display type, optional `more` link with arrow."""
    parts = [t(40, 52, f"// {label}", "mono", 13, fill=ACCENT),
             t(40, 92, title, "display", 32, extra='font-weight="600" letter-spacing="-0.64"')]
    if more:
        parts.append(t(W - 62, 90, more, "mono", 13, op=.7, extra='text-anchor="end"'))
        parts.append(icon("arrow-right", W - 54, 79, 14, .7))
    return "".join(parts)

# ---- hero: mirrors the home page hero ----
spec = [
    ("based", profile["location"]),
    ("backend", ", ".join(skills["backendAndData"][:4])),
    ("frontend", ", ".join(skills["frontendAndMobile"][:3])),
    ("infra", ", ".join(skills["cloudDevOpsAndSystems"][:3])),
]
first, last = profile["name"].split(" ", 1)
open_ = profile["availability"]["status"] == "open_to_opportunities"
H, px, py, pw = 480, 588, 150, 372
rows, y = [], py + 44
for i, (k, v) in enumerate(spec):
    vs = textwrap.wrap(v, 33)
    rows.append(f'<g class="up" style="animation-delay:{1.5 + i * .12:.2f}s">')
    if i:
        rows.append(f'<line x1="{px}" x2="{px + pw}" y1="{y}" y2="{y}" stroke="{LINE}"/>')
    rows.append(t(px + 20, y + 25, k, "mono", 12.5, .4))
    rows += [t(px + 108, y + 25 + j * 18, s, "mono", 12.5, .8) for j, s in enumerate(vs)]
    rows.append("</g>")
    y += 22 + 18 * len(vs)
bio = textwrap.wrap(profile["bio"], 62)
hero = svg(H, f"{profile['name']}, {profile['headline']}", f'''
<defs>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1" fill="{FG}" fill-opacity=".12"/></pattern>
<radialGradient id="fade" cx=".3" cy=".4" r=".75" gradientTransform="translate(.3 .4) scale(1 .6) translate(-.3 -.4)"><stop offset=".2" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<clipPath id="typeclip"><rect id="type" x="58" y="80" width="56" height="24"/></clipPath>
<filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>
{t(40, 98, "$", "mono", 14, fill=ACCENT)}
<g clip-path="url(#typeclip)">{t(58, 98, "whoami", "mono", 14, .5)}</g>
<g class="up" style="animation-delay:.7s">{t(36, 196, first, "display name", 96)}</g>
<g class="up" style="animation-delay:.82s"><text x="36" y="287" class="display name" font-size="96" fill="{FG}">{escape(last)}<tspan id="cursor" fill="{ACCENT}">_</tspan></text></g>
<g class="up" style="animation-delay:1.1s">{t(40, 340, profile["headline"], "display", 22, .85, extra='font-weight="500"')}</g>
<g class="up" style="animation-delay:1.25s">{"".join(t(40, 378 + i * 25, s, "sans", 15.5, .6) for i, s in enumerate(bio))}</g>
<g class="up" style="animation-delay:1.35s">
<rect x="{px}" y="{py}" width="{pw}" height="{y - py}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<circle id="pulse" cx="{px + 22}" cy="{py + 22}" r="4" fill="{ACCENT if open_ else FG}" fill-opacity="{1 if open_ else .3}" filter="url(#glow)"/>
{t(px + 36, py + 26, "status: open to opportunities" if open_ else "status: not looking", "mono", 12.5, .5)}
<line x1="{px}" x2="{px + pw}" y1="{py + 44}" y2="{py + 44}" stroke="{LINE}"/>
{"".join(rows)}
</g>''', extra_css=f'''.name{{font-weight:700;letter-spacing:-4.3px}}
#type{{animation:type .6s steps(6) .2s both}}
#cursor{{animation:blink 1s steps(1) infinite}}
#pulse{{animation:pulse 2s ease-in-out infinite;transform-origin:{px + 22}px {py + 22}px}}
@keyframes type{{from{{width:0}}to{{width:56px}}}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes pulse{{50%{{opacity:.35;transform:scale(.7)}}}}
@media (prefers-reduced-motion:reduce){{#type{{width:56px}}}}''')

def button(label, solid):
    w = round(len(label) * 7.85) + 42
    fill, text, stroke = (ACCENT, BG, "none") if solid else (BG, FG, "rgba(233,235,228,0.18)")
    return svg(44, label, f'''<rect x=".5" y=".5" width="{w - 1}" height="43" rx="6" fill="{fill}" stroke="{stroke}"/>
{t(w / 2, 27, label, "mono", 13, fill=text, extra='text-anchor="middle" font-weight="500"')}''', fonts=("JetBrains Mono",), w=w, bg=False)

# ---- work: one linked card per project, like the home page ProjectRow ----
def project(p, i):
    summary = textwrap.wrap(p["summary"], 92)
    ty = 120 + 24 * len(summary) + 10
    tags = "".join(f'<tspan dx="{12 if j else 0}" fill-opacity=".25">#</tspan><tspan fill-opacity=".55">{escape(s)}</tspan>' for j, s in enumerate(p["tags"][:5]))
    nda = f'<tspan dx="8" fill="{ACCENT}" fill-opacity=".8">[nda]</tspan>' if p["isStealth"] else ""
    return svg(ty + 34, p["title"], f'''<g class="up">
{t(40, 54, f"{i + 1:02d}", "mono", 13, .35)}
<text x="96" y="54" class="mono" font-size="12" fill="{FG}" fill-opacity=".45">{escape(p["category"])}{nda}</text>
{t(96, 88, p["title"], "display", 22, extra='font-weight="600" letter-spacing="-0.22"')}
{"".join(t(96, 120 + j * 24, s, "sans", 15, .6) for j, s in enumerate(summary))}
<text x="96" y="{ty}" class="mono" font-size="12" fill="{FG}">{tags}</text>
{icon("arrow-right", W - 58, 42, 18, .3)}
</g>''')

# ---- notes: heading + rows like the home page list ----
def notes_card():
    rows, y = [], 130
    for n in notes[:3]:
        rows.append(f'<line x1="40" x2="{W - 40}" y1="{y}" y2="{y}" stroke="{LINE}"/>')
        rows.append(t(40, y + 34, n["title"], "sans", 15, .85))
        rows.append(t(W - 40, y + 34, n["readTime"], "mono", 13.5, .4, extra='text-anchor="end"'))
        y += 56
    rows.append(f'<line x1="40" x2="{W - 40}" y1="{y}" y2="{y}" stroke="{LINE}"/>')
    return svg(y + 36, "Engineering notes", f'<g class="up">{heading("notes", "Engineering notes", "all notes")}{"".join(rows)}</g>')

# ---- contact: heading + the "Hiring a full-stack engineer?" panel ----
def contact_card():
    aside = textwrap.wrap(f"Open to: {'; '.join(profile['availability']['tracks'])}.", 34)
    ax, ay, aw, ah = 420, 40, W - 460, 120
    return svg(200, "Let's talk", f'''<g class="up">{heading("contact", "Let's talk")}
{"".join(t(40, 128 + j * 22, s, "sans", 14, .5) for j, s in enumerate(aside))}
<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
{t(ax + 32, ay + 68, "Hiring a full-stack engineer?", "display", 24, extra='font-weight="500"')}
<rect x="{ax + aw - 132}" y="{ay + 38}" width="100" height="44" rx="6" fill="{ACCENT}"/>
{t(ax + aw - 82, ay + 65, "./contact", "mono", 13, fill=BG, extra='text-anchor="middle" font-weight="500"')}
</g>''')

out.mkdir(parents=True, exist_ok=True)
files = {
    "hero.svg": hero,
    "btn-work.svg": button("./explore-architecture", True),
    "btn-contact.svg": button("./get-in-touch", False),
    "work.svg": svg(130, "Selected work", f'<g class="up">{heading("work", "Selected work", "all work")}</g>'),
    "notes.svg": notes_card(),
    "contact.svg": contact_card(),
}
# Contact page social rows; GitHub is skipped since the README already lives there.
for label, href in profile["contact"]["socials"].items():
    if label != "github":
        files[f"social-{label}.svg"] = svg(64, f"{label}: {href}", f'''<g class="up">
{t(40, 37, label, "mono", 14, .4)}
{t(156, 37, href.replace("https://", ""), "mono", 14, .85)}
{icon("arrow-up-right", W - 56, 24, 16, .3)}
</g>''', fonts=("JetBrains Mono",))
for i, p in enumerate(projects[:3]):  # same three as the home page; README.md links them in this order
    files[f"project-{i + 1}.svg"] = project(p, i)
# GitHub's raw CDN ignores query strings and caches by path, so each file name carries a content hash:
# a changed image gets a new URL, and README.md (next to the assets folder) is repointed to it.
readme = out.parent / "README.md"
md = readme.read_text()
for name, body in files.items():
    assert body.count("<g") == body.count("</g>"), f"malformed {name}"
    stem = name.removesuffix(".svg")
    hashed = f"{stem}.{hashlib.sha256(body.encode()).hexdigest()[:8]}.svg"
    for old in [out / name, *out.glob(f"{stem}.????????.svg")]:
        old.unlink(missing_ok=True)
    (out / hashed).write_text(body)
    md = re.sub(rf'{out.name}/{re.escape(stem)}(\.[0-9a-f]{{8}})?\.svg(\?v=\d+)?"', f'{out.name}/{hashed}"', md)
readme.write_text(md)
print("built", ", ".join(files), "| projects:", ", ".join(p["id"] for p in projects[:3]))
