"""Gemeinsame Bausteine für alle Seiten: Links, Chips, Karten, Essen-Listen, Seitenrahmen, Hell/Dunkel-Schalter."""
import urllib.parse as u, html, json
E = html.escape
GM = {"r": "transit", "w": "walking", "d": "driving"}


def g(q):
    return "https://www.google.com/maps/search/?api=1&query=" + u.quote_plus(q)


def a(q, sll):
    return "https://maps.apple.com/?" + u.urlencode({"q": q, "sll": sll})


def gdir(st, mode=None):
    p = {"api": "1", "origin": st[0], "destination": st[-1]}
    if len(st) > 2:
        p["waypoints"] = "|".join(st[1:-1])
    if mode:
        p["travelmode"] = mode
    return "https://www.google.com/maps/dir/?" + u.urlencode(p)


def adir(st, flag):
    return "https://maps.apple.com/?" + u.urlencode([("saddr", st[0])] + [("daddr", x) for x in st[1:]] + [("dirflg", flag)])


def chips(notes):
    if not notes:
        return ""
    return '<p class="chips">' + "".join(
        f'<span class="c {k}">{"✓ " if k == "ok" else ("! " if k == "res" else "")}{E(t)}</span>' for k, t in notes) + "</p>"


VEG_TIP = ('<p class="tip"><b>Vegetarisch bestellen</b>„Jay“ (เจ) heißt vegan, erkennbar an gelben Fahnen mit roter Schrift. '
           '„Mangsawirat“ (มังสวิรัติ) heißt vegetarisch. Fischsauce steckt in fast allem, dann „mai sai nam pla“ (ไม่ใส่น้ำปลา) dazusagen. '
           'Die Hinweise bei den Essens-Tipps: grün = gute vegetarische Auswahl, grau = fast nur Fleisch oder Fisch.</p>')


def btns(gl, al):
    return f'<nav><a href="{E(gl)}">Google</a><a href="{E(al)}">Apple</a></nav>'


CUP = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h12v4a6 6 0 0 1-6 6h0a6 6 0 0 1-6-6z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3.5v2.5M12 3.5v2.5"/></svg>'
BOWL = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M9 8l3-5M14 8l4-5"/></svg>'
REC = {"oeffi": "Öffis empfohlen", "boot": "Boot / Fähre", "fuss": "Zu Fuß", "grab": "Taxi / App", "taxi": "Taxi vorbuchen", "shuttle": "Hotel-Shuttle", "bolt": "Bolt / Taxi", "fahrer": "Mit Fahrer", "beides": "Bahn oder Bolt", "van": "Taxi oder Minivan", "fussgrab": "Zu Fuß oder Auto"}
KIND = {"cafe": ("c", CUP, "Café"), "food": ("f", BOWL, "Essen")}

# Hell ist Standard. Dunkel nur per Schalter, gemerkt pro Gerät.
THEME_HEAD = "<script>try{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;else document.documentElement.dataset.theme='light'}catch(e){document.documentElement.dataset.theme='light'}</script>"
THEME_BTN = '<button type="button" id="theme" class="theme">Dunkel</button>'
THEME_JS = """{
const b=document.getElementById('theme');
const cur=()=>document.documentElement.dataset.theme==='dark'?'dark':'light';
const lab=()=>{b.textContent=cur()==='dark'?'Hell':'Dunkel';b.setAttribute('aria-label',cur()==='dark'?'Zu hellem Design wechseln':'Zu dunklem Design wechseln')};
b.addEventListener('click',()=>{const n=cur()==='dark'?'light':'dark';document.documentElement.dataset.theme=n;try{localStorage.setItem('theme',n)}catch(e){};lab()});
lab();
}"""
TOKENS = """:root{color-scheme:light;--bg:light-dark(#e7e4df,#171513);--panel:light-dark(#fff,#23201d);--ink:light-dark(#141210,#f1ede7);--mute:light-dark(#5d5750,#b3aca3);--acc:#c8371e;--ok:light-dark(#2e7d32,#7bc47f);--line:light-dark(#d6d1ca,#3a3531);--cafe:#7a4a24;--food:#1d6a86}
:root[data-theme=dark]{color-scheme:dark}"""
TOP_CSS = """.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:0 0 8px;font-size:14px}.top a{color:var(--mute);text-decoration:none;font-weight:700}.top a[aria-current]{color:var(--ink)}
.theme{margin-left:auto;font:inherit;font-size:14px;font-weight:700;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:0 14px;min-height:40px;cursor:pointer}"""


# Orte mit Symbol statt Nummer (ohne Koordinate, damit die Tageskarte in der Stadt bleibt)
SYMBOL = {"Suvarnabhumi Airport Bangkok": "✈\ufe0e", "Suvarnabhumi Airport Departures Bangkok": "✈\ufe0e", "Krabi International Airport KBV": "✈\ufe0e"}
# Kurzname je Ort für die Beschriftung auf den Karten (ein Ort, ein Name, auf allen Seiten)
LABELS = {
    "Sarnies Cafe Sukhumvit 37 Bangkok": "Sarnies", "Benchasiri Park Bangkok": "Benchasiri Park", "Signature's Collection Tailor 573 Sukhumvit Road Bangkok": "Signature's",
    "Amanta Hotel & Residence Ratchada Bangkok": "Amanta", "MRT Thailand Cultural Centre Bangkok": "MRT Cultural Centre",
    "Yunomori Onsen & Spa Sukhumvit 26 Bangkok": "Yunomori Onsen", "EmQuartier Bangkok": "EmQuartier",
    "Phra Athit Road Bangkok": "Phra Athit Rd", "Culture Cafe 249 Samsen Road Bangkok": "Culture Cafe",
    "MRT Sam Yot Bangkok": "MRT Sam Yot", "Pak Khlong Talat Bangkok": "Blumenmarkt", "Golden Mount Wat Saket Bangkok": "Golden Mount", "Methavalai Sorndaeng Bangkok": "Methavalai", "Chao Phraya Sky Park Bangkok": "Sky Park", "Yaowarat Road Bangkok": "Chinatown", "Supanniga Eating Room Sathorn 10 Bangkok": "Supanniga", "Saras Sukhumvit Soi 20 Bangkok": "Saras", "Mercy Republic Sukhumvit 23 Bangkok": "Mercy Republic", "Museum Siam Bangkok": "Museum Siam", "Baan Koh Kwang Pool Villa Krabi 159 Moo 3 Nong Thale": "Baan Koh Kwang", "View Point Klong Muang Beach Krabi": "Insel vor Klong Muang", "Seedling vegan Klong Mung Road Koh Kwang Krabi": "Seedling", "Royal Tandoor Klong Muang Krabi": "Royal Tandoor", "Khao Ngon Nak Nature Trail Dragon Crest Krabi": "Dragon Crest", "Tubkaek Beach Krabi": "Tubkaek Beach", "Klong Muang Beach Krabi": "Klong Muang Beach", "Koh Kwang Beach Krabi": "Koh Kwang Beach",
    "Benjakitti Forest Park Bangkok": "Benjakitti Park", "Chatuchak Weekend Market Bangkok": "Chatuchak",
    "Grand Palace Bangkok": "Großer Palast", "Khao San Road Bangkok": "Khao San Rd", "Jodd Fairs Ratchada Bangkok": "Jodd Fairs",
    "Train Night Market Ratchada Bangkok": "Train Night Market", "Southern Bus Terminal Sai Tai Mai Bangkok": "Südterminal",
    "Maven Stylish Hotel Hua Hin": "Maven", "Hua Hin Night Market": "HPT-Büro", "Hua Hin Beach": "Strand",
    "Hua Hin Railway Station": "Bahnhof Hua Hin", "Cicada Market Hua Hin": "Cicada Market",
    "Bang Pu Beach Sam Roi Yot": "Bang Pu", "Phraya Nakhon Cave": "Phraya-Nakhon-Höhle", "Yok Sod Seafood Sam Roi Yot": "Yok Sod Seafood",
    "Khao Daeng Viewpoint Sam Roi Yot": "Aussicht Khao Daeng", "Wat Khao Daeng Sam Roi Yot": "Bootstour Khao Daeng",
    "Surat Thani Railway Station Phun Phin": "Bahnhof Surat Thani", "Caligo Resort Ban Ta Khun Surat Thani": "Caligo Resort",
    "Cheow Lan Lake Pier Ratchaprapha Ban Ta Khun": "Cheow Lan Pier", "Khao Sam Kloe Cheow Lan Lake": "Khao Sam Kloe",
    "Ao Nang Beach Krabi": "Ao Nang Beach", "Aonang Silver Orchid Resort Krabi": "Silver Orchid", "Nopparat Thara Beach Krabi": "Nopparat Thara", "Ao Nang Landmark Night Market Krabi": "Nachtmarkt",
    "Oasis Yoga Bungalows Koh Lanta": "Oasis", "Klong Dao Beach Koh Lanta": "Klong Dao Beach", "Krabi International Airport KBV": "Flughafen Krabi",
}


def short(n):
    for sep in (" (", ", ", " – ", " x "):
        n = n.split(sep)[0]
    return n if len(n) <= 26 else n[:25].rstrip() + "…"


# Adressen der Unterkünfte fürs Taxi: Englisch, Thai, Orientierungspunkt, Telefon. Quellen: Buchungsseiten (Booking, Hotels.com, Trip.com u. a.)
ADDR = {
    "Baan Koh Kwang Pool Villa Krabi 159 Moo 3 Nong Thale": dict(
        en="Baan Koh Kwang Pool Villa Krabi, 159 Moo 3, Nong Thale, Mueang Krabi, Krabi 81180",
        name="Baan Koh Kwang Pool Villa Krabi", th="159 หมู่ 3 ตำบลหนองทะเล อำเภอเมืองกระบี่ จังหวัดกระบี่ 81180",
        near="บ้านเกาะกวาง ใกล้หาดคลองม่วง", times="Check-in 14–22 Uhr, Check-out bis 11 Uhr"),
    "Amanta Hotel & Residence Ratchada Bangkok": dict(
        en="Amanta Hotel & Residence Ratchada, 77/88 Ratchadapisek Soi 5, Ratchadapisek Rd, Din Daeng, Bangkok 10407",
        name="อมันตา โฮเทล แอนด์ เรสซิเดนซ์ รัชดา", th="77/88 ซอยรัชดาภิเษก 5 ถนนรัชดาภิเษก แขวงดินแดง เขตดินแดง กรุงเทพมหานคร 10407",
        near="ใกล้ MRT ศูนย์วัฒนธรรมแห่งประเทศไทย", tel="+66 2 660 6300", times="Check-in ab 14:00, Check-out bis 12:00"),
    "Maven Stylish Hotel Hua Hin": dict(
        en="Maven Stylish Hotel Hua Hin, 120/99 Phet Kasem Rd, Hua Hin, Prachuap Khiri Khan 77110",
        name="Maven Stylish Hotel Hua Hin", th="120/99 ถนนเพชรเกษม ตำบลหัวหิน อำเภอหัวหิน จังหวัดประจวบคีรีขันธ์ 77110",
        near="ใกล้หอนาฬิกาหัวหิน", tel="+66 32 652 999", times="Check-in ab 14:00, Check-out bis 12:00"),
    "Caligo Resort Ban Ta Khun Surat Thani": dict(
        en="Caligo Resort, 299/7 Moo 5, Soi 7, Khao Phang, Ban Ta Khun, Surat Thani 84230",
        name="Caligo Resort", th="299/7 หมู่ 5 ซอย 7 ตำบลเขาพัง อำเภอบ้านตาขุน จังหวัดสุราษฎร์ธานี 84230",
        near="ใกล้ท่าเรือเขื่อนรัชชประภา", tel="+66 99 626 6736", times="Check-out bis 12:00"),
    "Aonang Silver Orchid Resort Krabi": dict(
        en="Aonang Silver Orchid Resort, 672 Moo 2, Ao Nang, Mueang Krabi, Krabi 81000",
        name="Aonang Silver Orchid Resort", th="672 หมู่ 2 ตำบลอ่าวนาง อำเภอเมืองกระบี่ จังหวัดกระบี่ 81000",
        near="ห่างหาดอ่าวนางประมาณ 1 กม.", tel="+66 75 695 365", times="Check-in ab 14:00, Check-out bis 12:00"),
    "Oasis Yoga Bungalows Koh Lanta": dict(
        en="Oasis Yoga Bungalows, 215 Moo 3, Saladan, Ko Lanta, Krabi 81150",
        name="Oasis Yoga Bungalows", th="215 หมู่ 3 ตำบลศาลาด่าน อำเภอเกาะลันตา จังหวัดกระบี่ 81150",
        near="ใกล้หาดคลองดาว", tel="+66 85 115 4067", times="Check-in ab 14:00, Check-out bis 11:00"),
    # Flughäfen: Krabi ohne Telefon, die Quellen nennen verschiedene Nummern
    "Krabi International Airport KBV": dict(
        en="Krabi International Airport (KBV), 133 Phet Kasem Rd, Nuea Khlong, Krabi 81130",
        name="ท่าอากาศยานนานาชาติกระบี่", th="133 ถนนเพชรเกษม ตำบลเหนือคลอง อำเภอเหนือคลอง จังหวัดกระบี่ 81130",
        near="ผู้โดยสารขาออกภายในประเทศ", times="Abflug So 17.01. um 17:20"),
    "Suvarnabhumi Airport Departures Bangkok": dict(
        en="Suvarnabhumi Airport (BKK), 999 Moo 1, Nong Prue, Bang Phli, Samut Prakan 10540",
        name="ท่าอากาศยานสุวรรณภูมิ", th="999 หมู่ 1 ตำบลหนองปรือ อำเภอบางพลี จังหวัดสมุทรปราการ 10540",
        near="ผู้โดยสารขาออก ชั้น 4", tel="+66 2 132 1888", times="Rückflug Mo 18.01. um 20:50"),
}


def addr_box(q, times=True):
    a = ADDR[q]
    copy = f'{a["name"]}\n{a["th"]}'
    tel = a.get("tel")
    call = f'<a href="tel:{tel.replace(" ", "")}">Anrufen {E(tel)}</a>' if tel else ""
    return (f'<div class="addr"><p class="al">Adresse fürs Taxi</p><p class="ae">{E(a["en"])}</p>'
            f'<p class="at" lang="th">{E(a["name"])}<br>{E(a["th"])}<br><span>{E(a["near"])}</span></p>'
            f'<div class="ab">{call}<button type="button" class="cp" data-t="{E(copy)}">Thai-Adresse kopieren</button></div>'
            f'{(chr(60) + "p class=am>" + E(a["times"]) + chr(60) + "/p>") if times else ""}</div>')


ADDR_CSS = """.addr{margin:10px 0 2px 40px;padding:10px 12px;border:1px dashed var(--line);border-radius:10px;background:var(--bg)}
.addr .al{margin:0 0 4px;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.addr .ae{margin:0 0 6px;font-size:14px}
.addr .at{margin:0 0 8px;font-size:17px;line-height:1.5;font-family:"Noto Sans Thai",Thonburi,"Leelawadee UI",Tahoma,system-ui,sans-serif}
.addr .at span{font-size:14px;color:var(--mute)}
.addr .ab{display:flex;gap:8px;flex-wrap:wrap}
.addr .ab a,.addr .ab button{font:inherit;font-size:14px;font-weight:700;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;cursor:pointer}
.addr .am{margin:8px 0 0;font-size:13px;color:var(--mute)}"""

ADDR_JS = """document.addEventListener('click',e=>{const b=e.target.closest('.cp');if(!b)return;const t=b.dataset.t;
const ok=()=>{const o=b.dataset.o||b.textContent;b.dataset.o=o;b.textContent='Kopiert ✓';setTimeout(()=>{b.textContent=o},1500)};
const fb=()=>{const ta=document.createElement('textarea');ta.value=t;ta.setAttribute('readonly','');ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok()}catch(_){}ta.remove()};
try{if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(ok,fb);else fb()}catch(_){fb()}});"""


# Anstrengung pro Tag (1 = Ruhetag, 10 = sehr anstrengend) und Hintergrund zu Highlights
def effort_box(eff):
    if not eff:
        return ""
    n, txt = eff
    lvl = "lo" if n <= 3 else ("mid" if n <= 6 else "hi")
    seg = "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(10))
    return (f'<div class="eff {lvl}"><p class="eh"><b>Anstrengung {n}/10</b><span class="eb" aria-hidden="true">{seg}</span></p>'
            f'<p class="et">{E(txt)}</p></div>')


def note_box(note):
    if not note:
        return ""
    return f'<div class="eff mid"><p class="eh"><b>{E(note[0])}</b></p><ul class="nl">' + "".join(f"<li>{E(x)}</li>" for x in note[1]) + "</ul></div>"


def bg_box(bg):
    txt, links = bg
    ln = " · ".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>' for t, u in links)
    return f'<details class="bg"><summary>Hintergrund</summary><p>{E(txt)}</p>{("<p class=bl>Mehr: " + ln + "</p>") if ln else ""}</details>'


EFF_CSS = """.eff{margin:0 0 14px;padding:10px 12px;border-radius:10px;background:var(--bg);border-left:4px solid var(--ok)}
.eff.mid{border-left-color:#c98a00}.eff.hi{border-left-color:var(--acc)}
.eff .eh{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 4px}
.eff .eb{display:inline-flex;gap:3px}.eff .eb i{width:12px;height:12px;border-radius:3px;background:var(--line)}
.eff.lo .eb i.on{background:var(--ok)}.eff.mid .eb i.on{background:#c98a00}.eff.hi .eb i.on{background:var(--acc)}
.eff .et{margin:0;font-size:14px;color:var(--mute)}
.eff .nl{list-style:disc;margin:0;padding-left:18px;font-size:14px}.eff .nl li{padding:2px 0;border:0}
details.bg{margin:8px 0 2px 40px;font-size:14px}
details.bg summary{cursor:pointer;font-weight:700;color:var(--acc);min-height:32px;display:flex;align-items:center}
details.bg p{margin:4px 0 6px}details.bg .bl{color:var(--mute)}details.bg a{color:var(--ink)}"""


def topnav(cur):
    items = [("ov", "index.html", "Übersicht"), ("bk", "bangkok.html", "Teil 1 · Bangkok"), ("hh", "hua-hin.html", "Teil 2 · Hua Hin"), ("ks", "khao-sok.html", "Teil 3 · Khao Sok"), ("kr", "krabi.html", "Teil 4 · Krabi"), ("la", "koh-lanta.html", "Teil 5 · Koh Lanta"), ("res", "reservierungen.html", "Reservierungen")]
    return '<p class="top">' + "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, h, t in items) + THEME_BTN + "</p>"


def page(cfg):
    """cfg: title, search, desc, nav, part, h1, sub, sll, hotel, days, C, tip, extra (html), extra_tabs, footer"""
    C, sll, H = cfg["C"], cfg["sll"], cfg["hotel"]
    secs = []
    BG, bgs = cfg.get("bg", {}), set()
    for d in cfg["days"]:
        pts, num = [], 0
        st_html, shown = "", set()
        Hs = d.get("hotels") or [d.get("hotel", H)]
        for t, n, s, nt, q in d["stations"]:
            ish = q in Hs
            if not ish and q not in SYMBOL:
                num += 1
            badge = "H" if ish else SYMBOL.get(q) or str(num)
            if q in C:
                la, lo = C[q][:2]
                pts.append(dict(t="h" if ish else "s", l=badge, n=n, b=LABELS.get(q) or short(n), la=la, lo=lo, g=g(q), a=a(q, sll), x=len(C[q]) > 2, m=any(k == "mich" for k, _ in nt)))
            st_html += (f'<li><div class="row"><span class="nr{" h" if ish else ""}" aria-hidden="true">{badge}</span><div class="tx"><b>{("<time>" + E(t) + "</time> ") if t else ""}{E(n)}</b><span>{E(s)}</span></div>'
                        f'{btns(g(q), a(q, sll))}</div>{chips(nt)}{bg_box(BG[q]) if q in BG and q not in bgs else ""}{addr_box(q, not any("Check" in x for _, x in nt)) if q in ADDR and q not in shown else ""}</li>')
            if q in BG:
                bgs.add(q)
            if q in ADDR:
                shown.add(q)
        food_html = ""
        if d.get("food"):
            li = ""
            for k, n, s, nt, q, co in d["food"]:
                cls, ico, lab = KIND[k]
                if co:
                    pts.append(dict(t=cls, l=ico, n=n, b=short(n), la=co[0], lo=co[1], g=g(q), a=a(q, sll), x=len(co) > 2, m=any(k == "mich" for k, _ in nt)))
                li += (f'<li><div class="row"><span class="nr {cls}" title="{lab}">{ico}</span><div class="tx"><b>{E(n)}</b><span>{E(s)}</span></div>'
                       f'{btns(g(q), a(q, sll))}</div>{chips(nt)}</li>')
            food_html = f'<h3>Essen &amp; Kaffee</h3><ul class="st food">{li}</ul>'
        # Doppelte Pins an exakt derselben Stelle zusammenfassen (z. B. Hotel als Start und Ziel)
        seen, uniq = set(), []
        for p in pts:
            key = (p["la"], p["lo"], p["t"])
            if key in seen:
                continue
            if p["t"] in ("c", "f") and any(u["t"] in ("s", "h") and abs(u["la"] - p["la"]) < 0.0004 and abs(u["lo"] - p["lo"]) < 0.0004 for u in uniq):
                continue  # liegt unter dem Hotel- oder Stations-Pin
            seen.add(key)
            uniq.append(p)
        mp = ""
        if uniq:
            mp = (f'<div class="map" data-pts="{E(json.dumps(uniq, ensure_ascii=False))}" role="img" aria-label="Karte mit den Orten dieses Tages"></div>'
                  f'<p class="maphint">Rot: Stationen · H: Hotel · braun: Café · blau: Essen. Gestrichelt heißt Lage ungefähr. Wird es eng, blenden sich Namen aus: reinzoomen oder Punkt antippen.</p>')
        rt = ""
        if d.get("route"):
            stops, legs = d["route"][0], d["route"][1]
            rlab = d["route"][2] if len(d["route"]) > 2 else "Vom Hotel über alle Stationen und zurück"
            lg = ""
            for leg in legs:
                n, m, o, t, f = leg[:5]
                rec, how = (leg[5], leg[6]) if len(leg) > 6 else (None, "")
                opts = leg[7] if len(leg) > 7 else []
                tag = f'<span class="rec {rec}">{REC[rec]}</span>' if rec else ""
                oh = ""
                if opts:
                    oh = '<ul class="opts">' + "".join(f'<li{" class=best" if i == 0 else ""}><b>{E(w)}</b><span>{E(t_)}</span><span>{E(p)}</span></li>' for i, (w, t_, p) in enumerate(opts)) + "</ul>"
                lg += (f'<li><div class="row"><div class="tx"><b>{E(n)}</b>{tag}</div>{btns(gdir([o, t], GM[f]), adir([o, t], f))}</div>'
                       f'{oh}{("<p class=how>" + E(how) + "</p>") if how else ""}</li>')
            rt = (f'<div class="route"><div class="row"><div class="tx"><b>Gesamtroute des Tages</b><span>{E(rlab)}</span></div>{btns(gdir(stops), adir(stops, "d"))}</div>'
                  f'<details><summary>Etappen: Zeit und Preis je Option ({len(legs)})</summary><ul>{lg}</ul></details></div>')
        secs.append(f'<section id="{d["id"]}" class="day"><h2>{E(d["title"])}</h2><p class="intro">{E(d["intro"])}</p>{effort_box(d.get("effort"))}{note_box(d.get("note"))}{mp}{rt}<ul class="st">{st_html}</ul>{food_html}</section>')
    tabs = [("alle", "Alle")] + [(d["id"], d["tab"]) for d in cfg["days"]] + cfg.get("extra_tabs", [])
    dates = {d["id"]: d["date"] for d in cfg["days"] if d.get("date")}
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(cfg["title"])}</title>
<meta name="claude:search" content="{E(cfg["search"])}">
<meta name="description" content="{E(cfg["desc"])}">
{THEME_HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="vendor/leaflet.css">
<style>
{TOKENS}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:760px;margin:0 auto;padding:16px 16px 56px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<style>
{TOP_CSS}
header p.part{{margin:4px 0 0;font-size:14px;color:var(--acc);font-weight:700}}
header h1{{font-size:clamp(32px,8vw,48px);line-height:1.05;margin:4px 0 6px}}
header p.sub{{color:var(--mute);margin:0 0 14px}}
.tip{{background:var(--panel);border-radius:14px;padding:12px 16px;margin:0 0 4px;font-size:15px}}.tip b{{display:block}}
.tabs{{display:flex;gap:8px;overflow-x:auto;padding:8px 0;position:sticky;top:0;background:var(--bg);z-index:1000}}
.tabs a{{flex:none;color:var(--ink);text-decoration:none;border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:9px 14px;font-size:14px}}
.tabs a[aria-current=true]{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.day{{background:var(--panel);border-radius:14px;padding:6px 16px 12px;margin:14px 0}}
h2{{font-size:21px;margin:12px 0 2px}}
h3{{font-size:17px;margin:18px 0 0;padding-top:12px;border-top:2px solid var(--ink)}}
.intro{{color:var(--mute);margin:0 0 6px;font-size:15px}}
ul{{list-style:none;margin:0;padding:0}}
.st>li{{padding:12px 0;border-top:1px solid var(--line)}}
h3+.st>li:first-child{{border-top:0}}
.row{{display:flex;gap:12px;align-items:center;justify-content:space-between}}
.tx{{flex:1}}.row b{{display:block}}.row span,.t{{display:block;color:var(--mute);font-size:14px}}
.row .nr{{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:13px;line-height:1;color:#fff;background:var(--acc);align-self:flex-start;margin-top:2px}}
.row .nr.h{{background:var(--ink);color:var(--bg)}}.row .nr.c{{background:var(--cafe)}}.row .nr.f{{background:var(--food)}}
time{{color:var(--acc);font-variant-numeric:tabular-nums}}
nav{{display:flex;gap:6px;flex:none}}
nav a{{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border-radius:10px;text-decoration:none;font-weight:700;font-size:14px;background:var(--ink);color:var(--bg)}}
nav a+a{{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}}
a:focus-visible,input:focus-visible,summary:focus-visible,button:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}}
.c{{font-size:13px;padding:3px 9px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}}
.c.veg{{color:var(--ok);border-color:var(--ok);background:color-mix(in srgb,var(--ok) 10%,transparent)}}.c.meat{{color:var(--mute)}}.c.mich{{color:#b5121b;border-color:#b5121b;font-weight:700}}.c.ok{{color:var(--ok);border-color:var(--ok)}}.c.res{{color:var(--acc);border-color:var(--acc);font-weight:700}}
.c.oat{{color:var(--cafe);border-color:var(--cafe);font-weight:700}}
:root[data-theme=dark] .c.oat{{color:#d9a679;border-color:#d9a679}}
.route{{border:1.5px solid var(--acc);border-radius:12px;padding:10px 12px;margin:8px 0 6px}}
.route .row b{{color:var(--acc)}}
.route li .tx b{{color:var(--ink)}}
.tx .rec{{display:inline-block;margin-top:4px;font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px;border:1.5px solid var(--line);color:var(--mute)}}
.tx .rec.oeffi,.tx .rec.boot{{color:var(--ok);border-color:var(--ok)}}.tx .rec.grab,.tx .rec.bolt,.tx .rec.taxi,.tx .rec.shuttle,.tx .rec.fahrer{{color:var(--acc);border-color:var(--acc)}}.tx .rec.beides,.tx .rec.van,.tx .rec.fussgrab{{color:var(--food);border-color:var(--food)}}
:root[data-theme=dark] .tx .rec.beides,:root[data-theme=dark] .tx .rec.van,:root[data-theme=dark] .tx .rec.fussgrab{{color:#7fc3dc;border-color:#7fc3dc}}
.how{{margin:6px 0 0;font-size:14px;color:var(--ink)}}
.opts{{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:4px}}
.opts li{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr) minmax(0,1.3fr);gap:8px;padding:6px 10px;border-radius:8px;background:var(--bg);font-size:14px;border:0}}
.opts li b{{font-size:14px}}.opts li span{{color:var(--mute)}}
.opts li.best{{outline:1.5px solid var(--ok)}}.opts li.best b::after{{content:" ✓";color:var(--ok)}}
details{{margin-top:8px;border-top:1px solid var(--line)}}
summary{{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:700;font-size:15px}}
details li{{padding:10px 0;border-top:1px solid var(--line)}}
.map{{height:min(62vw,340px);border-radius:12px;margin:10px 0 4px;background:var(--line);z-index:0}}
.map.notiles{{background:repeating-linear-gradient(45deg,var(--line) 0 10px,transparent 10px 20px)}}
.maphint{{color:var(--mute);font-size:13px;margin:0 0 4px}}
.pin{{border-radius:50%;display:grid;place-items:center;font:700 13px/1 "Schibsted Grotesk",system-ui,sans-serif;color:#fff;border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.45)}}
.pin .lb{{position:absolute;left:calc(100% + 5px);top:50%;transform:translateY(-50%);white-space:nowrap;font:700 12px/1.25 "Schibsted Grotesk",system-ui,sans-serif;color:var(--ink);background:var(--panel);padding:2px 6px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.28);pointer-events:none}}
.pin .lb.l{{left:auto;right:calc(100% + 5px)}}.pin .lb.off{{visibility:hidden}}.pin-c .lb,.pin-f .lb{{font-weight:400}}
.pin-s{{background:#c8371e}}.pin-h{{background:#141210}}.pin-c{{background:#7a4a24}}.pin-f{{background:#1d6a86}}.pin.approx{{border-style:dashed}}.pin.mi{{box-shadow:0 0 0 3px #b5121b}}
.leaflet-popup-content{{font:14px/1.4 "Schibsted Grotesk",system-ui,sans-serif}}.leaflet-popup-content a{{font-weight:700;color:#c8371e}}
.leaflet-tile-pane{{filter:saturate(.55) contrast(.82) brightness(1.06)}}
:root[data-theme=dark] .leaflet-tile-pane{{filter:invert(1) hue-rotate(180deg) brightness(.85) contrast(.9) saturate(.6)}}
footer{{color:var(--mute);font-size:13px;margin-top:24px}}
{ADDR_CSS}
{EFF_CSS}
a.big{{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;border-radius:12px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700}}
</style>
{topnav(cfg["nav"])}<header><p class="part">{E(cfg["part"])}</p><h1>{E(cfg["h1"])}</h1><p class="sub">{E(cfg["sub"])}</p></header>
{cfg.get("tip", "")}
<div class="tabs" role="navigation">{"".join(f'<a href="#{i}" data-tab="{i}">{E(t)}</a>' for i, t in tabs)}</div>
{"".join(secs)}
{cfg.get("extra", "")}
<footer>{cfg["footer"]}</footer>
</main>
<script src="vendor/leaflet.js"></script>
<script>
{THEME_JS}
{ADDR_JS}
{{
const dates={json.dumps(dates)};
const secs=[...document.querySelectorAll('.day')];
const tabs=[...document.querySelectorAll('.tabs a')];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
function initMap(el){{
  if(el._m||typeof L==='undefined')return;
  const pts=JSON.parse(el.dataset.pts);
  const m=L.map(el,{{scrollWheelZoom:false,zoomControl:false}});L.control.zoom({{position:'bottomright'}}).addTo(m);
  // Standard-OSM (CARTO verlangt inzwischen einen API-Key). Farben per CSS gedämpft, damit die Punkte hervortreten.
  const tl=L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:19,attribution:'&copy; OpenStreetMap'}}).addTo(m);
  tl.on('tileerror',()=>el.classList.add('notiles'));
  el._mk=[];
  const ll=pts.map((p,i)=>{{
    const ic=L.divIcon({{className:'pin pin-'+p.t+(p.x?' approx':'')+(p.m?' mi':''),html:p.l+'<span class="lb">'+esc(p.b||p.n)+'</span>',iconSize:[28,28],iconAnchor:[14,14],popupAnchor:[0,-14]}});
    const mk=L.marker([p.la,p.lo],{{icon:ic,title:p.n,zIndexOffset:p.t==='s'||p.t==='h'?500:0}}).addTo(m)
     .bindPopup('<b>'+esc(p.n)+'</b>'+(p.x?'<br><small>Lage ungefähr</small>':'')+'<br><a href="'+esc(p.g)+'">Google</a> · <a href="'+esc(p.a)+'">Apple</a>');
    el._mk.push({{mk,pr:(p.t==='h'?0:p.t==='s'?1:2)*1000+i}});
    return [p.la,p.lo];
  }});
  el._fit=()=>{{if(ll.length===1)m.setView(ll[0],15);else m.fitBounds(ll,{{padding:[34,34],maxZoom:15}})}};
  el._fit();
  el._m=m;
  // Ändert sich die Größe (Drehen, Tabwechsel), neu einpassen, solange niemand selbst gezoomt oder verschoben hat
  el.addEventListener('pointerdown',()=>{{el._user=true}},{{passive:true}});
  if('ResizeObserver' in window){{let w=0,h=0;new ResizeObserver(([e])=>{{const r=e.contentRect;if(!r.width||(r.width===w&&r.height===h))return;w=r.width;h=r.height;m.invalidateSize(false);if(!el._user)el._fit();declutter(el)}}).observe(el)}}
  m.on('zoomend moveend resize',()=>declutter(el));
  requestAnimationFrame(()=>declutter(el));
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>declutter(el));
}}
// Namen neben den Punkten: wichtigste zuerst (Hotel, Stationen, dann Essen). Rechts, sonst links, sonst ausblenden.
function declutter(el){{
  if(!el._mk)return;
  const box=el.getBoundingClientRect();if(!box.width)return;
  const ov=(a,b)=>!(a.right<=b.left||a.left>=b.right||a.bottom<=b.top||a.top>=b.bottom);
  const items=el._mk.slice().sort((a,b)=>a.pr-b.pr).map(it=>{{const e=it.mk.getElement();return e?{{e,lb:e.querySelector('.lb')}}:null}}).filter(Boolean);
  items.forEach(it=>it.lb.classList.remove('off','l'));
  const circ=items.map(it=>{{const r=it.e.getBoundingClientRect();return {{left:r.left+3,right:r.right-3,top:r.top+3,bottom:r.bottom-3}}}});
  const used=[...el.querySelectorAll('.leaflet-control-zoom,.leaflet-control-attribution')].map(c=>c.getBoundingClientRect());
  items.forEach((it,i)=>{{
    const fits=()=>{{const r=it.lb.getBoundingClientRect();
      if(r.left<box.left+2||r.right>box.right-2||r.top<box.top+2||r.bottom>box.bottom-2)return false;
      if(used.some(u=>ov(u,r))||circ.some((c,j)=>j!==i&&ov(c,r)))return false;
      used.push(r);return true}};
    if(fits())return;it.lb.classList.add('l');if(fits())return;it.lb.classList.add('off');
  }});
}}
const maps=[...document.querySelectorAll('.map')];
if(typeof L==='undefined')maps.forEach(e=>{{e.hidden=true;if(e.nextElementSibling)e.nextElementSibling.hidden=true}});
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting)initMap(e.target)}}),{{rootMargin:'200px'}}):null;
maps.forEach(e=>io?io.observe(e):initMap(e));
function show(id){{
  const all=!id||id==='alle'||!document.getElementById(id);
  secs.forEach(s=>s.hidden=!all&&s.id!==id);
  tabs.forEach(t=>t.setAttribute('aria-current',String(t.dataset.tab===(all?'alle':id))));
  window.scrollTo(0,0);
  setTimeout(()=>maps.forEach(e=>{{if(e._m){{e._m.invalidateSize();declutter(e)}}}}),50);
}}
function today(){{const d=new Date();const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');return Object.keys(dates).find(i=>dates[i]===k)}}
addEventListener('hashchange',()=>show(location.hash.slice(1)));
show(location.hash.slice(1)||today()||'alle');
}}
</script>
</body></html>'''
