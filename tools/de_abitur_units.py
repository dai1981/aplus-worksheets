# -*- coding: utf-8 -*-
"""Units of the Abitur for de_abitur.py: U(slug, dom, title, short, kb, ks, std, what, src).
src: [(kind, grade, slug)]  kind m = gen_de_mathe_k9/k10 (grade int), o = de_ober (grade None),
s = de_sci ("klasse-11"), d = de_deu ("klasse-11"), e = en_de_kN (grade int)."""


def U(slug, dom, title, short, kb, ks, std, what, src):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src)


def m(k, *slugs):
    return [("m", k, s) for s in slugs]


def o(*slugs):
    return [("o", None, s) for s in slugs]


def s(k, *slugs):
    return [("s", "klasse-%d" % k, x) for x in slugs]


def d(k, *slugs):
    return [("d", "klasse-%d" % k, x) for x in slugs]


def x(w, *names):
    return [("x", w, n) for n in names]


def e(k, *slugs):
    return [("e", k, x) for x in slugs]


AN, GEO, ST, GR = "Analysis", "Analytische Geometrie und lineare Algebra", "Stochastik", "Grundlagen (hilfsmittelfreier Teil)"

MATHEMATIK = [
    U("terme-potenzen-und-gleichungen", GR, "Terme, Potenzen, Wurzeln und Gleichungen", "Terme und Gleichungen",
      "Erst umformen, dann rechnen – ohne Taschenrechner.",
      "Potenz- und Wurzelgesetze, binomische Formeln, quadratische Gleichungen und Logarithmen im hilfsmittelfreien Teil.",
      "Die Schülerinnen und Schüler formen Terme mit Potenzen, Wurzeln und Logarithmen um und lösen Gleichungen ohne Hilfsmittel.",
      "Potenzgesetze, Wurzeln, quadratische Gleichungen, Logarithmen",
      m(9, "potenzgesetze", "rechnen-mit-wurzeln", "quadratische-gleichungen") + m(10, "logarithmus")),
    U("funktionen-und-ihre-eigenschaften", AN, "Funktionen und ihre Eigenschaften", "Funktionen",
      "Am Funktionsterm erkennst du den Verlauf des Graphen.",
      "Quadratische Funktionen, Potenz- und Polynomfunktionen, gebrochenrationale Funktionen: Symmetrie, Nullstellen, Verhalten im Unendlichen, Asymptoten.",
      "Die Schülerinnen und Schüler beschreiben Funktionen und ihre Graphen mit Symmetrie, Nullstellen, Globalverlauf, Polstellen und Asymptoten.",
      "Scheitelpunktform, Potenzfunktionen, Polynomfunktionen, Asymptoten",
      m(9, "quadratische-funktionen", "scheitelpunktform-und-normalform") + m(10, "potenzfunktionen", "polynomfunktionen")
      + o("gebrochenrationale-funktionen-und-asymptoten")),
    U("exponentialfunktionen-und-wachstum", AN, "Exponentialfunktionen und Wachstum", "Exponentialfunktionen",
      "Exponentielles Wachstum: in gleichen Zeiten gleicher Faktor.",
      "Exponentialfunktionen, Wachstums- und Zerfallsprozesse, Verdopplungs- und Halbwertszeit, Exponentialgleichungen mit Logarithmus.",
      "Die Schülerinnen und Schüler modellieren Wachstums- und Zerfallsprozesse mit Exponentialfunktionen und lösen Exponentialgleichungen.",
      "Wachstumsfaktor, Halbwertszeit, Exponentialgleichungen",
      m(10, "exponentialfunktionen", "exponentielles-wachstum-und-zerfall", "logarithmus")),
    U("trigonometrische-funktionen", AN, "Trigonometrische Funktionen", "Sinus und Kosinus",
      "Amplitude, Periode und Verschiebung lesen.",
      "Bogenmaß, Einheitskreis, Sinus- und Kosinusfunktion mit Amplitude und Periode, Sinus- und Kosinussatz.",
      "Die Schülerinnen und Schüler nutzen das Bogenmaß und den Einheitskreis und beschreiben Sinus- und Kosinusfunktionen mit ihren Parametern.",
      "Bogenmaß, Einheitskreis, Amplitude und Periode",
      m(10, "bogenmass-und-kreisausschnitt", "trigonometrie-am-einheitskreis", "sinus-und-kosinusfunktion", "sinussatz-und-kosinussatz")),
    U("ableitung-und-ableitungsregeln", AN, "Ableitung und Ableitungsregeln", "Ableitungen",
      "Die Ableitung ist die Steigung der Tangente.",
      "Änderungsrate, Tangente, Potenz-, Summen-, Produkt-, Quotienten- und Kettenregel.",
      "Die Schülerinnen und Schüler deuten die Ableitung als lokale Änderungsrate und leiten Funktionen mit den Ableitungsregeln ab.",
      "Tangentensteigung, Tangentengleichung, Produkt- und Kettenregel",
      o("ableitung-und-tangente", "ableitungsregeln")),
    U("kurvendiskussion-und-extremwertaufgaben", AN, "Kurvendiskussion und Extremwertaufgaben", "Kurvendiskussion",
      "f′(x) = 0 und Vorzeichenwechsel: Extremstelle.",
      "Nullstellen, Symmetrie, Monotonie, Extrem- und Wendepunkte sowie Optimierungsprobleme mit Nebenbedingung.",
      "Die Schülerinnen und Schüler untersuchen Funktionen mit Ableitungen und lösen Extremwertaufgaben.",
      "Extrempunkte, Wendepunkte, Monotonie, Optimierung",
      o("kurvendiskussion", "extremwertaufgaben")),
    U("integralrechnung", AN, "Integralrechnung", "Integralrechnung",
      "Fläche = Stammfunktion oben minus unten.",
      "Stammfunktionen, bestimmtes Integral mit dem Hauptsatz, Flächen zwischen Graph und x-Achse, rekonstruierter Bestand.",
      "Die Schülerinnen und Schüler bestimmen Stammfunktionen und berechnen bestimmte Integrale als Fläche und Bestand.",
      "Stammfunktion, Hauptsatz, Flächeninhalt",
      o("stammfunktionen", "bestimmtes-integral-und-flaechen")),
    U("folgen-reihen-und-grenzwerte", AN, "Folgen, Reihen und Grenzwerte", "Folgen und Reihen",
      "Arithmetisch: plus d. Geometrisch: mal q.",
      "Arithmetische und geometrische Folgen, Partialsummen, Summenzeichen und Grenzwerte geometrischer Reihen.",
      "Die Schülerinnen und Schüler beschreiben Folgen explizit und rekursiv und berechnen Partialsummen und Grenzwerte.",
      "explizite und rekursive Folgen, Partialsummen, Grenzwerte",
      o("arithmetische-und-geometrische-folgen", "reihen-und-grenzwerte")),
    U("vektoren-und-skalarprodukt", GEO, "Vektoren und Skalarprodukt", "Vektoren",
      "Skalarprodukt 0: die Vektoren sind orthogonal.",
      "Rechnen mit Vektoren im Raum, Betrag, Mittelpunkt, Linearkombination, Skalarprodukt und Winkel.",
      "Die Schülerinnen und Schüler rechnen mit Vektoren, bestimmen Längen und Winkel und prüfen Orthogonalität.",
      "Vektoren, Betrag, Skalarprodukt, Winkel",
      o("vektoren", "skalarprodukt-und-winkel")),
    U("geraden-ebenen-und-gleichungssysteme", GEO, "Geraden, Ebenen und Gleichungssysteme", "Geraden und Ebenen",
      "Lage prüfen: gleichsetzen und das Gleichungssystem lösen.",
      "Geraden- und Ebenengleichungen, Lagebeziehungen, Abstände und lineare Gleichungssysteme mit dem Gauß-Verfahren.",
      "Die Schülerinnen und Schüler beschreiben Geraden und Ebenen, untersuchen Lagebeziehungen und lösen lineare Gleichungssysteme.",
      "Parameterform, Koordinatenform, Lagebeziehungen, Gauß-Verfahren",
      o("geraden-und-ebenen-im-raum", "gleichungssysteme-mit-drei-unbekannten")),
    U("wahrscheinlichkeit-und-kombinatorik", ST, "Wahrscheinlichkeit und Kombinatorik", "Wahrscheinlichkeit",
      "Pfadregeln: entlang multiplizieren, dann addieren.",
      "Abzählen mit Fakultät und Binomialkoeffizient, Baumdiagramme, Vierfeldertafeln, bedingte Wahrscheinlichkeit und Erwartungswert.",
      "Die Schülerinnen und Schüler berechnen Wahrscheinlichkeiten mit Baumdiagramm und Vierfeldertafel, auch bedingte, und bestimmen Erwartungswerte.",
      "Kombinatorik, Pfadregeln, bedingte Wahrscheinlichkeit, Erwartungswert",
      o("kombinatorik", "bedingte-wahrscheinlichkeit") + m(9, "vierfeldertafeln") + m(10, "erwartungswert")),
    U("binomialverteilung-und-statistik", ST, "Binomialverteilung und Statistik", "Binomialverteilung",
      "P(X = k) = (n über k) · p^k · (1 − p)^(n − k)",
      "Bernoulli-Ketten, Binomialverteilung, Erwartungswert und Standardabweichung, Lage- und Streumaße.",
      "Die Schülerinnen und Schüler nutzen die Binomialverteilung in Sachzusammenhängen und beschreiben Daten mit Kennzahlen.",
      "Binomialverteilung, Erwartungswert, Standardabweichung, Quartile",
      o("binomialverteilung", "statistische-kennzahlen")),
]

LIT, SACH, SPR, SCHR = "Literarische Texte", "Pragmatische Texte und Rhetorik", "Sprache und Sprachreflexion", "Schreiben und Operatoren"

DEUTSCH = [
    U("literatur-epochen-lyrik-und-drama", LIT, "Literatur: Epochen, Lyrik und Drama", "Epochen, Lyrik und Drama",
      "Form, Inhalt und Epoche immer zusammen deuten.",
      "Literarische Epochen vom Barock bis nach 1945, Metrum, Reim und Stilmittel, Aufbau des Dramas, Gedichte im Epochenvergleich.",
      "Die Schülerinnen und Schüler ordnen literarische Texte Epochen zu und analysieren Gedichte und Dramenszenen mit Fachbegriffen.",
      "Epochenmerkmale, Autorinnen und Autoren, Metrum, Reimschema, Stilmittel, Dramenaufbau",
      d(9, "epochen-barock-bis-klassik", "drama-grundbegriffe") + d(10, "epochen-romantik-bis-nachkriegszeit", "lyrik-analysieren")
      + d(11, "aufklaerung-sturm-und-drang-und-klassik", "dramen-analysieren") + d(12, "romantik-realismus-und-moderne", "gedichte-im-epochenvergleich")
      + d(13, "literatur-nach-1945") + x(40, "d_werke", "d_reim")),
    U("epik-sachtexte-und-rhetorik", SACH, "Erzähltexte, Sachtexte und Rhetorik", "Epik, Sachtexte, Rhetorik",
      "Wer spricht mit welchem Ziel zu wem?",
      "Erzählperspektive und Zeitgestaltung, Sachtext- und Argumentationsanalyse, Kommunikationsmodelle, Gesprächs- und Redeanalyse.",
      "Die Schülerinnen und Schüler analysieren Erzähltexte, pragmatische Texte, Gespräche und Reden.",
      "Erzählperspektive, Argumenttypen, Kommunikationsmodelle, rhetorische Mittel",
      d(10, "sachtexte-analysieren", "kommunikationsmodelle", "rhetorik-und-reden") + d(11, "erzaehltexte-analysieren", "argumentation-analysieren")
      + d(12, "gespraeche-analysieren") + d(13, "rhetorik-im-abitur") + x(30, "d_satz")),
    U("sprache-und-sprachreflexion", SPR, "Sprache und Sprachreflexion", "Sprachreflexion",
      "Sprache verändert sich und prägt das Denken.",
      "Sprachvarietäten, Sprachwandel und Sprachkritik, Spracherwerb, Sprache und Denken, Sprache in Medien und Gesellschaft.",
      "Die Schülerinnen und Schüler reflektieren Sprachvarietäten, Sprachwandel, Spracherwerb und den Zusammenhang von Sprache, Denken und Gesellschaft.",
      "Varietäten, Sprachwandel, Spracherwerb, Sapir-Whorf",
      d(9, "sprachvarietaeten") + d(10, "sprachwandel") + d(11, "sprache-denken-und-wirklichkeit")
      + d(12, "spracherwerb", "sprachwandel-und-sprachkritik") + d(13, "sprache-medien-und-gesellschaft") + x(30, "d_konjunktiv")
      + x(30, "d_varietaet", "d_wandel", "d_erwerb", "d_komm", "d_sprachaussage", "d_komm2")),
    U("operatoren-und-schreiben-im-abitur", SCHR, "Operatoren und Schreiben im Abitur", "Operatoren und Schreiben",
      "Der Operator sagt dir, was du tun sollst.",
      "Operatoren, Interpretation und Erörterung, Zitieren und Textbelege, Kommasetzung.",
      "Die Schülerinnen und Schüler verstehen Operatoren, belegen Aussagen mit Zitaten und schreiben normgerecht.",
      "Operatoren, Interpretation, Erörterung, Zitieren, Kommasetzung",
      d(13, "operatoren-im-abitur", "interpretieren-und-eroertern") + d(9, "zitieren-und-textbelege", "kommasetzung-im-ueberblick")
      + x(30, "d_satz", "d_konjunktiv")),
]

EG, EW, EL, EK = "Grammatik", "Wortschatz", "Leseverstehen", "Sprachmittlung und Schreiben"

ENGLISCH = [
    U("zeitformen-und-bedingungssaetze", EG, "Zeitformen und Bedingungssätze", "Zeiten und if-Sätze",
      "Signalwörter und Bedingungen bestimmen die Zeitform.",
      "Alle Zeitformen, Future Perfect und Future Progressive, if-Sätze Typ 1 bis 3, gemischte Bedingungssätze, I wish und If only.",
      "Die Schülerinnen und Schüler verwenden Zeitformen und Bedingungssätze sicher und situationsangemessen.",
      "tenses, conditionals, mixed conditionals, I wish",
      e(9, "if-saetze-typ-3") + e(10, "zeitformen-im-ueberblick", "bedingungssaetze-im-ueberblick", "i-wish-und-if-only")
      + e(11, "future-perfect-und-future-progressive", "gemischte-bedingungssaetze", "it-s-time-would-rather-und-had-better")
      + e(13, "zeitformen-und-bedingungssaetze-im-abitur")),
    U("passiv-und-indirekte-rede", EG, "Passiv und indirekte Rede", "Passiv und indirekte Rede",
      "Indirekte Rede: oft eine Zeitform zurück (backshift).",
      "Passiv in allen Zeitformen, Passiv mit Berichtsverben, indirekte Rede, Fragen und Aufforderungen, Berichtsverben.",
      "Die Schülerinnen und Schüler bilden das Passiv und geben Aussagen, Fragen und Aufforderungen in indirekter Rede wieder.",
      "passive, reported speech, reporting verbs",
      e(9, "passiv-in-allen-zeitformen", "indirekte-fragen-und-aufforderungen") + e(11, "berichtsverben-und-indirekte-rede")
      + e(12, "passiv-mit-berichtsverben") + e(13, "indirekte-rede-und-passiv-im-abitur")),
    U("satzbau-und-stil", EG, "Satzbau und Stil", "Satzbau und Stil",
      "Inversion und cleft sentences betonen.",
      "Partizipialkonstruktionen, Inversion, cleft sentences, Modalverben in der Vergangenheit, Satzbau und Stil.",
      "Die Schülerinnen und Schüler verwenden komplexe Satzstrukturen und stilistische Mittel zur Hervorhebung.",
      "participle clauses, inversion, cleft sentences, modal perfect",
      e(9, "partizipialkonstruktionen") + e(10, "modalverben-in-der-vergangenheit") + e(12, "inversion", "hervorhebung-mit-cleft-sentences")
      + e(13, "satzbau-und-stil")),
    U("wortschatz-fuer-das-abitur", EW, "Wortschatz für das Abitur", "Wortschatz",
      "Wörter in Kollokationen und Themenfeldern lernen.",
      "Phrasal verbs, Wortbildung, Kollokationen und Themenwortschatz: Arbeit, Technik, Globalisierung, Wirtschaft.",
      "Die Schülerinnen und Schüler verfügen über einen differenzierten Wortschatz zu Abiturthemen.",
      "phrasal verbs, word formation, collocations, topic vocabulary",
      e(9, "phrasal-verbs", "wortbildung", "wortschatz-arbeit-und-gesellschaft") + e(10, "kollokationen-und-phrasal-verbs", "wortschatz-technik-und-gesellschaft")
      + e(11, "wortschatz-globalisierung-und-migration") + e(12, "wortschatz-wirtschaft-und-arbeitswelt") + e(13, "wortschatz-fuer-das-abitur")),
    U("leseverstehen", EL, "Leseverstehen", "Leseverstehen",
      "Erst die Frage lesen, dann im Text die Belegstelle suchen.",
      "Sachtexte, Berichte und anspruchsvolle Texte global und im Detail verstehen.",
      "Die Schülerinnen und Schüler verstehen anspruchsvolle authentische Texte global, selektiv und im Detail.",
      "Hauptaussage, Details, Schlussfolgerungen",
      e(9, "leseverstehen") + e(10, "leseverstehen") + e(12, "leseverstehen-anspruchsvolle-texte")),
    U("sprachmittlung-und-schreiben", EK, "Sprachmittlung und Schreiben", "Sprachmittlung",
      "Sinngemäß wiedergeben, nicht Wort für Wort.",
      "Verbindungswörter, formelle Briefe und E-Mails, Sprachmittlung, Textproduktion und typische Fehler.",
      "Die Schülerinnen und Schüler mitteln Inhalte adressatengerecht und schreiben zusammenhängende Texte.",
      "linking words, formal letters, mediation, typical mistakes",
      e(7, "gespraeche-weg-telefon-einladungen") + e(8, "sprachmittlung", "falsche-freunde") + e(9, "verbindungswoerter", "formelle-briefe-und-e-mails") + e(10, "sprachmittlung-und-formelle-sprache", "typische-fehler")
      + e(11, "verbindungswoerter-in-der-eroerterung") + e(12, "sprachmittlung-und-formelle-texte")
      + e(13, "typische-fehler-im-abitur", "sprachmittlung-und-textproduktion-im-abitur")),
]

BIOLOGIE = [
    U("zellbiologie-und-stoffwechsel", "Struktur und Funktion", "Zellbiologie, Enzyme und Stoffwechsel", "Zellen und Stoffwechsel",
      "Fotosynthese baut auf, Zellatmung baut ab.",
      "Zellaufbau, Biomembranen und Transport, Enzyme und Enzymkinetik, Zellatmung, Gärung, Lichtreaktion und Calvin-Zyklus.",
      "Die Schülerinnen und Schüler erklären Struktur und Funktion von Zellen und Enzymen sowie Zellatmung und Fotosynthese als Stoff- und Energieumwandlung.",
      "Zellorganellen, Membrantransport, Enzymkinetik, Zellatmung, Fotosynthese",
      s(7, "fotosynthese-und-zellatmung") + s(8, "vom-einzeller-zum-vielzeller") + s(10, "stoffwechsel-und-enzyme")
      + s(11, "zellbiologie-und-biomembranen", "enzyme-und-enzymkinetik", "zellatmung-und-energiestoffwechsel")
      + s(13, "fotosynthese-lichtreaktion-und-calvin-zyklus") + x(40, "b_zelle")),
    U("genetik", "Information und Kommunikation", "Genetik und Gentechnik", "Genetik",
      "DNA → mRNA → Protein.",
      "DNA und Zellteilung, Mendel, Proteinbiosynthese, Genregulation, molekulargenetische Methoden, Humangenetik und Gentechnik.",
      "Die Schülerinnen und Schüler erklären die Speicherung und Weitergabe genetischer Information und bewerten gentechnische Verfahren.",
      "Proteinbiosynthese, Genregulation, PCR, Stammbaumanalyse, Mendel",
      s(9, "genetik-dna-und-zellteilung", "vererbung-und-mendel") + s(10, "gentechnik-und-biotechnologie")
      + s(12, "proteinbiosynthese-und-genregulation", "molekulargenetische-methoden", "humangenetik-und-stammbaumanalyse")
      + x(30, "b_dna", "b_mutation") + x(20, "b_mendel")),
    U("neurobiologie-hormone-und-immunsystem", "Information und Kommunikation", "Neurobiologie, Hormone und Immunsystem", "Neurobiologie",
      "Aktionspotenzial: Alles-oder-nichts.",
      "Nervenzelle, Ruhe- und Aktionspotenzial, Synapsen, Sinnesorgane, Hormone und Regelkreise, Immunsystem.",
      "Die Schülerinnen und Schüler erklären Erregungsleitung, synaptische Übertragung, hormonelle Regelung und Immunreaktionen.",
      "Aktionspotenzial, Synapse, Regelkreis, Immunantwort",
      s(8, "sinnesorgane", "nervensystem-und-gehirn", "infektionen-und-immunsystem") + s(9, "hormone-und-regelung")
      + s(12, "neurobiologie-und-synapsen") + x(35, "b_neuro")
      + x(30, "b_nerv", "b_synapse", "b_hormon", "b_regel", "b_immun", "b_blut", "b_ablauf")),
    U("oekologie-und-evolution", "System und Entwicklung", "Ökologie und Evolution", "Ökologie und Evolution",
      "Energie fließt, Stoffe kreisen; Selektion passt an.",
      "Umweltfaktoren, Populationen, Energiefluss und Stoffkreisläufe, nachhaltige Nutzung, Evolutionsfaktoren und Artbildung.",
      "Die Schülerinnen und Schüler beschreiben Wechselwirkungen in Ökosystemen und erklären Angepasstheit und Artbildung mit Evolutionsfaktoren.",
      "Toleranzkurven, Populationswachstum, Kohlenstoffkreislauf, Selektion, Isolation",
      s(7, "oekosystem-wald", "oekosystem-see", "wirbellose-tiere") + s(9, "oekologie-und-stoffkreislaeufe") + s(10, "evolution")
      + s(11, "oekologie-populationen-und-umweltfaktoren")
      + s(13, "energiefluss-und-stoffkreislaeufe", "oekosysteme-und-nachhaltigkeit", "evolutionstheorie-und-artbildung") + x(35, "b_population")),
]

CHEMIE = [
    U("bindung-kinetik-und-gleichgewicht", "Struktur und chemisches Gleichgewicht", "Bindung, Reaktionsgeschwindigkeit und Gleichgewicht", "Bindung und Gleichgewicht",
      "Aus der Struktur folgen die Eigenschaften.",
      "Atombau und Periodensystem, Bindungsarten, zwischenmolekulare Kräfte, Reaktionsgeschwindigkeit, Katalyse und chemisches Gleichgewicht.",
      "Die Schülerinnen und Schüler erklären Stoffeigenschaften mit Bindungen und beschreiben Reaktionsgeschwindigkeit und chemisches Gleichgewicht.",
      "Bindungsarten, Wasserstoffbrücken, Katalysator, Massenwirkungsgesetz, Le Chatelier",
      s(8, "atombau-und-periodensystem", "salze-und-ionenbindung") + s(9, "molekuele-und-elektronenpaarbindung")
      + s(11, "molekuelstruktur-und-zwischenmolekulare-kraefte", "reaktionsgeschwindigkeit", "chemisches-gleichgewicht") + s(7, "chemische-reaktionen")
      + x(40, "c_gleichgewicht") + x(25, "c_stoffmenge")),
    U("saeuren-basen-und-redox", "Donator-Akzeptor-Konzept", "Säuren, Basen, Redoxreaktionen und Elektrochemie", "Säure-Base und Redox",
      "Protonen bei Säure-Base, Elektronen bei Redox.",
      "Brønsted-Konzept, pH-Wert, Titration und Puffer, Oxidationszahlen, galvanische Zellen, Batterien und Elektrolyse.",
      "Die Schülerinnen und Schüler beschreiben Säure-Base- und Redoxreaktionen mit dem Donator-Akzeptor-Konzept und berechnen pH-Werte.",
      "pH-Wert, Titration, Puffer, Oxidationszahl, galvanische Zelle, Elektrolyse",
      s(8, "metalle-und-redoxreaktionen") + s(9, "saeuren-und-laugen", "neutralisation-und-stoffmenge")
      + s(12, "saeure-base-gleichgewichte-und-ph-wert", "titration-und-puffer", "redoxreaktionen-und-elektrochemie", "batterien-akkus-und-elektrolyse")
      + x(40, "c_ph", "c_elektro")),
    U("organische-chemie", "Stoff-Teilchen-Beziehungen", "Organische Chemie, Kunststoffe und Naturstoffe", "Organische Chemie",
      "Die funktionelle Gruppe bestimmt die Stoffklasse.",
      "Kohlenwasserstoffe, Alkohole und Carbonsäuren, Isomerie, Reaktionsmechanismen, Aromaten, Kunststoffe und Naturstoffe.",
      "Die Schülerinnen und Schüler ordnen organische Stoffe Stoffklassen zu, beschreiben Reaktionsmechanismen und den Aufbau von Kunststoffen und Naturstoffen.",
      "Alkane, Alkohole, Isomerie, Substitution, Polymerisation, Kohlenhydrate, Proteine",
      s(10, "kohlenwasserstoffe", "alkohole-und-carbonsaeuren", "kunststoffe") + s(11, "funktionelle-gruppen-und-isomerie")
      + s(13, "organische-reaktionsmechanismen", "aromaten-und-farbstoffe", "kunststoffe-und-polymerisation", "naturstoffe-kohlenhydrate-fette-und-proteine") + x(35, "c_organik")),
]

PHYSIK = [
    U("mechanik-schwingungen-und-wellen", "Mechanik, Schwingungen und Wellen", "Mechanik, Schwingungen und Wellen", "Mechanik und Wellen",
      "F = m · a: Kraft ändert die Bewegung.",
      "Bewegungen und Würfe, Newtonsche Gesetze, Energie und Impuls, Kreisbewegung und Gravitation, Schwingungen, Wellen und Interferenz.",
      "Die Schülerinnen und Schüler beschreiben Bewegungen, Schwingungen und Wellen und nutzen Kräfte sowie Energie- und Impulserhaltung.",
      "Würfe, Newtonsche Gesetze, Impulserhaltung, Zentripetalkraft, Interferenz",
      s(8, "arbeit-energie-und-leistung") + s(10, "beschleunigte-bewegung", "newtonsche-gesetze")
      + s(11, "kinematik-und-wurfbewegungen", "impuls-und-stoesse", "kreisbewegung-und-gravitation", "mechanische-schwingungen")
      + s(12, "wellen-und-interferenz") + x(25, "p_wurf", "p_kreis", "p_schwingung", "p_welle", "p_mechanik") + x(15, "p_gravitation")),
    U("elektrizitaet-und-felder", "Elektrizität und Felder", "Elektrizität, Felder und Induktion", "Elektrizität und Felder",
      "Lorentzkraft: bewegte Ladung im Magnetfeld.",
      "Widerstand und Leistung, elektrisches Feld und Kondensator, Magnetfeld, Lorentzkraft, Induktion und elektromagnetische Schwingungen.",
      "Die Schülerinnen und Schüler beschreiben elektrische und magnetische Felder und erklären die elektromagnetische Induktion.",
      "Ohmsches Gesetz, Kondensator, Lorentzkraft, Induktion, Schwingkreis",
      s(9, "elektrischer-widerstand-und-ohmsches-gesetz", "elektrische-energie-und-leistung", "elektromagnetismus") + s(10, "induktion-und-generator")
      + s(12, "elektrisches-feld-und-kondensator", "magnetfeld-und-lorentzkraft", "elektromagnetische-induktion")
      + s(13, "elektromagnetische-schwingungen-und-wellen") + x(40, "p_kondensator", "p_magnet")),
    U("quanten-atom-und-kernphysik", "Quanten- und Atomphysik", "Quanten-, Atom- und Kernphysik", "Quanten- und Kernphysik",
      "Licht besteht aus Photonen mit E = h · f.",
      "Photoeffekt, Quantenobjekte, Atomhülle und Spektren, Atomkern, Radioaktivität und Kernenergie.",
      "Die Schülerinnen und Schüler erklären Quantenphänomene, Atomspektren, Radioaktivität und Kernreaktionen.",
      "Photoeffekt, Energieniveaus, Zerfallsarten, Halbwertszeit",
      s(10, "radioaktivitaet", "kernenergie-und-energieversorgung")
      + s(13, "quantenobjekte-und-photoeffekt", "atomhuelle-und-spektren", "atomkern-und-radioaktivitaet") + x(45, "p_quanten", "p_zerfall")),
]

UNITS = {"mathematik": MATHEMATIK, "deutsch": DEUTSCH, "englisch": ENGLISCH, "biologie": BIOLOGIE, "chemie": CHEMIE, "physik": PHYSIK}
