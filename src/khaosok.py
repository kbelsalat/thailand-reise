from lib import *

# Teil 3: Khao Sok (Cheow-Lan-See) und Weiterfahrt nach Ao Nang
H = "Caligo Resort Ban Ta Khun Surat Thani"
PIER = "Cheow Lan Lake Pier Ratchaprapha Ban Ta Khun"
SAMKLOE = "Khao Sam Kloe Cheow Lan Lake"
RAFT = "Cheow Lan Lake floating raft house"
AONANG = "Aonang Silver Orchid Resort Krabi"
SLL = "8.9767,98.8288"

C = {H: (8.97667, 98.82879), PIER: (8.97304, 98.81214, "ca."), SAMKLOE: (8.99704, 98.70885, "ca."), AONANG: (8.03499, 98.83015)}

# Hintergrund zu Highlights (Fakten aus Wikipedia und vom Betreiber EGAT, abgeglichen)
BG = {
 SAMKLOE: ("Der See ist künstlich. Für den Ratchaprapha-Damm, gebaut 1982–1987 und 95 m hoch, wurde der Fluss Khlong Saeng aufgestaut. Bis das Becken voll war, dauerte es fast ein Jahr. König Bhumibol taufte den Damm „Licht des Königreichs“. Der See liefert Strom, dient der Bewässerung und dem Hochwasserschutz und ist bis zu 90 m tief.", [("Wikipedia (en): See", "https://en.wikipedia.org/wiki/Cheow_Lan_Lake"), ("Damm", "https://en.wikipedia.org/wiki/Rajjaprabha_Dam")]),
}

days = [
 dict(id="k06", effort=(6, "Langer Tag mit ca. 8–10 km zu Fuß: morgens knapp 30 Min zum Pier, auf dem See optional die Dschungelwanderung zur Korallenhöhle, abends in Ao Nang zu Fuß zum Strand und zurück. Dazu früher Start und 2 Std. Autofahrt."), tab="Mi 06.01.", date="2027-01-06", title="Mi 06.01. · Cheow-Lan-See & weiter nach Ao Nang",
  intro="Morgens mit dem eigenen Longtail-Boot auf den Stausee, mittags packen und am frühen Nachmittag nach Ao Nang.",
  stations=[
   ("06:55", "Frühstück im Caligo", "Frühstück gibt es ab 7 Uhr, für die Abfahrt um 7:30 ist das knapp. Am Vorabend Kaffee to go oder Frühstück aufs Zimmer bestellen, dann knapp 30 Minuten zu Fuß zum Pier.",
    [("info", "Frühstück 7–10 Uhr, inklusive? Beim Check-in fragen")], H),
   ("07:25", "Cheow Lan Pier", "Ca. 2 km vom Caligo, morgens ist es noch kühl: zu Fuß knapp 30 Minuten, mit dem Auto 5–10 Minuten. Hier legen alle Longtail-Boote auf den See ab.",
    [("res", "Rückfahrt vom Pier um 11:30 beim Caligo anfragen"), ("info", "Bar: Nationalpark 300 Baht + Pier 40 Baht pro Person")], PIER),
   ("07:30", "Bootstour mit privatem Longtail", "Ca. 4 Stunden, nur ihr zwei mit Bootsführer. Früh los lohnt sich: Morgennebel zwischen den Felsen, die Gruppen aus dem Dorf sind erst gegen 9 Uhr am See.",
    [("res", "Privates Longtail buchen, über das Caligo oder direkt am Pier"), ("info", "Am Pier ca. 2.000 Baht für 2 Std., 2.800 für 3 Std. pro Boot; 4 Std. geschätzt ca. 3.500. Online ca. 160–185 USD"), ("info", "Morgens auf dem Boot kühl: Jacke mitnehmen")], PIER),
   ("ca. 8:15", "Khao Sam Kloe (Three Brothers)", "Drei Kalkfelsen, die mitten im See aus dem grünen Wasser ragen. Das bekannteste Fotomotiv des Sees.",
    [("info", "Mit etwas Glück Affen und Nashornvögel am Ufer")], SAMKLOE),
   ("ca. 9:00", "Korallenhöhle Tham Pakarang (optional)", "Kleine Wanderung unterwegs: vom Ufer ein Stück durch den Dschungel zum kleinen See 500 Rai, mit dem Bambusfloß hinüber, dann ca. 30 Minuten durch die Tropfsteinhöhle. Die Formen erinnern an Korallen, daher der Name.",
    [("info", "Mit dem Bootsführer ausmachen, ob es in die 4 Std. passt, sonst auf 5 Std. verlängern"), ("info", "Rutschig: Schuhe oder feste Sandalen"), ("info", "Kosten fürs Bambusfloß vorher erfragen")], "Tham Pakarang Coral Cave Cheow Lan Lake"),
   ("ca. 10:15", "Pause am Floßhaus", "Vom Steg ins Wasser springen, Kajak fahren, Kaffee oder ein frühes Mittagessen auf dem Floß.",
    [("info", "Badesachen und Handtuch"), ("info", "Wasserdichter Beutel fürs Handy")], RAFT),
   ("11:30", "Zurück am Pier", "Abholung durch das Caligo oder ein vorbestelltes Taxi.", [("info", "Abholzeit vorher ausmachen")], PIER),
   ("12:00", "Check-out Caligo", "Gepäck holen. Check-out ist bis 12 Uhr, das Gepäck bleibt während der Tour im Hotel.",
    [("info", "Late Check-out bis 12:30 fragen, dann bleibt Zeit zum Duschen")], H),
   ("12:30", "Abfahrt nach Ao Nang", "Mit dem Taxi ab Hotel ca. 1:45 bis 2 Stunden. Günstiger ist der Minivan um 12:15 oder 13:00 ab einem Büro nahe dem Pier, mit Stopps ca. 2,5 bis 3 Stunden.",
    [("res", "Taxi oder Minivan buchen"), ("info", "Ankunft mit Taxi ca. 14:30, mit Minivan ca. 15:30–16:00")], H),
   ("ca. 14:30", "Aonang Silver Orchid Resort", "Erste Nacht in Ao Nang. Bis zum Strand sind es ca. 1–1,3 km, gut 15 Minuten zu Fuß. Abends an die Strandpromenade.",
    [("ok", "Gebucht 06.–07.01."), ("info", "Check-in ab 14:00, Check-out bis 12:00"), ("info", "672 Moo 2, Ao Nang")], AONANG),
  ],
  route=([H, PIER, H, AONANG],
   [("Caligo → Cheow Lan Pier", "zu Fuß", H, PIER, "w", "fuss", "Ca. 2 km an der Straße entlang zum Damm, morgens um 7 noch kühl und ruhig. Öffis gibt es hier nicht. Wer lieber in Ruhe frühstückt: Gäste berichten, dass das Caligo sie zum Pier fährt, sonst organisiert es ein Taxi.",
     [("Zu Fuß", "knapp 30 Min", "kostenlos"), ("Hotel-Shuttle oder Taxi", "5–10 Min", "beim Caligo fragen")]),
    ("Cheow Lan Pier → Caligo", "Hotel-Shuttle oder Taxi", PIER, H, "d", "shuttle", "Zurück mit dem Auto, damit vor dem Check-out um 12 Uhr Zeit zum Duschen bleibt. Abholzeit vorher mit dem Hotel ausmachen, z. B. 11:30. Zu Fuß wären es knapp 30 Min in der Mittagssonne."),
    ("Caligo → Silver Orchid", "Taxi oder Minivan", H, AONANG, "d", "van", "Bus mit Umsteigen lohnt sich nicht. Am bequemsten ist ein Privattaxi ab Hotel bis vor die Tür des Silver Orchid: auf 12Go ab ca. 73 € pro Auto, ca. 1:45 bis 2 Stunden, Abfahrt frei wählbar. Günstiger ist der Minivan um 12:15 oder 13:00 für ca. 19–22 € pro Person, er bringt euch bis zum Hotel in Ao Nang. Er startet am Pier bzw. an einem Büro in der Nähe und lässt laut Bewertungen manchmal in Krabi umsteigen.",
     [("Privattaxi", "ca. 1:45–2 Std.", "ab ca. 73 € pro Auto"), ("Minivan 12:15 oder 13:00", "ca. 2,5–3 Std. mit Stopps", "ca. 38–44 € zu zweit")])],
   "Vom Caligo zum Pier und zurück, dann nach Ao Nang. Die Bootstour selbst ist nicht Teil der Route")),
]

ASK = ("info", "Hafermilch: vorher fragen")
food = {
 "k06": [
  ("cafe", "Kaffee im Caligo", "Das Resort hat eine eigene Rösterei, die Caligo Coffee Factory, eine halbe Stunde entfernt im Tal. Im Restaurant gibt es diesen Kaffee mit Blick über die Berge.", [ASK], H, (8.97667, 98.82879)),
  ("food", "Mittag auf dem Floßhaus", "Viele Floßhäuser kochen für Tagesgäste: Curry, gebratener Reis, Fisch aus dem See. Gut, wenn ihr erst gegen 13 Uhr losfahrt.", [("veg", "Gebratener Reis mit Gemüse geht fast immer: khao pad pak"), ("info", "Bei privaten Touren meist nicht inklusive, bar zahlen")], RAFT, None),
 ],
}
for d in days:
    d["food"] = food.get(d["id"], [])

TIP = ('<p class="tip"><b>Gut zu wissen am Stausee</b>Bargeld schon in Surat Thani holen: Am Damm gibt es kaum Geldautomaten, und Nationalparkgebühr, Floßhaus und Extras im Caligo zahlt ihr bar. '
       'Für das Boot: Badesachen, Sonnencreme, Mückenschutz, Jacke für den Morgen und ein wasserdichter Beutel. Rund um Neujahr laufen Transfers oft verspätet, also mit Puffer planen.</p>'
       '<p class="tip"><b>Was sich am Plan geändert hat</b>Khao Sok hat nur noch eine Nacht (05.–06.01. im Caligo). Am 06.01. geht es weiter nach Ao Nang, erste Nacht im Aonang Silver Orchid Resort. Ab 07.01. folgen Railay und Koh Phi Phi, die Aufteilung kommt noch. Ab 14.01. seid ihr im Oasis Yoga Bungalows auf Koh Lanta.</p>')
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'

out = page(dict(bg=BG, title="Thailand Teil 3 – Khao Sok",
    search="Tagesplan für den Cheow-Lan-Stausee in Khao Sok und die Fahrt nach Ao Nang: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Café und Essen, Gesamtroute und Etappen mit Empfehlung, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan 06.01.: Bootstour auf dem Cheow-Lan-See ab dem Caligo Resort und Weiterfahrt nach Ao Nang.",
    nav="ks", part="Teil 3 von unserer Thailand-Reise", h1="Khao Sok & Cheow-Lan-See",
    sub="06.01.2027 · Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP + VEG_TIP, extra=todosec, extra_tabs=[("todo", "Reservierungen")],
    footer='<a class="big" href="krabi.html">Weiter mit Teil 4: Krabi →</a>'))
open("../khao-sok.html", "w").write(out)
print("khao-sok.html", len(out))
