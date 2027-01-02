from lib import *

# Teil 4: Krabi-Region. Ao Nang (06.–07.01.), Klong Muang (07.–09.01.). Der Rest folgt, sobald gebucht.
H = "Aonang Silver Orchid Resort Krabi"
NTB = "Nopparat Thara Beach Krabi"
LM = "Ao Nang Landmark Night Market Krabi"
AONB = "Ao Nang Beach Krabi"
SLL = "8.0350,98.8302"

# Hotel: Koordinaten zweier Hotelseiten (ca. 150 m auseinander). Nachtmarkt: Plus Code 2RV6+2JC.
PAIPLONG = "Pai Plong Beach Ao Nang Krabi"
# Klong Muang (07.–09.01.): Hotel ohne veröffentlichte Koordinaten, daher ungefähr (ca. 700 m vom Koh Kwang Beach, 1,6 km vom Klong Muang Beach)
H2 = "Baan Koh Kwang Pool Villa Krabi 159 Moo 3 Nong Thale"
VIEW = "View Point Klong Muang Beach Krabi"
SEED = "Seedling vegan Klong Mung Road Koh Kwang Krabi"
RT = "Royal Tandoor Klong Muang Krabi"
DRAG = "Khao Ngon Nak Nature Trail Dragon Crest Krabi"
TUB = "Tubkaek Beach Krabi"
KMB = "Klong Muang Beach Krabi"
KKB = "Koh Kwang Beach Krabi"
C = {H: (8.03499, 98.83015), NTB: (8.04420, 98.81000, "ca."), LM: (8.04256, 98.81152), AONB: (8.03210, 98.82255, "ca."),
     H2: (8.0560, 98.7555, "ca."), VIEW: (8.052923, 98.748528), SEED: (8.055634, 98.752157), RT: (8.055678, 98.751358), DRAG: (8.097283, 98.74944, "ca."), TUB: (8.0950, 98.7400, "ca."), KMB: (8.0470, 98.7590, "ca.")}

# Hintergrund zu Highlights
BG = {
 DRAG: ("Khao Ngon Nak heißt etwa „Berg mit dem Kamm der Naga“: Der gezackte Felsgrat am Gipfel soll an den Rücken der Wasserschlange aus der Mythologie erinnern, daher der englische Name Dragon Crest. Der Weg liegt im Nationalpark Hat Noppharat Thara–Mu Ko Phi Phi.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Hat_Noppharat_Thara%E2%80%93Mu_Ko_Phi_Phi_National_Park")]),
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
 dict(id="a07", hotels=[H, H2], effort=(4, "Ca. 6–7 km zu Fuß: vormittags der Monkey Trail mit steilen Treppen, nachmittags am Strand und bei Ebbe über rutschige Felsen zur kleinen Insel. Dazwischen ca. 25 Min Autofahrt."), tab="Do 07.01.", date="2027-01-07", title="Do 07.01. · Weiter nach Klong Muang",
  intro="Vormittag in Ao Nang mit kleiner Dschungelrunde über den Monkey Trail, um 12 Uhr Check-out. Nach dem Mittagessen in die Pool-Villa nach Klong Muang, ruhiger und ursprünglicher als Ao Nang. Bei Ebbe zu Fuß zur kleinen Insel vor dem Strand, abends vegetarisch im Seedling.",
  stations=[
   ("08:00", "Frühstück im Silver Orchid", "Das Hotel serviert Frühstück, westlich und asiatisch.",
    [("info", "Ob es inklusive ist: in der Buchung nachsehen")], H),
   ("09:00", "Ao Nang Beach", "Vormittags ist es am Hauptstrand noch ruhig.",
    [("info", "Ca. 15 Min zu Fuß vom Hotel")], AONB),
   ("09:30", "Monkey Trail & Pai Plong Beach", "Kurzer Dschungelpfad am Südostende des Strands: Holzstege und steile Treppen über die Landzunge zur kleinen Bucht Pai Plong, oft mit Makaken. Ruhiger als der Hauptstrand, gut zum Baden. Gegen 11:15 auf demselben Weg zurück.",
    [("info", "Kostenlos, unter 1 km, ca. 15–20 Min pro Richtung"), ("info", "Essen wegpacken, Affen nicht füttern"), ("info", "Nach Regen rutschig: feste Sandalen"), ("info", "Am Strand liegt ein Resort: Regeln für Tagesgäste vor Ort prüfen")], PAIPLONG),
   ("12:00", "Check-out Silver Orchid", "Check-out bis 12 Uhr. Gepäck an der Rezeption lassen, im Ort Mittag essen (Tipps unten), danach mit Bolt oder Grab weiter.",
    [], H),
   ("ca. 14:00", "Baan Koh Kwang Pool Villa", "Zwei Nächte in Ban Ko Kwang bei Klong Muang, einem ruhigen Küstenort mit Moschee und Fischerbooten. Bis zum Koh Kwang Beach sind es ca. 700 m, bis zum Klong Muang Beach ca. 1,6 km. Erst mal in den Pool.",
    [("ok", "Gebucht 07.–09.01."), ("info", "Check-in 14–22 Uhr, Check-out bis 11 Uhr"), ("info", "Continental-Frühstück im Haus"), ("info", "159 Moo 3, Nong Thale")], H2),
   ("ca. 16:15", "Bei Ebbe zur Insel vor Klong Muang", "Bei Niedrigwasser kann man über Sand und Felsen zu der kleinen Insel vor dem Strand laufen und um sie herum klettern. Danach mit Blick auf die Inseln auf den Sonnenuntergang warten.",
    [("info", "Ebbe heute ca. 16:30 (Prognose Ao Nang), rechtzeitig zurück"), ("info", "Felsen rutschig: Wasserschuhe oder feste Sandalen"), ("info", "Sonnenuntergang ca. 18:20")], VIEW),
   ("ca. 18:30", "Abendessen: Seedling", "Kleines vegetarisches Bistro an der Klong Mung Rd mit fast nur veganer Küche: hausgemachtes Brot und Pflanzenkäse, Seitan, Tempeh. Die Köchin hat jeden Tag ein Tagesgericht. Von Gästen gelobt: Seitan-Kebab-Sandwich, Tofu-Scramble-Bowl, Tempeh-Shiitake-Salat.",
    [("veg", "Vegetarisch, fast alles vegan"), ("info", "Do 7–13 und 17–20 Uhr, freitags zu"), ("info", "Nur bar"), ("info", "Google 4,9 aus ca. 120 Bewertungen")], SEED),
  ],
  route=([H, AONB, PAIPLONG, H, H2, VIEW, SEED, H2],
   [("Hotel → Ao Nang Beach", "zu Fuß", H, AONB, "w", "fuss", "Ca. 1–1,3 km die Straße hinunter zum Strand.",
     [("Zu Fuß", "ca. 15 Min", "kostenlos"), ("Bolt oder Grab", "ca. 5 Min", "ca. 80–150 Baht")]),
    ("Ao Nang Beach → Pai Plong", "Monkey Trail", AONB, PAIPLONG, "w", "fuss", "Der Pfad beginnt am Südostende des Strands, hinter dem großen Parkplatz am Centara Ao Nang Beach Resort. Über die Landzunge, nicht im Dunkeln gehen.",
     [("Zu Fuß", "ca. 15–20 Min", "kostenlos")]),
    ("Pai Plong → Hotel", "zu Fuß", PAIPLONG, H, "w", "fuss", "Über den Monkey Trail zurück an den Strand von Ao Nang, dann die Straße hinauf zum Hotel, leicht bergauf.",
     [("Zu Fuß", "ca. 35 Min", "kostenlos"), ("Ab Ao Nang Beach mit Bolt oder Grab", "ca. 20 Min + 5 Min Fahrt", "ca. 80–150 Baht")]),
    ("Silver Orchid → Baan Koh Kwang", "Bolt oder Grab", H, H2, "d", "bolt", "Ca. 15 km an der Küste entlang nach Nordwesten über Nopparat Thara. Mit Gepäck am einfachsten per App. Den Preis habe ich nicht verlässlich gefunden, in der App vergleichen.",
     [("Bolt oder Grab", "ca. 20–25 Min", "Preis in der App prüfen")]),
    ("Villa → Insel vor Klong Muang", "zu Fuß", H2, VIEW, "w", "fuss", "Ca. 700 m zum Koh Kwang Beach, dann am Strand entlang zur kleinen Insel. Google Maps kennt den Punkt als „View Point Klong Muang Beach“.",
     [("Zu Fuß", "ca. 10–15 Min", "kostenlos")]),
    ("Insel → Seedling", "zu Fuß", VIEW, SEED, "w", "fuss", "Vom Strand zurück zur Klong Mung Rd, ca. 500 m.",
     [("Zu Fuß", "ca. 8 Min", "kostenlos")]),
    ("Seedling → Villa", "zu Fuß", SEED, H2, "w", "fuss", "Ganz in der Nähe. Abends Handylampe an, nicht überall gibt es Gehwege.")],
   "Vom Hotel in Ao Nang über den Monkey Trail, dann weiter nach Klong Muang, bei Ebbe zur Insel und zum Abendessen")),
 dict(id="a08", hotel=H2, effort=(7, "Dragon Crest: ca. 7,5 km hin und zurück mit gut 500 Höhenmetern, steil und heiß, oben kurz über Felsen. Danach Baden, nachmittags Pause, abends ca. 3–4 km am Strand."), tab="Fr 08.01.", date="2027-01-08", title="Fr 08.01. · Dragon Crest & Tubkaek",
  intro="Früh auf den Dragon Crest, den schönsten Aussichtsberg der Gegend, danach Baden am stillen Tubkaek Beach mit Blick auf die Hong-Inseln. Mittags Pool, zum Sonnenuntergang bei Ebbe an den Klong Muang Beach und indisch essen.",
  stations=[
   ("06:15", "Los zum Dragon Crest", "Am Vorabend ein Taxi übers Hotel ausmachen oder früh Bolt/Grab rufen: ca. 4 km bis zum Parkplatz am Nationalpark-Checkpoint bei Tubkaek.",
    [("info", "Pro Person 2 Liter Wasser, Frühstück to go")], H2),
   ("06:30", "Dragon Crest (Khao Ngon Nak)", "3,7 km pro Richtung durch dichten Wald, fast nur bergauf, kurz vor dem Gipfel ein kleines Stück Kletterei. Oben die Felsnase mit Blick über Tubkaek, Klong Muang, Ao Nang und die Inseln. Hoch ca. 1,5–2 Std., runter ca. 1 Std.",
    [("info", "Eintritt 200 Baht, am Ranger-Häuschen eintragen"), ("info", "Offiziell ab 8 Uhr, früher Start laut Berichten möglich; letzter Einstieg 14 Uhr"), ("info", "Feste Schuhe, Mückenschutz, Sonnencreme"), ("info", "Früh los: später sehr heiß und voller")], DRAG),
   ("ca. 10:30", "Tubkaek Beach", "Langer, ruhiger Strand mit weichem Sand und Blick auf die Kalkfelsen der Hong-Inseln, gesäumt von kleinen Resorts. Nach dem Abstieg genau richtig zum Abkühlen.",
    [("info", "Flut ca. 11:20: gut zum Schwimmen"), ("info", "Ein paar Strandlokale fürs Mittagessen")], TUB),
   ("ca. 13:30", "Pause in der Villa", "Die heißeste Zeit am Pool und im Schatten verbringen.", [], H2),
   ("ca. 16:45", "Klong Muang Beach", "Der nördliche Teil gilt als der schönere, mit bunten kleinen Strandbars. Bei Ebbe geht das Wasser weit zurück, dann lässt sich fast bis zur vorgelagerten Insel laufen.",
    [("info", "Ebbe ca. 17:00, Sonnenuntergang ca. 18:20"), ("info", "Zum Baden ist Flut besser, bei Ebbe steinig")], KMB),
   ("ca. 19:00", "Abendessen: Royal Tandoor", "Indisches Lokal an der Klong Mung Rd mit großer Karte. Vegane Gerichte sind klar gekennzeichnet, viele Currys gehen auch ohne Milchprodukte: einfach fragen.",
    [("veg", "Viele vegetarische und vegane Gerichte"), ("info", "Täglich ca. 10:30–23 Uhr"), ("info", "Google 4,9 aus ca. 1.600 Bewertungen")], RT),
  ],
  route=([H2, DRAG, TUB, H2, KMB, RT, H2],
   [("Villa → Dragon Crest", "Taxi, Bolt oder Grab", H2, DRAG, "d", "bolt", "Ca. 4 km bis zum Parkplatz. In Google Maps „Checkpoint Mu Ko Phi Phi National Park“ eingeben, das ist der Start des Wegs.",
     [("Taxi, Bolt oder Grab", "ca. 10 Min", "Preis in der App oder übers Hotel")]),
    ("Dragon Crest → Tubkaek Beach", "kurz fahren", DRAG, TUB, "d", "bolt", "Vom Parkplatz ca. 1–1,5 km zum Strand. Nach dem Abstieg lieber kurz fahren.",
     [("Bolt oder Grab", "ca. 5 Min", "Preis in der App"), ("Zu Fuß", "ca. 20 Min", "kostenlos")]),
    ("Tubkaek Beach → Villa", "Bolt oder Grab", TUB, H2, "d", "bolt", "Ca. 3,5 km zurück.",
     [("Bolt oder Grab", "ca. 10 Min", "Preis in der App")]),
    ("Villa → Klong Muang Beach", "zu Fuß", H2, KMB, "w", "fuss", "Ca. 1,6 km zum Strand.",
     [("Zu Fuß", "ca. 20 Min", "kostenlos")]),
    ("Klong Muang Beach → Royal Tandoor", "zu Fuß", KMB, RT, "w", "fuss", "Zurück Richtung Koh Kwang an die Klong Mung Rd."),
    ("Royal Tandoor → Villa", "zu Fuß", RT, H2, "w", "fuss", "Ganz in der Nähe, abends mit Handylampe.")],
   "Von der Villa zum Dragon Crest, an den Tubkaek Beach, zurück und abends an den Klong Muang Beach")),
 dict(id="a09", hotel=H2, effort=(1, "Nur kurze Wege zu Fuß: Frühstück, Baden, Check-out."), tab="Sa 09.01.", date="2027-01-09", title="Sa 09.01. · Check-out & weiter",
  intro="Frühstück im Seedling, noch einmal baden, um 11 Uhr Check-out. Wohin es danach geht, steht noch nicht fest.",
  stations=[
   ("07:30", "Frühstück bei Seedling", "Samstags ab 7 Uhr offen: Ciabatta-Frühstück, Tofu-Scramble-Bowl, frische Säfte. Wer mag, frühstückt stattdessen in der Villa.",
    [("veg", "Vegetarisch, fast alles vegan"), ("info", "Sa 7–13 Uhr"), ("info", "Nur bar")], SEED),
   ("09:00", "Koh Kwang Beach", "Letztes Bad am Strand vor der Haustür. Vormittags steigt das Wasser, gegen Mittag ist Flut.",
    [("info", "Ca. 700 m von der Villa"), ("info", "Flut ca. 11:45")], KKB),
   ("11:00", "Check-out", "Check-out bis 11 Uhr. Gepäck kann meist bleiben, bis die Weiterfahrt steht.",
    [("res", "Weiterreise und Unterkunft ab 09.01. buchen")], H2),
  ],
  route=([H2, SEED, KKB, H2],
   [("Villa → Seedling", "zu Fuß", H2, SEED, "w", "fuss", "Ganz in der Nähe an der Klong Mung Rd."),
    ("Seedling → Koh Kwang Beach", "zu Fuß", SEED, KKB, "w", "fuss", "Ein paar Minuten zum Strand."),
    ("Koh Kwang Beach → Villa", "zu Fuß", KKB, H2, "w", "fuss", "Ca. 700 m zurück.",
     [("Zu Fuß", "ca. 8 Min", "kostenlos")])],
   "Von der Villa zum Frühstück, an den Strand und zurück zum Check-out")),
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
  ("food", "Plant-erian", "Komplett veganes Restaurant in Ao Nang, gut fürs Mittagessen nach dem Check-out. Von Gästen gelobt: Pilz-Larb, Ananas-Reis, Khao Soi, Pad Thai, Blumenkohl-Wings. Etwas teurer als einfache Thai-Küchen.", [("veg", "100 % vegan"), ("info", "Täglich 10–22 Uhr"), ("info", "HappyCow 4,5 aus ca. 190 Bewertungen")], "Plant-erian vegan Ao Nang Krabi", (8.037059, 98.83349)),
 ],
 "a08": [
  ("food", "The Boat Coffee", "Lässiges Thai-Lokal direkt am Klong Muang Beach mit Sitzpodesten und Sitzsäcken, gut für einen Drink zum Sonnenuntergang. Die vegane Auswahl ist klein: Gebratener Reis, Nudeln und Suppe lassen sich ohne Ei und Fischsauce bestellen.", [("info", "Täglich 9–21 Uhr"), ("info", "Google 4,6 aus ca. 1.450 Bewertungen"), ("info", "Vegan nur wenige Gerichte, nachfragen")], "The Boat Coffee Klong Muang Krabi", (8.0457113, 98.7611712)),
 ],
}
for d in days:
    d["food"] = food.get(d["id"], [])

TIP = ('<p class="tip"><b>Unterwegs in Ao Nang</b>Grab fährt in Ao Nang und Krabi Town, Bolt auch und ist oft etwas günstiger. Manchmal gibt es wenig Fahrer, dann hilft eine größere Wagenklasse oder ein Tuk-Tuk mit vorher ausgemachtem Preis. '
       'Weiße Sammeltaxis (Songthaews) fahren tagsüber die Strandstraße entlang und nach Krabi Town, nur bar. Restaurants direkt an der Strandpromenade sind teurer: ein paar Straßen landeinwärts isst man besser und günstiger.</p>'
       '<p class="tip"><b>Ebbe und Flut in Klong Muang</b>Die Strände hier ändern sich mit der Tide stark: Bei Flut ist Baden am schönsten, bei Ebbe liegen Sand und Felsen frei und man kommt zu Fuß zur kleinen Insel. Prognose für Ao Nang: 07.01. Ebbe ca. 16:30, 08.01. Flut ca. 11:20 und Ebbe ca. 17:00, 09.01. Flut ca. 11:45. Vor Ort in einer Gezeiten-App nachsehen.</p>'
       '<p class="tip"><b>Statt Dragon Crest: Hong-Inseln</b>Von Tubkaek sind es mit dem Longtail nur ca. 25 Minuten zu den Hong-Inseln mit Lagune und Aussichtspunkt. Boote fahren direkt vor den Resorts am Strand ab, Preise vor Ort vergleichen.</p>'
       '<p class="tip"><b>So geht es weiter</b>Gebucht sind Ao Nang (06.–07.01.) und die Pool-Villa in Klong Muang (07.–09.01.). Ab 09.01. folgen Railay, Koh Phi Phi oder weitere Nächte in der Gegend, ab 14.01. die Oasis Yoga Bungalows auf Koh Lanta. Teil 4 wächst Schritt für Schritt mit.</p>')
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'

out = page(dict(bg=BG, title="Thailand Teil 4 – Krabi",
    search="Tagesplan für Ao Nang in der Krabi-Region: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Café und Essen, Gesamtroute und Etappen mit Zeit und Preis, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan 06.–09.01.: Ankunft in Ao Nang, Sonnenuntergang am Nopparat Thara Beach, zwei Nächte in Klong Muang mit Dragon Crest und Tubkaek Beach.",
    nav="kr", part="Teil 4 von unserer Thailand-Reise", h1="Krabi-Region · Ao Nang & Klong Muang",
    sub="06.–09.01.2027 · Wird Schritt für Schritt ergänzt. Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP + VEG_TIP, extra=todosec, extra_tabs=[("todo", "Reservierungen")],
    footer='<p>Die Tage vom 09. bis 14.01. folgen, sobald Railay, Koh Phi Phi und die Unterkünfte feststehen.</p><a class="big" href="koh-lanta.html">Weiter mit Teil 5: Koh Lanta →</a>'))
open("../krabi.html", "w").write(out)
print("krabi.html", len(out))
