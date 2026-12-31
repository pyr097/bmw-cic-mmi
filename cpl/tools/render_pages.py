"""Draws the plugin's pages for the README (docs/images/*.png) as they sit in the CIC's own menu, in the look of AAPlugin's
pictures (tools/dev/render_pages.py there). Rows come from CPPlugin.xml and their texts from cpl_messages.h, so a page that
changes is redrawn right. Drawings, not photos. Needs rsvg-convert and the Open Sans font.
install.png and installed.png are not drawn here: they are what cplsplash itself draws, run on a PC with a stand-in for libgf.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import re
import subprocess
import textwrap
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/images"
SRC = ROOT / "cpl/src"
MSG = dict(re.findall(r'#define CPL_MSG_(\w+) "([^"]*)"', (SRC / "cic/cpl_messages.h").read_text(encoding="utf-8")))
STATES = {s.get("id"): s for s in ET.parse(SRC / "plugin/CPPlugin.xml").getroot().iter("hmiState")}
ROWS, TOP, STEP = 7, 74, 56  # lines the CIC shows at once
APP = STATES["20"].get("text")
MEDIA = [("button", t) for t in ("CD/DVD", "Music collection", "External devices", APP, "Tone", "Bluetooth (audio)")]


def entries(state, texts):
    """The page's rows. texts: component id -> what the plugin writes there (a list: that many rows); else the XML's text."""
    out, line = [], False
    for c in STATES[state].find("components"):
        text = texts.get(c.get("id"), c.get("text"))
        if c.tag == "separator":
            line = True
            continue
        n = len(out)
        if isinstance(text, list):
            out += [("button" if c.tag == "list" else c.tag, t) for t in text]
        elif text or c.tag == "label":
            out.append((c.tag, text or ""))
        if line and len(out) > n:
            out[n] = (out[n][0] + " line", out[n][1])  # the separator before it: no row of its own
            line = False
    return out


def wrap(text):
    return textwrap.wrap(text, 40)


def rows(items, x, first, on, fill):
    o = []
    for i, (tag, text) in enumerate(items[first:first + ROWS]):
        y = TOP + i * STEP + 39
        tx = x + (38 if tag.split()[0] in ("checkbox", "radiobutton") else 0)
        if tag.endswith("line"):
            o.append(f'<path d="M{x} {y-39}h650" stroke="#4a4a48" stroke-width="2"/>')
        if text in on:
            o.append(f'<path d="M{tx-34} {y-11}l8 11 15-24" fill="none" stroke="{fill}" stroke-width="4"/>')
        o.append(f'<text x="{tx}" y="{y}" font-size="31" fill="{fill}" xml:space="preserve">{escape(text)}</text>')
    return "".join(o)


HEAD = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 520" font-family="Open Sans" font-weight="500">
<defs>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1d1d"/><stop offset="1" stop-color="#242424"/></linearGradient>
<linearGradient id="l" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#080808"/><stop offset="1" stop-color="#101010"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c3222"/><stop offset="1" stop-color="#16130f"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8edf4"/><stop offset="1" stop-color="#75808f"/></linearGradient>
<radialGradient id="b" cy=".25"><stop offset="0" stop-color="#4c586a"/><stop offset=".7" stop-color="#0b0e13"/></radialGradient>
<filter id="f" x="-1" width="3"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="s"><rect width="1280" height="480"/></clipPath>
<clipPath id="lc"><path d="M42 0Q104 240 52 480H396Q440 240 380 0Z"/></clipPath>
<clipPath id="rc"><path d="M380 0Q440 240 396 480H1238Q1262 240 1220 0Z"/></clipPath>
</defs>
<rect width="1320" height="520" rx="26" fill="#08090b"/>
<g transform="translate(20 20)" clip-path="url(#s)">
<rect width="1280" height="480" fill="#12100c"/>
<g fill="none" stroke="#6b5a38" stroke-width="3" opacity=".6">{"".join(f'<path d="M0 {120+i*22}Q50 {112+i*22} 90 {150+i*20}"/>' for i in range(18))}</g>'''
NOTE = '<circle cx="{0}" cy="270" r="32" fill="#14110c" stroke="#8a713f" stroke-width="4"/><path d="M{1} 284V258l20-5v26" fill="none" stroke="#8a713f" stroke-width="4"/><circle cx="{2}" cy="284" r="6" fill="#8a713f"/><circle cx="{3}" cy="279" r="6" fill="#8a713f"/>'


def draw(name, body):
    subprocess.run(["rsvg-convert", "-o", str(OUT / f"{name}.png")], input=(HEAD + body + "</g></svg>").encode(), check=True)


def menu(name, select):
    """The CIC's own CD/Multimedia list, with the plugin's entry picked."""
    y = TOP + select * STEP
    edges = "M42 0Q104 240 52 480M860 0Q920 240 876 480M1050 0Q1110 240 1066 480"
    draw(name, f'''<clipPath id="m"><path d="M42 0Q104 240 52 480H876Q920 240 860 0Z"/></clipPath>
<path d="M860 0Q920 240 876 480H1280V0Z" fill="#0e0e0d"/><path d="M1050 0Q1110 240 1066 480H1280V0Z" fill="#0a0a09"/>
<g clip-path="url(#m)"><rect width="930" height="480" fill="url(#r)"/><rect width="930" height="56" fill="url(#h)"/><path d="M66 58H920" stroke="#4a4a48" stroke-width="2"/></g>
<path d="{edges}" fill="none" stroke="#57462a" stroke-width="7"/><path d="M42 0Q104 240 52 480" fill="none" stroke="#a88748" stroke-width="13"/><path d="M39 0Q101 240 49 480" fill="none" stroke="#f0dca4" stroke-width="4"/>
<text x="150" y="40" font-size="31" fill="#d8bd84">CD/Multimedia</text>
{rows(MEDIA, 230, 0, ("Bluetooth (audio)",), "#fff")}
<path d="M100 {290 if y > 270 else 240}L150 {y+27}H164" fill="none" stroke="#f04a1c" stroke-width="3"/>
<rect x="164" y="{y+2}" width="620" height="{STEP-6}" fill="none" stroke="#f04a1c" stroke-width="4" rx="4"/>
<path d="M822 78Q840 270 826 458" fill="none" stroke="#8b8b89" stroke-width="7"/>
<circle cx="78" cy="270" r="55" fill="#8f7340"/><circle cx="78" cy="270" r="51" fill="url(#k)"/><circle cx="78" cy="270" r="40" fill="url(#b)"/><path d="M58 263v14l-13-7zM98 263v14l13-7z" fill="#dfe6ee"/>
{NOTE.format(896, 888, 883, 903)}''')


def page(name, title, items, parent, parent_title, parent_on=(), on=(), select=0, first=0):
    y = TOP + (select - first) * STEP
    bar = 380 * min(1, ROWS / len(items))
    by = 78 + (380 - bar) * (first / max(1, len(items) - ROWS))
    draw(name, f'''<g clip-path="url(#lc)"><rect width="460" height="480" fill="url(#l)"/><rect width="460" height="56" fill="url(#h)"/><path d="M66 58H420" stroke="#4a4a48" stroke-width="2"/>
<text x="118" y="40" font-size="30" fill="#85755a">{escape(parent_title)}</text>{rows(parent, 166, 0, parent_on, "#6e6e6c")}</g>
<g clip-path="url(#rc)"><rect x="370" width="900" height="480" fill="url(#r)"/><rect x="370" width="900" height="56" fill="url(#h)"/><path d="M400 58H1260" stroke="#4a4a48" stroke-width="2"/></g>
<path d="M42 0Q104 240 52 480M1220 0Q1262 240 1238 480" fill="none" stroke="#57462a" stroke-width="7"/>
<path d="M366 0Q426 240 382 480" fill="none" stroke="#000" stroke-width="22" opacity=".8" filter="url(#f)"/>
<path d="M380 0Q440 240 396 480" fill="none" stroke="#a88748" stroke-width="13"/><path d="M377 0Q437 240 393 480" fill="none" stroke="#f0dca4" stroke-width="4"/>
<text x="464" y="40" font-size="31" fill="#d8bd84">{escape(title)}</text>
<rect x="900" y="9" width="290" height="38" rx="5" fill="#110f0c" stroke="#4d4537" stroke-width="2"/><text x="1045" y="39" font-size="28" fill="#d8bd84" text-anchor="middle">14:30</text>
{rows(items, 494, first, on, "#fff")}
<path d="M424 240L470 {y+27}H482" fill="none" stroke="#f04a1c" stroke-width="3"/><circle cx="426" cy="238" r="5" fill="#f04a1c"/>
<rect x="482" y="{y+2}" width="680" height="{STEP-6}" fill="none" stroke="#f04a1c" stroke-width="4" rx="4"/>
<path d="M1184 78Q1200 270 1186 458" fill="none" stroke="#111" stroke-width="7"/>
<svg x="1170" y="{by:.0f}" width="40" height="{bar:.0f}" viewBox="1170 {by:.0f} 40 {bar:.0f}"><path d="M1184 78Q1200 270 1186 458" fill="none" stroke="#8b8b89" stroke-width="7"/></svg>
<circle cx="412" cy="270" r="55" fill="#8f7340"/><circle cx="412" cy="270" r="51" fill="url(#k)"/><circle cx="412" cy="270" r="40" fill="url(#b)"/><path d="M392 263v14l-13-7zM432 263v14l13-7z" fill="#dfe6ee"/>
{NOTE.format(78, 70, 65, 85)}
<circle cx="1242" cy="262" r="23" fill="#14110c" stroke="#8a713f" stroke-width="4"/><path d="M1231 262h22M1242 251v22" stroke="#8a713f" stroke-width="5"/>
''')


OUT.mkdir(parents=True, exist_ok=True)
M = MSG
main = entries("20", {"23": M["IDLE"]})
menu("menu", 3)
page("main", APP, main, MEDIA, "CD/Multimedia", (APP,))
page("phones", M["BTN_PHONES"], entries("40", {"42": ["My iPhone" + M["PHONE_IS_MAIN"], "Work iPhone"]}), main, APP, select=0)
page("settings", M["BTN_SETTINGS"], entries("600", {"602": M["S_LOGS"], "603": M["S_AUTO"], "606": M["S_POPUPS"],
     "605": M["DARK_ROW"] + M["DARK_NEVER"]}), main, APP, on=(M["S_LOGS"],))
page("dark-mode", M["DARK_TITLE"], entries("30", {"31": M["DARK_NEVER"], "32": M["DARK_LIGHTS"], "33": M["DARK_NIGHT"],
     "34": M["DARK_ALWAYS"], "35": M["DARK_BEAM"] + M["DARK_OFF"] + M["DARK_DAY"] + M["DARK_IS_DAY"]}),
     [("checkbox", M["S_LOGS"]), ("checkbox", M["S_AUTO"]), ("checkbox", M["S_POPUPS"]), ("button", M["DARK_ROW"] + M["DARK_NIGHT"])],
     M["BTN_SETTINGS"], (M["S_LOGS"],), on=(M["DARK_NIGHT"],), select=2)
page("pairing", M["PAIR_TITLE"], entries("70", {"71": wrap(M["PAIR_WITH"] + "My iPhone. " + M["PAIR_ASK"]),
     "72": M["PAIR_CODE"] + "123 456", "74": M["PAIR_YES"], "75": M["PAIR_NO"]}), main, APP, select=3)
page("restart", M["RESTART_TITLE"], entries("90", {"91": wrap(M["RESTART_FOR_CPL"]), "92": M["RESTART_YES"],
     "93": M["PHONE_KEEP"]}), main, APP, select=2)
