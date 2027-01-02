from lib import *

# Teil 5: Koh Lanta (14.–17.01.) und Rückreise über Bangkok (17.–18.01.).
# Fest gebucht: Oasis, Flug Krabi → Bangkok, Rückflug. Alles andere ist als "Noch offen" markiert und wird ergänzt.
H = "Oasis Yoga Bungalows Koh Lanta"
KD = "Klong Dao Beach Koh Lanta"
KBV = "Krabi International Airport KBV"
BKK = "Suvarnabhumi Airport Departures Bangkok"
ARR = "Suvarnabhumi Airport Bangkok"
SIG = "Signature's Collection Tailor 573 Sukhumvit Road Bangkok"
SLL = "7.6374,99.0311"
# Oasis: Kartenlink auf Wanderlog. Strand: ca. 190 m westlich davon. Flughafen und Schneider wie auf den anderen Seiten.
C = {H: (7.637361, 99.031104), KD: (7.63720, 99.02920, "ca."), KBV: (8.0986, 98.9862), SIG: (13.73255, 100.56696)}

# Kurse laut Oasis-Kursplan "January 11th - January 24th" (oasisyogabungalows.com/yoga.html, Stand 02.01.2027)
DROP = ("info", "Einfach hingehen, Liste ab 35 Min vorher am Yoga-Tisch")
PREIS = ("info", "400 Baht pro Person")

days = [
 dict(id="l14", effort=(3, "Vor allem Fahrt, ca. 2–3 Stunden. Danach nur noch Yoga und 5 Minuten zum Strand."), tab="Do 14.01.", date="2027-01-14", title="Do 14.01. · Ankommen auf Koh Lanta",
  intro="Anreise nach Koh Lanta, einchecken bei den Oasis Yoga Bungalows, ruhige Yin-Stunde und Sonnenuntergang am Klong Dao Beach.",
  note=("Noch offen", ["Anreise: hängt davon ab, wo ihr die Nacht davor seid (Ao Nang, Railay oder Koh Phi Phi). Optionen und Preise stehen in der Reservierungsliste.", "Abendessen außerhalb des Oasis."]),
  stations=[
   ("ab 14:00", "Oasis Yoga Bungalows", "Kleine Bungalow-Anlage mit Pool, Yoga-Halle und eigenem Restaurant, knapp 200 m vom Strand. Der Hauptort Saladan mit dem Pier liegt gleich nördlich.",
    [("ok", "Gebucht 14.–17.01."), ("info", "Check-in ab 14:00, laut Booking schon ab 13:00, bis 21:00"), ("info", "Nachtruhe 22–7 Uhr")], H),
   ("16:30", "Yin Yoga im Oasis", "Ruhige, lang gehaltene Dehnungen, genau richtig nach der Fahrt. Bis 17:45, danach passt es direkt zum Sonnenuntergang.", [PREIS, DROP, ("info", "Matten sind da")], H),
   ("18:00", "Sonnenuntergang am Klong Dao Beach", "Breiter, flacher Sandstrand nach Westen, ca. 3 km lang und familiär. Zu Fuß ein paar Minuten vom Bungalow.", [("info", "Sonnenuntergang ca. 18:25")], KD),
  ],
  route=([H, KD, H], [("Oasis → Klong Dao Beach", "zu Fuß", H, KD, "w", "fuss", "Knapp 200 m nach Westen.", [("Zu Fuß", "ca. 3–5 Min", "kostenlos")])],
   "Vom Oasis zu Fuß an den Strand und zurück")),
 dict(id="l15", effort=(3, "Ruhetag mit ein bis zwei Yoga-Stunden, sonst Strand und Pool."), tab="Fr 15.01.", date="2027-01-15", title="Fr 15.01. · Yoga & Strand",
  intro="Ein ganzer Tag ohne Programm: morgens Yoga, dann frühstücken, Strand, Pool und am Nachmittag noch mal dehnen.",
  note=("Noch offen", ["Die Stunden zwischen Frühstück und 16:30: bewusst frei, füllen wir noch.", "Abendessen."]),
  stations=[
   ("07:00", "Meditation (optional)", "Kostenlose Meditation vor dem Yoga, bis 7:45.", [("info", "Kostenlos")], H),
   ("08:00", "Flow Yoga im Oasis", "Fließende Stunde bis 9:15. Viel Gewicht auf den Händen, bei Problemen mit den Handgelenken lieber Yin um 10:00.", [PREIS, DROP], H),
   ("ca. 09:30", "Frühstück in The Oasis Kitchen", "Im Oasis: gesunde Küche, auch vegetarisch, vegan und glutenfrei.", [("veg", "Vegetarisch und vegan"), ("info", "Täglich 7–21 Uhr")], H),
   ("16:30", "Sunset Stretch im Oasis", "Lockere Dehnstunde bis 17:45, danach zum Sonnenuntergang an den Strand.", [PREIS, DROP], H),
   ("18:00", "Klong Dao Beach", "Sonnenuntergang und Spaziergang am Wasser, bei Ebbe ist der Strand besonders breit.", [("info", "Sonnenuntergang ca. 18:25")], KD),
  ],
  route=([H, KD, H], [("Oasis → Klong Dao Beach", "zu Fuß", H, KD, "w", "fuss", "Knapp 200 m nach Westen.", [("Zu Fuß", "ca. 3–5 Min", "kostenlos")])],
   "Vom Oasis zu Fuß an den Strand und zurück")),
 dict(id="l16", effort=(3, "Ruhetag. Mit Bootstour zu den Inseln eher 5."), tab="Sa 16.01.", date="2027-01-16", title="Sa 16.01. · Inseltour oder Ruhetag",
  intro="Letzter ganzer Tag auf der Insel. Entweder mit dem Boot zum Schnorcheln nach Koh Rok und Koh Haa oder noch ein Tag Yoga und Strand.",
  note=("Noch offen", ["Tagestour Koh Rok & Koh Haa: ja oder nein? Dann fallen die Yoga-Stunden am Vormittag weg.", "Transfer zum Flughafen für morgen spätestens heute bestellen.", "Abendessen."]),
  stations=[
   ("08:00", "Gentle Flow im Oasis", "Sanfte Stunde bis 9:15. Wer mehr will: Flow von 10:00 bis 11:15.", [PREIS, DROP], H),
   ("16:30", "Yin Yoga im Oasis", "Letzte Abendstunde, bis 17:45.", [PREIS, DROP], H),
   ("18:00", "Klong Dao Beach", "Letzter Sonnenuntergang auf Koh Lanta.", [("info", "Sonnenuntergang ca. 18:25")], KD),
  ],
  route=([H, KD, H], [("Oasis → Klong Dao Beach", "zu Fuß", H, KD, "w", "fuss", "Knapp 200 m nach Westen.", [("Zu Fuß", "ca. 3–5 Min", "kostenlos")])],
   "Vom Oasis zu Fuß an den Strand und zurück")),
 dict(id="l17", effort=(4, "Reisetag: 2–3 Std. Auto mit Autofähre, 1,5 Std. Flug, abends Fahrt in die Stadt."), tab="So 17.01.", date="2027-01-17", title="So 17.01. · Über Krabi nach Bangkok",
  intro="Morgens noch eine Yoga-Stunde, mittags zum Flughafen Krabi, um 17:20 Flug nach Bangkok.",
  note=("Noch offen", ["Transfer Koh Lanta → Flughafen Krabi.", "Hotel in Bangkok für eine Nacht (17.–18.01.).", "Airline und Flugnummer des Flugs nach Bangkok: vom Ticket ergänzen."]),
  stations=[
   ("08:00", "Flow Yoga im Oasis", "Letzte Stunde, bis 9:15. Yin um 10:00 endet erst 11:15, das wird mit dem Check-out knapp.", [PREIS, DROP], H),
   ("11:00", "Check-out", "Bis 11:00 auschecken, das Gepäck kann meist bis zur Abfahrt an der Rezeption bleiben.", [("info", "Check-out bis 11:00")], H),
   ("12:00", "Abfahrt zum Flughafen", "Mit dem Auto über die Brücke nach Lanta Noi und mit einer kurzen Autofähre aufs Festland. Normal 2 bis 3 Stunden. Im Januar kann die Schlange an der Fähre eine Stunde extra kosten, deshalb lieber um 12 als um 13 Uhr los.",
    [("res", "Privattaxi vorbuchen"), ("info", "Fähre ca. 6–22 Uhr, fährt ab, wenn sie voll ist")], H),
   ("ca. 15:00", "Flughafen Krabi (KBV)", "Spätestens 15:50 da sein, also 1,5 Stunden vor dem Abflug.", [("info", "Terminal steht auf dem Ticket")], KBV),
   ("17:20", "Flug Krabi → Bangkok Suvarnabhumi", "Abflug 17:20 in Krabi (KBV), Ankunft 18:50 in Bangkok Suvarnabhumi (BKK).", [("ok", "Gebucht")], KBV),
   ("18:50", "Ankunft in Suvarnabhumi", "Mit der Airport Rail Link in die Stadt: in Makkasan umsteigen zur MRT Phetchaburi, in Phaya Thai zur BTS.", [("res", "Hotel für die Nacht noch offen"), ("info", "35 Baht bis Makkasan, 45 Baht bis Phaya Thai")], ARR),
  ],
  route=([H, KBV],
   [("Oasis → Flughafen Krabi", "Privattaxi", H, KBV, "d", "taxi", "Ca. 75–85 km mit einer Autofähre (Überfahrt 10–15 Min), man bleibt im Auto sitzen. Sammel-Vans sind billiger, fahren aber zu festen Zeiten und holen noch andere ab.",
     [("Privattaxi", "ca. 2–3 Std.", "ca. 2.400–2.800 Baht pro Auto"), ("Sammel-Van", "ca. 3 Std.", "ab ca. 350 Baht p. P.")])],
   "Vom Oasis zum Flughafen Krabi")),
 dict(id="l18", effort=(4, "Ca. 2–4 km zu Fuß in der Stadt, abends Langstreckenflug."), tab="Mo 18.01.", date="2027-01-18", title="Mo 18.01. · Schneider & Rückflug",
  intro="Vormittags beim Schneider anprobieren und abholen, am späten Nachmittag zum Flughafen, um 20:50 geht es nach Hause.",
  note=("Noch offen", ["Alles zwischen Schneider und Abfahrt: füllen wir, sobald das Hotel steht.", "Flugnummer und Umstieg des Rückflugs: vom Ticket ergänzen."]),
  stations=[
   ("ca. 10:00", "Schneider Signature's Collection", "Anprobieren und abholen. Gleich zur Öffnung hin, damit Zeit für Änderungen bleibt.", [("info", "Täglich 10–22 Uhr"), ("info", "573 Sukhumvit Rd, zwischen Soi 31 und 33"), ("info", "+66 89 453 4780")], SIG),
   ("16:45", "Spätestens los zum Flughafen", "Montags ist ab ca. 16:30 Rushhour: Die Bahn ist dann verlässlicher als ein Auto. Vorher kurz prüfen, ob die Airport Rail Link normal fährt, 2026 gab es mehrere Störungen.", [], SIG),
   ("ca. 17:45", "Flughafen Suvarnabhumi (BKK)", "Ca. 3 Stunden vor dem Abflug da sein.", [], BKK),
   ("20:50", "Rückflug ab Bangkok", "Abflug 20:50 in Suvarnabhumi. Um diese Zeit fliegt Etihad EY407 nach Abu Dhabi, das passt zu eurem Hinflug. Bitte mit dem Ticket abgleichen.", [("ok", "Gebucht"), ("res", "Flugnummer prüfen")], BKK),
  ],
  route=([SIG, BKK],
   [("Schneider → Suvarnabhumi", "BTS/MRT + Airport Rail Link", SIG, BKK, "r", "oeffi", "BTS Phrom Phong bis Asok, MRT Sukhumvit bis Phetchaburi, kurzer überdachter Weg nach Makkasan, dort die Airport Rail Link bis Suvarnabhumi.",
     [("BTS, MRT + Airport Rail Link", "ca. 60–70 Min", "ca. 140 Baht (2 Pers.)"), ("Bolt oder Taxi", "45–90 Min, Rushhour", "ca. 350–450 Baht plus Maut")])],
   "Vom Schneider zum Flughafen")),
]

KITCHEN = ("food", "The Oasis Kitchen", "Restaurant der Oasis Yoga Bungalows: gesunde Küche zum Frühstück, Mittag und Abendessen.", [("veg", "Vegetarisch, vegan und glutenfrei"), ("info", "Täglich 7–21 Uhr")], H, C[H][:2])
for d in days:
    d["food"] = [KITCHEN] if d["id"] in ("l14", "l15", "l16", "l17") else []

yoga = '''<section id="yoga" class="day"><h2>Yoga-Plan im Oasis</h2><p class="intro">Alle Stunden während unserer Nächte, aus dem Kursplan des Oasis für den 11. bis 24. Januar.</p>
<ul class="st">
<li><span class="t"><b>Do 14.01.</b><br>8:00–9:15 Gentle Flow · 10:00–11:15 Flow · 16:30–17:45 Yin</span></li>
<li><span class="t"><b>Fr 15.01.</b><br>7:00–7:45 Meditation (kostenlos) · 8:00–9:15 Flow · 10:00–11:15 Yin · 16:30–17:45 Sunset Stretch</span></li>
<li><span class="t"><b>Sa 16.01.</b><br>8:00–9:15 Gentle Flow · 10:00–11:15 Flow · 16:30–17:45 Yin</span></li>
<li><span class="t"><b>So 17.01.</b><br>8:00–9:15 Flow · 10:00–11:15 Yin</span></li>
<li><span class="t"><b>Preise</b><br>1 Stunde 400 Baht, 5er-Karte 1.750, 10er-Karte 3.000. Meditation ist kostenlos. Ob Hausgäste weniger zahlen, vor Ort fragen.</span></li>
<li><span class="t"><b>Anmelden</b><br>Nur vor Ort, nicht per Telefon oder Mail. Ab 35 Minuten vorher liegt die Liste am Yoga-Tisch, beim ersten Mal etwas früher da sein. Matten gibt es kostenlos.</span></li>
</ul><p><a class="big" href="https://www.oasisyogabungalows.com/yoga.html" target="_blank" rel="noopener">Kursplan beim Oasis →</a></p></section>'''
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'

out = page(dict(title="Thailand Teil 5 – Koh Lanta & Rückreise",
    search="Tagesplan für Koh Lanta und die Rückreise über Bangkok: Stationen mit Uhrzeiten und Hinweisen, Yoga-Kursplan, Karte mit nummerierten Orten, Hoteladresse auf Thai, Flugzeiten und Transfers, jeweils mit Knöpfen für Google Maps und Apple Maps. Offene Punkte sind markiert. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan 14.–18.01.: Oasis Yoga Bungalows auf Koh Lanta, Flug Krabi–Bangkok am 17.01. und Rückflug am 18.01.",
    nav="la", part="Teil 5 von unserer Thailand-Reise", h1="Koh Lanta & Rückreise",
    sub="14.–18.01.2027 · Hotel und Flüge stehen, offene Punkte sind je Tag markiert. Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=VEG_TIP, extra=yoga + todosec, extra_tabs=[("yoga", "Yoga-Plan"), ("todo", "Reservierungen")],
    footer='<a class="big" href="index.html">Zurück zur Übersicht →</a>'))
open("../koh-lanta.html", "w").write(out)
print("koh-lanta.html", len(out))
