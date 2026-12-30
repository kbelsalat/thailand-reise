from lib import *

# Teil 4: Krabi-Region. Bisher: Ankunft in Ao Nang (06.01.) und Check-out (07.01.). Der Rest folgt, sobald gebucht.
H = "Aonang Silver Orchid Resort Krabi"
NTB = "Nopparat Thara Beach Krabi"
LM = "Ao Nang Landmark Night Market Krabi"
AONB = "Ao Nang Beach Krabi"
SLL = "8.0350,98.8302"

# Hotel: Koordinaten zweier Hotelseiten (ca. 150 m auseinander). Nachtmarkt: Plus Code 2RV6+2JC.
C = {H: (8.03499, 98.83015), NTB: (8.04420, 98.81000, "ca."), LM: (8.04256, 98.81152), AONB: (8.03210, 98.82255, "ca.")}

days = [
 dict(id="a06", tab="Mi 06.01.", date="2027-01-06", title="Mi 06.01. · Ankommen in Ao Nang",
  intro="Nach der Fahrt aus Khao Sok einchecken und durchatmen. Zum Sonnenuntergang an den ruhigen Nopparat Thara Beach, danach Abendessen auf dem Nachtmarkt direkt dahinter.",
  stations=[
   ("ca. 14:30", "Aonang Silver Orchid Resort", "Erste Nacht in Ao Nang. Bis zum Strand von Ao Nang sind es ca. 1–1,3 km, gut 15 Minuten zu Fuß. Pool zum Abkühlen nach der Fahrt.",
    [("ok", "Gebucht 06.–07.01."), ("info", "Check-in ab 14:00, Check-out bis 12:00"), ("info", "672 Moo 2, Ao Nang")], H),
   ("17:30", "Nopparat Thara Beach", "Langer Strand im Nationalpark gleich nördlich von Ao Nang: ruhiger, mit Schatten unter Kasuarinen und einfachen Thai-Garküchen. Abends sind hier eher Thai-Familien als Bars. Bei Ebbe weite Sandflächen.",
    [("info", "Sonnenuntergang ca. 18:20"), ("info", "Bei Ebbe spiegelt sich der Himmel auf dem nassen Sand")], NTB),
   ("18:45", "Ao Nang Landmark Night Market", "Nachtmarkt direkt hinter dem Strand: rund 30–40 Garküchen mit gegrilltem Fisch, Pad Thai, Roti und Mango Sticky Rice, dazu Livemusik. Nicht zu verwechseln mit dem kleineren Nachtmarkt im Ort.",
    [("info", "Ca. 17–23 Uhr"), ("info", "Bargeld, kleine Scheine")], LM),
   ("ca. 20:30", "Zurück zum Hotel", "Per Bolt oder Grab in ein paar Minuten zurück.", [], H),
  ],
  route=([H, NTB, LM, H],
   [("Hotel → Nopparat Thara", "Bolt oder zu Fuß", H, NTB, "d", "fussgrab", "Ca. 2,5 km. Mit dem Auto ein paar Minuten, zu Fuß eine gute halbe Stunde. Grab hat in Krabi meist mehr Fahrer, Bolt ist oft etwas günstiger: beide Apps vergleichen.",
     [("Bolt oder Grab", "ca. 5–10 Min", "ca. 80–150 Baht"), ("Zu Fuß", "ca. 30–35 Min", "kostenlos")]),
    ("Nopparat Thara → Nachtmarkt", "zu Fuß", NTB, LM, "w", "fuss", "Der Markt liegt direkt hinter dem Strand, ein paar Minuten zu Fuß."),
    ("Nachtmarkt → Hotel", "Bolt oder Grab", LM, H, "d", "grab", "Abends fahren kaum noch Sammeltaxis. Bolt oder Grab bestellen, sonst ein Tuk-Tuk mit vorher ausgemachtem Preis.",
     [("Bolt oder Grab", "ca. 5–10 Min", "ca. 80–200 Baht")])],
   "Vom Hotel zum Sonnenuntergang an den Nopparat Thara Beach, zum Nachtmarkt und zurück")),
 dict(id="a07", tab="Do 07.01.", date="2027-01-07", title="Do 07.01. · Check-out & weiter",
  intro="Ruhiger Vormittag in Ao Nang, um 12 Uhr Check-out. Wohin es danach geht, steht noch nicht fest: Railay, Koh Phi Phi oder weiter in Ao Nang.",
  stations=[
   ("08:30", "Frühstück im Silver Orchid", "Das Hotel serviert Frühstück, westlich und asiatisch.",
    [("info", "Ob es inklusive ist: in der Buchung nachsehen")], H),
   ("09:30", "Ao Nang Beach", "Vormittags ist es am Hauptstrand noch ruhig. Von hier fahren auch die Longtail-Boote nach Railay und Tonsai, falls es danach dorthin geht.",
    [("info", "Ca. 15 Min zu Fuß vom Hotel")], AONB),
   ("12:00", "Check-out", "Check-out bis 12 Uhr. Gepäck kann meist an der Rezeption bleiben, bis die Weiterfahrt steht.",
    [("res", "Weiterreise und Unterkunft ab 07.01. buchen")], H),
  ],
  route=([H, AONB, H],
   [("Hotel → Ao Nang Beach", "zu Fuß", H, AONB, "w", "fuss", "Ca. 1–1,3 km die Straße hinunter zum Strand.",
     [("Zu Fuß", "ca. 15 Min", "kostenlos"), ("Bolt oder Grab", "ca. 5 Min", "ca. 80–150 Baht")]),
    ("Ao Nang Beach → Hotel", "zu Fuß", AONB, H, "w", "fuss", "Wie auf dem Hinweg, leicht bergauf.")],
   "Vom Hotel an den Strand von Ao Nang und zurück zum Check-out")),
]

ASK = ("info", "Hafermilch: vorher fragen")
food = {
 "a06": [
  ("cafe", "Well Craft Cafe", "Kleines Café in lokaler Hand an der Hauptstraße. Fantasievolle Kaffeegetränke, gute Desserts, Klimaanlage. Süße lässt sich anpassen.", [("info", "Hafermilch und Mandelmilch")], "Well Craft Cafe Ao Nang Krabi", None),
  ("food", "Boat Noodle Ao Nang", "Nudelsuppen und Thai-Klassiker zu kleinen Preisen, eine Minute vom Hotel. Gut für einen schnellen Happen nach der Ankunft.", [("info", "Täglich ca. 10–21 Uhr")], "Boat Noodle Ao Nang Thai Food Krabi", None),
  ("food", "Amp & Aing", "Familienbetrieb abseits der Strandmeile: einfache, frisch gekochte Thai-Küche, günstig, oft alle Tische voll. Wenig Englisch, Zeigen hilft.", [("info", "Abends oft kurz warten")], "Amp and Aing Restaurant Ao Nang Krabi", None),
 ],
 "a07": [
  ("cafe", "Café 8.98", "Beliebtes Café an der Ecke der Hauptstraße, falls das Hotelfrühstück nicht reizt. Bekannt, aber verlässlich.", [("info", "Hafermilch und Mandelmilch")], "Cafe 8.98 Ao Nang Krabi", None),
 ],
}
for d in days:
    d["food"] = food.get(d["id"], [])

TIP = ('<p class="tip"><b>Unterwegs in Ao Nang</b>Grab fährt in Ao Nang und Krabi Town, Bolt auch und ist oft etwas günstiger. Manchmal gibt es wenig Fahrer, dann hilft eine größere Wagenklasse oder ein Tuk-Tuk mit vorher ausgemachtem Preis. '
       'Weiße Sammeltaxis (Songthaews) fahren tagsüber die Strandstraße entlang und nach Krabi Town, nur bar. Restaurants direkt an der Strandpromenade sind teurer: ein paar Straßen landeinwärts isst man besser und günstiger.</p>'
       '<p class="tip"><b>So geht es weiter</b>Gebucht ist bisher nur die erste Nacht (06.–07.01.). Ab 07.01. folgen Railay, Koh Phi Phi oder weitere Nächte in Ao Nang, ab 14.01. die Oasis Yoga Bungalows auf Koh Lanta. Teil 4 wächst Schritt für Schritt mit.</p>')
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'

out = page(dict(title="Thailand Teil 4 – Krabi",
    search="Tagesplan für Ao Nang in der Krabi-Region: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Café und Essen, Gesamtroute und Etappen mit Zeit und Preis, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan 06.–07.01.: Ankunft in Ao Nang, Sonnenuntergang am Nopparat Thara Beach, Nachtmarkt und Check-out.",
    nav="kr", part="Teil 4 von unserer Thailand-Reise", h1="Krabi-Region · Ao Nang",
    sub="06.–07.01.2027 · Wird Schritt für Schritt ergänzt. Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP, extra=todosec, extra_tabs=[("todo", "Reservierungen")],
    footer="Die Tage ab 07.01. folgen, sobald Railay, Koh Phi Phi und die Unterkünfte feststehen."))
open("../krabi.html", "w").write(out)
print("krabi.html", len(out))
