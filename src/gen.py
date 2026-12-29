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
H="Amanta Hotel & Residence Ratchada Bangkok"; B="Benjakitti Forest Park Bangkok"
P=dict(yun="Yunomori Onsen & Spa Sukhumvit 26 Bangkok",emq="EmQuartier Bangkok",cc="Culture Cafe 249 Samsen Road Bangkok",
  sat="Sathorn Pier Bangkok",tt="Tha Tien Pier Bangkok",gp="Grand Palace Bangkok",wp="Wat Pho Bangkok",wa="Wat Arun Bangkok",
  sala="Sala Rattanakosin Bangkok",ks="Khao San Road Bangkok",jj="Chatuchak Weekend Market Bangkok",lum="Lumpini Park Bangkok",
  yao="Yaowarat Road Bangkok",st="Southern Bus Terminal Sai Tai Mai Bangkok",hpt="Hua Hin Night Market",mav="Maven Stylish Hotel Hua Hin",
  mrt="MRT Thailand Cultural Centre Bangkok",samyot="MRT Sam Yot Bangkok",jodd="Jodd Fairs Ratchada Bangkok",train="Train Night Market Ratchada Bangkok",
  ban="Phra Athit Road Bangkok")
# station: (time,name,summary,[(kind,text)],query)   kind: ok/res/info
days=[
 dict(id="basis",tab="Basis",title="Basis in Bangkok",intro="31.12. bis 03.01. wohnen wir im Amanta. Alles Wichtige ist mit der MRT Blue Line erreichbar.",stations=[
  ("","Amanta Hotel & Residence Ratchada","Unser Hotel, 77/88 Ratchadaphisek Rd, Din Daeng. 5 Minuten zu Fuß zur MRT Thailand Cultural Centre.",[("info","Check-in ab 14 Uhr, Check-out bis 12 Uhr")],H),
  ("","MRT Thailand Cultural Centre","Unsere Station, Blue Line. Ausgang 3 führt zum Train Night Market, Ausgang 4 zu Jodd Fairs.",[],P["mrt"]),
 ],route=None),
 dict(id="d31",tab="Do 31.12.",date="2026-12-31",title="Do 31.12. · Onsen, Mall, Silvester",intro="Entspannt in den Tag, abends Silvester im Culture Cafe.",stations=[
  ("11:15","Abfahrt Hotel","MRT bis Sukhumvit, dort in die BTS umsteigen: Asok → Phrom Phong, eine Station. Etwa 40 Minuten.",[],P["mrt"]),
  ("12:00","Yunomori Onsen & Spa","Japanisches Onsen mit Thai-Massage im A-Square, Sukhumvit Soi 26. Täglich 10–24 Uhr.",[("ok","Massage reserviert"),("info","Badesachen sind im Badebereich nicht erlaubt"),("info","Onsen vor Spa-Behandlungen, Thai-Massage ist die Ausnahme")],P["yun"]),
  ("15:30","EmQuartier / Emporium","Große Malls direkt an der BTS Phrom Phong, gut für SIM, Hüllen und Handy-Zubehör.",[],P["emq"]),
  ("18:00","Hotel, frisch machen","Zurück mit BTS und MRT.",[],H),
  ("20:00","Abendessen in Banglamphu","Rund um Phra Athit Rd und Samsen Rd gibt es viele Lokale, nah am Club.",[("info","An Silvester früh essen gehen, es wird voll")],P["ban"]),
  ("22:00","Culture Cafe – Silvester","Club in der 249 Thanon Samsen, Phra Nakhon.",[("ok","Ticket geklärt")],P["cc"]),
  ("ca. 01:00","Heimweg","Von der MRT Sam Yot fährt die Blue Line direkt bis Thailand Cultural Centre. Zur Station kurz per Grab oder Tuk-Tuk.",[("info","MRT und BTS fahren an Silvester bis 2 Uhr"),("info","Grab ist um Mitternacht teuer und langsam")],P["samyot"]),
 ],route=([H,P["yun"],P["emq"],H,P["cc"],H],[
   ("Hotel → Yunomori","MRT + BTS",H,P["yun"],"r"),("Yunomori → EmQuartier","zu Fuß",P["yun"],P["emq"],"w"),
   ("EmQuartier → Hotel","BTS + MRT",P["emq"],H,"r"),("Hotel → Culture Cafe","MRT, Rest zu Fuß",H,P["cc"],"r"),
   ("Culture Cafe → Hotel","über MRT Sam Yot",P["cc"],H,"r")])),
 dict(id="d01",tab="Fr 01.01.",date="2027-01-01",title="Fr 01.01. · Fluss & Tempel",intro="Der Große Palast ist heute zu. Dafür Lumpini, Bootsfahrt, Wat Pho, Wat Arun und Sonnenuntergang. Für Tempel Schultern und Knie bedecken und Bargeld dabeihaben.",stations=[
  ("11:00","Lumpini Park","Großer Stadtpark mit See und Waranen. Gut zum Ausnüchtern nach Silvester.",[("info","Geöffnet ab 4:30 Uhr"),("info","MRT Lumphini oder Silom")],P["lum"]),
  ("13:00","Sathorn Pier","Bootsfahrt auf dem Chao Phraya flussaufwärts bis Tha Tien. Der Pier liegt direkt an der BTS Saphan Taksin.",[("info","Ticket am Pier, Bargeld")],P["sat"]),
  ("14:00","Wat Pho","Tempel des 46 Meter langen Liegenden Buddha und älteste Massageschule Thailands.",[("info","300 Baht, nur bar"),("info","Geöffnet 08:00–18:30"),("info","In der Halle Schuhe ausziehen"),("info","Thai-Massage vor Ort ohne Reservierung, 30 Min ab 260 Baht")],P["wp"]),
  ("15:45","Tha Tien Pier","Fähre über den Fluss zum Wat Arun. Fährt alle paar Minuten und kostet nur ein paar Baht.",[],P["tt"]),
  ("16:00","Wat Arun","Tempel der Morgenröte am anderen Ufer. Am Nachmittag ist das Licht am schönsten.",[("info","200 Baht, nur bar"),("info","08:00–18:00, letzter Einlass ca. 17:30")],P["wa"]),
  ("17:30","Sala Rattanakosin Rooftop","Rooftop-Bar gegenüber dem Wat Arun, Sonnenuntergang über dem Fluss. Mit der Fähre zurück nach Tha Tien.",[("res","Tisch reservieren, steht auf der Liste")],P["sala"]),
  ("19:30","Chinatown Yaowarat","Streetfood-Meile, abends am lebendigsten. Von der MRT Sanam Chai eine Station bis Wat Mangkon.",[],P["yao"]),
 ],route=([H,P["lum"],P["sat"],P["wp"],P["wa"],P["yao"],H],[
   ("Hotel → Lumpini Park","MRT",H,P["lum"],"r"),("Lumpini → Sathorn Pier","MRT + BTS Saphan Taksin",P["lum"],P["sat"],"r"),
   ("Sathorn Pier → Tha Tien","Boot",P["sat"],P["tt"],"r"),("Tha Tien → Wat Pho","zu Fuß",P["tt"],P["wp"],"w"),
   ("Wat Pho → Wat Arun","Fähre ab Tha Tien",P["wp"],P["wa"],"r"),("Wat Arun → Sala Rattanakosin","Fähre zurück",P["wa"],P["sala"],"r"),
   ("Sala Rattanakosin → Chinatown","MRT Sanam Chai → Wat Mangkon",P["sala"],P["yao"],"r"),("Chinatown → Hotel","MRT",P["yao"],H,"r")])),
 dict(id="d02",tab="Sa 02.01.",date="2027-01-02",title="Sa 02.01. · Markt & Palast",intro="Morgens Chatuchak, mittags mit der Blue Line direkt zum Großen Palast, abends Khao San.",stations=[
  ("06:30","Joggen zum Benjakitti Park","Optional. Vom Hotel zu Fuß 5,1 km, im Park eine 2-km-Runde um den See mit Kilometermarken und Trinkbrunnen.",[("info","Park 4:30–22:00 geöffnet"),("info","Vorher Feinstaub (PM2.5) checken")],B),
  ("09:00","Chatuchak Weekend Market","Riesiger Wochenendmarkt mit über 15.000 Ständen. Die MRT Kamphaeng Phet führt direkt hinein.",[("info","Samstag und Sonntag 9–18 Uhr"),("info","Früh hin, ab Mittag heiß und voll"),("info","Bar zahlen, handeln ist normal")],P["jj"]),
  ("12:30","Großer Palast & Wat Phra Kaew","Königspalast mit dem Smaragd-Buddha. Von Kamphaeng Phet fährt die Blue Line direkt bis Sanam Chai.",[("res","Tickets online kaufen, steht auf der Liste"),("info","500 Baht, Ticketverkauf 08:30–15:30, schließt ca. 16:30"),("info","2–3 Stunden einplanen"),("info","Strenge Kleiderordnung: Schultern und Knie bedeckt"),("info","Kurz vorher prüfen, ob wegen Zeremonien geschlossen ist")],P["gp"]),
  ("16:30","Khao San Road","Backpacker-Straße mit Bars und Streetfood. Etwa 15 Minuten zu Fuß vom Palast. Zurück per MRT ab Sam Yot oder Grab.",[],P["ks"]),
 ],route=([H,B,H,P["jj"],P["gp"],P["ks"],H],[
   ("Hotel → Benjakitti","Laufen",H,B,"w"),("Benjakitti → Hotel","Laufen",B,H,"w"),
   ("Hotel → Chatuchak","MRT",H,P["jj"],"r"),("Chatuchak → Großer Palast","MRT Blue Line direkt bis Sanam Chai",P["jj"],P["gp"],"r"),
   ("Großer Palast → Khao San","zu Fuß oder Tuk-Tuk",P["gp"],P["ks"],"w"),("Khao San → Hotel","MRT oder Grab",P["ks"],H,"r")])),
 dict(id="abends",tab="Abends",title="Abends am Hotel",intro="Für die Abende ohne Programm: zwei Nachtmärkte direkt an unserer MRT-Station.",stations=[
  ("","Jodd Fairs Ratchada","Großer Nachtmarkt mit rund 800 Ständen, vor allem Essen.",[("info","Täglich ca. 17–1 Uhr"),("info","3 Minuten vom MRT-Ausgang 4")],P["jodd"]),
  ("","Train Night Market Ratchada","Nachtmarkt hinter der Esplanade, seit März 2026 wieder geöffnet.",[("info","5 Minuten vom MRT-Ausgang 3")],P["train"]),
 ],route=None),
 dict(id="d03",tab="So 03.01.",date="2027-01-03",title="So 03.01. · Weiter nach Hua Hin",intro="Mit dem Bus nach Hua Hin. Dort geht es mit Teil 2 weiter.",stations=[
  ("07:45","Grab zum Südterminal","Busbahnhof Sai Tai Mai im Westen der Stadt. 40–60 Minuten einplanen.",[],P["st"]),
  ("09:00","Bus nach Hua Hin","HPT, Klasse Bus mit Gepäckfach. Ankunft 12:00 am HPT-Büro, das liegt am Nachtmarkt.",[("ok","Gebucht"),("info","Etwa 30 Minuten vorher einchecken")],P["st"]),
  ("12:30","Maven Stylish Hotel Hua Hin","120/99 Petchkasem Rd. Gepäck abgeben, eingecheckt wird meist erst am Nachmittag.",[("ok","Gebucht 03.–05.01.")],P["mav"]),
 ],route=([H,P["st"],P["hpt"],P["mav"]],[
   ("Hotel → Südterminal","Grab",H,P["st"],"d"),("HPT-Büro Hua Hin → Maven","Grab",P["hpt"],P["mav"],"d")],"Vom Amanta über den Bus bis zum Maven in Hua Hin")),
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
tabs=[("alle","Alle")]+[(d["id"],d["tab"]) for d in days]+[("run","Joggen"),("todo","Reservierungen")]
dates={d["id"]:d["date"] for d in days if d.get("date")}
page=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thailand Teil 1 – Bangkok</title>
<meta name="claude:search" content="Tagesplan einer Bangkok-Reise mit Tabs pro Tag: Stationen mit Kurzinfos und Hinweisen, Gesamtrouten und Etappen, jeweils mit Knöpfen für Google Maps und Apple Maps. Dazu eine Laufstrecke zum Park. Sieht aus wie ein Reise-Spickzettel fürs Handy.">
<meta name="description" content="Tagesplan Bangkok 31.12.–03.01. mit Orten, Routen und Hinweisen.">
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
<p class="top"><a href="index.html" aria-current="page">Teil 1 · Bangkok</a><a href="hua-hin.html">Teil 2 · Hua Hin</a><a href="reservierungen.html">Reservierungen</a></p><header><p class="part">Teil 1 von unserer Thailand-Reise</p><h1>Bangkok</h1><p class="sub">31.12.2026 bis 03.01.2027 · Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.</p></header>
<div class="tabs" role="navigation">{"".join(f'<a href="#{i}" data-tab="{i}">{E(t)}</a>' for i,t in tabs)}</div>
{"".join(secs)}
{run}
{todosec}
<footer><a class="big" href="hua-hin.html">Weiter mit Teil 2: Hua Hin →</a></footer>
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
open("../index.html","w").write(page)
print(len(page))
