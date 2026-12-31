from lib import *
H="Maven Stylish Hotel Hua Hin"; B=H
CALIGO="Caligo Resort Ban Ta Khun Surat Thani"
P=dict(hpt="Hua Hin Night Market",beach="Hua Hin Beach",station="Hua Hin Railway Station",cicada="Cicada Market Hua Hin",
  bangpu="Bang Pu Beach Sam Roi Yot",cave="Phraya Nakhon Cave",yoksod="Yok Sod Seafood Sam Roi Yot",kd="Khao Daeng Viewpoint Sam Roi Yot",
  watkd="Wat Khao Daeng Sam Roi Yot",sst="Surat Thani Railway Station Phun Phin",dam="Ratchaprapha Dam Khao Sok")
# Hintergrund zu Highlights (Fakten aus Wikipedia und Reiseführern, abgeglichen)
BG = {
 P["station"]: ("1911 erreichte die Südbahn Hua Hin, das heutige Holzgebäude stammt von 1926. Erst mit der Bahn wurde aus dem Fischerort ein Seebad, in den 1920ern kamen königliche Sommerpaläste dazu. Der rot-weiße Pavillon war der königliche Warteraum: Er stand ursprünglich am Sanam-Chandra-Palast in Nakhon Pathom und wurde später hierher versetzt. Seit Dezember 2023 halten die Züge am neuen Hochbahnhof daneben, der alte Bahnhof ist ein Denkmal.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Hua_Hin_railway_station")]),
 P["cave"]: ("Benannt ist die Höhle nach Phraya Nakhon, einem Fürsten von Nakhon Si Thammarat, der hier der Überlieferung nach vor einem Sturm Schutz suchte. König Chulalongkorn (Rama V.) kam mehrmals. Für seinen Besuch 1890 wurde der Pavillon in Bangkok gefertigt und in der Höhle aufgebaut. Später kam auch Rama VII., die Namenszeichen beider Könige stehen an der Felswand. Der Pavillon ist heute das Wahrzeichen der Provinz Prachuap Khiri Khan.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Phraya_Nakhon_Cave")]),
 P["kd"]: ("Sam Roi Yot wurde 1966 Thailands erster Küstennationalpark. Der Name wird meist als „Berg mit 300 Gipfeln“ übersetzt, sicher ist das nicht: Eine Legende erzählt von 300 Überlebenden einer gesunkenen chinesischen Dschunke. Zum Park gehört Thailands größtes Süßwassermarschland, seit 2008 ein Ramsar-Schutzgebiet.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Khao_Sam_Roi_Yot_National_Park")]),
}
days=[
 dict(id="h03",effort=(4,"Reisetag: früh los, 3,5 Std. Bus. Nachmittags ca. 6 km zu Fuß, flach: Strand, Bahnhof und gut 1 Stunde am Strand entlang zum Cicada Market."),tab="So 03.01.",date="2027-01-03",title="So 03.01. · Ankommen in Hua Hin",intro="Der Bus kommt um 12:00 an. Danach ganz entspannt: Strand, Bahnhof, abends der Cicada Market.",stations=[
  ("12:00","HPT-Büro Hua Hin","Hier kommt der Bus an. Das Büro liegt am Nachtmarkt im Zentrum, zum Hotel sind es ca. 700 m: 10 Minuten zu Fuß oder mit Gepäck kurz per Tuk-Tuk.",[],P["hpt"]),
  ("12:30","Maven Stylish Hotel","Unser Hotel bis 05.01., 120/99 Petchkasem Rd.",[("ok","Gebucht 03.–05.01."),("info","Gepäck abgeben, eingecheckt wird meist erst am Nachmittag")],H),
  ("14:30","Strand von Hua Hin","Langer Stadtstrand, gut für den ersten Nachmittag am Meer.",[],P["beach"]),
  ("16:30","Bahnhof Hua Hin","Historischer Holzbahnhof mit königlichem Warteraum, schönes Fotomotiv. Die Züge halten seit Dezember 2023 am neuen Hochbahnhof gleich daneben, dort fahren wir am 05.01. ab.",[("info","Danach zu Fuß am Strand entlang zum Cicada Market")],P["station"]),
  ("18:00","Cicada Market","Kunst- und Essensmarkt am Wochenende, etwa 4 km südlich vom Zentrum, direkt vor der Einfahrt des Hyatt Regency.",[("info","Freitag bis Sonntag 16–23 Uhr")],P["cicada"]),
 ],route=([H,P["beach"],P["station"],P["cicada"],H],[])),
 dict(id="h04",effort=(8,"Ca. 6–7 km zu Fuß, viel davon bergauf: um die Landzunge und 30–45 Min steile Treppen zur Höhle und zurück, nach dem Mittag der steile, steinige Pfad auf den Khao Daeng. Dazu Hitze und pralle Sonne. Zum Erholen: Mittag am Strand und die Bootstour."),tab="Mo 04.01.",date="2027-01-04",title="Mo 04.01. · Nationalpark Sam Roi Yot",intro="Ganzer Tag mit eigenem Fahrer: Höhle zum Lichtstrahl, Mittag am Strand, Aussichtspunkt und Bootstour. Feste Schuhe, Wasser, Sonnenschutz und Bargeld mitnehmen.",stations=[
  ("08:45","Fahrer ab Hotel","Bis Bang Pu ist es etwa eine Stunde. Ein Fahrer für den ganzen Tag kostet laut mehreren Anbietern ca. 2.000–2.600 Baht pro Auto (ca. 55–70 €), Benzin inklusive. Eintritt und Boot zahlt ihr selbst.",[("res","Fahrer buchen, am besten über das Maven"),("info","Richtwert ca. 2.400 Baht, Rückkehr ca. 17:45 vorher absprechen")],H),
  ("09:45","Bang Pu","Startpunkt zur Höhle: 15 Minuten zu Fuß um die Landzunge, dann 30–45 Minuten steile Treppen.",[("info","Feste Schuhe und viel Wasser")],P["bangpu"]),
  ("10:30","Phraya-Nakhon-Höhle","Riesige Höhle mit eingestürzter Decke und königlichem Pavillon, auf den der Lichtstrahl fällt.",[("info","Bestes Licht ca. 10:30–11:30"),("info","Eintritt 200 Baht, bar"),("info","Ab 08:00 geöffnet")],P["cave"]),
  ("12:30","Mittagessen in Bang Pu","Yok Sod Seafood liegt an der Straße kurz vor Bang Pu, mit Fisch direkt von den Booten vor Ort. Geöffnet ca. 9:30–18 Uhr.",[],P["yoksod"]),
  ("14:00","Aussichtspunkt Khao Daeng","Bekanntester Aussichtspunkt im Park, Rundumblick über Dörfer, Strand und Berge. Steiler, steiniger Pfad, ca. 20–30 Minuten hoch.",[("info","Letzter Einlass ca. 15:00, spätestens dann los")],P["kd"]),
  ("15:30","Bootstour Khlong Khao Daeng","Knapp eine Stunde mit dem Boot ab Wat Khao Daeng durch Mangroven und Kalkfelsen bis zur Mündung ins Meer.",[("info","Boote fahren ca. 8:00–16:30, daher spätestens 15:30 los"),("info","500 Baht pro Boot (bis 6 Personen), bar")],P["watkd"]),
  ("ca. 17:45","Zurück in Hua Hin","Abendessen in der Stadt.",[],H),
 ],route=([H,P["cave"],P["kd"],P["watkd"],H],[])),
 dict(id="h05",effort=(2,"Körperlich leicht: 5 Min zu Fuß zum Bahnhof, dann knapp 6 Std. im Zug und 1 Std. Taxi. Lang ist der Tag trotzdem."),tab="Di 05.01.",date="2027-01-05",title="Di 05.01. · Mit dem Zug nach Khao Sok",intro="Mit dem Tageszug in den Süden, abends ins Caligo Resort am Stausee.",stations=[
  ("09:30","Check-out Maven","Der Bahnhof liegt nur ein paar Hundert Meter entfernt, mit Gepäck geht auch ein Tuk-Tuk.",[],H),
  ("10:00","Bahnhof Hua Hin","Abfahrt vom neuen Hochbahnhof direkt neben dem alten Holzbahnhof, zum Bahnsteig mit Aufzug oder Rolltreppe. 30 Minuten vor Abfahrt da sein.",[("info","Seit 15.12.2023 halten alle Züge am neuen Bahnhof")],P["station"]),
  ("10:36","Zug SP43 nach Surat Thani","Knapp 6 Stunden, nur Sitzplätze 2. Klasse mit Klimaanlage.",[("ok","Gebucht"),("info","Essen und Wasser mitnehmen"),("info","Pulli einpacken, die Klimaanlage ist oft kühl")],P["station"]),
  ("16:20","Bahnhof Surat Thani","Liegt in Phun Phin, etwa 14 km außerhalb der Stadt.",[],P["sst"]),
  ("16:45","Taxi zum Caligo Resort","Privattaxi direkt vom Bahnhof zum Hotel, ca. 55 Minuten. Nach dem Zug fährt kein passender Van mehr.",[("res","Taxi buchen: auf 12Go ab ca. 38 € pro Auto"),("info","Zugnummer SP43 angeben, falls er Verspätung hat")],P["sst"]),
  ("ca. 17:45","Caligo Resort","Villa mit Jacuzzi und Blick in die Berge, ca. 10 Minuten vom Bootspier. Morgens liegt oft Nebel im Tal, daher der Name. Weiter geht es in Teil 3.",[("ok","Gebucht 05.–06.01."),("info","Ankunft gegen 18 Uhr ans Resort melden"),("info","Fahrt zum Pier am 06.01. gleich mit anfragen")],CALIGO),
 ],route=([H,P["station"],P["sst"],CALIGO],[],
   "Vom Maven über die Zugstrecke bis zum Caligo Resort am Stausee")),
]

SLL = "12.5684,99.9577"
C = {H: (12.56641, 99.95811), P["hpt"]: (12.57102, 99.95525), P["beach"]: (12.56900, 99.96150, "ca."), P["station"]: (12.56462, 99.95517),
     P["cicada"]: (12.53435, 99.96621), P["bangpu"]: (12.21019, 100.00561), P["yoksod"]: (12.21300, 100.00100, "ca."), P["cave"]: (12.19761, 100.01140),
     P["kd"]: (12.13308, 99.96043), P["watkd"]: (12.13531, 99.96013), P["sst"]: (9.10397, 99.23058), P["dam"]: (8.97213, 98.80578, "ca."), CALIGO: (8.97667, 98.82879)}
ASK = ("info", "Hafermilch: vorher fragen")
JEKPIA = ("food", "Jek Pia Kaffeehaus", "Über 70 Jahre altes Kaffeehaus in einem Holzhaus, Ecke Soi 57. Reissuppe, frittierte Pa Tong Ko, Thai-Kaffee aus dem Stofffilter. Abends gibt es Seafood und Thai-Hotpot.",
          [("veg", "Pa Tong Ko und Kaffee vegetarisch, die Reissuppe meist mit Fleisch oder Fisch"), ("info", "Täglich 6:30–12:30 und 17–19:30"), ("info", "Thai-Kaffee mit Kondensmilch, schwarz heißt kafae dam"), ("info", "Gegenüber frittiert Somchai Pa Tong Ko, 5:30–9:30")],
          "Jek Pia Coffee Shop Hua Hin Soi 57", (12.57166, 99.95724))
VELO = ("cafe", "Velo Café", "Kleines Fahrrad-Café an der Naebkehardt Rd, zwei Brüder rösten selbst. Piccolo Latte oder Pour-over mit Thai-Bohnen. Öffnet früh.", [ASK, ("info", "Laut Portal täglich ca. 7–14 Uhr, am 03.01. also gleich nach dem Ankommen")],
        "Velo Cafe Naebkehardt Road Hua Hin", (12.57640, 99.95661))
CHATCHAI = ("food", "Chatchai-Markt", "Alter Markt im Zentrum, 3 Minuten vom HPT-Büro. Muscheln in süß-scharfer Chilisauce mit Klebreis, Obst, Garküchen. Weiter drinnen ist es günstiger.",
            [("veg", "Obst und Klebreis vegetarisch, die Garküchen gemischt"), ("info", "Täglich ca. 5–16 Uhr")], "Chatchai Market Hua Hin", (12.57186, 99.95585))
food = {
 "h03": [
  CHATCHAI,
  ("food", "Kluay Thod Pa Jay", "Zwei Omas frittieren Banane, Süßkartoffel, Kürbis und Taro, die Tüte für ein paar Baht. Snack für den Nachmittag.", [("veg", "Vegetarisch"), ("info", "Täglich ca. 7–15 Uhr"), ("info", "Soi 55")], "Kluay Thod Pa Jay Hua Hin Soi 55", (12.57361, 99.95734, "ca.")),
  VELO,
  ("cafe", "Wake/Up Café, Khao Takiab", "Das einzige Café in der Gegend mit bestätigter Pflanzenmilch. Liegt in Khao Takiab, ca. 15 Minuten mit Bolt oder Grab, nah am Strand und am Affenberg.", [("oat", "Hafer- und Mandelmilch laut HappyCow"), ("info", "Täglich ca. 7–16 Uhr")], "Wake Up Cafe and Bar Khao Takiab Hua Hin", (12.51200, 99.97900, "ca.")),
 ],
 "h04": [
  JEKPIA[:2] + ("Frühstück um 7:30, bevor der Fahrer kommt. " + JEKPIA[2],) + JEKPIA[3:],
  ("food", "Baan Itsara", "Seafood-Lokal an der Naebkehardt Rd. Jakobsmuscheln mit Thai-Basilikum, Tintenfisch mit Salzei, ganzer Fisch nach Gewicht. Portionen eher klein.", [("meat", "Fast nur Seafood"), ("info", "Täglich 11–22 Uhr")], "Baan Itsara Naebkehardt Road Hua Hin", (12.58242, 99.95570)),
 ],
 "h05": [
  VELO[:2] + ("Frühstück und Kaffee für unterwegs, bevor es zum Zug geht.",) + VELO[3:],
  CHATCHAI[:2] + ("Proviant für 6 Stunden Zug: Klebreis, Grillhähnchen, geschnittenes Obst.",) + CHATCHAI[3:],
  ("food", "Abendessen im Caligo", "Restaurant mit Blick ins Tal: Thai-Gerichte, Pizza, Lachs. Oder Shabu-Hotpot auf der eigenen Terrasse. Ringsum gibt es kaum Lokale.", [("veg", "Pizza und Thai-Gerichte auch ohne Fleisch, nachfragen"), ("info", "Extras vor Ort laut Portalen nur bar")], CALIGO, (8.97667, 98.82879)),
 ],
}
# Etappen: (name, kurz, von, nach, modus, empfehlung, so geht's)
DRV = "Mit dem gebuchten Fahrer. Im Nationalpark gibt es keine Öffis."
LEGS = {
 "h03": [
  ("HPT-Büro → Maven", "zu Fuß oder Tuk-Tuk", P["hpt"], H, "d", "fussgrab", "Nur ca. 700 m. Mit Gepäck lieber Tuk-Tuk oder ein Auto per App.",
   [("Zu Fuß", "ca. 10 Min", "kostenlos"), ("Tuk-Tuk, Bolt oder Grab", "ca. 5 Min", "ca. 60–100 Baht")]),
  ("Maven → Strand", "zu Fuß", H, P["beach"], "w", "fuss", "Ca. 10 Min zu Fuß Richtung Meer."),
  ("Strand → Bahnhof", "zu Fuß", P["beach"], P["station"], "w", "fuss", "Ca. 10–15 Min zu Fuß die Damnoen Kasem Rd hinauf."),
  ("Bahnhof → Cicada Market", "zu Fuß am Strand", P["station"], P["cicada"], "w", "fuss", "Ca. 4,5 km, gut 1 Stunde: vom Bahnhof die Damnoen Kasem Rd hinunter an den Strand, dann am Wasser entlang nach Süden. Auf Höhe des Hyatt Regency vom Strand hoch, der Markt liegt direkt vor dessen Einfahrt. Steht das Wasser zu hoch, zurück an die Petchkasem Rd und ins grüne Sammeltaxi (Songthaew) Richtung Khao Takiab, am Cicada Market klingeln.",
   [("Zu Fuß am Strand", "ca. 60–70 Min", "kostenlos"), ("Songthaew", "ca. 15 Min plus Warten", "ca. 40 Baht zu zweit"), ("Bolt oder Grab", "ca. 10 Min", "ca. 120–180 Baht")]),
  ("Cicada Market → Maven", "Bolt oder Grab", P["cicada"], H, "d", "grab", "Abends fahren die Songthaews selten und unzuverlässig. In Hua Hin hat Grab meist mehr Fahrer als Bolt, beide Apps vergleichen.",
   [("Bolt oder Grab", "ca. 10 Min", "ca. 120–180 Baht"), ("Songthaew, falls eins kommt", "ca. 15 Min", "ca. 40 Baht zu zweit"), ("Zu Fuß über die Petchkasem Rd", "ca. 45 Min", "kostenlos")]),
 ],
 "h04": [
  ("Maven → Bang Pu", "Fahrer, ca. 1 Stunde", H, P["bangpu"], "d", "fahrer", "Im Nationalpark gibt es keine Öffis und kaum Bolt oder Grab. Stückweise per Taxi ist nicht günstiger: Hin und zurück kostet etwa so viel wie der Fahrer, und im Park kommt ihr nicht von Ort zu Ort.",
   [("Fahrer ganzer Tag", "ca. 1 Std. pro Strecke", "ca. 2.000–2.600 Baht pro Auto"), ("Taxi nur Hinfahrt", "ca. 1 Std.", "ca. 1.000 Baht, danach festsitzen")]),
  ("Bang Pu → Höhle", "zu Fuß", P["bangpu"], P["cave"], "w", "fuss", "15 Min am Strand entlang und über die Landzunge, dann 30–45 Min steile Treppen. Alternativ bringen Longtail-Boote von Bang Pu zum Strand Laem Sala, dann bleiben nur die Treppen."),
  ("Bang Pu → Yok Sod Seafood", "zu Fuß", P["bangpu"], P["yoksod"], "w", "fuss", "Ca. 600 m an der Straße entlang, knapp 10 Min. Der Fahrer wartet am Restaurant."),
  ("Yok Sod → Khao Daeng", "Fahrer", P["yoksod"], P["kd"], "d", "fahrer", DRV),
  ("Khao Daeng → Wat Khao Daeng", "zu Fuß", P["kd"], P["watkd"], "w", "fuss", "Nur ein paar Hundert Meter vom Fuß des Aussichtspunkts zum Bootsanleger am Tempel. Der Fahrer wartet dort."),
  ("Wat Khao Daeng → Maven", "Fahrer", P["watkd"], H, "d", "fahrer", DRV),
 ],
 "h05": [
  ("Maven → Bahnhof Hua Hin", "zu Fuß, ca. 5 Minuten", H, P["station"], "w", "fuss", "Ca. 5 Min zu Fuß, mit Gepäck geht auch ein Tuk-Tuk.",
   [("Zu Fuß", "ca. 5 Min", "kostenlos"), ("Tuk-Tuk", "ca. 3 Min", "ca. 60–100 Baht")]),
  ("Bahnhof Surat Thani → Caligo Resort", "Taxi", P["sst"], CALIGO, "d", "taxi", "Öffis nicht empfohlen: Der einzige Sammel-Van fährt morgens um 7 Uhr. Bus bis Ban Ta Khun und dann Taxi spart wenig, und abends steht man dort mit Gepäck. Vorgebuchtes Taxi ab Bahnhof, auf 12Go ab ca. 38 € pro Auto, ca. 55 Minuten bis vor die Tür.",
   [("Vorgebuchtes Taxi", "ca. 55 Min", "ab ca. 38 € pro Auto"), ("Bus + Taxi ab Ban Ta Khun", "ca. 2–2,5 Std. mit Warten", "grob ca. 700–900 Baht zu zweit")]),
 ],
}
# Etappen stehen nur in LEGS (die Tage tragen dort eine leere Liste)
for d in days:
    if d["id"] in LEGS:
        r = d["route"]
        d["route"] = (r[0], LEGS[d["id"]]) + tuple(r[2:])
for d in days:
    d["food"] = food.get(d["id"], [])
TIP = '<p class="tip"><b>Unterwegs in Hua Hin</b>Grüne Sammeltaxis (Songthaews) fahren die Petchkasem Rd zwischen Flughafen und Khao Takiab entlang, einfach heranwinken und zum Aussteigen klingeln, nur Bargeld. Abends lieber Bolt, Grab oder Tuk-Tuk. Grab hat in Hua Hin meist mehr Fahrer, beide Apps vergleichen. Beim Tuk-Tuk den Preis vorher ausmachen.</p>' + '<p class="tip"><b>Hafermilch auf Thai</b>„nom oat“ (นมโอ๊ต) sagen oder zeigen. In Hua Hin ist sie selten: in alten Kaffeehäusern gibt es nur Kondensmilch, dort Americano oder kafae dam (schwarz) bestellen.</p>'
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'
out = page(dict(bg=BG, title="Thailand Teil 2 – Hua Hin",
    search="Tagesplan für Hua Hin und den Nationalpark Sam Roi Yot mit Tabs pro Tag: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Cafés und Lokalen, Gesamtrouten und Etappen, jeweils mit Knöpfen für Google Maps und Apple Maps. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan Hua Hin und Sam Roi Yot 03.–05.01. mit Orten, Karten, Cafés, Restaurants, Routen und Hinweisen.",
    nav="hh", part="Teil 2 von unserer Thailand-Reise", h1="Hua Hin & Sam Roi Yot",
    sub="03.01. bis 05.01.2027 · Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP + VEG_TIP, extra=todosec, extra_tabs=[("todo", "Reservierungen")],
    footer='<a class="big" href="khao-sok.html">Weiter mit Teil 3: Khao Sok →</a>'))
open("../hua-hin.html", "w").write(out)
print("hua-hin.html", len(out))
