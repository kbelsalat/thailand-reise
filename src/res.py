import html, urllib.parse as u
from lib import THEME_HEAD, THEME_JS, TOKENS, TOP_CSS, topnav, ADDR, addr_box, ADDR_CSS, ADDR_JS
E=html.escape
taxi="https://12go.asia/en/travel/surat-thani-train-station/cheow-lan-lake-pier?"+u.urlencode({"date":"2027-01-05","people":"2"})
# (id, datum, was, hinweis, status, link, linktext)  status: ok / open / opt
groups=[
 ("Vor der Landung",[
  ("tdac","Mi 30.12., vor der Landung","Einreisekarte TDAC (beide einzeln)","Pflicht und kostenlos, frühestens 72 Stunden vor Ankunft. Adresse in Thailand: das Amanta. QR-Code als Screenshot sichern","open","https://tdac.immigration.go.th","Offizielle Seite"),
 ]),
 ("Schon gebucht",[
  ("fl0","Mi 30.12.","Hinflug nach Bangkok Suvarnabhumi","Mit Etihad über Abu Dhabi, Landung Do 31.12. um 06:45","ok",None,None),
  ("hb1","31.12.–03.01.","Hotel Bangkok: Amanta Hotel & Residence Ratchada","77/88 Ratchadapisek Soi 5, Din Daeng · Check-in ab 14:00","ok",None,None),
  ("yun","Do 31.12., 12:30","Yunomori Onsen & Spa: Massage + Onsen","A-Square, Sukhumvit Soi 26","ok",None,None),
  ("cc","Do 31.12.","Culture Cafe: Silvester","249 Thanon Samsen","ok",None,None),
  ("bus","So 03.01., 09:00","Bus Bangkok → Hua Hin (HPT)","Ab Südterminal Sai Tai Mai, an 12:00 HPT-Büro Hua Hin","ok",None,None),
  ("hh","03.–05.01.","Hotel Hua Hin: Maven Stylish Hotel","120/99 Phet Kasem Rd, Hua Hin · Check-in ab 14:00","ok",None,None),
  ("zug","Di 05.01., 10:36","Zug SP43 Hua Hin → Surat Thani","Ankunft 16:20 am Bahnhof Surat Thani (Phun Phin)","ok",None,None),
  ("cal","05.–06.01.","Hotel Khao Sok: Caligo Resort (1 Nacht)","299/7 Moo 5, Soi 7, Khao Phang, Ban Ta Khun · nah am Bootspier","ok",None,None),
  ("sor","06.–07.01.","Hotel Ao Nang: Aonang Silver Orchid Resort (1 Nacht)","672 Moo 2, Ao Nang · Check-in ab 14:00, Check-out bis 12:00","ok",None,None),
  ("kkw","07.–09.01.","Villa Klong Muang: Baan Koh Kwang Pool Villa (2 Nächte)","159 Moo 3, Nong Thale · Check-in 14–22 Uhr, Check-out bis 11 Uhr","ok",None,None),
  ("lan","14.–17.01.","Hotel Koh Lanta: Oasis Yoga Bungalows (3 Nächte)","215 Moo 3, Saladan, Koh Lanta · Check-out bis 11:00","ok",None,None),
  ("fl1","So 17.01., 17:20","Flug Krabi → Bangkok Suvarnabhumi","Krabi (KBV) ab 17:20, Bangkok (BKK) an 18:50. Bis 15:50 am Flughafen sein","ok",None,None),
  ("fl2","Mo 18.01., 20:50","Rückflug ab Bangkok Suvarnabhumi","Ca. 3 Stunden vorher am Flughafen sein. Flugnummer vom Ticket ergänzen, zur Uhrzeit passt Etihad EY407 über Abu Dhabi","ok",None,None),
 ]),
 ("Bald reservieren: Bangkok & Hua Hin",[
  ("sig1","Do 31.12., ca. 16:00","Schneider Signature's Collection: Maß nehmen","573 Sukhumvit Rd, zwischen Soi 31 und 33, täglich 10–22 Uhr, ohne Termin. +66 89 453 4780. Anprobe für Sa 02.01. abends vereinbaren","open",None,None),
  ("meth","Sa 02.01., 19:00","Abendessen Methavalai Sorndaeng","78/2 Ratchadamnoen Klang Rd, am Demokratiedenkmal. Täglich 10:30–22 Uhr. Samstagabend reservieren, über den Michelin Guide oder per Facebook Messenger","open","https://guide.michelin.com/en/bangkok-region/bangkok/restaurant/methavalai-sorndaeng","Michelin Guide"),
  ("gp","Sa 02.01.","Großer Palast: Tickets","Online auf der offiziellen Seite (Konto nötig), QR-Code kommt per Mail. Ticketverkauf bis 15:30. Vor Ort gibt es auch Automaten. Kurz vorher Schließtage prüfen","open","https://www.royalgrandpalace.th/en/buy-ticket","Offizielle Seite"),
  ("drv","Mo 04.01.","Fahrer für Sam Roi Yot (ganzer Tag)","Richtwert ca. 2.000–2.600 Baht pro Auto (ca. 55–70 €), Benzin inklusive, ca. 8:45–17:45. Eintritt 200 Baht p. P. und Boot 500 Baht extra. Am einfachsten über das Maven","open",None,None),
 ]),
 ("Bald reservieren: Khao Sok",[
  ("taxi","Di 05.01., ca. 16:45","Taxi Bahnhof Surat Thani → Caligo Resort","Auf 12Go ab ca. 38 € pro Auto, ca. 55 Min. Zugnummer SP43 angeben","open",taxi,"12Go für den 05.01."),
  ("boat","Mi 06.01., 07:30","Privates Longtail auf dem Cheow-Lan-See (ca. 4 Std.)","Am Pier ca. 2.000 Baht für 2 Std., 2.800 für 3 Std. pro Boot, 4 Std. geschätzt ca. 3.500 (online ca. 160–185 USD). Dazu 300 Baht Nationalpark + 40 Baht Pier p. P. Über das Caligo, Fahrt zum Pier gleich mit anfragen","open",None,None),
  ("ksan","Mi 06.01., ca. 12:30","Transfer Caligo → Ao Nang","Taxi ab Hotel ab ca. 73 € pro Auto oder Minivan 12:15/13:00 ab ca. 19 € pro Person","open","https://12go.asia/en/travel/cheow-lan-lake-pier/ao-nang?date=2027-01-06&people=2","12Go für den 06.01."),
 ]),
 ("Später: Krabi, Inseln, Rückreise",[
  ("an","09.–14.01.","Unterkünfte Krabi-Region (5 Nächte)","Railay, Koh Phi Phi oder weiter in Ao Nang: Aufteilung noch offen. Ca. 100 € pro Nacht","open",None,None),
  ("hong","Fr 08.01. oder So 10.01.","Tagestour Koh Hong oder Phang Nga","Eins von beiden reicht, beide sind Kalkfelsen und Lagunen","opt",None,None),
  ("maya","Auf Phi Phi, früh","Privates Longtail: Maya Bay & Pileh Lagoon zum Sonnenaufgang","Maya Bay ist von 1. Oktober bis 31. Juli offen, Baden dort verboten","open",None,None),
  ("ferry2","Do 14.01.","Transfer nach Koh Lanta","Ab Ao Nang (Schätzung): Privattaxi bis zum Hotel ca. 2.500 Baht pro Auto, ca. 2,5 Std.; Speedboot ca. 850 Baht p. P., ca. 2 Std., legt in Saladan an wie euer Hotel; Minivan ca. 300–550 Baht p. P., ca. 3 Std. Ab Phi Phi nur Fähre oder Speedboot","open",None,None),
  ("rok","14.–17.01.","Tagestour Koh Rok & Koh Haa","Optional, Schnorcheln","opt",None,None),
  ("kbv","So 17.01., ca. 12:00","Transfer Koh Lanta → Flughafen Krabi","Privattaxi ca. 2.400–2.800 Baht pro Auto inkl. Autofähre (ca. 65–75 €), 2–3 Std., im Januar plus Wartezeit an der Fähre. Sammel-Van ab ca. 350 Baht p. P., aber feste Zeiten: für den Flug um 17:20 lieber privat","open",None,None),
  ("sig2","Mo 18.01., vormittags","Schneider Signature's Collection: anprobieren und abholen","Früh hin, damit Zeit für Änderungen bleibt. Spätestens ca. 16:45 weiter zum Flughafen","open",None,None),
  ("bkk2","17.–18.01.","Hotel Bangkok (1 Nacht)","Am besten mit gutem Weg nach Suvarnabhumi, z. B. an der Airport Rail Link","open",None,None),
 ]),
]
lab={"ok":"Gebucht","open":"Offen","opt":"Optional"}
# Reservierung → Adresse fürs Taxi
HOTEL_ADDR={"hb1":"Amanta Hotel & Residence Ratchada Bangkok","hh":"Maven Stylish Hotel Hua Hin","cal":"Caligo Resort Ban Ta Khun Surat Thani","sor":"Aonang Silver Orchid Resort Krabi","kkw":"Baan Koh Kwang Pool Villa Krabi 159 Moo 3 Nong Thale","lan":"Oasis Yoga Bungalows Koh Lanta","fl1":"Krabi International Airport KBV","fl2":"Suvarnabhumi Airport Departures Bangkok"}
assert all(v in ADDR for v in HOTEL_ADDR.values())
out=[]
for gt,items in groups:
    li=""
    for i,d,w,h,s,l,lt in items:
        link=f'<a class="lk" href="{E(l)}">{E(lt)} →</a>' if l else ""
        ak=HOTEL_ADDR.get(i)
        li+=f'<li data-s="{s}"><label><input type="checkbox" id="r-{i}"{" checked" if s=="ok" else ""}><span class="w"><b>{E(w)}</b><span class="d">{E(d)}</span>{("<span class=h>"+E(h)+"</span>") if h else ""}{link}</span><span class="s {s}">{lab[s]}</span></label>{addr_box(ak) if ak else ""}</li>'
    out.append(f'<section class="day"><h2>{E(gt)}</h2><ul class="res">{li}</ul></section>')
n_ok=sum(1 for _,it in groups for x in it if x[4]=="ok"); n_open=sum(1 for _,it in groups for x in it if x[4]=="open")
page=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thailand – Reservierungen</title>
<meta name="claude:search" content="Reservierungsliste für eine Thailand-Reise: Buchungen nach Abschnitten gruppiert, mit Status gebucht, offen oder optional, Filtern und Abhak-Kästchen. Sieht aus wie eine Checkliste fürs Handy.">
<meta name="description" content="Was für die Thailand-Reise gebucht ist und was noch reserviert werden muss.">
{THEME_HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&display=swap" rel="stylesheet">
<style>
{TOKENS}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:760px;margin:0 auto;padding:16px 16px 56px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<style>
{TOP_CSS}
h1{{font-size:clamp(32px,8vw,48px);line-height:1.05;margin:4px 0 6px}}
.sub{{color:var(--mute);margin:0 0 12px}}
.stat{{display:flex;gap:10px;margin:0 0 6px}}.stat div{{background:var(--panel);border-radius:12px;padding:10px 14px}}.stat b{{display:block;font-size:28px;line-height:1.1}}.stat .o b{{color:var(--acc)}}.stat .k b{{color:var(--ok)}}
.filter{{display:flex;gap:8px;overflow-x:auto;padding:8px 0;position:sticky;top:0;background:var(--bg);z-index:2}}
.filter button{{flex:none;font:inherit;font-size:14px;color:var(--ink);border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:9px 14px;min-height:40px;cursor:pointer}}
.filter button[aria-pressed=true]{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.day{{background:var(--panel);border-radius:14px;padding:6px 16px 12px;margin:14px 0}}
h2{{font-size:20px;margin:12px 0 4px}}
ul{{list-style:none;margin:0;padding:0}}
.res li{{border-top:1px solid var(--line)}}.res li:first-child{{border-top:0}}
.res label{{display:flex;gap:12px;align-items:flex-start;padding:12px 0;cursor:pointer}}
.res input{{width:22px;height:22px;margin-top:2px;accent-color:var(--ok);flex:none}}
.w{{flex:1}}.w b{{display:block}}.d{{display:block;color:var(--acc);font-size:14px;font-weight:700}}.h{{display:block;color:var(--mute);font-size:14px}}
.lk{{display:inline-flex;align-items:center;min-height:40px;font-weight:700;font-size:14px;color:var(--ink)}}
.s{{flex:none;font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}}
.s.ok{{color:var(--ok);border-color:var(--ok)}}.s.open{{color:var(--acc);border-color:var(--acc)}}
li.done .w b{{text-decoration:line-through;color:var(--mute)}}
footer{{color:var(--mute);font-size:13px;margin-top:24px}}
a:focus-visible,input:focus-visible,button:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
{ADDR_CSS}
.res .addr{{margin:0 0 4px 34px}}
</style>
{topnav("res")}
<h1>Reservierungen</h1>
<p class="sub">Die ganze Reise vom 31.12. bis 18.01. Wird unterwegs ergänzt, sobald Adressen und Entscheidungen feststehen.</p>
<div class="stat"><div class="k"><b>{n_ok}</b>gebucht</div><div class="o"><b>{n_open}</b>noch offen</div></div>
<div class="filter"><button type="button" data-f="all" aria-pressed="true">Alle</button><button type="button" data-f="open" aria-pressed="false">Noch offen</button><button type="button" data-f="ok" aria-pressed="false">Gebucht</button></div>
{"".join(out)}
<footer>Abhaken speichert nur auf diesem Handy. Was dauerhaft gebucht ist, tragen wir bei der nächsten Aktualisierung fest ein.</footer>
</main>
<script>
{THEME_JS}
{ADDR_JS}
{{
const lis=[...document.querySelectorAll('.res li')];
const btn=[...document.querySelectorAll('.filter button')];
let f='all';
function done(li){{return li.querySelector('input').checked}}
function apply(){{lis.forEach(li=>{{li.classList.toggle('done',done(li));li.hidden=(f==='open'&&done(li))||(f==='ok'&&!done(li));}});
  document.querySelectorAll('.day').forEach(s=>s.hidden=[...s.querySelectorAll('li')].every(l=>l.hidden));}}
btn.forEach(b=>b.addEventListener('click',()=>{{f=b.dataset.f;btn.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));apply();}}));
lis.forEach(li=>{{const cb=li.querySelector('input');try{{const v=localStorage.getItem(cb.id);if(v!==null)cb.checked=v==='1';}}catch(e){{}}
  cb.addEventListener('change',()=>{{try{{localStorage.setItem(cb.id,cb.checked?'1':'0')}}catch(e){{}};apply();}});}});
apply();
}}
</script>
</body></html>'''
open("../reservierungen.html","w").write(page)
print(len(page), n_ok, n_open)
