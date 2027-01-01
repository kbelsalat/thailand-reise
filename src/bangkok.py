from lib import *
H="Amanta Hotel & Residence Ratchada Bangkok"; B="Benjakitti Forest Park Bangkok"
P=dict(yun="Yunomori Onsen & Spa Sukhumvit 26 Bangkok",emq="EmQuartier Bangkok",cc="Culture Cafe 249 Samsen Road Bangkok",
  sat="Sathorn Pier Bangkok",tt="Tha Tien Pier Bangkok",gp="Grand Palace Bangkok",wp="Wat Pho Bangkok",wa="Wat Arun Bangkok",
  pkt="Pak Khlong Talat Bangkok",sky="Chao Phraya Sky Park Bangkok",ks="Khao San Road Bangkok",jj="Chatuchak Weekend Market Bangkok",lum="Lumpini Park Bangkok",
  yao="Yaowarat Road Bangkok",st="Southern Bus Terminal Sai Tai Mai Bangkok",hpt="Hua Hin Night Market",mav="Maven Stylish Hotel Hua Hin",
  mrt="MRT Thailand Cultural Centre Bangkok",samyot="MRT Sam Yot Bangkok",jodd="Jodd Fairs Ratchada Bangkok",train="Train Night Market Ratchada Bangkok",
  ban="Phra Athit Road Bangkok",air="Suvarnabhumi Airport Bangkok",sar="Sarnies Cafe Sukhumvit 37 Bangkok",ben="Benchasiri Park Bangkok",sig="Signature's Collection Tailor 573 Sukhumvit Road Bangkok",rr="Rung Rueang Pork Noodle Sukhumvit 26 Bangkok",gm="Golden Mount Wat Saket Bangkok",meth="Methavalai Sorndaeng Bangkok")
# station: (time,name,summary,[(kind,text)],query)   kind: ok/res/info
days=[
 dict(id="basis",tab="Basis",title="Basis in Bangkok",intro="31.12. bis 03.01. wohnen wir im Amanta. Alles Wichtige ist mit der MRT Blue Line erreichbar.",stations=[
  ("","Amanta Hotel & Residence Ratchada","Unser Hotel, 77/88 Ratchadaphisek Rd, Din Daeng. 5 Minuten zu Fuß zur MRT Thailand Cultural Centre.",[("info","Check-in ab 14 Uhr, Check-out bis 12 Uhr")],H),
  ("","MRT Thailand Cultural Centre","Unsere Station, Blue Line. Ausgang 3 führt zum Train Night Market, Ausgang 4 zu Jodd Fairs.",[],P["mrt"]),
 ],route=None),
 dict(id="d31",effort=(5,"Ca. 6–7 km zu Fuß, dazu Langstreckenflug, Jetlag, 33 °C und die lange Silvesternacht. Zum Erholen: Onsen und Massage am Mittag, später 2 Stunden Pause im Hotel."),tab="Do 31.12.",date="2026-12-31",title="Do 31.12. · Ankunft, Handys, Onsen, Schneider, Silvester",intro="Morgens landen, Gepäck ins Hotel, dann Frühstück, Park und Handys rund um die BTS Phrom Phong. Um 12:30 ist das Yunomori reserviert, danach kurz zum Schneider, abends Silvester im Culture Cafe.",
  note=("Wenn es am Flughafen länger dauert",["Am Hotel bis ca. 09:45: Plan wie unten.","Am Hotel bis ca. 10:45: Kaffee zum Mitnehmen statt Frühstück, Park auslassen, direkt zu den Handys.","Noch später: per Bolt direkt vom Hotel zum Yunomori, die Handys kommen nach dem Onsen dran.","Erst nach ca. 11:15 aus dem Flughafen raus: mit Gepäck direkt zum Yunomori und dort kurz anrufen, +66 2 259 5778."]),stations=[
  ("06:45","Landung in Suvarnabhumi","Passkontrolle, Gepäck, Bargeld holen. Für alles zusammen 60–90 Minuten einplanen, in der Hochsaison auch mal mehr. Gegen 08:15 ins Taxi. Das offizielle Taxi steht auf Ebene 1 zwischen Tor 4 und 7: Nummer am Automaten ziehen, Thai-Adresse unten zeigen, Fahrt mit Taxameter.",[("res","TDAC-Einreisekarte vor der Landung ausfüllen"),("info","Frische Sachen fürs Onsen griffbereit packen")],P["air"]),
  ("ca. 09:00","Hotel: Gepäck abgeben","Die Rezeption ist rund um die Uhr besetzt. Gepäck dalassen und nach einem früheren Check-in fragen. Nur den Tagesrucksack mitnehmen: Pässe, frische Sachen, Ladekabel.",[("info","Check-in ab 14 Uhr"),("info","Um ca. 09:15 wieder los")],H),
  ("09:45","Frühstück & Kaffee: Sarnies","Großes Café in der Soi 37, wenige Minuten von der BTS Phrom Phong. Eggs Benedict, Toasties, viel Vegetarisches, guter Kaffee.",[("oat","Hafermilch laut Google"),("info","Am 31.12. von 7 bis 22 Uhr offen"),("info","Nur Kaffee? Halo Koffee, siehe unten")],P["sar"]),
  ("10:30","Benchasiri Park","Kleiner Park mit See und Skulpturen, direkt neben dem Emporium. Eine Runde dauert ca. 15–20 Minuten.",[("info","Eintritt frei")],P["ben"]),
  ("10:50","EmQuartier: Handys","Handys zuerst: Der AIS-Shop im EmQuartier macht SIM und eSIM, der Samsung-Store ist im 3. Stock (Gebäude A). Hüllen und Zubehör gibt es auch gegenüber im Emporium.",[("info","Shops ab 10 Uhr"),("info","Reisepass mitnehmen, für die SIM nötig"),("info","Spätestens 12:05 weiter")],P["emq"]),
  ("12:30","Yunomori Onsen & Spa","Japanisches Onsen mit Thai-Massage im A-Square, Sukhumvit Soi 26. Etwa 10 Minuten früher da sein.",[("ok","Reserviert um 12:30"),("info","Badesachen sind im Badebereich nicht erlaubt"),("info","Onsen vor Spa-Behandlungen, Thai-Massage ist die Ausnahme")],P["yun"]),
  ("ca. 16:00","Schneider: Signature's Collection","Maß nehmen und Stoff aussuchen, ca. 30–40 Minuten. Zwischen Soi 31 und 33, nur ca. 5 Minuten zu Fuß vom EmQuartier. Sind die Handys schon bis 11:20 fertig, geht es auch vor dem Onsen. Abholung am Mo 18.01. vormittags.",[("info","Täglich 10–22 Uhr, ohne Termin"),("info","Silvester vorher kurz anfragen: +66 89 453 4780 (auch WhatsApp)"),("info","Leinenhemd ca. 2.100–2.800 Baht, Chino ab ca. 2.500 Baht"),("info","Anprobe für Sa 02.01. abends vereinbaren"),("info","Stoff, Preis, Anzahlung und Termin schriftlich geben lassen")],P["sig"]),
  ("ca. 17:15","Hotel, einchecken und ausruhen","Zimmer beziehen, schlafen, frisch machen. Die Nacht wird lang.",[],H),
  ("20:00","Abendessen in Banglamphu","Rund um Phra Athit Rd und Samsen Rd gibt es viele Lokale, nah am Club. Gegen 19:15 am Hotel los.",[("info","An Silvester früh essen gehen, es wird voll")],P["ban"]),
  ("22:00","Culture Cafe – Silvester","Club in der 249 Thanon Samsen, Phra Nakhon.",[("ok","Ticket geklärt")],P["cc"]),
  ("ca. 01:00","Heimweg","Von der MRT Sam Yot fährt die Blue Line direkt bis Thailand Cultural Centre, zur Station kurz per Tuk-Tuk. Oder direkt Bolt, in der Silvesternacht mit Aufpreis.",[("info","MRT und BTS fahren an Silvester bis 2 Uhr"),("info","Bolt und Grab sind um Mitternacht teuer und langsam")],P["samyot"]),
 ],route=([P["air"],H,P["sar"],P["ben"],P["emq"],P["yun"],P["sig"],H,P["cc"],H],[],"Vom Flughafen über das Hotel und alle Stationen, abends zurück ins Hotel")),
 dict(id="d01",effort=(6,"Ca. 8–10 km zu Fuß: Runde im Lumpini und die Tempelanlagen. Mittags heiß, am Prang des Wat Arun steile Stufen. Zum Durchatmen: Bootsfahrt und Sonnenuntergang auf dem Sky Park."),tab="Fr 01.01.",date="2027-01-01",title="Fr 01.01. · Fluss & Tempel",intro="Der Große Palast ist heute zu. Dafür Lumpini, Bootsfahrt, Wat Pho, Wat Arun, Blumenmarkt und Sonnenuntergang auf dem Sky Park. Für Tempel Schultern und Knie bedecken und Bargeld dabeihaben.",stations=[
  ("11:00","Lumpini Park","Großer Stadtpark mit See und Waranen. Gut zum Ausnüchtern nach Silvester.",[("info","Geöffnet ab 4:30 Uhr"),("info","MRT Lumphini oder Silom")],P["lum"]),
  ("13:00","Sathorn Pier","Bootsfahrt auf dem Chao Phraya flussaufwärts bis Tha Tien. Der Pier liegt direkt an der BTS Saphan Taksin.",[("info","Wochenende und Feiertag: gelbe Flagge, die orange fährt dann nicht"),("info","23 Baht p. P., bar am Schalter oder an Bord")],P["sat"]),
  ("14:00","Wat Pho","Tempel des 46 Meter langen Liegenden Buddha und älteste Massageschule Thailands.",[("info","300 Baht, nur bar"),("info","Geöffnet 08:00–18:30"),("info","Kleiderordnung: Schultern und Knie bedeckt, nichts Durchsichtiges"),("info","In der Halle Schuhe ausziehen"),("info","Thai-Massage vor Ort ohne Reservierung, 30 Min ab 260 Baht")],P["wp"]),
  ("15:45","Tha Tien Pier","Fähre über den Fluss zum Wat Arun. Fährt alle paar Minuten und kostet nur ein paar Baht.",[],P["tt"]),
  ("16:00","Wat Arun","Tempel der Morgenröte am anderen Ufer. Am Nachmittag ist das Licht am schönsten.",[("info","200 Baht, nur bar"),("info","Kleiderordnung: Schultern und Knie bedeckt, Sarong am Eingang"),("info","08:00–18:00, letzter Einlass ca. 17:30")],P["wa"]),
  ("17:15","Blumenmarkt Pak Khlong Talat","Bangkoks Großmarkt für Blumen, rund um die Uhr offen und mit wenig Touristen: Jasmin-Girlanden, Ringelblumen, Berge von Rosen und Orchideen. Am Fluss liegt der Yodpiman River Walk mit Cafés und Restaurants auf der Terrasse.",[("info","Rund um die Uhr, Eintritt frei"),("info","Von Tha Tien ca. 15 Min zu Fuß")],P["pkt"]),
  ("17:45","Chao Phraya Sky Park","Kostenloser Park auf einer nie fertig gebauten Bahnbrücke über den Fluss. Sonnenuntergang über Thonburi, flussaufwärts sieht man den Wat Arun. Die Aussichtsplattform Lan Tawan Ron liegt am Thonburi-Ende.",[("info","Geöffnet 5–20 Uhr, Eintritt frei, keine Reservierung"),("info","Sonnenuntergang ca. 18:00"),("info","Aufgang gleich beim Blumenmarkt, auch mit Aufzug")],P["sky"]),
  ("ca. 19:30","Abendessen: Jodd Fairs Ratchada","Großer Nachtmarkt mit rund 800 Ständen, vor allem Essen, direkt an unserer MRT-Station. Danach ca. 5–10 Min zu Fuß ins Hotel.",[("info","Täglich ca. 17–1 Uhr"),("info","MRT Thailand Cultural Centre, Ausgang 4, dann ca. 3 Min")],P["jodd"]),
 ],route=([H,P["lum"],P["sat"],P["wp"],P["wa"],P["pkt"],P["sky"],P["jodd"],H],[])),
 dict(id="d02",effort=(9,"Härtester Tag: morgens ca. 7–9 km joggen bis zum Frühstück, dazu ca. 10–11 km zu Fuß über den Chatuchak im Gedränge, durch den Großen Palast in der Mittagssonne mit langer Kleidung, zur Khao San abends gut 300 Stufen auf den Golden Mount und nach dem Essen noch Chinatown. Wenn ihr müde seid: Joggen kürzen, den Golden Mount auslassen oder Chinatown kurz halten."),tab="Sa 02.01.",date="2027-01-02",title="Sa 02.01. · Markt & Palast",intro="Morgens Chatuchak, mittags mit der Blue Line direkt zum Großen Palast, nachmittags Khao San, zum Sonnenuntergang auf den Golden Mount, zum Abendessen ins Methavalai Sorndaeng und danach durch Chinatown.",stations=[
  ("06:30","Joggen zum Benjakitti Park","Optional. Vom Hotel zu Fuß 5,1 km, im Park eine 2-km-Runde um den See mit Kilometermarken und Trinkbrunnen. Danach ca. 2 km weiter zum Frühstück an der Sukhumvit Soi 26.",[("info","Park 4:30–22:00 geöffnet"),("info","Vorher Feinstaub (PM2.5) checken"),("info","Bargeld und Karte für die Bahn zurück mitnehmen")],B),
  ("08:00","Frühstück bei Rung Rueang","Nudelsuppe zum Frühstück wie die Einheimischen, Michelin Bib Gourmand, ca. 60–80 Baht pro Schale. Bestellen: Nudelsuppe mit Schwein, klar oder als Tom Yum. Danach mit BTS und MRT zurück ins Hotel zum Duschen.",[("mich","Michelin Bib Gourmand"),("info","Täglich 8–17 Uhr, nur bar"),("info","Morgens kaum Schlange, ab ca. 11:30 voll"),("meat","Nur Schwein, nichts Vegetarisches")],P["rr"]),
  ("ca. 09:45","Chatuchak Weekend Market","Riesiger Wochenendmarkt mit über 15.000 Ständen. Die MRT Kamphaeng Phet führt direkt hinein.",[("info","Samstag und Sonntag 9–18 Uhr"),("info","Früh hin, ab Mittag heiß und voll"),("info","Bar zahlen, handeln ist normal")],P["jj"]),
  ("12:30","Großer Palast & Wat Phra Kaew","Königspalast mit dem Smaragd-Buddha. Von Kamphaeng Phet fährt die Blue Line direkt bis Sanam Chai.",[("res","Tickets online kaufen, steht auf der Liste"),("info","500 Baht, Ticketverkauf 08:30–15:30, schließt ca. 16:30"),("info","2–3 Stunden einplanen"),("info","Strenge Kleiderordnung: Schultern und Knie bedeckt"),("info","Kurz vorher prüfen, ob wegen Zeremonien geschlossen ist")],P["gp"]),
  ("16:30","Khao San Road","Backpacker-Straße mit Bars und Streetfood. Etwa 20 Minuten zu Fuß vom Palast. Für einen Snack in der Nähe: K. Panich oder Mae Prapha, beide schließen gegen 17:30–18 Uhr.",[],P["ks"]),
  ("ca. 17:30","Golden Mount (Wat Saket)","Künstlicher Hügel mit goldenem Chedi und Rundumblick über die Altstadt, ideal zum Sonnenuntergang. Gut 300 Stufen winden sich gemütlich um den Hügel.",[("info","Täglich 7–19 Uhr, Eintritt 100 Baht, bar"),("info","Sonnenuntergang gegen 18 Uhr"),("info","Mit Aussicht ca. 1–1,5 Std.")],P["gm"]),
  ("19:00","Abendessen: Methavalai Sorndaeng","Klassische Thai-Küche am Demokratiedenkmal, seit über 60 Jahren nach denselben Rezepten. Ca. 500–1.000 Baht pro Person. Günstiger und schneller: Thipsamai, ein paar Minuten vom Golden Mount (siehe Essens-Tipps).",[("res","Für Samstagabend reservieren"),("mich","Im Michelin Guide"),("veg","Eigene Seite mit vegetarischen und veganen Gerichten"),("info","Täglich 10:30–22 Uhr, letzte Bestellung 21:30")],P["meth"]),
  ("ca. 20:30","Chinatown Yaowarat","Streetfood-Meile, am Samstagabend am vollsten. Nach dem Essen zum Bummeln und für einen Nachtisch von den Ständen. Zur MRT Wat Mangkon sind es nur ein paar Minuten, von dort geht es ohne Umsteigen zum Hotel.",[("info","Vom Methavalai ca. 10–15 Min mit Tuk-Tuk oder Bolt")],P["yao"]),
 ],route=([H,B,P["rr"],H,P["jj"],P["gp"],P["ks"],P["gm"],P["meth"],P["yao"],H],[])),
 dict(id="abends",tab="Abends",title="Abends am Hotel",intro="Für die Abende ohne Programm: zwei Nachtmärkte direkt an unserer MRT-Station.",stations=[
  ("","Jodd Fairs Ratchada","Großer Nachtmarkt mit rund 800 Ständen, vor allem Essen.",[("info","Täglich ca. 17–1 Uhr"),("info","3 Minuten vom MRT-Ausgang 4")],P["jodd"]),
  ("","Train Night Market Ratchada","Nachtmarkt hinter der Esplanade, seit März 2026 wieder geöffnet.",[("info","5 Minuten vom MRT-Ausgang 3")],P["train"]),
 ],route=None),
 dict(id="d03",effort=(4,"Reisetag: früh los, 3,5 Std. Bus. Nachmittags ca. 6 km zu Fuß in Hua Hin, u. a. am Strand entlang zum Cicada Market, siehe Teil 2."),tab="So 03.01.",date="2027-01-03",title="So 03.01. · Weiter nach Hua Hin",intro="Mit dem Bus nach Hua Hin. Dort geht es mit Teil 2 weiter.",stations=[
  ("07:45","Bolt zum Südterminal","Busbahnhof Sai Tai Mai im Westen der Stadt. 40–60 Minuten einplanen.",[],P["st"]),
  ("09:00","Bus nach Hua Hin","HPT, Klasse Bus mit Gepäckfach. Ankunft 12:00 am HPT-Büro, das liegt am Nachtmarkt.",[("ok","Gebucht"),("info","Etwa 30 Minuten vorher einchecken")],P["st"]),
  ("12:30","Maven Stylish Hotel Hua Hin","120/99 Petchkasem Rd. Gepäck abgeben, eingecheckt wird meist erst am Nachmittag.",[("ok","Gebucht 03.–05.01.")],P["mav"]),
 ],route=([H,P["st"],P["hpt"],P["mav"]],[],"Vom Amanta über den Bus bis zum Maven in Hua Hin")),
]

SLL = "13.7563,100.5018"
# Koordinaten für die Karte: Ortsquery -> (lat, lon[, "ca."])  drittes Feld = Lage nur ungefähr
C = {H: (13.76550, 100.56771), P["mrt"]: (13.76600, 100.57000), P["yun"]: (13.72048, 100.56698), P["emq"]: (13.73196, 100.56964),
     P["cc"]: (13.76470, 100.49970, "ca."), P["sat"]: (13.71837, 100.51257), P["tt"]: (13.74579, 100.49040), P["gp"]: (13.74935, 100.49186),
     P["wp"]: (13.74635, 100.49274), P["wa"]: (13.74390, 100.48851), P["pkt"]: (13.74250, 100.49660, "ca."), P["sky"]: (13.73897, 100.49850), P["ks"]: (13.75891, 100.49727),
     P["jj"]: (13.80027, 100.55112), P["lum"]: (13.73060, 100.54154), P["yao"]: (13.73784, 100.51286), P["st"]: (13.78040, 100.42305),
     P["hpt"]: (12.57102, 99.95525), P["mav"]: (12.56641, 99.95811), P["samyot"]: (13.74709, 100.50190), P["jodd"]: (13.76817, 100.57092),
     P["train"]: (13.76718, 100.56858), P["ban"]: (13.76223, 100.49401), P["sar"]: (13.73072, 100.57027), P["ben"]: (13.73068, 100.56750), P["sig"]: (13.73255, 100.56696), B: (13.72908, 100.55476)}
OAT = ("oat", "Hafermilch laut Bewertungen")
ASK = ("info", "Hafermilch: vorher fragen")
# (art, name, kurz, hinweise, google-query, koordinaten)   art: cafe / food
food = {
 "d31": [
  ("cafe", "Halo Koffee", "Kleine Rösterei direkt unter der BTS Phrom Phong, ideal für einen schnellen Kaffee statt Frühstück. Zwei Bohnen zur Wahl: schokoladig oder fruchtig.", [("oat", "Hafermilch ohne Aufpreis laut Bewertungen"), ("info", "Mo–Fr 7:30–15:30 Uhr")], "Halo Koffee Phrom Phong Bangkok", (13.73017, 100.56980)),
  ("cafe", "AROON Café", "An der Ecke Sukhumvit Rd / Soi 26, auf dem Weg vom EmQuartier zum Yunomori. Kleines Café mit Bohnen aus aller Welt.", [OAT, ("info", "Vorher in Google prüfen, ob noch offen"), ("info", "Flat White ab ca. 120 Baht")], "AROON cafe 714/6 Sukhumvit Road Bangkok", (13.73000, 100.56820, "ca.")),
  ("cafe", "PAGA Microroastery", "Weißes Labor-Café in der Soi 31, der Röster war zweimal rumänischer Brewers-Cup-Champion. Freddo probieren, ganz ohne Milch geht Espresso Tonic.", [("info", "Täglich 8–17 Uhr"), ("info", "Nur bar"), ASK, ("info", "15 Min zu Fuß von der BTS Phrom Phong")], "PAGA Microroastery Sukhumvit 31 Bangkok", (13.73874, 100.56646)),
  ("food", "Emporium Food Hall", "Food Court oben im Emporium, direkt an der BTS Phrom Phong. Ableger bekannter Garküchen, z. B. Khao Soi von Ong Tong, am Tisch sitzen vor allem Thais. Ein Essen kostet unter 200 Baht. Vegan: Stand Talalaks.", [("veg", "Vegan: Stand Talalaks"), ("info", "Erst an der Kasse eine Food-Karte aufladen"), ("info", "Täglich ca. 10–22 Uhr")], "Emporium Food Hall Bangkok", (13.7300, 100.5695, "ca.")),
  ("food", "Thipsamai", "Falls ihr heute Abend vegetarisch essen wollt: Bangkoks bekannteste Pad-Thai-Adresse mit eigenem vegetarischem Pad Thai, an der Maha Chai Rd beim Golden Mount. Vom Culture Cafe ca. 20–25 Min zu Fuß oder kurz Tuk-Tuk.", [("veg", "Eigenes vegetarisches Pad Thai"), ("info", "Hatte 2018 den Michelin Bib Gourmand"), ("info", "9–24 Uhr, dienstags zu"), ("info", "An Silvester evtl. anders, vorher in Google prüfen")], "Thipsamai Pad Thai Maha Chai Road Bangkok", (13.752763, 100.504824)),
  ("food", "Karim Roti-Mataba", "Altes Thai-muslimisches Lokal am Santichaiprakan-Park, ein paar Minuten vom Culture Cafe. Mataba, Massaman-Curry, Roti mit Banane. Oben mit Klimaanlage.", [("meat", "Vegetarisch nur Roti, z. B. mit Banane"), ("info", "Donnerstags bis ca. 21 Uhr"), ("info", "An Silvester evtl. früher zu, vorher in Google prüfen"), ("info", "Halal")], "Karim Roti Mataba 136 Phra Athit Road Bangkok", (13.76365, 100.49574)),
 ],
 "d01": [
  ("food", "Polo Fried Chicken (Gai Tod Jay Kee)", "Direkt am Lumpini Park: knuspriges Hähnchen unter einem Berg frittiertem Knoblauch, dazu Som Tam und Klebreis. Familienbetrieb in dritter Generation, mittags voller Büroleute.", [("meat", "Fast nur Hähnchen"), ("info", "Täglich ca. 7–21 Uhr"), ("info", "Nur bar"), ("info", "Feiertag: kurz vorher in Google prüfen")], "Polo Fried Chicken Soi Polo Bangkok", (13.73228, 100.54605)),
  ("food", "Baan Phadthai", "Mittag vor dem Boot: Pad Thai als Gourmet-Version in einem alten Ladenhaus an der Charoen Krung Soi 44, ca. 10 Min zu Fuß vom Sathorn Pier.", [("mich", "Im Michelin Guide"), ("veg", "Vegetarisches Pad Thai ca. 160–190 Baht"), ("info", "Ab 11 Uhr offen"), ("info", "Neujahr: Öffnung vorher in Google prüfen")], "Baan Phadthai Charoen Krung 44 Bangkok", (13.7207913, 100.5155046)),
  ("cafe", "Elefin Coffee", "Kleine Rösterei gegenüber vom Wat Pho. Nur Arabica aus Chiang Rai, im Haus geröstet. Mit Klimaanlage, gut für die Pause zwischen den Tempeln.", [ASK, ("info", "Täglich ca. 7–19 Uhr")], "Elefin Coffee Wat Pho Maharaj Road Bangkok", (13.74418, 100.49268)),
  ("food", "Supanniga Eating Room x Roots", "Thai-Hausmannskost nach den Rezepten der Großmutter, auf der Flussterrasse mit Blick auf den Wat Arun. Kaffee kommt von der Rösterei Roots. Gut, wenn ihr vor dem Sonnenuntergang noch mit Blick auf den Wat Arun sitzen wollt.", [("mich", "Im Michelin Guide"), ("veg", "Eigene vegetarische Karte: z. B. Pad Thai mit Tofu 220 Baht, grünes Curry mit Pilzen 250 Baht"), ("info", "Täglich ca. 11–22 Uhr"), ("info", "Zum Sonnenuntergang reservieren")], "Supanniga Eating Room Tha Tien Bangkok", (13.74426, 100.49178)),
  ("food", "K. Panich", "Mango-Klebreis nach einem 80 Jahre alten Familienrezept, dazu Klebreis mit Banane oder Taro. Passt nach dem Wat Pho als Snack to go: ca. 15 Min zu Fuß hin und ca. 15 Min weiter zum Tha Tien Pier, also rund 30 Min Umweg. Dafür den Wat Pho etwas kürzer machen.", [("mich", "Michelin Bib Gourmand"), ("veg", "Vegetarisch"), ("info", "Mo–Sa ca. 7–17:30 Uhr"), ("info", "Neujahr: Öffnung vorher in Google prüfen"), ("info", "Nur bar")], "K. Panich Tanao Road Bangkok", (13.7520907, 100.4983633)),
  ("food", "Thipsamai", "Abendessen nach dem Sky Park: Bangkoks bekannteste Pad-Thai-Adresse mit eigenem vegetarischem Pad Thai, an der Maha Chai Rd. Vom Blumenmarkt ca. 10 Min mit Tuk-Tuk oder Bolt, zu Fuß ca. 20 Min.", [("veg", "Eigenes vegetarisches Pad Thai"), ("info", "Hatte 2018 den Michelin Bib Gourmand"), ("info", "9–24 Uhr, dienstags zu"), ("info", "Neujahr: Öffnung vorher in Google prüfen")], "Thipsamai Pad Thai Maha Chai Road Bangkok", (13.752763, 100.504824)),
  ("food", "Methavalai Sorndaeng", "Falls ihr lieber in Ruhe sitzen wollt: klassische Thai-Küche am Demokratiedenkmal, ca. 10–15 Min mit Bolt vom Sky Park. Steht morgen am 02.01. im Plan, ihr könnt die Tage tauschen.", [("mich", "Im Michelin Guide"), ("veg", "Eigene Seite mit vegetarischen und veganen Gerichten"), ("res", "Freitagabend besser reservieren"), ("info", "Täglich 10:30–22 Uhr")], "Methavalai Sorndaeng Bangkok", (13.75630, 100.50300, "ca.")),
 ],
 "d02": [
  ("food", "Or Tor Kor Market", "Gegenüber vom Chatuchak: Bangkoks feinster Frischmarkt, überdacht und sauber. Mangos, Curry-Pasten, Garküchen. Tipp: Sood Jai Gai Yang Som Tum für Grillhähnchen und Papayasalat.", [("veg", "Viel Obst, auch vegetarische Garküchen"), ("info", "Täglich ab 6 Uhr"), ("info", "MRT Kamphaeng Phet, Ausgang 3")], "Or Tor Kor Market Bangkok", (13.79713, 100.54757)),
  ("food", "Nattaporn Kokos-Eis", "Seit über 70 Jahren Eis aus frischer Kokosmilch statt Sahne. Kokos, Mango und Erdbeere sind ohne Milch. Liegt auf dem Weg vom Palast zur Khao San.", [("veg", "Vegetarisch, Kokos, Mango und Erdbeere sogar vegan"), ("info", "Mo–Sa 9–17 Uhr"), ("info", "Ein paar Sorten mit Milch, nachfragen")], "Nattaporn Ice Cream 94 Phraeng Phuthon Bangkok", (13.75320, 100.49790, "ca.")),
  ("cafe", "KAYY Coffee", "Kleines Café im Viertel um die Khao San, viel gelobt für Kaffee und Matcha.", [("oat", "Hafer-, Soja- und Mandelmilch laut HappyCow"), ("info", "Täglich 8–17 Uhr")], "KAYY Coffee Talat Yot Phra Nakhon Bangkok", (13.75950, 100.49800, "ca.")),
  ("food", "K. Panich", "Mango-Klebreis nach einem 80 Jahre alten Familienrezept, dazu Klebreis mit Banane oder Taro. Kleiner Laden an der Tanao Rd in der Altstadt.", [("mich", "Michelin Bib Gourmand"), ("veg", "Vegetarisch"), ("info", "Mo–Sa ca. 7–17:30 Uhr, So zu"), ("info", "Nur bar")], "K. Panich Tanao Road Bangkok", (13.7520907, 100.4983633)),
  ("food", "Mae Prapha Crispy Pancake", "Knusprige Mini-Pfannkuchen (Khanom Bueang) seit über 50 Jahren, frisch gebacken. An der Phra Sumen Rd, ein paar Schritte von der Khao San.", [("mich", "Michelin Bib Gourmand"), ("veg", "Süße Variante vegetarisch, die herzhafte meist mit Garnelen"), ("info", "Täglich 9–18 Uhr"), ("info", "Nur bar")], "Mae Prapha Crispy Pancake Phra Sumen Road Bangkok", (13.7624586, 100.4976169)),
  ("food", "Thipsamai", "Bangkoks bekannteste Pad-Thai-Adresse, seit 1966 unter diesem Namen, an der Maha Chai Rd ein paar Minuten vom Golden Mount. Günstige Alternative zum Methavalai.", [("veg", "Eigenes vegetarisches Pad Thai"), ("info", "Hatte 2018 den Michelin Bib Gourmand"), ("info", "9–24 Uhr, dienstags zu"), ("info", "Abends oft Schlange")], "Thipsamai Pad Thai Maha Chai Road Bangkok", (13.752763, 100.504824)),
  ("food", "Krua Apsorn (Dinso Rd)", "Die Gründerin hat jahrzehntelang für die Königinmutter gekocht. Krabben-Omelett, gelbes Curry mit Garnelen und Lotus. Voll mit Einheimischen, 10 Minuten von der Khao San.", [("meat", "Vor allem Seafood und Fleisch"), ("info", "Mo–Sa ca. 10:30–20 Uhr"), ("info", "Nur bar"), ("info", "Gegen 17 Uhr hin, dann ist Platz")], "Krua Apsorn 169 Dinso Road Bangkok", (13.75524, 100.50176)),
 ],
 "abends": [
  ("food", "Huai Khwang Nachtmarkt", "Echter Nachbarschaftsmarkt eine MRT-Station weiter. Thai-chinesische Garküchen, Obst, Massagen, bis spät in die Nacht. Lokaler als Jodd Fairs. In der Pracha Rat Bamphen Rd daneben liegt Bangkoks neues Chinatown mit Dumpling-Läden.", [("veg", "Gemischt, auch Obst und Vegetarisches"), ("info", "MRT Huai Khwang")], "Huai Khwang Night Market Bangkok", (13.77765, 100.56849)),
 ],
}
C[P["rr"]] = (13.72845, 100.57067)  # Michelin Guide
C[P["gm"]] = (13.75387, 100.50658)
C[P["meth"]] = (13.75630, 100.50300, "ca.")  # am Demokratiedenkmal

# Hintergrund zu Highlights (Fakten aus Wikipedia und Reiseführern, abgeglichen)
BG = {
 P["ben"]: ("Der Park entstand 1992 zum 60. Geburtstag von Königin Sirikit. Vorher stand hier das Wetteramt. Mit knapp 5 Hektar ist er einer der kleineren Stadtparks.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Benchasiri_Park")]),
 P["lum"]: ("Bangkoks erster öffentlicher Park. 1925 stellte König Rama VI. dafür königliches Land zur Verfügung, ursprünglich für eine große Ausstellung. Benannt nach Lumbini, dem Geburtsort Buddhas in Nepal. Bekannt für die großen Bindenwarane, die am See unterwegs sind.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Lumphini_Park")]),
 P["wp"]: ("Einer der ältesten Tempel Bangkoks, älter als die Hauptstadt selbst. Rama I. ließ ihn neu und größer aufbauen, seine Asche liegt hier. Der liegende Buddha entstand 1832 unter Rama III.: 46 m lang, 15 m hoch, mit Blattgold überzogen, die Fußsohlen mit Perlmutt eingelegt. Wegen seiner vielen Steininschriften, etwa zu Medizin und Massage, gilt Wat Pho als erste öffentliche Universität Thailands und als Geburtsort der Thai-Massage.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Wat_Pho")]),
 P["wa"]: ("Der Tempel der Morgenröte ist nach Aruna benannt, dem indischen Gott der Morgenröte. Den Tempel gab es schon im 17. Jahrhundert. König Taksin soll hier nach dem Fall Ayutthayas im Morgengrauen angelegt haben und nannte ihn Wat Chaeng, Tempel der Morgenröte. Bis 1784/85 stand hier der Smaragd-Buddha, dann brachte Rama I. ihn über den Fluss in den Wat Phra Kaew. Den zentralen Prang begann Rama II., Rama III. vollendete ihn und ließ ihn mit Porzellanscherben verzieren.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Wat_Arun")]),
 P["sky"]: ("In der Mitte der Phra-Pokklao-Brücke liegt eine Trasse, die für die Lavalin-Hochbahn gebaut wurde. Das Projekt wurde 1992 gestoppt, die Trasse lag fast 30 Jahre brach. Im Juni 2020 öffnete hier ein Park: 280 m lang, 8,5 m breit, mit Aufzügen an beiden Enden.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Chao_Phraya_Sky_Park")]),
 P["yao"]: ("Als Rama I. 1782 den Königspalast baute, mussten die chinesischen Händler, die dort lebten, flussabwärts nach Sampheng ziehen: der Anfang von Chinatown. Die rund 1,5 km lange Yaowarat Road ordnete Rama V. 1891 nach mehreren Großbränden an, gebaut wurde sie 1892–1900. Ihr geschwungener Verlauf soll einem Drachen gleichen und gilt als gutes Zeichen fürs Geschäft.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Yaowarat_Road")]),
 P["pkt"]: ("Der Name heißt „Markt an der Kanalmündung“. Unter Rama I. lag hier ein schwimmender Markt, unter Rama V. ein Fischmarkt, später ein Obst- und Gemüsemarkt. Heute ist es Bangkoks wichtigster Blumenmarkt. Am meisten los ist vor Sonnenaufgang, wenn Boote und Lastwagen die Blumen aus den Provinzen bringen.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Pak_Khlong_Talat")]),
 P["rr"]: ("Seit Jahrzehnten eine feste Größe in Phrom Phong und regelmäßig mit dem Michelin Bib Gourmand ausgezeichnet. Die zwei Läden nebeneinander waren einmal ein Familienbetrieb, den ein alter Streit geteilt hat. Beide werden weiter von der Familie geführt.", [("Michelin Guide", "https://guide.michelin.com/en/bangkok-region/bangkok/restaurant/guay-tiew-mu-rung-rueang")]),
 P["gm"]: ("Der Hügel ist künstlich: Rama III. wollte hier einen riesigen Chedi nach dem Vorbild von Ayutthaya bauen, doch er stürzte im weichen Boden ein. Auf dem Schutthügel begann Rama IV. einen kleineren Chedi, fertig wurde er unter Rama V., der eine Buddha-Reliquie darin einsetzen ließ. Die Betonmauern kamen in den 1940ern dazu, damit nichts abrutscht. Bis in die 1960er war der Hügel der höchste Punkt Bangkoks.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Wat_Saket")]),
 P["jj"]: ("Der Markt begann 1942 auf dem Sanam Luang vor dem Königspalast. 1982 zog er hierher, weil der Platz für die 200-Jahr-Feier Bangkoks gebraucht wurde. Heute über 15.000 Stände in 27 Abschnitten und rund 200.000 Besucher an einem Wochenende.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Chatuchak_Weekend_Market")]),
 P["gp"]: ("Rama I. ließ den Palast ab 1782 bauen, als er die Hauptstadt von Thonburi auf die andere Flussseite verlegte. Bis 1925 lebten König und Hof hier, heute dient der Palast für Zeremonien. Im Wat Phra Kaew steht der Smaragd-Buddha, Thailands heiligste Buddhafigur. Trotz des Namens ist er aus grünem Jade-Stein geschnitzt.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Grand_Palace")]),
 P["ks"]: ("Khao San heißt geschälter Reis: Die nur gut 400 m lange Straße war früher ein Reismarkt. Ab den 1980ern vermieteten Familien Zimmer an Rucksackreisende, in den 1990ern wurde sie zum bekanntesten Backpacker-Viertel der Welt, verstärkt durch den Roman und Film The Beach.", [("Wikipedia (en)", "https://en.wikipedia.org/wiki/Khaosan_Road")]),
}

# Etappen: (name, kurz, von, nach, modus, empfehlung, so geht's, optionen[(wie, dauer, preis)])  Preise geschätzt, Bahn für zwei Personen
Z2 = " zu zweit"
LEGS = {
 "d31": [
  ("Flughafen → Hotel", "Taxi", P["air"], H, "d", "grab", "Mit Gepäck nach dem Nachtflug am bequemsten, am Feiertag ist der Berufsverkehr schwächer. Offizielles Taxi auf Ebene 1, Tor 4–7. Zum Taxameter kommen 50 Baht Flughafengebühr und die Maut, bar zahlen. Ist die Taxischlange sehr lang: Airport Rail Link im Untergeschoss bis Makkasan, über den Fußgängersteg zur MRT Phetchaburi, 2 Stationen bis Thailand Cultural Centre, dann 5 Min zu Fuß.",
   [("Taxi", "35–60 Min", "ca. 350–500 Baht mit Gebühr und Maut"), ("Rail Link + MRT", "ca. 60–70 Min", "ca. 110 Baht" + Z2)]),
  ("Hotel → Frühstück", "MRT + BTS", H, P["sar"], "r", "oeffi", "MRT 3 Stationen nach Süden bis Sukhumvit, über den Übergang zur BTS Asok, 1 Station bis Phrom Phong, dann ca. 5 Min zu Fuß in die Soi 37.",
   [("MRT + BTS", "ca. 30–35 Min", "ca. 80 Baht" + Z2), ("Bolt", "20–35 Min", "ca. 100–150 Baht")]),
  ("Frühstück → Benchasiri Park", "zu Fuß", P["sar"], P["ben"], "w", "fuss", "Ca. 5 Min, über die BTS-Station Phrom Phong auf die andere Seite der Sukhumvit Rd."),
  ("Benchasiri Park → EmQuartier", "zu Fuß", P["ben"], P["emq"], "w", "fuss", "Ca. 5 Min, am Emporium vorbei und über die BTS-Brücke."),
  ("EmQuartier → Yunomori", "Bolt oder zu Fuß", P["emq"], P["yun"], "d", "bolt", "Ca. 1,5 km die Soi 26 hinunter. Mittags bei 33 °C und mit fester Reservierung lieber Bolt, spätestens um 12:05 los.",
   [("Bolt", "5–15 Min", "ca. 50–70 Baht"), ("Zu Fuß", "ca. 20 Min", "kostenlos")]),
  ("Yunomori → Signature's", "Bolt oder zu Fuß", P["yun"], P["sig"], "d", "bolt", "Ca. 1,6 km: die Soi 26 hoch zur Sukhumvit Rd, dann ein Stück nach Westen auf die andere Straßenseite.",
   [("Bolt", "5–15 Min", "ca. 50–80 Baht"), ("Zu Fuß", "ca. 20–25 Min", "kostenlos")]),
  ("Signature's → Hotel", "zu Fuß + MRT", P["sig"], H, "r", "oeffi", "Nachmittags ist Rushhour, dazu Silvesterverkehr. Ca. 12 Min zu Fuß die Sukhumvit Rd nach Westen bis Asok, dort direkt in die MRT Sukhumvit, 3 Stationen nach Norden bis Thailand Cultural Centre.",
   [("Zu Fuß + MRT", "ca. 35 Min", "ca. 45 Baht" + Z2), ("Bolt", "30–60 Min im Stau", "ca. 120–200 Baht")]),
  ("Hotel → Culture Cafe", "MRT + Tuk-Tuk", H, P["cc"], "r", "oeffi", "MRT Blue Line ohne Umsteigen 11 Stationen nach Süden bis Sam Yot, von dort 10 Min Tuk-Tuk zur Samsen Rd. Mit dem Auto quer durch die Stadt ist es an Silvester langsam und teuer.",
   [("MRT + Tuk-Tuk", "ca. 45 Min", "ca. 180–230 Baht" + Z2), ("Bolt", "45–75 Min an Silvester", "ca. 250–400 Baht")]),
  ("Culture Cafe → Hotel", "Tuk-Tuk + MRT oder Bolt", P["cc"], H, "r", "beides", "Die MRT fährt an Silvester bis ca. 2 Uhr: Tuk-Tuk zur MRT Sam Yot, dann 11 Stationen bis Thailand Cultural Centre. Später oder zu müde: Bolt direkt, in der Silvesternacht mit Aufpreis und Wartezeit.",
   [("Tuk-Tuk + MRT", "ca. 50 Min", "ca. 180–230 Baht" + Z2), ("Bolt", "ca. 30 Min plus Wartezeit", "ca. 250–450 Baht mit Aufpreis")]),
 ],
 "d01": [
  ("Hotel → Lumpini Park", "MRT", H, P["lum"], "r", "oeffi", "MRT Blue Line ohne Umsteigen 6 Stationen nach Süden bis Lumphini. Polo Fried Chicken liegt 5 Min vom Park in der Soi Polo.",
   [("MRT", "ca. 20 Min mit Fußweg", "ca. 60 Baht" + Z2), ("Bolt", "15–20 Min", "ca. 100–140 Baht")]),
  ("Lumpini → Sathorn Pier", "Bolt oder MRT + BTS", P["lum"], P["sat"], "d", "beides", "Am Neujahrstag ist wenig Verkehr, mit Bolt ohne Umsteigen. Mit der Bahn: MRT 1 Station bis Si Lom, BTS Sala Daeng 4 Stationen Richtung Bang Wa bis Saphan Taksin, Ausgang 2 zum Pier.",
   [("Bolt", "ca. 15 Min", "ca. 80–120 Baht"), ("MRT + BTS", "ca. 25 Min", "ca. 95 Baht" + Z2), ("Zu Fuß über die Silom Rd", "ca. 50 Min, ca. 4 km", "kostenlos, mittags heiß")]),
  ("Sathorn Pier → Tha Tien", "Boot, gelbe Flagge", P["sat"], P["tt"], "r", "boot", "Am Wochenende und an Feiertagen fährt keine orange Flagge. Dann die gelbe Flagge nehmen: gleiche Strecke mit weniger Stopps, hält aber an Tha Tien (N8). Ticket bar am Schalter im Sathorn Pier kaufen oder an Bord beim Kassierer zahlen, Kleingeld bereithalten. Den Takt am Feiertag veröffentlicht niemand verlässlich, also etwas Wartezeit einplanen. Alternative: Tourist-Boot mit blauer Flagge, ca. alle 30 Min. Es hält nicht mehr an Tha Tien, aber direkt am Wat Arun und an Tha Maharaj.",
   [("Boot, gelbe Flagge", "ca. 20 Min Fahrt", "46 Baht" + Z2), ("Tourist-Boot, blaue Flagge", "ca. 30 Min bis Wat Arun", "80 Baht" + Z2 + ", Tagespass 150 Baht p. P.")]),
  ("Tha Tien → Wat Pho", "zu Fuß", P["tt"], P["wp"], "w", "fuss", "Ca. 5 Min zu Fuß vom Pier zum Eingang."),
  ("Wat Pho → Wat Arun", "Fähre ab Tha Tien", P["wp"], P["wa"], "r", "boot", "Zurück zum Tha Tien Pier und mit der Querfähre über den Fluss. Fährt alle paar Minuten, wenige Baht bar, ca. 5 Min."),
  ("Wat Arun → Blumenmarkt", "Fähre + zu Fuß", P["wa"], P["pkt"], "w", "boot", "Querfähre zurück nach Tha Tien, spätestens gegen 17:30 (fährt laut vorsichtigster Quelle bis ca. 18 Uhr). Dann ca. 15 Min zu Fuß die Maha Rat Rd nach Süden.",
   [("Fähre + zu Fuß", "ca. 25 Min", "5 Baht pro Person"), ("Fähre + Tuk-Tuk", "ca. 15 Min", "5 Baht p. P. + ca. 60–100 Baht")]),
  ("Blumenmarkt → Sky Park", "zu Fuß", P["pkt"], P["sky"], "w", "fuss", "Wenige Minuten, Aufgang an der Phra-Pokklao-Brücke, auch mit Aufzug."),
  ("Sky Park → Jodd Fairs", "zu Fuß + MRT oder Boot + MRT", P["sky"], P["jodd"], "r", "oeffi", "Ca. 10 Min zu Fuß vom Blumenmarkt zur MRT Sanam Chai, dann Blue Line ohne Umsteigen 12 Stationen bis Thailand Cultural Centre, Ausgang 4. Oder ab Pier Saphan Phut (N6) mit der gelben Flagge einen Halt: flussaufwärts bis Rajinee (N7), ein paar Minuten zur MRT Sanam Chai, oder flussabwärts bis Ratchawong (N5), ca. 12–15 Min zur MRT Wat Mangkon (10 Stationen).",
   [("Zu Fuß + MRT", "ca. 45 Min", "ca. 85 Baht" + Z2), ("Boot + MRT", "ca. 45–55 Min", "ca. 46 Baht Boot + ca. 80 Baht MRT" + Z2), ("Bolt", "ca. 30–40 Min", "ca. 170–250 Baht")]),
  ("Jodd Fairs → Hotel", "zu Fuß", P["jodd"], H, "w", "fuss", "Ca. 5–10 Min zu Fuß über die Ratchadaphisek Rd."),
 ],
 "d02": [
  ("Hotel → Benjakitti", "Laufen", H, B, "w", "fuss", "Laufen, 5,1 km über Ratchadaphisek Rd und Asok Montri. Details im Tab Joggen."),
  ("Benjakitti → Rung Rueang", "Laufen oder gehen", B, P["rr"], "w", "fuss", "Ca. 2–2,5 km nach Osten bis zur Sukhumvit Soi 26, der Laden liegt im vorderen Teil der Soi. Rung Rueang öffnet um 8 Uhr: Wer früh dran ist, dreht vorher noch eine Seerunde."),
  ("Rung Rueang → Hotel", "BTS + MRT", P["rr"], H, "r", "oeffi", "Ca. 7 Min zu Fuß zur BTS Phrom Phong, eine Station bis Asok, dort zur MRT Sukhumvit und 3 Stationen bis Thailand Cultural Centre. Samstags früh ist es ruhig.",
   [("BTS + MRT", "ca. 30 Min mit Fußwegen", "ca. 95 Baht" + Z2), ("Bolt", "ca. 20 Min", "ca. 100–150 Baht")]),
  ("Hotel → Chatuchak", "MRT", H, P["jj"], "r", "oeffi", "MRT Blue Line ohne Umsteigen 7 Stationen nach Norden bis Kamphaeng Phet. Ausgang 2 führt in den Markt, Ausgang 3 zum Or Tor Kor. Rund um den Markt staut es samstags.",
   [("MRT", "ca. 20 Min", "ca. 60 Baht" + Z2), ("Bolt", "20–40 Min, samstags Stau", "ca. 100–150 Baht")]),
  ("Chatuchak → Großer Palast", "MRT direkt bis Sanam Chai", P["jj"], P["gp"], "r", "oeffi", "Ab Kamphaeng Phet ohne Umsteigen bis Sanam Chai, Bahnsteig Richtung Bang Sue nehmen (13 Stationen). In die andere Richtung kommt man auch an, aber erst nach 19 Stationen. Ab Sanam Chai 15 Min zu Fuß am Wat Pho entlang, bei Mittagshitze lieber kurz Tuk-Tuk.",
   [("MRT + kurz Tuk-Tuk", "ca. 45 Min", "ca. 90 Baht" + Z2 + " plus ca. 60–100 Baht Tuk-Tuk"), ("Bolt", "35–60 Min", "ca. 180–260 Baht")]),
  ("Großer Palast → Khao San", "zu Fuß oder Tuk-Tuk", P["gp"], P["ks"], "w", "fuss", "Über den Sanam Luang. Mit Abstecher zum Kokos-Eis und zum Krua Apsorn eher 30 Min. Beim Tuk-Tuk den Preis vorher ausmachen.",
   [("Zu Fuß", "ca. 20 Min", "kostenlos"), ("Tuk-Tuk", "ca. 10 Min", "ca. 100–150 Baht")]),
  ("Khao San → Golden Mount", "zu Fuß", P["ks"], P["gm"], "w", "fuss", "Ca. 1,5 km, gut 20 Min: die Ratchadamnoen Klang Rd entlang am Demokratiedenkmal vorbei nach Osten, über den Kanal zum Eingang an der Boriphat Rd.",
   [("Zu Fuß", "gut 20 Min", "kostenlos"), ("Tuk-Tuk", "ca. 10 Min", "ca. 60–100 Baht, vorher aushandeln")]),
  ("Golden Mount → Methavalai", "zu Fuß", P["gm"], P["meth"], "w", "fuss", "Ca. 1 km zurück Richtung Demokratiedenkmal, gut 12 Min. Abends angenehm kühl."),
  ("Methavalai → Chinatown", "Tuk-Tuk oder Bolt", P["meth"], P["yao"], "d", "bolt", "Ca. 2,5 km nach Südosten. Nach dem Essen am bequemsten mit Tuk-Tuk (Preis vorher ausmachen) oder Bolt. Mit der Bahn: ca. 15 Min zu Fuß zur MRT Sam Yot, 1 Station bis Wat Mangkon.",
   [("Tuk-Tuk oder Bolt", "ca. 10–15 Min", "ca. 80–150 Baht"), ("Zu Fuß + MRT", "ca. 25 Min", "ca. 40 Baht" + Z2), ("Zu Fuß", "ca. 35 Min", "kostenlos")]),
  ("Chinatown → Hotel", "MRT oder Bolt", P["yao"], H, "r", "beides", "MRT Wat Mangkon, Blue Line ohne Umsteigen 10 Stationen bis Thailand Cultural Centre. Nach 22 Uhr geht auch Bolt gut. Zum Einsteigen eine Seitenstraße wählen, auf der Yaowarat selbst steht man im Stau.",
   [("MRT", "ca. 35 Min mit Fußweg", "ca. 75 Baht" + Z2), ("Bolt, nach 22 Uhr", "ca. 25 Min", "ca. 150–200 Baht")]),
 ],
 "d03": [
  ("Hotel → Südterminal", "Bolt", H, P["st"], "d", "bolt", "Öffis nicht empfohlen: Am Terminal hält keine Bahn, mit Gepäck umständlich. Bolt oder Grab am Vorabend vorbestellen.",
   [("Bolt", "40–60 Min", "ca. 250–350 Baht")]),
  ("HPT-Büro Hua Hin → Maven", "zu Fuß oder Tuk-Tuk", P["hpt"], P["mav"], "d", "fussgrab", "Nur ca. 700 m. Mit Gepäck lieber Tuk-Tuk oder ein Auto per App.",
   [("Zu Fuß", "ca. 10 Min", "kostenlos"), ("Tuk-Tuk, Bolt oder Grab", "ca. 5 Min", "ca. 60–100 Baht")]),
 ],
}
# Etappen stehen nur in LEGS (die Tage tragen dort eine leere Liste)
for d in days:
    if d["id"] in LEGS:
        r = d["route"]
        d["route"] = (r[0], LEGS[d["id"]]) + tuple(r[2:])
for d in days:
    d["food"] = food.get(d["id"], [])
jg = gdir([H, B], "walking"); ja = adir([H, B], "w")
run = f'''<section id="run" class="day"><h2>Joggen</h2><p class="intro">Vom Hotel zu Fuß in den Benjakitti Park, ganz ohne MRT.</p>
<div class="route"><div class="row"><div class="tx"><b>Hotel → Benjakitti Park, 5,1 km</b><span>Über Ratchadaphisek Rd und Asok Montri (Soi Sukhumvit 21)</span></div>{btns(jg, ja)}</div></div>
<ul class="st"><li><span class="t">Am 02.01. mit Frühstück: vom Park ca. 2 km weiter zu Rung Rueang (Sukhumvit Soi 26, ab 8 Uhr), zusammen ca. 7–9 km. Zurück mit BTS und MRT.</span></li>
<li><span class="t">Hin, eine Seerunde (2 km) und zurück sind rund 12 km. Länger geht es über den Verbindungsweg am Nordende bis in den Lumpini Park.</span></li>
<li><span class="t">Echte Nebenstraßen gibt es kaum. Die Strecke läuft an einer großen Achse mit breiten Gehwegen, drei große Kreuzungen (Rama 9, Phetchaburi, Asok). Früh um 6 Uhr ist es ruhig.</span></li>
<li><span class="t">Vorher Luftqualität checken, z. B. in der App IQAir. Bei Orange oder Rot kürzer laufen oder ins Hotel-Gym.</span></li></ul></section>'''
todosec = '<section id="todo" class="day"><h2>Reservierungen</h2><p class="intro">Was gebucht ist und was noch reserviert werden muss, für die ganze Reise.</p><p><a class="big" href="reservierungen.html">Zur Reservierungsliste →</a></p></section>'
TIP = '<p class="tip"><b>Öffis in Bangkok</b>Bahn, wenn es direkt geht oder Rushhour ist (ca. 7–9:30 und 16:30–19:30 Uhr). Bolt, wenn keine Bahn in der Nähe ist, spät abends und an Feiertagen. Bolt ist meist günstiger als Grab, findet aber öfter keinen Fahrer: Dann Grab oder ein Taxi mit Taxameter („meter, please“). Uber gibt es in Thailand nicht. Preise auf der Seite sind Schätzungen, die Bahn für zwei Personen. Pro Person kostet die MRT 17–43 Baht, die BTS ab 17 Baht. MRT (blaue Linie): Visa oder Mastercard kontaktlos ans Drehkreuz halten, jede Person mit eigener Karte. BTS (Skytrain): Ticket am Automaten, Kleingeld bereithalten.</p>' + '<p class="tip"><b>Hafermilch auf Thai</b>„nom oat“ (นมโอ๊ต) sagen oder zeigen. In alten Kaffeehäusern gibt es nur Kondensmilch, dort Americano oder kafae dam (schwarz) bestellen. Thai-Tee und Thai-Eiskaffee kommen fast immer mit Milch.</p>'
out = page(dict(bg=BG, title="Thailand Teil 1 – Bangkok",
    search="Tagesplan einer Bangkok-Reise mit Tabs pro Tag: Stationen mit Kurzinfos und Hinweisen, Karte mit nummerierten Orten, Cafés und Lokalen, Gesamtrouten und Etappen, jeweils mit Knöpfen für Google Maps und Apple Maps. Dazu eine Laufstrecke zum Park. Sieht aus wie ein Reise-Spickzettel fürs Handy.",
    desc="Tagesplan Bangkok 31.12.–03.01. mit Orten, Karten, Cafés, Restaurants, Routen und Hinweisen.",
    nav="bk", part="Teil 1 von unserer Thailand-Reise", h1="Bangkok",
    sub="31.12.2026 bis 03.01.2027 · Jeder Ort und jede Etappe öffnet direkt in Google Maps oder Apple Maps.",
    sll=SLL, hotel=H, days=days, C=C, tip=TIP + VEG_TIP, extra=run + todosec,
    extra_tabs=[("run", "Joggen"), ("todo", "Reservierungen")],
    footer='<a class="big" href="hua-hin.html">Weiter mit Teil 2: Hua Hin →</a>'))
open("../bangkok.html", "w").write(out)
print("bangkok.html", len(out))
