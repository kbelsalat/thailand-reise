import urllib.parse as u, html, json
E=html.escape
SLL="13.7563,100.5018"
def g(q): return "https://www.google.com/maps/search/?api=1&query="+u.quote_plus(q)
def a(q): return "https://maps.apple.com/?"+u.urlencode({"q":q,"sll":SLL})
def gdir(st,mode=None):
    p={"api":"1","origin":st[0],"destination":st[-1]}
    if len(st)>2: p["waypoints"]="|".join(st[1:-1])
    if mode: p["travelmode"]=mode
    return "https://www.google.com/maps/dir/?"+u.urlencode(p)
def adir(st,flag):
    return "https://maps.apple.com/?"+u.urlencode([("saddr",st[0])]+[("daddr",x) for x in st[1:]]+[("dirflg",flag)])
GM={"r":"transit","w":"walking","d":"driving"}
H="Maven Stylish Hotel Hua Hin"; B=H
P=dict(hpt="Hua Hin Night Market",beach="Hua Hin Beach",station="Hua Hin Railway Station",cicada="Cicada Market Hua Hin",
  bangpu="Bang Pu Beach Sam Roi Yot",cave="Phraya Nakhon Cave",yoksod="Yok Sod Seafood Sam Roi Yot",kd="Khao Daeng Viewpoint Sam Roi Yot",
  watkd="Wat Khao Daeng Sam Roi Yot",sst="Surat Thani Railway Station Phun Phin",dam="Ratchaprapha Dam Khao Sok")
days=[
 dict(id="h03",tab="So 03.01.",date="2027-01-03",title="So 03.01. · Ankommen in Hua Hin",intro="Der Bus kommt um 12:00 an. Danach ganz entspannt: Strand, Bahnhof, abends der Cicada Market.",stations=[
  ("12:00","HPT-Büro Hua Hin","Hier kommt der Bus an. Das Büro liegt am Nachtmarkt im Zentrum, von dort kurz per Grab zum Hotel.",[],P["hpt"]),
  ("12:30","Maven Stylish Hotel","Unser Hotel bis 05.01., 120/99 Petchkasem Rd.",[("ok","Gebucht 03.–05.01."),("info","Gepäck abgeben, eingecheckt wird meist erst am Nachmittag")],H),
  ("14:30","Strand von Hua Hin","Langer Stadtstrand, gut für den ersten Nachmittag am Meer.",[],P["beach"]),
  ("16:30","Bahnhof Hua Hin","Historischer Holzbahnhof, schönes Fotomotiv. Hier fahren wir am 05.01. ab.",[],P["station"]),
  ("18:00","Cicada Market","Kunst- und Essensmarkt am Wochenende, etwa 4 km südlich vom Zentrum.",[("info","Freitag bis Sonntag 16–23 Uhr")],P["cicada"]),
 ],route=([H,P["beach"],P["station"],P["cicada"],H],[
   ("HPT-Büro → Maven","Grab",P["hpt"],H,"d"),("Maven → Strand","Grab oder zu Fuß",H,P["beach"],"d"),
   ("Strand → Bahnhof","zu Fuß",P["beach"],P["station"],"w"),("Bahnhof → Cicada Market","Grab",P["station"],P["cicada"],"d"),
   ("Cicada Market → Maven","Grab",P["cicada"],H,"d")])),
 dict(id="h04",tab="Mo 04.01.",date="2027-01-04",title="Mo 04.01. · Nationalpark Sam Roi Yot",intro="Ganzer Tag mit eigenem Fahrer: Höhle zum Lichtstrahl, Mittag am Strand, Aussichtspunkt und Bootstour. Feste Schuhe, Wasser, Sonnenschutz und Bargeld mitnehmen.",stations=[
  ("08:45","Fahrer ab Hotel","Bis Bang Pu ist es etwa eine Stunde.",[("res","Fahrer buchen, am besten über das Maven"),("info","Preis und Wartezeit vorher absprechen")],H),
  ("09:45","Bang Pu","Startpunkt zur Höhle: 15 Minuten zu Fuß um die Landzunge, dann 30–45 Minuten steile Treppen.",[("info","Feste Schuhe und viel Wasser")],P["bangpu"]),
  ("10:30","Phraya-Nakhon-Höhle","Riesige Höhle mit eingestürzter Decke und königlichem Pavillon, auf den der Lichtstrahl fällt.",[("info","Bestes Licht ca. 10:30–11:30"),("info","Eintritt 200 Baht, bar"),("info","Ab 08:00 geöffnet")],P["cave"]),
  ("13:00","Mittagessen in Bang Pu","Seafood am Strand, z. B. Yok Sod Seafood, das in der Gegend beliebt ist.",[],P["yoksod"]),
  ("14:30","Aussichtspunkt Khao Daeng","Bekanntester Aussichtspunkt im Park, Rundumblick über Dörfer, Strand und Berge.",[("info","Letzter Einlass 15:30")],P["kd"]),
  ("16:30","Bootstour Khlong Khao Daeng","Eine Stunde mit dem Boot durch die Mangroven ab Wat Khao Daeng, am schönsten 16:30–17:00.",[("info","Zuletzt ca. 500 Baht")],P["watkd"]),
  ("18:30","Zurück in Hua Hin","Abendessen in der Stadt.",[],H),
 ],route=([H,P["cave"],P["kd"],P["watkd"],H],[
   ("Maven → Bang Pu","Fahrer, ca. 1 Stunde",H,P["bangpu"],"d"),("Bang Pu → Höhle","zu Fuß",P["bangpu"],P["cave"],"w"),
   ("Bang Pu → Yok Sod Seafood","Fahrer",P["bangpu"],P["yoksod"],"d"),("Yok Sod → Khao Daeng","Fahrer",P["yoksod"],P["kd"],"d"),
   ("Khao Daeng → Wat Khao Daeng","Fahrer",P["kd"],P["watkd"],"d"),("Wat Khao Daeng → Maven","Fahrer",P["watkd"],H,"d")])),
 dict(id="h05",tab="Di 05.01.",date="2027-01-05",title="Di 05.01. · Mit dem Zug nach Khao Sok",intro="Mit dem Tageszug in den Süden, abends am Stausee in Khao Sok.",stations=[
  ("09:30","Check-out Maven","Kurz per Grab zum Bahnhof.",[],H),
  ("10:00","Bahnhof Hua Hin","30 Minuten vor Abfahrt da sein.",[],P["station"]),
  ("10:36","Zug SP43 nach Surat Thani","Knapp 6 Stunden, nur Sitzplätze 2. Klasse mit Klimaanlage.",[("ok","Gebucht"),("info","Essen und Wasser mitnehmen"),("info","Pulli einpacken, die Klimaanlage ist oft kühl")],P["station"]),
  ("16:20","Bahnhof Surat Thani","Liegt in Phun Phin, etwa 14 km außerhalb der Stadt.",[],P["sst"]),
  ("16:45","Taxi nach Khao Sok","Privattaxi zur Unterkunft an der Ostseite am Stausee. Nach dem Zug fahren keine Linienbusse mehr.",[("res","Taxi buchen, sobald die Unterkunft feststeht"),("info","Zugnummer SP43 angeben, falls er Verspätung hat")],P["dam"]),
  ("ca. 18:00","Ankunft Khao Sok","Unterkunft an der Ostseite, nah an den Floßhäusern. Weiter geht es in Teil 3.",[("res","Unterkunft 05.–07.01. buchen")],P["dam"]),
 ],route=([H,P["station"],P["sst"],P["dam"]],[
   ("Maven → Bahnhof Hua Hin","Grab",H,P["station"],"d"),("Bahnhof Surat Thani → Khao Sok Ostseite","Taxi",P["sst"],P["dam"],"d")],
   "Vom Maven über die Zugstrecke bis Khao Sok. Ziel ist vorerst der Ratchaprapha-Damm, bis die Unterkunft feststeht")),
]
todos=[("yun","Yunomori: Massage 31.12., 12 Uhr",True),("cc","Culture Cafe: Silvester-Ticket",True),
 ("gp","Großer Palast: Tickets online für Sa 02.01.",False),("sala","Sala Rattanakosin: Tisch für Fr 01.01., Sonnenuntergang",False),
 ("drv","Fahrer für Mo 04.01. Sam Roi Yot (über das Maven)",False),("taxi","Taxi Di 05.01. Surat Thani Bahnhof → Unterkunft am See",False),
 ("ks","Unterkunft Khao Sok 05.–07.01. (Ostseite am Stausee)",False)]
def chips(notes):
    if not notes: return ""
    return '<p class="chips">'+"".join(f'<span class="c {k}">{"✓ " if k=="ok" else ("! " if k=="res" else "")}{E(t)}</span>' for k,t in notes)+"</p>"
def btns(gl,al): return f'<nav><a href="{E(gl)}">Google</a><a href="{E(al)}">Apple</a></nav>'
secs=[]
for d in days:
    st="".join(f'<li><div class="row"><div><b>{("<time>"+E(t)+"</time> ") if t else ""}{E(n)}</b><span>{E(s)}</span></div>{btns(g(q),a(q))}</div>{chips(nt)}</li>' for t,n,s,nt,q in d["stations"])
    rt=""
    if d["route"]:
        stops,legs=d["route"][0],d["route"][1]
        rlab=d["route"][2] if len(d["route"])>2 else "Vom Hotel über alle Stationen und zurück"
        lg="".join(f'<li><div class="row"><div><b>{E(n)}</b><span>{E(m)}</span></div>{btns(gdir([o,t],GM[f]),adir([o,t],f))}</div></li>' for n,m,o,t,f in legs)
        rt=f'<div class="route"><div class="row"><div><b>Gesamtroute des Tages</b><span>{E(rlab)}</span></div>{btns(gdir(stops),adir(stops,"d"))}</div><details><summary>Etappen mit Navigation ({len(legs)})</summary><ul>{lg}</ul></details></div>'
    secs.append(f'<section id="{d["id"]}" class="day"><h2>{E(d["title"])}</h2><p class="intro">{E(d["intro"])}</p>{rt}<ul class="st">{st}</ul></section>')
jg=gdir([H,B],"walking"); ja=adir([H,B],"w")
run=f'''<section id="run" class="day"><h2>Joggen</h2><p class="intro">Vom Hotel zu Fuß in den Benjakitti Park, ganz ohne MRT.</p>
<div class="route"><div class="row"><div><b>Hotel → Benjakitti Park, 5,1 km</b><span>Über Ratchadaphisek Rd und Asok Montri (Soi Sukhumvit 21)</span></div>{btns(jg,ja)}</div></div>
<ul class="st"><li><span class="t">Hin, eine Seerunde (2 km) und zurück sind rund 12 km. Länger geht es über den Verbindungsweg am Nordende bis in den Lumpini Park.</span></li>
<li><span class="t">Echte Nebenstraßen gibt es kaum. Die Strecke läuft an einer großen Achse mit breiten Gehwegen, drei große Kreuzungen (Rama 9, Phetchaburi, Asok). Früh um 6 Uhr ist es ruhig.</span></li>
<li><span class="t">Vorher Luftqualität checken, z. B. in der App IQAir. Bei Orange oder Rot kürzer laufen oder ins Hotel-Gym.</span></li></ul></section>'''
todo="".join(f'<li><label><input type="checkbox" id="t-{i}" data-def="{1 if dn else 0}"{" checked" if dn else ""}> <span>{E(t)}</span></label></li>' for i,t,dn in todos)
todosec='<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'
tabs=[("alle","Alle")]+[(d["id"],d["tab"]) for d in days]+[("todo","Reservierungen")]
run=""
dates={d["id"]:d["date"] for d in days if d.get("date")}
page=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thailand Teil 2 – Hua Hin</title>
<meta name="claude:search" content="Tagesplan für Hua Hin und den Nationalpark Sam Roi Yot mit Tabs pro Tag: Stationen mit Kurzinfos und Hinweisen, Gesamtrouten und Etappen, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.">
<meta name="description" content="Tagesplan Hua Hin und Sam Roi Yot 03.–05.01. mit Orten, Routen und Hinweisen.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--panel:light-dark(#fff,#23201d);--ink:light-dark(#141210,#f1ede7);--mute:light-dark(#5d5750,#b3aca3);--acc:#c8371e;--ok:light-dark(#2e7d32,#7bc47f);--line:light-dark(#d6d1ca,#3a3531)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:760px;margin:0 auto;padding:16px 16px 56px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<style>
header p.part{{margin:4px 0 0;font-size:14px;color:var(--acc);font-weight:700}}
header h1{{font-size:clamp(32px,8vw,48px);line-height:1.05;margin:4px 0 6px}}
header p.sub{{color:var(--mute);margin:0 0 14px}}
.tabs{{display:flex;gap:8px;overflow-x:auto;padding:8px 0;position:sticky;top:0;background:var(--bg);z-index:2}}
.tabs a{{flex:none;color:var(--ink);text-decoration:none;border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:9px 14px;font-size:14px}}
.tabs a[aria-current=true]{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.day{{background:var(--panel);border-radius:14px;padding:6px 16px 12px;margin:14px 0}}
h2{{font-size:21px;margin:12px 0 2px}}
.intro{{color:var(--mute);margin:0 0 6px;font-size:15px}}
ul{{list-style:none;margin:0;padding:0}}
.st>li{{padding:12px 0;border-top:1px solid var(--line)}}
.row{{display:flex;gap:12px;align-items:center;justify-content:space-between}}
.row b{{display:block}}.row span,.t{{display:block;color:var(--mute);font-size:14px}}
time{{color:var(--acc);font-variant-numeric:tabular-nums}}
nav{{display:flex;gap:6px;flex:none}}
nav a{{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border-radius:10px;text-decoration:none;font-weight:700;font-size:14px;background:var(--ink);color:var(--bg)}}
nav a+a{{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}}
a:focus-visible,input:focus-visible,summary:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}}
.c{{font-size:13px;padding:3px 9px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}}
.c.ok{{color:var(--ok);border-color:var(--ok)}}.c.res{{color:var(--acc);border-color:var(--acc);font-weight:700}}
.route{{border:1.5px solid var(--acc);border-radius:12px;padding:10px 12px;margin:8px 0 6px}}
.route .row b{{color:var(--acc)}}
details{{margin-top:8px;border-top:1px solid var(--line)}}
summary{{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:700;font-size:15px}}
details li{{padding:10px 0;border-top:1px solid var(--line)}}
.todo li{{padding:8px 0;border-top:1px solid var(--line)}}
.todo label{{display:flex;gap:12px;align-items:center;min-height:44px;cursor:pointer}}
.todo input{{width:22px;height:22px;accent-color:var(--acc);flex:none}}
.todo input:checked+span{{text-decoration:line-through;color:var(--mute)}}
footer{{color:var(--mute);font-size:13px;margin-top:24px}}
.top{{display:flex;flex-wrap:wrap;gap:14px;margin:0 0 8px;font-size:14px}}.top a{{color:var(--mute);text-decoration:none;font-weight:700}}.top a[aria-current]{{color:var(--ink)}}
a.big{{display:inline-flex;align-items:center;min-height:48px;padding:0 16px;border-radius:12px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700}}
</style>
<p class="top"><a href="index.html">Teil 1 · Bangkok</a><a href="hua-hin.html" aria-current="page">Teil 2 · Hua Hin</a><a href="reservierungen.html">Reservierungen</a></p><header><p class="part">Teil 2 von unserer Thailand-Reise</p><h1>Hua Hin & Sam Roi Yot</h1><p class="sub">03.01. bis 05.01.2027 · Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.</p></header>
<div class="tabs" role="navigation">{"".join(f'<a href="#{i}" data-tab="{i}">{E(t)}</a>' for i,t in tabs)}</div>
{"".join(secs)}
{run}
{todosec}
<footer>Teil 3 (Khao Sok) folgt.</footer>
</main>
<script>
{{
const dates={json.dumps(dates)};
const secs=[...document.querySelectorAll('.day')];
const tabs=[...document.querySelectorAll('.tabs a')];
function show(id){{
  const all=!id||id==='alle'||!document.getElementById(id);
  secs.forEach(s=>s.hidden=!all&&s.id!==id);
  tabs.forEach(t=>t.setAttribute('aria-current',String(t.dataset.tab===(all?'alle':id))));
  window.scrollTo(0,0);
}}
function today(){{const d=new Date();const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');return Object.keys(dates).find(i=>dates[i]===k)}}
addEventListener('hashchange',()=>show(location.hash.slice(1)));
show(location.hash.slice(1)||today()||'alle');
document.querySelectorAll('.todo input').forEach(cb=>{{
  try{{const v=localStorage.getItem(cb.id);if(v!==null)cb.checked=v==='1';}}catch(e){{}}
  cb.addEventListener('change',()=>{{try{{localStorage.setItem(cb.id,cb.checked?'1':'0')}}catch(e){{}}}});
}});
}}
</script>
</body></html>'''
open("../hua-hin.html","w").write(page)
print(len(page))
