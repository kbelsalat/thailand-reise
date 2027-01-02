from lib import *

# Teil 4: Krabi-Region. Bisher: Ankunft in Ao Nang (06.01.) und Check-out (07.01.). Der Rest folgt, sobald gebucht.
H = "Aonang Silver Orchid Resort Krabi"
NTB = "Nopparat Thara Beach Krabi"
LM = "Ao Nang Landmark Night Market Krabi"
AONB = "Ao Nang Beach Krabi"
SLL = "8.0350,98.8302"

# Hotel: Koordinaten zweier Hotelseiten (ca. 150 m auseinander). Nachtmarkt: Plus Code 2RV6+2JC.
PAIPLONG = "Pai Plong Beach Ao Nang Krabi"
C = {H: (8.03499, 98.83015), NTB: (8.04420, 98.81000, "ca."), LM: (8.04256, 98.81152), AONB: (8.03210, 98.82255, "ca.")}

# Hintergrund zu Highlights
BG = {
 NTB: ("Der Strand gehört zum Meeres-Nationalpark Hat Noppharat Thara–Mu Ko Phi Phi. Er wurde 1983 gegründet, umfasst rund 388 km² und schließt auch die Phi-Phi-Inseln ein.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Hat_Noppharat_Thara%E2%80%93Mu_Ko_Phi_Phi_National_Park")]),
}

days = [
 dict(id="a06", effort=(6, "Langer Tag mit ca. 8–10 km zu Fuß: morgens knapp 30 Min zum Pier, auf dem See optional die Dschungelwanderung zur Korallenhöhle, abends in Ao Nang zu Fuß zum Strand und zurück. Dazu früher Start und 2 Std. Autofahrt."), tab="Mi 06.01.", date="2027-01-06", title="Mi 06.01. · Ankommen in Ao Nang",
  intro="Nach der Fahrt aus Khao Sok einchecken und durchatmen. Zum Sonnenuntergang zu Fuß an den ruhigen Nopparat Thara Beach, danach Abendessen auf dem Nachtmarkt direkt dahinter.",
  stations=[
   ("ca. 14:30", "Aonang Silver Orchid Resort", "Erste Nacht in Ao Nang. Bis zum Strand von Ao Nang sind es ca. 1–1,3 km, gut 15 Minuten zu Fuß. Pool zum Abkühlen nach der Fahrt.",
    [("ok", "Gebucht 06.–07.01."), ("info", "Check-in ab 14:00, Check-out bis 12:00"), ("info", "672 Moo 2, Ao Nang")], H),
   ("17:30", "Nopparat Thara Beach", "Langer Strand im Nationalpark gleich nördlich von Ao Nang: ruhiger, mit Schatten unter Kasuarinen und einfachen Thai-Garküchen. Abends sind hier eher Thai-Familien als Bars. Bei Ebbe weite Sandflächen.",
    [("info", "Sonnenuntergang ca. 18:20"), ("info", "Bei Ebbe spiegelt sich der Himmel auf dem nassen Sand")], NTB),
   ("18:45", "Ao Nang Landmark Night Market", "Nachtmarkt direkt hinter dem Strand: rund 30–40 Garküchen mit gegrilltem Fisch, Pad Thai, Roti und Mango Sticky Rice, dazu Livemusik. Nicht zu verwechseln mit dem kleineren Nachtmarkt im Ort.",
    [("info", "Ca. 17–23 Uhr"), ("info", "Bargeld, kleine Scheine")], LM),
   ("ca. 20:30", "Zurück zum Hotel", "Zu Fuß gut 30 Minuten durch den Ort, abends ist dort viel los. Wer müde ist: per Bolt oder Grab in ein paar Minuten.", [], H),
  ],
  route=([H, NTB, LM, H],
   [("Hotel → Nopparat Thara", "zu Fuß", H, NTB, "w", "fuss", "Ca. 2,5–3 km: die Straße hinunter zum Strand von Ao Nang und an der Promenade nach Nordwesten. Eine Landzunge trennt die beiden Strände, um sie herum geht es ein Stück an der Straße entlang. Für 17:30 gegen 16:50 los.",
     [("Zu Fuß", "ca. 35–40 Min", "kostenlos"), ("Bolt oder Grab", "ca. 5–10 Min", "ca. 80–150 Baht")]),
    ("Nopparat Thara → Nachtmarkt", "zu Fuß", NTB, LM, "w", "fuss", "Der Markt liegt direkt hinter dem Strand, ein paar Minuten zu Fuß."),
    ("Nachtmarkt → Hotel", "zu Fuß", LM, H, "w", "fuss", "Ca. 2,5 km zurück durch den Ort. Wer nach dem Essen müde ist: Bolt oder Grab, Grab hat in Krabi meist mehr Fahrer, Bolt ist oft etwas günstiger. Sammeltaxis fahren abends kaum noch.",
     [("Zu Fuß", "ca. 30–35 Min", "kostenlos"), ("Bolt oder Grab", "ca. 5–10 Min", "ca. 80–200 Baht")])],
   "Zu Fuß vom Hotel zum Sonnenuntergang an den Nopparat Thara Beach, zum Nachtmarkt und zurück")),
 dict(id="a07", effort=(3, "Ca. 4–5 km zu Fuß, kurz steil auf den Treppen des Monkey Trail. Sonst Strand und Baden."), tab="Do 07.01.", date="2027-01-07", title="Do 07.01. · Check-out & weiter",
  intro="Vormittag in Ao Nang mit kleiner Dschungelrunde über den Monkey Trail zur Bucht Pai Plong, um 12 Uhr Check-out. Wohin es danach geht, steht noch nicht fest: Railay, Koh Phi Phi oder weiter in Ao Nang.",
  stations=[
   ("08:00", "Frühstück im Silver Orchid", "Das Hotel serviert Frühstück, westlich und asiatisch.",
    [("info", "Ob es inklusive ist: in der Buchung nachsehen")], H),
   ("09:00", "Ao Nang Beach", "Vormittags ist es am Hauptstrand noch ruhig. Von hier fahren auch die Longtail-Boote nach Railay und Tonsai, falls es danach dorthin geht.",
    [("info", "Ca. 15 Min zu Fuß vom Hotel")], AONB),
   ("09:30", "Monkey Trail & Pai Plong Beach", "Kurzer Dschungelpfad am Südostende des Strands: Holzstege und steile Treppen über die Landzunge zur kleinen Bucht Pai Plong, oft mit Makaken. Ruhiger als der Hauptstrand, gut zum Baden. Gegen 11:15 auf demselben Weg zurück.",
    [("info", "Kostenlos, unter 1 km, ca. 15–20 Min pro Richtung"), ("info", "Essen wegpacken, Affen nicht füttern"), ("info", "Nach Regen rutschig: feste Sandalen"), ("info", "Am Strand liegt ein Resort: Regeln für Tagesgäste vor Ort prüfen")], PAIPLONG),
   ("12:00", "Check-out", "Check-out bis 12 Uhr. Gepäck kann meist an der Rezeption bleiben, bis die Weiterfahrt steht.",
    [("res", "Weiterreise und Unterkunft ab 07.01. buchen")], H),
  ],
  route=([H, AONB, PAIPLONG, H],
   [("Hotel → Ao Nang Beach", "zu Fuß", H, AONB, "w", "fuss", "Ca. 1–1,3 km die Straße hinunter zum Strand.",
     [("Zu Fuß", "ca. 15 Min", "kostenlos"), ("Bolt oder Grab", "ca. 5 Min", "ca. 80–150 Baht")]),
    ("Ao Nang Beach → Pai Plong", "Monkey Trail", AONB, PAIPLONG, "w", "fuss", "Der Pfad beginnt am Südostende des Strands, hinter dem großen Parkplatz am Centara Ao Nang Beach Resort. Über die Landzunge, nicht im Dunkeln gehen.",
     [("Zu Fuß", "ca. 15–20 Min", "kostenlos")]),
    ("Pai Plong → Hotel", "zu Fuß", PAIPLONG, H, "w", "fuss", "Über den Monkey Trail zurück an den Strand von Ao Nang, dann die Straße hinauf zum Hotel, leicht bergauf.",
     [("Zu Fuß", "ca. 35 Min", "kostenlos"), ("Ab Ao Nang Beach mit Bolt oder Grab", "ca. 20 Min + 5 Min Fahrt", "ca. 80–150 Baht")])],
   "Vom Hotel an den Strand von Ao Nang, über den Monkey Trail nach Pai Plong und zurück zum Check-out")),
]

ASK = ("info", "Hafermilch: vorher fragen")
food = {
 "a06": [
  ("cafe", "Well Craft Cafe", "Kleines Café in lokaler Hand an der Hauptstraße. Fantasievolle Kaffeegetränke, gute Desserts, Klimaanlage. Süße lässt sich anpassen.", [("info", "Hafermilch und Mandelmilch"), ("info", "Öffnungszeiten nicht gefunden, vorher in Google prüfen")], "Well Craft Cafe Ao Nang Krabi", None),
  ("food", "Boat Noodle Ao Nang", "Nudelsuppen und Thai-Klassiker zu kleinen Preisen, eine Minute vom Hotel. Gut für einen schnellen Happen nach der Ankunft.", [("meat", "Brühe meist mit Fleisch, vegetarisch nachfragen"), ("info", "Täglich ca. 10–21 Uhr")], "Boat Noodle Ao Nang Thai Food Krabi", None),
  ("food", "Amp & Aing", "Familienbetrieb abseits der Strandmeile: einfache, frisch gekochte Thai-Küche, günstig, oft alle Tische voll. Wenig Englisch, Zeigen hilft.", [("veg", "Einfache Thai-Küche, Vegetarisches auf Nachfrage"), ("info", "Abends oft kurz warten"), ("info", "Täglich ca. 10–22:30 Uhr")], "Amp and Aing Restaurant Ao Nang Krabi", None),
 ],
 "a07": [
  ("cafe", "Café 8.98", "Beliebtes Café an der Ecke der Hauptstraße, falls das Hotelfrühstück nicht reizt. Bekannt, aber verlässlich.", [("info", "Hafermilch und Mandelmilch"), ("info", "Täglich ca. 7–22 Uhr")], "Cafe 8.98 Ao Nang Krabi", None),
 ],
}
for d in days:
    d["food"] = food.get(d["id"], [])

TIP = ('<p class="tip"><b>Unterwegs in Ao Nang</b>Grab fährt in Ao Nang und Krabi Town, Bolt auch und ist oft etwas günstiger. Manchmal gibt es wenig Fahrer, dann hilft eine größere Wagenklasse oder ein Tuk-Tuk mit vorher ausgemachtem Preis. '
       'Weiße Sammeltaxis (Songthaews) fahren tagsüber die Strandstraße entlang und nach Krabi Town, nur bar. Restaurants direkt an der Strandpromenade sind teurer: ein paar Straßen landeinwärts isst man besser und günstiger.</p>'
       '<p class="tip"><b>So geht es weiter</b>Gebucht ist bisher nur die erste Nacht (06.–07.01.). Ab 07.01. folgen Railay, Koh Phi Phi oder weitere Nächte in Ao Nang, ab 14.01. die Oasis Yoga Bungalows auf Koh Lanta. Teil 4 wächst Schritt für Schritt mit.</p>')
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'

out = page(dict(bg=BG, title="Thailand Teil 4 – Krabi",
    search="Tagesplan für Ao Nang in der Krabi-Region: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Café und Essen, Gesamtroute und Etappen mit Zeit und Preis, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan 06.–07.01.: Ankunft in Ao Nang, Sonnenuntergang am Nopparat Thara Beach, Nachtmarkt und Check-out.",
    nav="kr", part="Teil 4 von unserer Thailand-Reise", h1="Krabi-Region · Ao Nang",
    sub="06.–07.01.2027 · Wird Schritt für Schritt ergänzt. Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP + VEG_TIP, extra=todosec, extra_tabs=[("todo", "Reservierungen")],
    footer='<p>Die Tage vom 07. bis 14.01. folgen, sobald Railay, Koh Phi Phi und die Unterkünfte feststehen.</p><a class="big" href="koh-lanta.html">Weiter mit Teil 5: Koh Lanta →</a>'))
open("../krabi.html", "w").write(out)
print("krabi.html", len(out))
