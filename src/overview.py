"""Startseite: Verlauf der ganzen Reise mit eigener Karte, Kilometern, Übernachtungen und Fortschritt."""
from lib import *
import json, math

G = json.load(open("geo.json"))


def proj(gm):
    s = gm["scale"]; tx, ty = gm["translate"]
    return lambda lat, lon: (s * math.radians(lon) + tx, -s * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) + ty)


PM, PI = proj(G["main"]), proj(G["inset"])


def curve(pts):
    """Weiche Linie durch alle Punkte (Catmull-Rom als Bezier)."""
    if len(pts) == 2:
        return "M%.1f %.1f L%.1f %.1f" % (*pts[0], *pts[1])
    d = "M%.1f %.1f" % pts[0]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += " C%.1f %.1f %.1f %.1f %.1f %.1f" % (*c1, *c2, *p2)
    return d


def arc(a, b, bend):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
    c = (mx - dy / L * bend, my + dx / L * bend)
    mid = (0.25 * a[0] + 0.5 * c[0] + 0.25 * b[0], 0.25 * a[1] + 0.5 * c[1] + 0.25 * b[1])
    return "M%.1f %.1f Q%.1f %.1f %.1f %.1f" % (*a, *c, *b), mid


# Orte (lat, lon)
BKK = (13.765, 100.568); HH = (12.566, 99.958); SST = (9.104, 99.231); CAL = (8.977, 98.829); PIER = (8.973, 98.812)
SAMK = (8.997, 98.709); AON = (8.032, 98.823); PP = (7.7275, 98.7765); LAN = (7.632, 99.031); KBV = (8.0986, 98.9862); KMU = (8.056, 98.756)
SRY = (12.198, 100.011); BKKAIR = (13.69, 100.75); MAYA = (7.6775, 98.766); RAIL = (8.0115, 98.8375); HONG = (8.077, 98.680); ROK = (7.21, 99.07)

# Phi Phi fehlt in den Kartendaten, daher grob von Hand
PHIDON = [(7.786, 98.769), (7.779, 98.786), (7.762, 98.791), (7.747, 98.783), (7.740, 98.772), (7.733, 98.781), (7.724, 98.791), (7.714, 98.784), (7.720, 98.767), (7.734, 98.759), (7.751, 98.761), (7.767, 98.764)]
PHILEH = [(7.701, 98.768), (7.696, 98.776), (7.681, 98.774), (7.668, 98.769), (7.672, 98.760), (7.688, 98.761)]

STAYS = [
    dict(id="bkk", name="Bangkok", ll=BKK, n="3+1", dates="31.12.–03.01.", mapdates="31.12.–03.01. · 17.–18.01.", hotel="Amanta Hotel & Residence Ratchada, 77/88 Ratchadapisek Soi 5", st="ok", link="bangkok.html", part="Teil 1",
         hl="Onsen, Silvester im Culture Cafe, Wat Pho, Wat Arun, Großer Palast, Chatuchak", nights=3, fr="2026-12-31", to="2027-01-03"),
    dict(id="hh", name="Hua Hin", ll=HH, n="2", dates="03.–05.01.", hotel="Maven Stylish Hotel, 120/99 Phet Kasem Rd", st="ok", link="hua-hin.html", part="Teil 2",
         hl="Ausflug nach Sam Roi Yot mit Phraya-Nakhon-Höhle", nights=2, fr="2027-01-03", to="2027-01-05"),
    dict(id="ks", name="Khao Sok", ll=CAL, n="1", dates="05.–06.01.", hotel="Caligo Resort, 299/7 Moo 5, Khao Phang", st="ok", link="khao-sok.html", part="Teil 3",
         hl="Longtail-Tour auf dem Cheow-Lan-See", nights=1, fr="2027-01-05", to="2027-01-06"),
    dict(id="an", name="Ao Nang", map="Ao Nang", ll=AON, n="1", dates="06.–07.01.", hotel="Aonang Silver Orchid Resort, 672 Moo 2", st="ok", link="krabi.html", part="Teil 4",
         hl="Ankommen, abends an die Strandpromenade", nights=1, fr="2027-01-06", to="2027-01-07"),
    dict(id="km", name="Klong Muang", ll=KMU, n="2", dates="07.–09.01.", hotel="Baan Koh Kwang Pool Villa, 159 Moo 3, Nong Thale", st="ok", link="krabi.html", part="Teil 4",
         hl="Dragon Crest, Tubkaek Beach, bei Ebbe zu Fuß zur Insel vor Klong Muang", nights=2, fr="2027-01-07", to="2027-01-09"),
    dict(id="kr", name="Krabi-Region & Inseln", ll=AON, n="5", dates="09.–14.01.", hotel="Railay, Koh Phi Phi oder weiter in Ao Nang: Aufteilung und Unterkünfte noch offen", st="open", link=None, part=None,
         hl="Railay, Koh Phi Phi mit Maya Bay, Koh Hong oder Phang Nga", nights=5, fr="2027-01-09", to="2027-01-14"),
    dict(id="lan", name="Koh Lanta", ll=LAN, n="3", dates="14.–17.01.", hotel="Oasis Yoga Bungalows, 215 Moo 3, Saladan", st="ok", link="koh-lanta.html", part="Teil 5",
         hl="Yoga und Entspannen, optional Koh Rok", nights=3, fr="2027-01-14", to="2027-01-17"),
    dict(id="bkk2", name="Bangkok", ll=BKK, n="1", dates="17.–18.01.", hotel="Hotel noch offen", st="open", link="koh-lanta.html#l17", part="Teil 5",
         hl="Ankunft 18:50 in Suvarnabhumi, am 18.01. vormittags zum Schneider, Rückflug um 20:50 vom selben Flughafen", nights=1, fr="2027-01-17", to="2027-01-18"),
]
LEGS = [
    dict(id="l1", date="2027-01-03", mode="road", icon="Bus", name="Bangkok → Hua Hin", km=195, dur="ca. 3 Std.", st="ok", note="09:00 ab Südterminal",
         pts=[BKK, (13.78, 100.42), (13.55, 100.27), (13.41, 100.0), (13.11, 99.94), (12.80, 99.97), HH], lab=("Bus · 195 km", (13.22, 100.16), "start")),
    dict(id="l2", date="2027-01-04", mode="trip", icon="Fahrer", name="Ausflug Sam Roi Yot", km=140, dur="ganzer Tag", st="open", note="Mit Fahrer, ca. 2.000–2.600 Baht pro Auto",
         pts=[HH, (12.40, 99.975), SRY], lab=None),
    dict(id="l3", date="2027-01-05", mode="train", icon="Zug", name="Hua Hin → Surat Thani", km=422, dur="5:44 Std.", st="ok", note="SP43, 10:36 bis 16:20",
         pts=[HH, (12.20, 99.87), (11.81, 99.79), (11.21, 99.51), (10.80, 99.30), (10.49, 99.17), (9.96, 99.07), (9.60, 99.15), (9.39, 99.20), SST], lab=("Zug · 422 km", (11.0, 99.62), "start")),
    dict(id="l4", date="2027-01-05", mode="road", icon="Taxi", name="Surat Thani → Caligo Resort", km=65, dur="ca. 1 Std.", st="open", note="Taxi ab Bahnhof, ab ca. 38 € pro Auto",
         pts=[SST, (9.07, 99.10), (8.96, 98.97), (8.93, 98.90), CAL], lab=("Taxi · 65 km", (8.90, 99.02), "start")),
    dict(id="l5", date="2027-01-06", mode="boat", icon="Boot", name="Longtail auf dem Cheow-Lan-See", km=30, dur="ca. 4 Std.", st="open", note="Privat ab 7:30, ca. 3.500 Baht pro Boot (geschätzt)",
         pts=[PIER, (8.985, 98.76), SAMK], lab=("Boot", (9.06, 98.74), "middle")),
    dict(id="l6", date="2027-01-06", mode="road", icon="Taxi", name="Khao Sok → Ao Nang", km=165, dur="ca. 2 Std.", st="open", note="Taxi ab ca. 73 € pro Auto oder Minivan, ca. 12:30",
         pts=[CAL, (8.857, 98.815), (8.62, 98.83), (8.51, 98.82), (8.38, 98.73), (8.20, 98.80), (8.08, 98.86), AON], lab=("Taxi · 165 km", (8.55, 98.88), "start")),
    dict(id="l7", date="2027-01-07", mode="road", icon="Auto", name="Ao Nang → Klong Muang", km=15, dur="ca. 20–25 Min.", st="open", note="Bolt oder Grab nach dem Check-out, Preis in der App",
         pts=[AON, (8.045, 98.80), KMU], lab=None),
    dict(id="l8", date="2027-01-14", mode="open", icon="Weiter", name="nach Koh Lanta", km=70, dur="ca. 2–3 Std.", st="open", note="Ab Ao Nang: Taxi ca. 2.500 Baht pro Auto, Speedboot oder Minivan; hängt davon ab, wo ihr vorher seid",
         pts=[AON, (7.88, 98.90), (7.72, 98.99), LAN], lab=None),
    dict(id="l9", date="2027-01-17", mode="road", icon="Auto", name="Koh Lanta → Flughafen Krabi", km=85, dur="ca. 2 Std.", st="open", note="Privattaxi ca. 2.400–2.800 Baht inkl. kurzer Autofähre, gegen 12 Uhr los: im Januar Schlangen an der Fähre",
         pts=[LAN, (7.648, 99.045), (7.67, 99.08), (7.73, 99.10), (7.90, 99.07), (8.05, 99.00), KBV], lab=None),
    dict(id="l10", date="2027-01-17", mode="flight", icon="Flug", name="Krabi → Bangkok Suvarnabhumi", km=650, dur="17:20–18:50", st="ok", note="gebucht", arc=(KBV, BKKAIR), lab=("Flug · 650 km", None, "start")),
]
MODES = [("flight", "Flug"), ("road", "Straße"), ("train", "Zug"), ("boat", "Boot"), ("open", "Offen")]
km_mode = {m: sum(l["km"] for l in LEGS if (l["mode"] if l["mode"] != "trip" else "road") == m) for m, _ in MODES}
TOTAL = sum(km_mode.values())
ST = {s["id"]: s for s in STAYS}
NIGHTS = sum(s["nights"] for s in STAYS)
BOOKED = sum(1 for s in STAYS if s["st"] == "ok")


def de(n):
    return f"{n:,}".replace(",", ".")


def leg_svg(l, P, show_label=True):
    cls = f'leg m-{l["mode"]}'
    if l["mode"] == "flight":
        a, b = P(*l["arc"][0]), P(*l["arc"][1])
        d, mid = arc(a, b, 120 if P is PM else 160)
        lab = ""
        if show_label and l["lab"]:
            lab = f'<text class="ll" x="{mid[0] + 8:.1f}" y="{mid[1]:.1f}">{E(l["lab"][0])}</text>'
        return f'<g class="{cls}" data-leg="{l["id"]}"><path class="ln" d="{d}"/>{lab}</g>'
    pts = [P(*p) for p in l["pts"]]
    d = curve(pts)
    inner = f'<path class="ln" d="{d}"/>'
    if l["mode"] == "train":
        inner = f'<path class="ln" d="{d}"/><path class="ties" d="{d}"/>'
    lab = ""
    if show_label and l["lab"] and l["lab"][1]:
        x, y = P(*l["lab"][1])
        lab = f'<text class="ll" x="{x:.1f}" y="{y:.1f}" text-anchor="{l["lab"][2]}">{E(l["lab"][0])}</text>'
    return f'<g class="{cls}" data-leg="{l["id"]}">{inner}{lab}</g>'


def poly(pts, P):
    return "M" + " L".join("%.1f %.1f" % P(*p) for p in pts) + "Z"


def stay_pin(s, P, side, dy=0, r=12, sub=True):
    x, y = P(*s["ll"])
    tx = x + (r + 6) * (1 if side == "r" else -1)
    anc = "start" if side == "r" else "end"
    num = s["n"]
    fs = 12 if len(num) < 3 else 10
    subl = f'<text class="sl" x="{tx:.1f}" y="{y + dy + 14:.1f}" text-anchor="{anc}">{E(s.get("mapdates", s["dates"]))}</text>' if sub else ""
    return (f'<a href="#t-{s["id"]}" class="stay" data-stay="{s["id"]}"><circle class="pulse" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'
            f'<circle class="pin st-{s["st"]}" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'
            f'<text class="pn" x="{x:.1f}" y="{y + 4:.1f}" font-size="{fs}">{num}</text>'
            f'<text class="nl" x="{tx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{E(s.get("map", s["name"]))}</text>{subl}</a>')


def hl(name, ll, P, side="r", opt=False, dy=4):
    x, y = P(*ll)
    tx = x + (9 if side == "r" else -9)
    return (f'<g class="hl{" opt" if opt else ""}"><rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" transform="rotate(45 {x:.1f} {y:.1f})"/>'
            f'<text class="hn" x="{tx:.1f}" y="{y + dy:.1f}" text-anchor="{"start" if side == "r" else "end"}">{E(name)}</text></g>')


def place(name, ll, P, side="r"):
    x, y = P(*ll)
    tx = x + (7 if side == "r" else -7)
    return f'<g class="town"><circle cx="{x:.1f}" cy="{y:.1f}" r="3"/><text x="{tx:.1f}" y="{y + 4:.1f}" text-anchor="{"start" if side == "r" else "end"}">{E(name)}</text></g>'


def sea(name, ll, P, anchor="middle"):
    x, y = P(*ll)
    return f'<text class="sea" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{E(name)}</text>'


# ---------- Hauptkarte ----------
gm = G["main"]
ix0, iy0 = PM(8.22, 98.5); ix1, iy1 = PM(7.12, 99.28)
main_svg = f'''<svg class="map" viewBox="0 0 {gm["W"]} {gm["H"]}" role="img" aria-label="Karte der ganzen Route von Bangkok über Hua Hin, Khao Sok und Ao Nang bis Koh Lanta">
<rect class="seaf" width="{gm["W"]}" height="{gm["H"]}"/>
<path class="land2" d="{gm["other"]}"/><path class="land" d="{gm["th"]}"/>
<path class="land" d="{poly(PHIDON, PM)}"/><path class="land" d="{poly(PHILEH, PM)}"/>
{sea("Golf von Thailand", (11.9, 100.72), PM)}{sea("Andamanensee", (9.9, 97.83), PM, "start")}
<text class="cty" x="{PM(13.35, 98.95)[0]:.1f}" y="{PM(13.35, 98.95)[1]:.1f}" text-anchor="middle">Myanmar</text>
<a href="#detail"><rect class="ibox" x="{ix0:.1f}" y="{iy0:.1f}" width="{ix1 - ix0:.1f}" height="{iy1 - iy0:.1f}" rx="6"/>
<text class="ib" x="{ix1 + 4:.1f}" y="{iy1 - 4:.1f}">Detailkarte</text></a>
{"".join(leg_svg(l, PM, l["id"] not in ("l5", "l8", "l9")) for l in LEGS)}
{place("Surat Thani", SST, PM)}<g class="town"><circle cx="{PM(*BKKAIR)[0]:.1f}" cy="{PM(*BKKAIR)[1]:.1f}" r="3"/></g>
{hl("Sam Roi Yot · Ausflug", SRY, PM)}
{stay_pin(ST["bkk"], PM, "l", 2)}{stay_pin(ST["hh"], PM, "r", -2)}{stay_pin(ST["ks"], PM, "l", -6, sub=True)}
{hl("Koh Phi Phi", PP, PM, "l")}{stay_pin(ST["an"], PM, "l", -10, r=11)}{stay_pin(ST["lan"], PM, "r", 4, r=10)}
</svg>'''

# ---------- Detailkarte Krabi & Inseln ----------
gi = G["inset"]
kx, ky = PI(*KBV)
fx, fy = PI(8.20, 99.25)
legs_i = ""
for l in LEGS:
    if l["id"] in ("l6", "l7", "l8", "l9"):
        legs_i += leg_svg(l, PI, False)
ilab = [("Taxi aus Khao Sok", (8.17, 98.79), "end"), ("14.01. nach Lanta, Weg offen", (7.86, 98.86), "end"), ("Auto · 85 km", (7.86, 99.11), "start")]
inset_svg = f'''<svg class="map" viewBox="0 0 {gi["W"]} {gi["H"]}" role="img" aria-label="Detailkarte Krabi mit Ao Nang, Koh Phi Phi und Koh Lanta">
<rect class="seaf" width="{gi["W"]}" height="{gi["H"]}"/>
<path class="land" d="{gi["th"]}"/><path class="land" d="{poly(PHIDON, PI)}"/><path class="land" d="{poly(PHILEH, PI)}"/>
{sea("Andamanensee", (7.45, 98.6), PI, "start")}
{legs_i}
<g class="leg m-flight" data-leg="l10"><path class="ln" d="M{kx:.1f} {ky:.1f} Q{(kx + fx) / 2 + 30:.1f} {(ky + fy) / 2 + 10:.1f} {fx:.1f} {fy:.1f}"/></g>
{"".join(f'<text class="ll{" mu" if "offen" in t else ""}" x="{PI(*p)[0]:.1f}" y="{PI(*p)[1]:.1f}" text-anchor="{a}">{E(t)}</text>' for t, p, a in ilab)}
<text class="ll" x="{fx - 6:.1f}" y="{fy + 16:.1f}" text-anchor="end">Flug nach Bangkok</text>
<g class="town"><circle cx="{kx:.1f}" cy="{ky:.1f}" r="3"/><text x="{kx + 7:.1f}" y="{ky + 4:.1f}">Flughafen Krabi</text></g>
{hl("Railay", RAIL, PI, "r", dy=12)}{hl("Koh Hong", HONG, PI, "l", True)}{hl("Koh Phi Phi", PP, PI, "l", dy=0)}{hl("Maya Bay & Pileh", MAYA, PI, "l", dy=12)}{hl("Koh Rok", ROK, PI, "r", True)}
{stay_pin(ST["an"], PI, "r", -6, r=12)}{stay_pin(ST["km"], PI, "l", -22, r=12, sub=False)}{stay_pin(ST["lan"], PI, "r", 0, r=13)}
</svg>'''

# ---------- Zeitleiste ----------
order = ["bkk", "l1", "hh", "l2", "l3", "l4", "ks", "l5", "l6", "an", "l7", "km", "kr", "l8", "lan", "l9", "l10", "bkk2"]
S = {s["id"]: s for s in STAYS}; LG = {l["id"]: l for l in LEGS}
tl = '<li class="tl m-flight" data-leg="l0"><div class="when"><span>30.12.</span></div><div class="what"><b>Hinflug</b> nach Bangkok Suvarnabhumi<span class="km">Mit Etihad über Abu Dhabi, Landung am 31.12. um 06:45</span></div></li>'
for k in order:
    if k in S:
        s = S[k]
        chip = '<span class="c ok">✓ gebucht</span>' if s["st"] == "ok" else '<span class="c res">! noch offen</span>'
        link = f'<a class="more" href="{s["link"]}">{s["part"]} öffnen →</a>' if s["link"] else ""
        tl += (f'<li class="ts" id="t-{k}" data-stay="{k}" data-fr="{s["fr"]}" data-to="{s["to"]}"><div class="when"><b>{E(s["dates"])}</b><span>{s["nights"]} {"Nacht" if s["nights"] == 1 else "Nächte"}</span></div>'
               f'<div class="what"><h3>{E(s["name"])}<span class="now-tag">heute</span></h3><p>{E(s["hotel"])} {chip}</p><p class="hlp">{E(s["hl"])}</p>{link}</div></li>')
    else:
        l = LG[k]
        d = l["date"][8:10] + "." + l["date"][5:7] + "."
        note = (" · " + E(l["note"])) if l["note"] else ""
        tl += (f'<li class="tl m-{l["mode"]}" id="t-{k}" data-leg="{k}" data-date="{l["date"]}"><div class="when"><span>{d}</span></div>'
               f'<div class="what"><b>{E(l["icon"])}</b> {E(l["name"])}<span class="km">{de(l["km"])} km · {E(l["dur"])}{note}</span></div></li>')
tl += '<li class="tl m-flight"><div class="when"><span>18.01.</span></div><div class="what"><b>Rückflug</b> 20:50 ab Suvarnabhumi<span class="km">Ca. 3 Stunden vorher am Flughafen sein, also gegen 17:45</span></div></li>'

bars = "".join(f'<div class="bar"><span class="bl">{lab}</span><span class="bt"><i class="m-{m}" style="width:{km_mode[m] / max(km_mode.values()) * 100:.0f}%"></i></span><b>{de(km_mode[m])} km</b></div>' for m, lab in MODES)

data = dict(start="2026-12-31", end="2027-01-18", total=TOTAL,
            stays=[dict(id=s["id"], name=s["name"], fr=s["fr"], to=s["to"]) for s in STAYS],
            legs=[dict(id="l0", date="2026-12-30", km=0, name="Hinflug")] + [dict(id=l["id"], date=l["date"], km=l["km"], name=l["name"]) for l in LEGS])

html_out = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thailand 2026/27 – Unsere Route</title>
<meta name="claude:search" content="Übersicht einer knapp dreiwöchigen Thailand-Reise: eigene gezeichnete Karte mit der ganzen Route, Übernachtungsorten samt Anzahl der Nächte, Highlights und Kilometern je Etappe, dazu Fortschritt nach Datum und eine Zeitleiste aller Stationen. Sieht aus wie eine illustrierte Reiseroute fürs Handy.">
<meta name="description" content="Route der Thailand-Reise 31.12.2026–18.01.2027 mit Karte, Kilometern, Übernachtungen und Fortschritt.">
{THEME_HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700;900&display=swap" rel="stylesheet">
<style>
{TOKENS}
:root{{--sea:light-dark(#cde2e5,#15262c);--landf:light-dark(#f7f2e8,#2c2824);--land2:light-dark(#e4ddcf,#221f1c);--coast:light-dark(#b8ae9d,#4d463f);--halo:light-dark(rgba(247,242,232,.92),rgba(21,38,44,.88))}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1180px;margin:0 auto;padding:16px 16px 56px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<style>
{TOP_CSS}
header p.part{{margin:4px 0 0;font-size:14px;color:var(--acc);font-weight:700}}
header h1{{font-size:clamp(34px,8vw,52px);line-height:1.05;margin:4px 0 8px;font-weight:900}}
.status{{font-size:17px;font-weight:700;margin:0 0 12px}}
.prog{{height:10px;border-radius:99px;background:var(--panel);border:1px solid var(--line);overflow:hidden}}.prog i{{display:block;height:100%;width:0;background:var(--acc)}}
.progt{{color:var(--mute);font-size:14px;margin:6px 0 14px}}
.figs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:0 0 16px}}
.fig{{background:var(--panel);border-radius:14px;padding:12px 14px}}.fig b{{display:block;font-size:28px;line-height:1.1;font-weight:900}}.fig span{{color:var(--mute);font-size:14px}}
</style>
{topnav("ov")}
<header><p class="part">Thailand · 31.12.2026 bis 18.01.2027</p><h1>Bangkok bis Koh Lanta, ca. {de(round(TOTAL, -1))} km</h1>
<p class="status" id="status">19 Tage, {NIGHTS} Nächte.</p>
<div class="prog" aria-hidden="true"><i id="pbar"></i></div><p class="progt" id="ptext">Bisher 0 von ca. {de(round(TOTAL, -1))} km</p></header>
<div class="figs"><div class="fig"><b>{NIGHTS}</b><span>Nächte, davon 8 rund um Krabi</span></div><div class="fig"><b>{BOOKED} von {len(STAYS)}</b><span>Unterkünften gebucht</span></div><div class="fig"><b>{de(km_mode["train"])} km</b><span>mit dem Zug am Stück</span></div><div class="fig"><b>{de(km_mode["road"])} km</b><span>auf der Straße</span></div></div>
<style>
.grid{{display:grid;gap:18px}}@media(min-width:900px){{.grid{{grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:start}}.mapcol{{position:sticky;top:12px}}}}
.mapcard{{background:var(--panel);border-radius:16px;padding:10px;overflow:hidden}}
.map{{display:block;width:100%;height:auto;border-radius:10px}}
.mapcap{{color:var(--mute);font-size:13px;margin:8px 4px 2px}}
.seaf{{fill:var(--sea)}}.land{{fill:var(--landf);stroke:var(--coast);stroke-width:.6}}.land2{{fill:var(--land2);stroke:var(--coast);stroke-width:.5}}
.sea{{fill:light-dark(#6f97a0,#6f97a0);font-size:12px;font-style:italic;letter-spacing:.02em}}
.cty{{fill:var(--mute);font-size:12px}}
.ibox{{fill:none;stroke:var(--ink);stroke-width:1;stroke-dasharray:3 3;opacity:.55}}.ib{{font-size:11px;fill:var(--ink);opacity:.7}}
.leg .ln{{fill:none;stroke:var(--acc);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
.m-train .ln{{stroke-width:4}}.m-train .ties{{fill:none;stroke:var(--landf);stroke-width:2;stroke-dasharray:4 5}}
.m-boat .ln{{stroke:#1d6a86;stroke-dasharray:1 6;stroke-width:3.2}}
:root[data-theme=dark] .m-boat .ln{{stroke:#7fc3dc}}
.m-trip .ln{{stroke-width:2;stroke-dasharray:5 4}}
.m-flight .ln{{stroke-width:1.6;stroke-dasharray:7 5;opacity:.9}}
.m-open .ln{{stroke:var(--mute);stroke-width:2.4;stroke-dasharray:2 6}}
.leg.done .ln{{stroke:var(--ink)}}.leg.done.m-train .ties{{stroke:var(--landf)}}
.ll,.nl,.sl,.hn,.town text{{paint-order:stroke;stroke:var(--halo);stroke-width:3.5px;stroke-linejoin:round}}
.ll{{font-size:11.5px;font-weight:700;fill:var(--acc)}}.ll.mu{{fill:var(--mute)}}
.nl{{font-size:14px;font-weight:900;fill:var(--ink)}}.sl{{font-size:11px;fill:var(--mute)}}
.pin{{fill:var(--acc);stroke:var(--landf);stroke-width:2.5}}.pin.st-open{{fill:var(--landf);stroke:var(--acc);stroke-width:2.5}}
.pn{{fill:#fff;font-weight:900;text-anchor:middle}}.st-open+.pn{{fill:var(--acc)}}
.pulse{{fill:var(--acc);opacity:0;transform-box:fill-box;transform-origin:center}}
.stay.now .pulse{{animation:pulse 1.8s ease-out infinite}}
@keyframes pulse{{0%{{opacity:.55;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.hl rect{{fill:var(--ink)}}.hl.opt rect{{fill:var(--landf);stroke:var(--ink);stroke-width:1.2}}.hn{{font-size:11.5px;fill:var(--ink)}}
.town circle{{fill:var(--landf);stroke:var(--ink);stroke-width:1.5}}.town text{{font-size:11.5px;fill:var(--ink)}}
.stay:focus-visible circle.pin{{stroke:var(--ink);stroke-width:4}}
h2{{font-size:22px;margin:22px 0 8px}}
</style>
<div class="grid"><div class="mapcol"><div class="mapcard">{main_svg}
<p class="mapcap">Zahl im Kreis: Nächte am Ort. Voller Kreis heißt gebucht, leerer Kreis noch offen. Rauten sind Highlights, hohl heißt optional. Bereits gefahrene Strecken werden dunkel.</p></div></div>
<div>
<style>
.tl-list{{list-style:none;margin:0;padding:0}}
.tl-list li{{display:grid;grid-template-columns:96px minmax(0,1fr);gap:12px;position:relative}}
.when b{{display:block;font-size:15px}}.when span{{color:var(--mute);font-size:14px}}
.ts .what{{background:var(--panel);border-radius:14px;padding:12px 14px;margin:6px 0}}
.ts h3{{margin:0 0 2px;font-size:20px;line-height:1.2}}.ts p{{margin:2px 0;font-size:15px}}.hlp{{color:var(--mute)}}
.ts .when{{padding-top:16px}}
.tl .what{{padding:6px 0 6px 14px;border-left:3px solid var(--acc);font-size:15px;margin-left:2px}}
.tl.m-boat .what{{border-left:3px dotted #1d6a86}}.tl.m-open .what{{border-left:3px dotted var(--mute)}}.tl.m-flight .what,.tl.m-trip .what{{border-left-style:dashed}}
.tl .when{{padding-top:6px}}
.km{{display:block;color:var(--mute);font-size:14px}}
.c{{font-size:13px;padding:2px 8px;border-radius:999px;border:1px solid var(--line);color:var(--mute);white-space:nowrap}}
.c.ok{{color:var(--ok);border-color:var(--ok)}}.c.res{{color:var(--acc);border-color:var(--acc);font-weight:700}}
.more{{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:var(--acc);text-decoration:none}}
.now-tag{{display:none;margin-left:8px;font-size:12px;vertical-align:middle;background:var(--acc);color:#fff;border-radius:99px;padding:2px 8px}}
.ts.now .what{{outline:2.5px solid var(--acc)}}.ts.now .now-tag{{display:inline-block}}
.tl.done .what{{border-left-color:var(--ink);opacity:.7}}.ts.done .what{{opacity:.7}}
.bars{{background:var(--panel);border-radius:14px;padding:12px 14px}}
.bar{{display:grid;grid-template-columns:64px minmax(0,1fr) 76px;gap:10px;align-items:center;padding:5px 0;font-size:15px}}
.bt{{height:12px;background:var(--bg);border-radius:99px;overflow:hidden}}.bt i{{display:block;height:100%;background:var(--acc);border-radius:99px}}.bt i.m-boat{{background:#1d6a86}}.bt i.m-train{{background:var(--ink)}}.bt i.m-open{{background:var(--mute)}}
.bar b{{text-align:right;font-variant-numeric:tabular-nums}}
.note{{color:var(--mute);font-size:13px;margin:8px 0 0}}
footer{{color:var(--mute);font-size:13px;margin-top:24px}}
a:focus-visible,button:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
</style>
<h2>Die Route Tag für Tag</h2>
<ol class="tl-list">{tl}</ol>
<h2>Strecke nach Verkehrsmittel</h2>
<div class="bars">{bars}<p class="note">Kilometer sind gerundete Schätzungen: Straße und Fähre nach üblicher Strecke, der Zug nach Bahnkilometern, der Flug als Luftlinie. Ausflüge in den Städten sind nicht mitgezählt, die Wege rund um Krabi folgen, sobald die Aufteilung steht.</p></div>
<h2 id="detail">Krabi &amp; Inseln im Detail</h2>
<div class="mapcard">{inset_svg}<p class="mapcap">Rund um Ao Nang mit Railay und Koh Phi Phi, dann Koh Lanta. Die Aufteilung der 8 Nächte ist noch offen. Phi Phi ist von Hand eingezeichnet.</p></div>
</div></div>
<footer><a class="big" href="bangkok.html">Los geht's mit Teil 1: Bangkok →</a><p>Offene Buchungen stehen in der <a href="reservierungen.html">Reservierungsliste</a>.</p></footer>
</main>
<style>a.big{{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;border-radius:12px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700}}footer a{{color:var(--acc)}}</style>
<script>
{THEME_JS}
{{
const D={json.dumps(data, ensure_ascii=False)};
const d0=new Date();const T=d0.getFullYear()+'-'+String(d0.getMonth()+1).padStart(2,'0')+'-'+String(d0.getDate()).padStart(2,'0');
const day=s=>Date.UTC(+s.slice(0,4),+s.slice(5,7)-1,+s.slice(8,10))/864e5;
const fmt=n=>n.toLocaleString('de-DE');
let km=0;
D.legs.forEach(l=>{{const done=l.date<T;if(done)km+=l.km;document.querySelectorAll('[data-leg="'+l.id+'"]').forEach(e=>e.classList.toggle('done',done))}});
let cur=null;
D.stays.forEach(s=>{{const now=s.fr<=T&&T<s.to, done=s.to<=T;if(now)cur=s;
  document.querySelectorAll('.ts[data-stay="'+s.id+'"]').forEach(e=>{{e.classList.toggle('now',now);e.classList.toggle('done',done&&!now)}});
  const pinId=s.id==='bkk2'?'bkk':s.id;if(now)document.querySelectorAll('.stay[data-stay="'+pinId+'"]').forEach(e=>e.classList.add('now'))}});
const st=document.getElementById('status');
if(T<D.start){{const n=day(D.start)-day(T);st.textContent=n===1?'Es geht los: heute im Flieger, morgen früh Bangkok!':'Noch '+n+' Tage bis Bangkok.'}}
else if(T>D.end){{st.textContent='Die Reise ist vorbei. Willkommen zurück!'}}
else{{const k=day(T)-day(D.start)+1;const today=D.legs.filter(l=>l.date===T).map(l=>l.name);st.textContent='Tag '+k+' von 19'+(cur?' · heute in '+cur.name:'')+(today.length?' · unterwegs: '+today.join(', '):'')}}
document.getElementById('pbar').style.width=(km/D.total*100).toFixed(1)+'%';
document.getElementById('ptext').textContent='Bisher '+fmt(km)+' von ca. '+fmt(Math.round(D.total/10)*10)+' km';
}}
</script>
</body></html>'''
open("../index.html", "w").write(html_out)
print("index.html", len(html_out), "total km", TOTAL, km_mode, "nights", NIGHTS)
