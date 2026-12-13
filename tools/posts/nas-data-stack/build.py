import glob, os, sys

# fonts: npm pack @fontsource/bricolage-grotesque @fontsource/public-sans @fontsource/jetbrains-mono, untar each
F = os.environ.get("FONT_DIR", "fonts")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "../../../assets/posts/nas-data-stack/stack.png")
def ff(fam, pkg, w):
    p = glob.glob(f"{F}/fontsource-{pkg}*/package/files/{pkg}-latin-{w}-normal.woff2")[0]
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{os.path.abspath(p)}') format('woff2');}}"

fonts = "".join([ff("Bricolage", "bricolage-grotesque", w) for w in (500, 700, 800)] +
                [ff("Public", "public-sans", w) for w in (400, 500, 600, 700)] +
                [ff("Mono", "jetbrains-mono", w) for w in (400, 500)])

INK, SOFT, FAINT, RULE = "#1f2326", "#565c60", "#858a87", "#d3d6d2"
PAPER, CARD, TAPE, TAPED = "#f3f4f2", "#fbfbfa", "#ff2e88", "#c2005e"
W, H = 1200, 700

out = []
def a(s): out.append(s)

def card(x, y, w, h, title, sub, accent=False, tag=None):
    stroke = TAPE if accent else INK
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CARD}" stroke="{stroke}" stroke-width="{2 if accent else 1.5}"/>')
    a(f'<text x="{x+16}" y="{y+30}" class="ct">{title}</text>')
    a(f'<text x="{x+16}" y="{y+52}" class="cs">{sub}</text>')
    if tag:
        a(f'<text x="{x+w-14}" y="{y+29}" class="tg" text-anchor="end">{tag}</text>')

def arrow(x1, y1, x2, y2, color=INK, dash=False, head=True):
    d = ' stroke-dasharray="6 5"' if dash else ''
    m = f' marker-end="url(#{"ah" if color==INK else "ahp"})"' if head else ''
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.75"{d}{m}/>')

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'''<defs>
<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#e5e7e4" stroke-width="1"/></pattern>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker>
<marker id="ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{TAPE}"/></marker>
</defs>''')

# sheet
a(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
a(f'<rect x="24" y="24" width="{W-48}" height="{H-48}" fill="url(#g)"/>')
a(f'<rect x="16" y="16" width="{W-32}" height="{H-32}" fill="none" stroke="{INK}" stroke-width="2"/>')
a(f'<rect x="24" y="24" width="{W-48}" height="{H-48}" fill="none" stroke="{INK}" stroke-width="0.75"/>')

a('<g transform="translate(0,-60)">')
# header
# legend
lx = 760
a(f'<line x1="{lx}" y1="104" x2="{lx+40}" y2="104" stroke="{INK}" stroke-width="1.75" marker-end="url(#ah)"/>')
a(f'<text x="{lx+52}" y="109" class="lg">data</text>')
a(f'<line x1="{lx+110}" y1="104" x2="{lx+150}" y2="104" stroke="{TAPE}" stroke-width="1.75" stroke-dasharray="6 5" marker-end="url(#ahp)"/>')
a(f'<text x="{lx+162}" y="109" class="lg">access + alerts</text>')
a(f'<line x1="{lx+300}" y1="104" x2="{lx+340}" y2="104" stroke="{SOFT}" stroke-width="3"/>')
a(f'<text x="{lx+352}" y="109" class="lg">power</text>')

# NAS boundary
NX, NY, NW, NH = 268, 148, 892, 452
a(f'<rect x="{NX}" y="{NY}" width="{NW}" height="{NH}" rx="16" fill="{PAPER}" fill-opacity="0.72" stroke="{INK}" stroke-width="2.25"/>')
a(f'<rect x="{NX+24}" y="{NY-15}" width="360" height="30" rx="15" fill="{INK}"/>')
a(f'<text x="{NX+42}" y="{NY+5}" class="tab">NAS</text>')
a(f'<text x="{NX+86}" y="{NY+5}" class="tab2">Docker containers, managed in Portainer</text>')

# column A: ingest
AX, AW = 322, 220
ys = [184, 276, 368]
card(AX, ys[0], AW, 70, "n8n", "schedules, fetches APIs", tag="IN")
card(AX, ys[1], AW, 70, "FastAPI worker", "Python jobs", tag="IN")
card(AX, ys[2], AW, 70, "Home Assistant", "lights, scenes, history", tag="IN")

# cylinder
cx, top, bot, rx, ry = 714, 206, 438, 112, 24
a(f'<path d="M{cx-rx} {top} V{bot} A{rx} {ry} 0 0 0 {cx+rx} {bot} V{top}" fill="{CARD}" stroke="{INK}" stroke-width="2.25"/>')
a(f'<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="{TAPE}" stroke="{INK}" stroke-width="2.25"/>')
a(f'<path d="M{cx-rx} {top+30} A{rx} {ry} 0 0 0 {cx+rx} {top+30}" fill="none" stroke="{RULE}" stroke-width="1.5"/>')
a(f'<text x="{cx}" y="{top+80}" class="db" text-anchor="middle">Postgres</text>')
a(f'<text x="{cx}" y="{top+108}" class="db2" text-anchor="middle">+ PostGIS</text>')
a(f'<text x="{cx}" y="{top+136}" class="cs" text-anchor="middle">one server, many schemas</text>')
chips = ["baseball", "cad", "maps", "home"]
for i, c in enumerate(chips):
    x = cx - 90 + (i % 2) * 94
    y = top + 154 + (i // 2) * 32
    a(f'<rect x="{x}" y="{y}" width="86" height="25" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.25"/>')
    a(f'<text x="{x+43}" y="{y+17}" class="mono" text-anchor="middle">{c}</text>')

# ingest arrows -> db
for y, ty in zip(ys, [262, 318, 374]):
    arrow(AX + AW, y + 35, cx - rx - 6, ty)

# column C: outputs
CX, CW = 904, 230
card(CX, ys[0], CW, 70, "Desk displays", "LED ticker, pixel clock", tag="OUT")
card(CX, ys[1], CW, 70, "Custom web pages", "maps, stats, status", tag="OUT")
card(CX, ys[2], CW, 70, "Gotify", "push alerts to my phone", accent=True)
arrow(cx + rx + 2, 262, CX - 6, ys[0] + 35)
arrow(cx + rx + 2, 318, CX - 6, ys[1] + 35)

# health checks (dashed pink, routed under the db)
hy = 474
a(f'<path d="M{AX} {ys[0]+35} H{AX-24} V{hy} H{CX+CW/2} V{ys[2]+70+8}" fill="none" stroke="{TAPE}" stroke-width="1.75" stroke-dasharray="6 5" marker-end="url(#ahp)"/>')
a(f'<path d="M{AX} {ys[1]+35} H{AX-24}" fill="none" stroke="{TAPE}" stroke-width="1.75" stroke-dasharray="6 5"/>')
a(f'<circle cx="{AX-24}" cy="{ys[1]+35}" r="3.5" fill="{TAPE}"/>')
a(f'<text x="{cx}" y="{hy+20}" class="hc" text-anchor="middle">health checks from n8n + the worker</text>')

# supporting cast
sy = 528
a(f'<line x1="{NX+20}" y1="{sy-14}" x2="{NX+NW-20}" y2="{sy-14}" stroke="{RULE}" stroke-width="1"/>')
a(f'<text x="{AX}" y="{sy+24}" class="kk2">ALSO ON BOARD</text>')
x = AX + 128
for c in ["wiki", "notes", "DNS ad-blocking", "media server", "web server"]:
    w = 22 + len(c) * 8.3
    a(f'<rect x="{x}" y="{sy+5}" width="{w}" height="28" rx="14" fill="{CARD}" stroke="{INK}" stroke-width="1.25"/>')
    a(f'<text x="{x+w/2}" y="{sy+24}" class="pill" text-anchor="middle">{c}</text>')
    x += w + 10

# left zone: remote access
a(f'<text x="48" y="232" class="kk2">YOU, ANYWHERE</text>')
card(48, 246, 176, 70, "Phone + laptop", "VPN only")
arrow(224, 281, NX - 4, 281, color=TAPE, dash=True)
a(f'<text x="48" y="342" class="mono2">Tailscale, NAS as</text>')
a(f'<text x="48" y="360" class="mono2">subnet router.</text>')
a(f'<text x="48" y="384" class="mono2" style="fill:{TAPED}">No open ports.</text>')

a(f'<text x="48" y="472" class="kk2">CODE</text>')
card(48, 486, 176, 70, "GitHub repos", "mirrored nightly")
arrow(224, 521, NX - 4, 521)

# below: UPS + backup
UY = 640
card(322, UY, 220, 70, "UPS", "clean shutdown on outage")
a(f'<line x1="432" y1="{UY}" x2="432" y2="{NY+NH}" stroke="{SOFT}" stroke-width="3"/>')
a(f'<text x="442" y="{UY-14}" class="mono2">power + USB signal</text>')
card(600, UY, 230, 70, "Second NAS", "backup target")
a(f'<line x1="542" y1="{UY+35}" x2="600" y2="{UY+35}" stroke="{SOFT}" stroke-width="3"/>')
a(f'<text x="571" y="{UY+57}" class="mono3" text-anchor="middle">network</text>')
a(f'<text x="571" y="{UY+70}" class="mono3" text-anchor="middle">client</text>')
arrow(715, NY + NH, 715, UY - 4)
a(f'<text x="727" y="{UY-14}" class="mono2">nightly backup</text>')

# title block
TX, TY, TW, TH = 880, 626, 280, 98
a(f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" fill="{CARD}" stroke="{INK}" stroke-width="1.5"/>')
a(f'<line x1="{TX}" y1="{TY+56}" x2="{TX+TW}" y2="{TY+56}" stroke="{INK}" stroke-width="1"/>')
a(f'<line x1="{TX+96}" y1="{TY+56}" x2="{TX+96}" y2="{TY+TH}" stroke="{INK}" stroke-width="1"/>')
a(f'<line x1="{TX+176}" y1="{TY+56}" x2="{TX+176}" y2="{TY+TH}" stroke="{INK}" stroke-width="1"/>')
a(f'''<g transform="translate({TX+12},{TY+10}) scale(0.36)" fill="none" stroke-width="8" stroke-linejoin="round">
<path d="M50 8 C70 8 94 33 94 59 C94 81 74 92 50 92 C26 92 6 81 6 59 C6 33 30 8 50 8Z" stroke="#9fa4a1"/>
<path d="M50 31 C62 31 76 45 76 61 C76 74 64 80 50 80 C36 80 24 74 24 61 C24 45 38 31 50 31Z" stroke="{INK}"/>
<circle cx="50" cy="61" r="10" fill="{TAPE}" stroke="none"/></g>''')
a(f'<text x="{TX+56}" y="{TY+28}" class="tb1">Fifty Shades of Grading</text>')
a(f'<text x="{TX+56}" y="{TY+45}" class="tb2">fiftyshadesofgrading.com</text>')
for i, (k, v) in enumerate([("SHEET", "H-01"), ("SCALE", "NTS"), ("DATE", "2026-12-13")]):
    x0 = [TX, TX+96, TX+176][i]
    a(f'<text x="{x0+10}" y="{TY+72}" class="tbk">{k}</text>')
    a(f'<text x="{x0+10}" y="{TY+90}" class="tbv">{v}</text>')

a('</g>')
a('</svg>')
svg = "\n".join(out)

css = f"""{fonts}
html,body{{margin:0;background:{PAPER};}}
text{{font-family:'Public';fill:{INK};}}
.h1{{font-family:'Bricolage';font-weight:800;font-size:34px;letter-spacing:-0.8px;}}
.kk{{font-weight:600;font-size:13px;letter-spacing:2px;fill:{TAPED};}}
.kk2{{font-weight:600;font-size:12px;letter-spacing:1.8px;fill:{FAINT};}}
.ct{{font-weight:700;font-size:18px;}}
.cs{{font-weight:400;font-size:14px;fill:{SOFT};}}
.tg{{font-family:'Mono';font-size:11px;fill:{FAINT};letter-spacing:1px;}}
.tab{{font-family:'Bricolage';font-weight:800;font-size:16px;fill:#fff;letter-spacing:.5px;}}
.tab2{{font-weight:500;font-size:14px;fill:#e8eae7;}}
.db{{font-family:'Bricolage';font-weight:800;font-size:30px;letter-spacing:-0.5px;}}
.db2{{font-family:'Bricolage';font-weight:500;font-size:21px;}}
.mono{{font-family:'Mono';font-size:13px;font-weight:500;}}
.mono2{{font-family:'Mono';font-size:12.5px;fill:{SOFT};}}
.mono3{{font-family:'Mono';font-size:11px;fill:{SOFT};}}
.hc{{font-family:'Mono';font-size:12.5px;fill:{TAPED};}}
.pill{{font-weight:600;font-size:13.5px;}}
.lg{{font-family:'Mono';font-size:12.5px;fill:{SOFT};}}
.tb1{{font-family:'Bricolage';font-weight:800;font-size:16px;letter-spacing:-0.2px;}}
.tb2{{font-family:'Mono';font-size:11px;fill:{SOFT};}}
.tbk{{font-weight:600;font-size:10px;letter-spacing:1.5px;fill:{FAINT};}}
.tbv{{font-family:'Mono';font-size:13px;font-weight:500;}}
"""
html_path = os.path.join(HERE, "stack.html")
open(html_path, "w").write(f"<!doctype html><html><head><style>{css}</style></head><body>{svg}</body></html>")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto("file://" + html_path)
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    pg.screenshot(path=OUT, clip={"x": 0, "y": 0, "width": W, "height": H})
    b.close()
print("ok")
