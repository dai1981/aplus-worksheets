# -*- coding: utf-8 -*-
"""Germany, Klasse 5 to 13: drawings that other countries use too, with German names, and German curves.  new name = drawing | title / part = name ~ what it does"""
import copy, importlib
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ in der Luft", "solar eclipse": "Sonnenfinsternis", "lunar eclipse": "Mondfinsternis"}
T = """de-tierzelle = animalcell-lo | Eine Tierzelle
 cyto = Zellplasma ~ füllt die Zelle aus, hier laufen viele Vorgänge ab
 mem = Zellmembran ~ begrenzt die Zelle und regelt den Stoffaustausch
 nuc = Zellkern ~ enthält die Erbinformation und steuert die Zelle
de-pflanzenzelle = plantcell-lo | Eine Pflanzenzelle
 wall = Zellwand ~ gibt der Zelle eine feste Form
 cyto = Zellplasma ~ füllt den Raum zwischen Membran und Vakuole
 mem = Zellmembran ~ liegt innen an der Zellwand an
 vac = Vakuole ~ ist mit Zellsaft gefüllt
 nuc = Zellkern ~ enthält die Erbinformation
 chl = Chloroplasten ~ betreiben Fotosynthese
de-tierzelle2 = animalcell | Tierzelle im Elektronenmikroskop
 cyto = Zellplasma ~ ist der Raum, in dem die Organellen liegen
 mem = Zellmembran ~ besteht aus einer Doppelschicht von Lipiden
 nuc = Zellkern ~ enthält die DNA
 mit = Mitochondrien ~ gewinnen Energie durch Zellatmung
 rib = Ribosomen ~ bauen Proteine
de-mikroskop = ca-scope | Das Lichtmikroskop
 arm = Stativ ~ ist der Griff zum Tragen
 eye = Okular ~ ist die Linse, durch die du schaust
 obj = Objektive ~ sind Linsen dicht über dem Präparat
 foc = Triebrad ~ stellt das Bild scharf
 sta = Objekttisch ~ hält den Objektträger
 lig = Lampe ~ beleuchtet das Präparat von unten
de-bakterium = bacteria | Eine Bakterienzelle
 flag = Geißel ~ treibt das Bakterium voran
 wall = Zellwand ~ gibt Form und Schutz
 mem = Zellmembran ~ regelt, was hinein- und hinausgelangt
 dna = ringförmige DNA ~ liegt frei im Zellplasma, ohne Zellkern
 plas = Plasmid ~ ist ein kleiner zusätzlicher DNA-Ring
 rib = Ribosomen ~ bauen Proteine
de-nervenzelle = neuron | Eine Nervenzelle
 den = Dendriten ~ nehmen Signale von anderen Zellen auf
 ax = Axon ~ leitet das Signal weiter
 my = Myelinscheide ~ isoliert das Axon und macht die Leitung schneller
 body = Zellkörper ~ enthält den Zellkern
 end = Endknöpfchen ~ geben das Signal an die nächste Zelle weiter
de-blatt = leaf | Ein Laubblatt im Querschnitt
 cut = Kutikula ~ ist eine Wachsschicht gegen Verdunstung
 up = obere Epidermis ~ ist die durchsichtige Abschlussschicht
 pal = Palisadengewebe ~ enthält die meisten Chloroplasten
 sp = Schwammgewebe ~ hat große Zwischenräume für die Gase
 vein = Leitbündel ~ bringt Wasser und holt Zucker ab
 gu = Schließzellen ~ öffnen und schließen den Spalt
 st = Spaltöffnung ~ lässt Kohlenstoffdioxid hinein
de-kohlenstoff = carbon | Der Kohlenstoffkreislauf
 tree = Fotosynthese ~ holt Kohlenstoffdioxid aus der Luft
 cow = Zellatmung ~ gibt Kohlenstoffdioxid aus dem Tier ab
 fac = Verbrennung ~ setzt gespeicherten Kohlenstoff schnell frei
 sea = Ozean ~ nimmt Kohlenstoffdioxid auf und gibt es ab
 dec = Destruenten ~ zersetzen tote Lebewesen
 coal = fossile Brennstoffe ~ speichern Kohlenstoff seit Millionen Jahren
de-schaltzeichen = symbols | Schaltzeichen
 cell = Zelle ~ hat einen langen und einen kurzen Strich
 batt = Batterie ~ besteht aus mehreren Zellen
 lamp = Lampe ~ ist ein Kreis mit Kreuz
 so = offener Schalter ~ unterbricht den Stromkreis
 motor = Motor ~ wandelt elektrische Energie in Bewegung um
 buz = Summer ~ macht ein Geräusch
de-schaltzeichen2 = symbols2 | Schaltzeichen für Messungen
 res = Widerstand ~ begrenzt den Strom
 am = Strommesser ~ wird in Reihe geschaltet
 vm = Spannungsmesser ~ wird parallel geschaltet
 vr = regelbarer Widerstand ~ lässt sich verändern
 ldr = LDR ~ ändert seinen Widerstand mit dem Licht
 di = Diode ~ lässt den Strom nur in eine Richtung durch
de-atom = atom | Das Kern-Hülle-Modell
 shell = Atomhülle ~ ist fast leer, hier bewegen sich die Elektronen
 nuc = Atomkern ~ enthält fast die ganze Masse
 pro = Protonen ~ sind positiv geladen
 neu = Neutronen ~ haben keine Ladung
 ele = Elektronen ~ sind negativ geladen
de-welle = wave | Eine Welle
 cr = Wellenberg ~ ist der höchste Punkt
 tr = Wellental ~ ist der tiefste Punkt
 am = Amplitude ~ ist die größte Auslenkung aus der Mitte
 wl = Wellenlänge ~ reicht von Berg zu Berg
de-mitose = ca-mitosis | Vier Phasen der Mitose
 pro = Prophase ~ die Chromosomen werden kurz und dick sichtbar
 met = Metaphase ~ die Chromosomen liegen in der Mitte nebeneinander
 ana = Anaphase ~ die Chromatiden werden zu den Polen gezogen
 tel = Telophase ~ zwei neue Zellkerne entstehen
de-galvani = ca-galv | Eine galvanische Zelle aus Zink und Kupfer
 zns = Zinksalz-Lösung ~ nimmt neue Zink-Ionen auf
 cus = Kupfersalz-Lösung ~ gibt Kupfer-Ionen ab
 an = Zink-Elektrode ~ gibt Elektronen ab, hier wird oxidiert
 cat = Kupfer-Elektrode ~ hier werden Kupfer-Ionen reduziert
 sb = Salzbrücke ~ gleicht die Ladungen durch Ionen aus
 wir = Draht ~ leitet die Elektronen
de-energiezelle = ca-energy | Mitochondrium und Chloroplast
 mout = äußere Membran ~ umhüllt das Mitochondrium
 min = innere Membran ~ ist gefaltet, hier sitzt die Atmungskette
 mat = Matrix ~ hier läuft der Citratzyklus ab
 cout = Chloroplastenhülle ~ umgibt den Chloroplasten
 str = Stroma ~ hier läuft der Calvin-Zyklus ab
 gra = Thylakoide ~ hier läuft die Lichtreaktion ab
de-niere = ca-nephron | Ein Nephron der Niere
 glo = Glomerulus ~ ist ein Knäuel aus Kapillaren, hier wird gefiltert
 bow = Bowman-Kapsel ~ fängt den Primärharn auf
 pct = proximaler Tubulus ~ holt Glucose und Wasser zurück
 loh = Henle-Schleife ~ baut ein Salzgefälle auf
 dct = distaler Tubulus ~ regelt Salze und pH-Wert
 col = Sammelrohr ~ hier wirkt das Hormon ADH
de-windrad = ie-turbine | Im Inneren einer Windkraftanlage
 blade = Rotorblätter ~ fangen die Bewegungsenergie des Windes ein
 hub = Nabe ~ verbindet die Rotorblätter
 gear = Getriebe ~ macht aus langsamer Drehung eine schnelle
 shaft = Welle ~ überträgt die Drehung
 gen = Generator ~ wandelt Bewegung in elektrische Energie um
 tow = Turm ~ hält den Rotor hoch im Wind
 cab = Erdkabel ~ bringt den Strom zum Netz
de-pumpspeicher = ie-hydro | Ein Pumpspeicherkraftwerk
 up = Oberbecken ~ speichert Lageenergie
 tun = Druckleitung ~ führt das Wasser nach unten
 tur = Pumpturbine ~ wird vom Wasser gedreht oder pumpt es hinauf
 gen = Generator ~ wandelt Bewegung in elektrische Energie um
 low = Unterbecken ~ sammelt das Wasser unten
 line = Hochspannungsleitung ~ transportiert die Energie mit wenig Verlust
de-linse = sg-lens | Bildentstehung an der Sammellinse
 ax = optische Achse ~ geht gerade durch die Mitte der Linse
 obj = Gegenstand ~ steht außerhalb der Brennweite
 lens = Sammellinse ~ bricht das Licht zur Achse hin
 ray = Parallelstrahl ~ geht nach der Linse durch den Brennpunkt
 f = Brennpunkt F ~ hier treffen sich parallele Strahlen
 img = Bild ~ steht auf dem Kopf und ist reell
de-zotte = sg-villus | Eine Darmzotte im Dünndarm
 epi = dünne Wand ~ ist nur eine Zellschicht dick
 mic = Mikrovilli ~ vergrößern die Oberfläche noch einmal
 cap = Blutkapillaren ~ nehmen Traubenzucker und Aminosäuren auf
 lac = Lymphgefäß ~ nimmt die Fette auf
de-motor = sg-motor | Ein einfacher Gleichstrommotor
 n = Nordpol ~ gehört zum festen Magneten und ist rot
 s = Südpol ~ gehört zum festen Magneten und ist blau
 coil = Leiterschleife ~ dreht sich im Magnetfeld
 com = Kommutator ~ polt den Strom nach jeder halben Drehung um
 br = Schleifkontakte ~ bringen den Strom auf den Kommutator
 bat = Batterie ~ liefert die Spannung
de-trafo = sg-trans | Ein Transformator im Ladegerät
 core = Eisenkern ~ führt das Magnetfeld zur zweiten Spule
 pri = Primärspule ~ liegt an 230 V Wechselspannung
 sec = Sekundärspule ~ hat hier weniger Windungen
 in = Eingang ~ kommt aus der Steckdose
 load = Gerät ~ braucht nur eine kleine Spannung
de-destillation = sg-distil | Destillation von Salzwasser
 flask = Destillierkolben ~ enthält das siedende Gemisch
 ther = Thermometer ~ misst die Temperatur des Dampfes
 cond = Kühler ~ macht aus Dampf wieder Flüssigkeit
 rec = Vorlage ~ fängt das Destillat auf
 heat = Gasbrenner ~ erhitzt das Gemisch
de-chroma = sg-chroma | Papierchromatografie von Filzstiften
 paper = Filterpapier ~ saugt die Flüssigkeit nach oben
 solv = Laufmittel ~ löst die Farbstoffe und nimmt sie mit
 start = Startlinie ~ wird mit Bleistift gezeichnet
 front = Laufmittelfront ~ zeigt, wie weit die Flüssigkeit kam
 one = Reinstoff ~ bleibt ein einziger Fleck
 mix = Farbgemisch ~ trennt sich in mehrere Flecken
de-erdoel = sg-frac | Fraktionierte Destillation von Erdöl
 gas = Gase ~ steigen ganz nach oben, zum Beispiel Propan
 pet = Benzin ~ siedet schon bei niedriger Temperatur
 ker = Kerosin ~ treibt Flugzeuge an
 die = Diesel und Heizöl ~ kondensieren in der Mitte
 lub = Schmieröl ~ besteht aus langen Molekülen
 bit = Bitumen ~ bleibt unten und wird für Straßen gebraucht
 cru = heißes Rohöl ~ kommt vom Ofen in den Turm
de-gebaermutter = sg-plac | Das Kind in der Gebärmutter
 ute = Gebärmutter ~ ist ein dehnbarer Muskel
 sac = Fruchtblase ~ umhüllt das Kind
 flu = Fruchtwasser ~ schützt vor Stößen
 pla = Plazenta ~ tauscht Stoffe zwischen Mutter und Kind aus
 cord = Nabelschnur ~ verbindet Kind und Plazenta
 bab = Fetus ~ wächst etwa neun Monate heran
de-weiblich = sg-female | Weibliche Geschlechtsorgane von vorn
 duct = Eileiter ~ bringt die Eizelle zur Gebärmutter
 ov = Eierstock ~ lässt jeden Monat eine Eizelle reifen
 ut = Gebärmutter ~ hier wächst ein Kind heran
 cer = Gebärmutterhals ~ ist der enge untere Teil
 vag = Scheide ~ verbindet die inneren Organe nach außen
de-kapillare = sg-vessel | Blutgefäße
 art = Arterie ~ führt Blut vom Herzen weg
 cap = Kapillaren ~ sind so dünn, dass Stoffe hindurchgehen
 vein = Vene ~ führt Blut zum Herzen hin
 cell = Körperzellen ~ verbrauchen Sauerstoff
 dif = Stoffaustausch ~ Sauerstoff hinaus, Kohlenstoffdioxid hinein
de-elektromagnet = in-emag | Ein Elektromagnet
 nail = Eisennagel ~ ist der Kern und verstärkt das Magnetfeld
 coil = Spule ~ ist isolierter Draht in vielen Windungen
 clip = Büroklammern ~ werden angezogen, solange Strom fließt
 bat = Batterie ~ treibt den Strom an
 sw = Schalter ~ macht den Magneten an und aus
de-finsternis = in-eclipse | Zwei Arten von Finsternis
 sun = Sonne ~ ist die Lichtquelle
 m1 = Neumond ~ steht zwischen Sonne und Erde
 um = Schatten des Mondes ~ trifft nur einen kleinen Teil der Erde
 e = Erde ~ wirft einen langen Schatten in den Weltraum
 m2 = Vollmond ~ wandert durch den Schatten der Erde
de-chloroplast = in-chloro | Ein Chloroplast
 env = Doppelmembran ~ umhüllt den Chloroplasten
 str = Stroma ~ hier wird Kohlenstoffdioxid fixiert
 lam = Stromathylakoid ~ verbindet die Stapel
 gra = Granum ~ ist ein Stapel aus Thylakoiden
 sta = Stärkekorn ~ speichert vorübergehend Zucker
 dna = eigene DNA ~ ist ein Hinweis auf die Endosymbiontentheorie
de-antikoerper = in-antib | Ein Antikörper
 hvy = schwere Kette ~ ist die lange Kette, es gibt zwei davon
 lgt = leichte Kette ~ ist die kurze Kette außen
 bind = Bindungsstelle ~ passt nur zu einem bestimmten Antigen
 ss = Disulfidbrücke ~ hält die Ketten zusammen
 ag = Antigen ~ sitzt auf der Oberfläche des Erregers
de-operon = in-lacop | Das lac-Operon von E. coli
 i = Regulatorgen ~ enthält den Bauplan für den Repressor
 p = Promotor ~ hier bindet die RNA-Polymerase
 o = Operator ~ hier bindet der Repressor
 rep = Repressor ~ blockiert das Ablesen, solange keine Lactose da ist
 z = lacZ ~ codiert das Enzym, das Lactose spaltet
 y = lacY ~ codiert das Transportprotein für Lactose
 a = lacA ~ codiert eine Transacetylase
de-doppelspalt = in-ydse | Interferenz am Doppelspalt
 src = Einzelspalt ~ macht das Licht kohärent
 two = Doppelspalt ~ erzeugt zwei Elementarwellen
 wav = überlagerte Wellen ~ verstärken und schwächen sich
 scr = Schirm ~ zeigt das Streifenmuster
 br = Maximum ~ der Gangunterschied ist ein Vielfaches der Wellenlänge
 dk = Minimum ~ Wellenberg trifft auf Wellental
de-rutherford = nz-foil | Rutherfords Streuversuch
 src = radioaktive Quelle ~ sendet Alphateilchen aus
 foil = Goldfolie ~ ist nur wenige tausend Atome dick
 st = gerade Bahnen ~ zeigen, dass das Atom fast leer ist
 small = leicht abgelenkte Bahnen ~ kommen nahe an einem Kern vorbei
 back = zurückgestreute Teilchen ~ treffen fast genau auf einen Kern
 scr = Leuchtschirm ~ blitzt auf, wo ein Teilchen auftrifft
de-treibhaus = ca-green | Der Treibhauseffekt
 gas = Treibhausgase ~ sind zum Beispiel Kohlenstoffdioxid und Wasserdampf
 land = Erdoberfläche ~ wird vom Sonnenlicht erwärmt
 ice = Eis und Schnee ~ werfen viel Sonnenlicht zurück
 sun = Sonnenlicht ~ geht fast ungehindert durch die Luft
 ir = Wärmestrahlung ~ wird vom warmen Boden abgegeben
 back = Gegenstrahlung ~ schickt Wärme zum Boden zurück
 out = Strahlung ins All ~ lässt Wärme entweichen
de-boden = ca-soil | Ein Schnitt durch den Boden
 lit = Laubstreu ~ besteht aus frischen, abgefallenen Blättern
 top = Oberboden ~ ist dunkel und enthält viel Humus
 worm = Regenwurm ~ lockert und mischt die Erde
 sub = Unterboden ~ ist heller und fester
 par = verwittertes Gestein ~ besteht aus Brocken
 bed = festes Gestein ~ liegt ganz unten
de-kraftwerk = za-power | Vom Kohlekraftwerk zur Steckdose
 coal = Kohle ~ enthält chemische Energie
 boil = Dampfkessel ~ macht aus Wasser heißen Dampf
 turb = Turbine ~ wird vom Dampf gedreht
 gen = Generator ~ erzeugt die Spannung durch Induktion
 pyl = Hochspannungsmast ~ trägt die Leitungen übers Land
 tow = Kühlturm ~ gibt Abwärme an die Luft ab
de-hebebuehne = ca-lift | Eine hydraulische Hebebühne
 fl = Hydraulikflüssigkeit ~ gibt den Druck überallhin gleich weiter
 sp = kleiner Kolben ~ wird mit wenig Kraft weit gedrückt
 fo = kleine Kraft ~ erzeugt den Druck
 bp = großer Kolben ~ übt eine große Kraft aus
 car = Auto ~ wird ein kleines Stück gehoben
de-kraftmesser = sg-spring | Ein Federkraftmesser
 spr = Feder ~ wird durch die Kraft länger
 ptr = Zeiger ~ zeigt den Messwert an
 sca = Skala ~ ist in Newton eingeteilt
 hook = Haken ~ hier hängt man die Last ein
 load = Last ~ zieht mit ihrer Gewichtskraft
de-verkupfern = sg-cellz | Verkupfern durch Elektrolyse
 sol = Kupfersulfat-Lösung ~ ist der Elektrolyt
 an = Kupfer-Anode ~ löst sich langsam auf
 cat = Löffel als Kathode ~ wird mit Kupfer überzogen
 bat = Gleichspannungsquelle ~ treibt die Reaktion an
 ion = Kupfer-Ionen ~ wandern zum Minuspol
de-harn = sg-urin | Das Harnsystem
 ven = Nierenvene ~ bringt gereinigtes Blut zurück
 art = Nierenarterie ~ bringt Blut mit Harnstoff
 kid = Niere ~ filtert das Blut
 ure = Harnleiter ~ führt den Urin zur Blase
 bla = Harnblase ~ sammelt den Urin
 uret = Harnröhre ~ führt den Urin nach außen
de-biogas = in-biogas | Eine Biogasanlage
 mix = Zulauf ~ hier kommen Gülle und Pflanzenreste hinein
 tank = Fermenter ~ hier vergären Bakterien ohne Sauerstoff
 dome = Gasspeicher ~ sammelt das Biogas
 gas = Gasleitung ~ führt das Gas zum Motor
 out = Gärrest ~ dient als Dünger
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    parts = [a for a in p[3] if a[0] in p[4] or a[1]]; miss = [a[0] for a in parts if a[0] not in p[4]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
import pics_sci
C = """heating | Zeit → | Temperatur | Eis wird gleichmäßig erwärmt. Zieh die Kugel dorthin, wo das Eis <b>schmilzt</b>. ~ Beim Schmelzen bleibt die Temperatur bei 0 °C. Die Energie löst die Teilchen von ihren festen Plätzen. | Eis wird gleichmäßig erwärmt. Zieh die Kugel dorthin, wo das Wasser <b>siedet</b>. ~ Beim Sieden bleibt die Temperatur bei 100 °C. Die Energie trennt die Teilchen voneinander. | Eis wird gleichmäßig erwärmt. Zieh die Kugel dorthin, wo <b>nur flüssiges Wasser</b> da ist und wärmer wird. ~ Zwischen Schmelzen und Sieden steigt die Temperatur gleichmäßig.
cooling | Zeit → | Temperatur | Flüssiges Wachs kühlt ab. Zieh die Kugel dorthin, wo es <b>erstarrt</b>. ~ Beim Erstarren bleibt die Temperatur gleich, weil die Teilchen Energie abgeben. | Flüssiges Wachs kühlt ab. Zieh die Kugel dorthin, wo <b>alles fest</b> ist. ~ Nach dem waagerechten Stück ist alles fest und wird nur noch kälter.
logistic | Zeit → | Zahl der Tiere | Zieh die Kugel dorthin, wo die Population <b>am schnellsten wächst</b>. ~ In der Mitte ist die Kurve am steilsten: viele Tiere pflanzen sich fort, und es gibt noch genug Futter. | Zieh die Kugel dorthin, wo die <b>Umweltkapazität</b> erreicht ist. ~ Die Kurve ist flach: Es werden etwa so viele geboren, wie sterben.
exo | Reaktionsverlauf → | Energie | Zieh die Kugel zu den <b>Edukten</b> (Ausgangsstoffen). ~ Die Edukte stehen links am Anfang. | Zieh die Kugel dorthin, wo die <b>Aktivierungsenergie</b> aufgebracht ist. ~ Der Anstieg von den Edukten bis zum Gipfel ist die Aktivierungsenergie. | Zieh die Kugel zu den <b>Produkten</b>. ~ Die Produkte liegen tiefer als die Edukte: Energie wurde frei. Die Reaktion ist exotherm.
endo | Reaktionsverlauf → | Energie | Zieh die Kugel zu den <b>Produkten</b>. ~ Die Produkte liegen höher als die Edukte: Energie wurde aufgenommen. Die Reaktion ist endotherm. | Zieh die Kugel auf den <b>Gipfel</b> des Energieberges. ~ Der Anstieg von den Edukten bis zum Gipfel ist die Aktivierungsenergie.
enzyme | Temperatur (°C) | Aktivität des Enzyms | Zieh die Kugel zum <b>Temperaturoptimum</b> dieses menschlichen Enzyms. ~ Nahe der Körpertemperatur arbeitet das Enzym am schnellsten. | Zieh die Kugel dorthin, wo das Enzym <b>denaturiert</b> ist. ~ Bei großer Hitze ändert das aktive Zentrum seine Form. Das Substrat passt nicht mehr. | Zieh die Kugel dorthin, wo das Enzym langsam arbeitet, weil es <b>kalt</b> ist. ~ Bei Kälte treffen sich die Teilchen seltener. Das Enzym ist nicht zerstört.
lightrate | Lichtstärke → | Fotosyntheserate | Zieh die Kugel dorthin, wo das <b>Licht</b> der begrenzende Faktor ist. ~ Hier bringt mehr Licht noch mehr Fotosynthese. | Zieh die Kugel dorthin, wo <b>etwas anderes als Licht</b> begrenzt. ~ Mehr Licht hilft nicht mehr. Jetzt fehlen Kohlenstoffdioxid oder Wärme.
predprey | Zeit → | Zahl der Tiere | Blau: Beute. Rot: Räuber. Zieh die Kugel auf der blauen Kurve dorthin, wo es <b>am meisten Beutetiere</b> gibt. ~ Kurz danach erreicht auch die rote Kurve ihr Maximum. | Blau: Beute. Rot: Räuber. Zieh die Kugel auf der blauen Kurve dorthin, wo es <b>am wenigsten Beutetiere</b> gibt. ~ Bald danach finden auch die Räuber zu wenig Nahrung.
equil | Zeit → | Konzentration | Blau: Edukt. Rot: Produkt. Zieh die Kugel dorthin, wo das <b>Gleichgewicht</b> erreicht ist. ~ Beide Kurven sind waagerecht: Hin- und Rückreaktion sind gleich schnell. | Blau: Edukt. Rot: Produkt. Zieh die Kugel dorthin, wo die <b>Hinreaktion am schnellsten</b> ist. ~ Am Anfang ist am meisten Edukt da, die Kurve ist am steilsten.
rate | Zeit → | Gasvolumen | Zieh die Kugel dorthin, wo die Reaktion <b>am schnellsten</b> ist. ~ Am Anfang ist die Kurve am steilsten, weil noch viele Teilchen da sind. | Zieh die Kugel dorthin, wo die Reaktion <b>beendet</b> ist. ~ Die Kurve ist waagerecht: Ein Edukt ist verbraucht.
terminal | Zeit → | Geschwindigkeit | Eine Fallschirmspringerin springt ab. Zieh die Kugel dorthin, wo sie zum ersten Mal mit <b>konstanter Geschwindigkeit</b> fällt. ~ Der Luftwiderstand ist so groß geworden wie die Gewichtskraft. | Eine Fallschirmspringerin springt ab. Zieh die Kugel dorthin, wo sich der <b>Fallschirm öffnet</b>. ~ Die Geschwindigkeit nimmt plötzlich ab, weil der Luftwiderstand stark steigt.
action | Zeit (ms) | Spannung (mV) | Zieh die Kugel zum <b>Ruhepotenzial</b>. ~ Innen liegt die Spannung bei etwa −70 mV. | Zieh die Kugel dorthin, wo Natrium-Ionen <b>einströmen</b> (Depolarisation). ~ Die Natriumkanäle sind offen, die Spannung steigt steil an. | Zieh die Kugel dorthin, wo Kalium-Ionen <b>ausströmen</b> (Repolarisation). ~ Die Kaliumkanäle öffnen sich, die Spannung sinkt wieder.
glucose | Zeit → | Blutzucker | Jemand isst eine Mahlzeit. Zieh die Kugel dorthin, wo <b>am meisten Insulin</b> gebraucht wird. ~ Nach dem Essen ist der Blutzucker am höchsten. Insulin senkt ihn. | Jemand isst eine Mahlzeit. Zieh die Kugel dorthin, wo der <b>Normalwert wieder erreicht</b> ist. ~ Die negative Rückkopplung bringt den Wert zurück.
keeling | Jahr | CO₂ in der Luft (ppm) | Zieh die Kugel dorthin, wo zum ersten Mal etwa <b>400 ppm</b> erreicht wurden. ~ Auf dem Mauna Loa wurden um 2014/2015 etwa 400 ppm gemessen. | Zieh die Kugel dorthin, wo es etwa <b>350 ppm</b> waren. ~ Das war Ende der 1980er-Jahre. 1960 waren es etwa 317 ppm.
bind | Zahl der Nukleonen → | Bindungsenergie pro Nukleon | Zieh die Kugel zu den <b>stabilsten</b> Kernen. ~ Das Maximum liegt in der Nähe von Eisen. | Zieh die Kugel zu den Kernen, die durch <b>Fusion</b> Energie abgeben. ~ Sehr leichte Kerne rücken beim Verschmelzen auf der steilen Kurve nach oben. | Zieh die Kugel zu den Kernen, die durch <b>Spaltung</b> Energie abgeben. ~ Sehr schwere Kerne rücken beim Zerfall in mittelschwere nach oben.
titr | Volumen der Natronlauge → | pH-Wert | Salzsäure wird mit Natronlauge titriert. Zieh die Kugel zum <b>Äquivalenzpunkt</b>. ~ In der Mitte des steilen Stücks ist alle Säure neutralisiert. Der pH-Wert ist 7. | Salzsäure wird mit Natronlauge titriert. Zieh die Kugel dorthin, wo noch <b>viel Säure übrig</b> ist. ~ Vor dem steilen Stück ist die Säure im Überschuss."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["de-" + n] = c
