# Builds the GitHub profile README header + buttons in the site's hero style.
# GitHub serves README SVGs as <img>, which can't load web fonts, so the site's woff2 subsets are inlined.
import base64, sys
from pathlib import Path

media = Path(sys.argv[1])  # <site>/.next/static/media
out = Path(sys.argv[2])
FONTS = {
    "Space Grotesk": "237858b39a32779d-s.p.2cyn07wtgehh0.woff2",
    "IBM Plex Sans": "48eea41d8317494f-s.p.0wiir8udbzjvx.woff2",
    "JetBrains Mono": "9a321a2c78eff0b5-s.p.1bkzbscqrt8rl.woff2",
}

def face(*families):
    return "".join(
        f"@font-face{{font-family:'{f}';src:url(data:font/woff2;base64,{base64.b64encode((media / FONTS[f]).read_bytes()).decode()}) format('woff2');font-weight:100 900}}"
        for f in families
    )

BG, FG, ACCENT, PANEL = "#0b0c0a", "#e9ebe4", "#c5f24a", "#121410"
LINE = "rgba(233,235,228,0.1)"
MONO = "'JetBrains Mono',ui-monospace,monospace"
DISPLAY = "'Space Grotesk',ui-sans-serif,sans-serif"
SANS = "'IBM Plex Sans',ui-sans-serif,sans-serif"

# Mirrors the `spec` panel on the home page; values pre-wrapped to fit the column.
spec = [
    ("based", ["Kochi, Kerala, India"]),
    ("backend", ["TypeScript, Node.js, NestJS,", "PostgreSQL"]),
    ("frontend", ["Next.js, React,", "React Native (CLI & Expo)"]),
    ("infra", ["AWS (RDS, S3, EC2), GitHub", "Actions CI/CD, Vercel"]),
]
bio = [
    "Architecting scalable backend systems, multi-tenant platforms,",
    "and cross-platform web & mobile applications. Currently a",
    "Software Engineer at TechTaliya Informatics.",
]

W, H = 1000, 480
px, py, pw = 588, 150, 372
rows, y = [], py + 44
for i, (k, vs) in enumerate(spec):
    h = 22 + 18 * len(vs)
    rows.append(f'<g class="row" style="animation-delay:{1.5 + i * 0.12:.2f}s">')
    if i:
        rows.append(f'<line x1="{px}" x2="{px + pw}" y1="{y}" y2="{y}" stroke="{LINE}"/>')
    rows.append(f'<text x="{px + 20}" y="{y + 25}" class="mono k">{k}</text>')
    rows += [f'<text x="{px + 108}" y="{y + 25 + j * 18}" class="mono v">{v.replace("&", "&amp;")}</text>' for j, v in enumerate(vs)]
    rows.append("</g>")
    y += h
ph = y - py

hero = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Govind Sankar, Full-Stack Software Engineer">
<style>{face("Space Grotesk", "IBM Plex Sans", "JetBrains Mono")}
.mono{{font-family:{MONO}}}
.prompt{{font-size:14px;fill:{FG};fill-opacity:.5}}
.name{{font-family:{DISPLAY};font-size:96px;font-weight:700;letter-spacing:-4.3px;fill:{FG}}}
.head{{font-family:{DISPLAY};font-size:22px;font-weight:500;fill:{FG};fill-opacity:.85}}
.bio{{font-family:{SANS};font-size:15.5px;fill:{FG};fill-opacity:.6}}
.k{{font-size:12.5px;fill:{FG};fill-opacity:.4}}
.v{{font-size:12.5px;fill:{FG};fill-opacity:.8}}
.st{{font-size:12.5px;fill:{FG};fill-opacity:.5}}
#type{{animation:type .6s steps(6) .2s both}}
.up{{animation:up .7s cubic-bezier(.2,.7,.2,1) both}}
.row{{animation:up .5s ease-out both}}
#cursor{{animation:blink 1s steps(1) infinite}}
#pulse{{animation:pulse 2s ease-in-out infinite;transform-origin:{px + 22}px {py + 22}px}}
@keyframes type{{from{{width:0}}to{{width:56px}}}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes pulse{{50%{{opacity:.35;transform:scale(.7)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}#type{{width:56px}}}}
</style>
<defs>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1" fill="{FG}" fill-opacity=".12"/></pattern>
<radialGradient id="fade" cx=".3" cy=".4" r=".75" gradientTransform="translate(.3 .4) scale(1 .6) translate(-.3 -.4)"><stop offset=".2" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<clipPath id="typeclip"><rect id="type" x="58" y="80" width="56" height="24"/></clipPath>
<filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>
<text x="40" y="98" class="mono prompt"><tspan fill="{ACCENT}" fill-opacity="1">$</tspan></text>
<text x="58" y="98" class="mono prompt" clip-path="url(#typeclip)">whoami</text>
<g class="up" style="animation-delay:.7s"><text x="36" y="196" class="name">Govind</text></g>
<g class="up" style="animation-delay:.82s"><text x="36" y="287" class="name">Sankar<tspan id="cursor" fill="{ACCENT}">_</tspan></text></g>
<g class="up" style="animation-delay:1.1s"><text x="40" y="340" class="head">Full-Stack Software Engineer</text></g>
<g class="up" style="animation-delay:1.25s">{"".join(f'<text x="40" y="{378 + i * 25}" class="bio">{l.replace("&", "&amp;")}</text>' for i, l in enumerate(bio))}</g>
<g class="up" style="animation-delay:1.35s">
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<circle id="pulse" cx="{px + 22}" cy="{py + 22}" r="4" fill="{ACCENT}" filter="url(#glow)"/>
<text x="{px + 36}" y="{py + 26}" class="mono st">status: open to opportunities</text>
<line x1="{px}" x2="{px + pw}" y1="{py + 44}" y2="{py + 44}" stroke="{LINE}"/>
{"".join(rows)}
</g>
</svg>'''

def button(label, solid):
    w = round(len(label) * 7.85) + 42
    fill, text, stroke = (ACCENT, BG, "none") if solid else (BG, FG, "rgba(233,235,228,0.18)")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="44" viewBox="0 0 {w} 44" role="img" aria-label="{label}">
<style>{face("JetBrains Mono")}</style>
<rect x=".5" y=".5" width="{w - 1}" height="43" rx="6" fill="{fill}" stroke="{stroke}"/>
<text x="{w / 2}" y="27" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="500" fill="{text}">{label}</text>
</svg>'''

out.mkdir(parents=True, exist_ok=True)
(out / "hero.svg").write_text(hero)
(out / "btn-work.svg").write_text(button("./explore-architecture", True))
(out / "btn-contact.svg").write_text(button("./get-in-touch", False))
assert "Sankar" in hero and hero.count("<g") == hero.count("</g>"), "malformed hero svg"
print("ok", {p.name: p.stat().st_size for p in out.glob("*.svg")})
