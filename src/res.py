import html, urllib.parse as u
E=html.escape
taxi="https://12go.asia/en/travel/surat-thani-train-station/khao-sok?"+u.urlencode({"date":"2027-01-05","people":"2"})
# (id, datum, was, hinweis, status, link, linktext)  status: ok / open / opt
groups=[
 ("Schon gebucht",[
  ("hb1","31.12.–03.01.","Hotel Bangkok: Amanta Hotel & Residence Ratchada","77/88 Ratchadaphisek Rd, Din Daeng","ok",None,None),
  ("yun","Do 31.12., 12:00","Yunomori Onsen & Spa: Massage + Onsen","A-Square, Sukhumvit Soi 26","ok",None,None),
  ("cc","Do 31.12.","Culture Cafe: Silvester","249 Thanon Samsen","ok",None,None),
  ("bus","So 03.01., 09:00","Bus Bangkok → Hua Hin (HPT)","Ab Südterminal Sai Tai Mai, an 12:00 HPT-Büro Hua Hin","ok",None,None),
  ("hh","03.–05.01.","Hotel Hua Hin: Maven Stylish Hotel","120/99 Petchkasem Rd","ok",None,None),
  ("zug","Di 05.01., 10:36","Zug SP43 Hua Hin → Surat Thani","Ankunft 16:20 am Bahnhof Surat Thani (Phun Phin)","ok",None,None),
 ]),
 ("Bald reservieren: Bangkok & Hua Hin",[
  ("sala","Fr 01.01., ca. 17:30","Sala Rattanakosin Rooftop: Tisch zum Sonnenuntergang","Zum Sonnenuntergang sind die Tische schnell weg","open",None,None),
  ("gp","Sa 02.01.","Großer Palast: Tickets","Online bis zu einen Monat vorher, Ticketverkauf bis 15:30. Kurz vorher Schließtage prüfen","open","https://www.royalgrandpalace.th/en","Offizielle Seite"),
  ("drv","Mo 04.01.","Fahrer für Sam Roi Yot (ganzer Tag)","Am einfachsten über das Maven. Preis und Wartezeit vorher absprechen","open",None,None),
 ]),
 ("Bald reservieren: Khao Sok",[
  ("ksu","05.–07.01.","Unterkunft Khao Sok, Ostseite am Stausee","Nah an den Floßhäusern, eine Nacht davon evtl. im Floßhaus","open",None,None),
  ("taxi","Di 05.01., ca. 16:45","Taxi Bahnhof Surat Thani → Unterkunft","Nach dem Zug fahren keine Linienbusse mehr. Adresse der Unterkunft und Zugnummer SP43 angeben","open",taxi,"12Go für den 05.01."),
  ("raft","06.–07.01.","Floßhaus-Tour auf dem Cheow-Lan-See","Optional, falls eine Nacht auf dem See","opt",None,None),
  ("ksan","Do 07.01.","Transfer Khao Sok → Ao Nang","Rund 3 Stunden Minivan oder Privattaxi","open",None,None),
 ]),
 ("Später: Krabi, Inseln, Rückreise",[
  ("an","07.–11.01.","Hotel Ao Nang (4 Nächte)","Ca. 100 € pro Nacht","open",None,None),
  ("hong","Fr 08.01. oder So 10.01.","Tagestour Koh Hong oder Phang Nga","Eins von beiden reicht, beide sind Kalkfelsen und Lagunen","opt",None,None),
  ("ferry1","Mo 11.01.","Fähre Ao Nang → Koh Phi Phi","","open",None,None),
  ("pp","11.–13.01.","Hotel Koh Phi Phi, Long Beach (2 Nächte)","Ruhig, aber zu Fuß ins Dorf","open",None,None),
  ("maya","Di 12.01., früh","Privates Longtail: Maya Bay & Pileh Lagoon zum Sonnenaufgang","Maya Bay ist von 1. Oktober bis 31. Juli offen, Baden dort verboten","open",None,None),
  ("ferry2","Mi 13.01.","Fähre Koh Phi Phi → Koh Lanta","","open",None,None),
  ("lan","13.–17.01.","Hotel Koh Lanta (4 Nächte, Luxus + Yoga)","150–200 € pro Nacht","open",None,None),
  ("rok","13.–17.01.","Tagestour Koh Rok & Koh Haa","Optional, Schnorcheln","opt",None,None),
  ("kbv","So 17.01.","Transfer Lanta → Flughafen Krabi + Flug Krabi → Bangkok","","open",None,None),
  ("bkk2","17.–18.01.","Hotel Bangkok (1 Nacht)","","open",None,None),
 ]),
]
lab={"ok":"Gebucht","open":"Offen","opt":"Optional"}
out=[]
for gt,items in groups:
    li=""
    for i,d,w,h,s,l,lt in items:
        link=f'<a class="lk" href="{E(l)}">{E(lt)} →</a>' if l else ""
        li+=f'<li data-s="{s}"><label><input type="checkbox" id="r-{i}"{" checked" if s=="ok" else ""}><span class="w"><b>{E(w)}</b><span class="d">{E(d)}</span>{("<span class=h>"+E(h)+"</span>") if h else ""}{link}</span><span class="s {s}">{lab[s]}</span></label></li>'
    out.append(f'<section class="day"><h2>{E(gt)}</h2><ul class="res">{li}</ul></section>')
n_ok=sum(1 for _,it in groups for x in it if x[4]=="ok"); n_open=sum(1 for _,it in groups for x in it if x[4]=="open")
page=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thailand – Reservierungen</title>
<meta name="claude:search" content="Reservierungsliste für eine Thailand-Reise: Buchungen nach Abschnitten gruppiert, mit Status gebucht, offen oder optional, Filtern und Abhak-Kästchen. Sieht aus wie eine Checkliste fürs Handy.">
<meta name="description" content="Was für die Thailand-Reise gebucht ist und was noch reserviert werden muss.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--panel:light-dark(#fff,#23201d);--ink:light-dark(#141210,#f1ede7);--mute:light-dark(#5d5750,#b3aca3);--acc:#c8371e;--ok:light-dark(#2e7d32,#7bc47f);--line:light-dark(#d6d1ca,#3a3531)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
main{{max-width:760px;margin:0 auto;padding:16px 16px 56px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<style>
.top{{display:flex;flex-wrap:wrap;gap:14px;margin:0 0 8px;font-size:14px}}.top a{{color:var(--mute);text-decoration:none;font-weight:700}}.top a[aria-current]{{color:var(--ink)}}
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
</style>
<p class="top"><a href="index.html">Teil 1 · Bangkok</a><a href="hua-hin.html">Teil 2 · Hua Hin</a><a href="reservierungen.html" aria-current="page">Reservierungen</a></p>
<h1>Reservierungen</h1>
<p class="sub">Die ganze Reise vom 31.12. bis 18.01. Wird unterwegs ergänzt, sobald Adressen und Entscheidungen feststehen.</p>
<div class="stat"><div class="k"><b>{n_ok}</b>gebucht</div><div class="o"><b>{n_open}</b>noch offen</div></div>
<div class="filter"><button type="button" data-f="all" aria-pressed="true">Alle</button><button type="button" data-f="open" aria-pressed="false">Noch offen</button><button type="button" data-f="ok" aria-pressed="false">Gebucht</button></div>
{"".join(out)}
<footer>Abhaken speichert nur auf diesem Handy. Was dauerhaft gebucht ist, tragen wir bei der nächsten Aktualisierung fest ein.</footer>
</main>
<script>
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
