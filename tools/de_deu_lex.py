# -*- coding: utf-8 -*-
"""Deutsch: Wortlisten für die Übungen (Nomen mit Genus/Plural/Genitiv, Verben mit Formen, Adjektive mit Steigerung)."""

# Nomen: (Wort, Genus, Plural, Genitiv Singular, Silben)
NOMEN = [
    ("Hund", "m", "Hunde", "Hundes", "Hund"), ("Baum", "m", "Bäume", "Baumes", "Baum"), ("Tisch", "m", "Tische", "Tisches", "Tisch"),
    ("Stuhl", "m", "Stühle", "Stuhles", "Stuhl"), ("Ball", "m", "Bälle", "Balles", "Ball"), ("Apfel", "m", "Äpfel", "Apfels", "Ap-fel"),
    ("Vogel", "m", "Vögel", "Vogels", "Vo-gel"), ("Garten", "m", "Gärten", "Gartens", "Gar-ten"), ("Lehrer", "m", "Lehrer", "Lehrers", "Leh-rer"),
    ("Bruder", "m", "Brüder", "Bruders", "Bru-der"), ("Vater", "m", "Väter", "Vaters", "Va-ter"), ("Zug", "m", "Züge", "Zuges", "Zug"),
    ("Berg", "m", "Berge", "Berges", "Berg"), ("Fisch", "m", "Fische", "Fisches", "Fisch"), ("Schuh", "m", "Schuhe", "Schuhes", "Schuh"),
    ("Freund", "m", "Freunde", "Freundes", "Freund"), ("Stift", "m", "Stifte", "Stiftes", "Stift"), ("Hut", "m", "Hüte", "Hutes", "Hut"),
    ("Brief", "m", "Briefe", "Briefes", "Brief"), ("Koffer", "m", "Koffer", "Koffers", "Kof-fer"), ("Löffel", "m", "Löffel", "Löffels", "Löf-fel"),
    ("Teller", "m", "Teller", "Tellers", "Tel-ler"), ("Schrank", "m", "Schränke", "Schrankes", "Schrank"), ("Wald", "m", "Wälder", "Waldes", "Wald"),
    ("Mann", "m", "Männer", "Mannes", "Mann"), ("Wurm", "m", "Würmer", "Wurmes", "Wurm"), ("Igel", "m", "Igel", "Igels", "I-gel"),
    ("Kuchen", "m", "Kuchen", "Kuchens", "Ku-chen"), ("Bus", "m", "Busse", "Busses", "Bus"), ("Schlüssel", "m", "Schlüssel", "Schlüssels", "Schlüs-sel"),
    ("Pinsel", "m", "Pinsel", "Pinsels", "Pin-sel"), ("Esel", "m", "Esel", "Esels", "E-sel"), ("Elefant", "m", "Elefanten", "Elefanten", "E-le-fant"),
    ("Kindergarten", "m", "Kindergärten", "Kindergartens", "Kin-der-gar-ten"), ("Schmetterling", "m", "Schmetterlinge", "Schmetterlings", "Schmet-ter-ling"),
    ("Katze", "f", "Katzen", "Katze", "Kat-ze"), ("Blume", "f", "Blumen", "Blume", "Blu-me"), ("Tasche", "f", "Taschen", "Tasche", "Ta-sche"),
    ("Schule", "f", "Schulen", "Schule", "Schu-le"), ("Lampe", "f", "Lampen", "Lampe", "Lam-pe"), ("Tür", "f", "Türen", "Tür", "Tür"),
    ("Uhr", "f", "Uhren", "Uhr", "Uhr"), ("Hand", "f", "Hände", "Hand", "Hand"), ("Maus", "f", "Mäuse", "Maus", "Maus"),
    ("Nacht", "f", "Nächte", "Nacht", "Nacht"), ("Stadt", "f", "Städte", "Stadt", "Stadt"), ("Frau", "f", "Frauen", "Frau", "Frau"),
    ("Tante", "f", "Tanten", "Tante", "Tan-te"), ("Mutter", "f", "Mütter", "Mutter", "Mut-ter"), ("Schwester", "f", "Schwestern", "Schwester", "Schwes-ter"),
    ("Gabel", "f", "Gabeln", "Gabel", "Ga-bel"), ("Kerze", "f", "Kerzen", "Kerze", "Ker-ze"), ("Straße", "f", "Straßen", "Straße", "Stra-ße"),
    ("Brücke", "f", "Brücken", "Brücke", "Brü-cke"), ("Wolke", "f", "Wolken", "Wolke", "Wol-ke"), ("Banane", "f", "Bananen", "Banane", "Ba-na-ne"),
    ("Birne", "f", "Birnen", "Birne", "Bir-ne"), ("Tafel", "f", "Tafeln", "Tafel", "Ta-fel"), ("Ente", "f", "Enten", "Ente", "En-te"),
    ("Kuh", "f", "Kühe", "Kuh", "Kuh"), ("Wand", "f", "Wände", "Wand", "Wand"), ("Zeitung", "f", "Zeitungen", "Zeitung", "Zei-tung"),
    ("Tomate", "f", "Tomaten", "Tomate", "To-ma-te"), ("Giraffe", "f", "Giraffen", "Giraffe", "Gi-raf-fe"), ("Schokolade", "f", "Schokoladen", "Schokolade", "Scho-ko-la-de"),
    ("Erdbeere", "f", "Erdbeeren", "Erdbeere", "Erd-bee-re"), ("Rakete", "f", "Raketen", "Rakete", "Ra-ke-te"), ("Gurke", "f", "Gurken", "Gurke", "Gur-ke"),
    ("Haus", "n", "Häuser", "Hauses", "Haus"), ("Kind", "n", "Kinder", "Kindes", "Kind"), ("Buch", "n", "Bücher", "Buches", "Buch"),
    ("Auto", "n", "Autos", "Autos", "Au-to"), ("Bett", "n", "Betten", "Bettes", "Bett"), ("Fenster", "n", "Fenster", "Fensters", "Fens-ter"),
    ("Pferd", "n", "Pferde", "Pferdes", "Pferd"), ("Schaf", "n", "Schafe", "Schafes", "Schaf"), ("Bild", "n", "Bilder", "Bildes", "Bild"),
    ("Glas", "n", "Gläser", "Glases", "Glas"), ("Ei", "n", "Eier", "Eies", "Ei"), ("Fahrrad", "n", "Fahrräder", "Fahrrades", "Fahr-rad"),
    ("Heft", "n", "Hefte", "Heftes", "Heft"), ("Licht", "n", "Lichter", "Lichtes", "Licht"), ("Lied", "n", "Lieder", "Liedes", "Lied"),
    ("Tier", "n", "Tiere", "Tieres", "Tier"), ("Blatt", "n", "Blätter", "Blattes", "Blatt"), ("Schiff", "n", "Schiffe", "Schiffes", "Schiff"),
    ("Spiel", "n", "Spiele", "Spieles", "Spiel"), ("Zimmer", "n", "Zimmer", "Zimmers", "Zim-mer"), ("Messer", "n", "Messer", "Messers", "Mes-ser"),
    ("Sofa", "n", "Sofas", "Sofas", "So-fa"), ("Brot", "n", "Brote", "Brotes", "Brot"), ("Huhn", "n", "Hühner", "Huhnes", "Huhn"),
    ("Nest", "n", "Nester", "Nestes", "Nest"), ("Dach", "n", "Dächer", "Daches", "Dach"), ("Kissen", "n", "Kissen", "Kissens", "Kis-sen"),
    ("Krokodil", "n", "Krokodile", "Krokodils", "Kro-ko-dil"), ("Telefon", "n", "Telefone", "Telefons", "Te-le-fon"), ("Kaninchen", "n", "Kaninchen", "Kaninchens", "Ka-nin-chen"),
]
ART = {"m": "der", "f": "die", "n": "das"}
GEN_WORT = {"m": "männlich", "f": "weiblich", "n": "sächlich"}
# Kasus der bestimmten Artikel: Kasus → {m, f, n, pl}
KASUS_ART = {"Nominativ": {"m": "der", "f": "die", "n": "das"}, "Genitiv": {"m": "des", "f": "der", "n": "des"},
             "Dativ": {"m": "dem", "f": "der", "n": "dem"}, "Akkusativ": {"m": "den", "f": "die", "n": "das"}}
UNBEST = {"Nominativ": {"m": "ein", "f": "eine", "n": "ein"}, "Akkusativ": {"m": "einen", "f": "eine", "n": "ein"},
          "Dativ": {"m": "einem", "f": "einer", "n": "einem"}, "Genitiv": {"m": "eines", "f": "einer", "n": "eines"}}
NOM_D = {r[0]: r for r in NOMEN}
WEAK = {"Elefant"}   # n-Deklination: Dativ/Akkusativ Elefanten

# Verben: (Infinitiv, ich, du, er, Präteritum (ich/er), Partizip II, Hilfsverb, Ergänzung)
VERBEN = [
    ("gehen", "gehe", "gehst", "geht", "ging", "gegangen", "sein", "in die Schule"),
    ("laufen", "laufe", "läufst", "läuft", "lief", "gelaufen", "sein", "zum Bus"),
    ("fahren", "fahre", "fährst", "fährt", "fuhr", "gefahren", "sein", "nach Hause"),
    ("schlafen", "schlafe", "schläfst", "schläft", "schlief", "geschlafen", "haben", "lange"),
    ("essen", "esse", "isst", "isst", "aß", "gegessen", "haben", "einen Apfel"),
    ("lesen", "lese", "liest", "liest", "las", "gelesen", "haben", "ein Buch"),
    ("sehen", "sehe", "siehst", "sieht", "sah", "gesehen", "haben", "einen Film"),
    ("sprechen", "spreche", "sprichst", "spricht", "sprach", "gesprochen", "haben", "mit der Lehrerin"),
    ("geben", "gebe", "gibst", "gibt", "gab", "gegeben", "haben", "dem Hund Wasser"),
    ("nehmen", "nehme", "nimmst", "nimmt", "nahm", "genommen", "haben", "den Bus"),
    ("helfen", "helfe", "hilfst", "hilft", "half", "geholfen", "haben", "der Nachbarin"),
    ("trinken", "trinke", "trinkst", "trinkt", "trank", "getrunken", "haben", "Saft"),
    ("singen", "singe", "singst", "singt", "sang", "gesungen", "haben", "ein Lied"),
    ("schreiben", "schreibe", "schreibst", "schreibt", "schrieb", "geschrieben", "haben", "einen Brief"),
    ("finden", "finde", "findest", "findet", "fand", "gefunden", "haben", "den Schlüssel"),
    ("kommen", "komme", "kommst", "kommt", "kam", "gekommen", "sein", "zu spät"),
    ("bleiben", "bleibe", "bleibst", "bleibt", "blieb", "geblieben", "sein", "zu Hause"),
    ("fliegen", "fliege", "fliegst", "fliegt", "flog", "geflogen", "sein", "nach Spanien"),
    ("schwimmen", "schwimme", "schwimmst", "schwimmt", "schwamm", "geschwommen", "sein", "im See"),
    ("spielen", "spiele", "spielst", "spielt", "spielte", "gespielt", "haben", "Fußball"),
    ("lachen", "lache", "lachst", "lacht", "lachte", "gelacht", "haben", "laut"),
    ("malen", "male", "malst", "malt", "malte", "gemalt", "haben", "ein Bild"),
    ("kaufen", "kaufe", "kaufst", "kauft", "kaufte", "gekauft", "haben", "Brot"),
    ("bauen", "baue", "baust", "baut", "baute", "gebaut", "haben", "eine Burg"),
    ("kochen", "koche", "kochst", "kocht", "kochte", "gekocht", "haben", "Nudeln"),
    ("lernen", "lerne", "lernst", "lernt", "lernte", "gelernt", "haben", "Vokabeln"),
    ("hören", "höre", "hörst", "hört", "hörte", "gehört", "haben", "Musik"),
    ("machen", "mache", "machst", "macht", "machte", "gemacht", "haben", "die Hausaufgaben"),
    ("tanzen", "tanze", "tanzt", "tanzt", "tanzte", "getanzt", "haben", "im Wohnzimmer"),
    ("warten", "warte", "wartest", "wartet", "wartete", "gewartet", "haben", "auf den Bus"),
    ("arbeiten", "arbeite", "arbeitest", "arbeitet", "arbeitete", "gearbeitet", "haben", "im Garten"),
    ("rennen", "renne", "rennst", "rennt", "rannte", "gerannt", "sein", "zum Spielplatz"),
    ("denken", "denke", "denkst", "denkt", "dachte", "gedacht", "haben", "an die Ferien"),
    ("bringen", "bringe", "bringst", "bringt", "brachte", "gebracht", "haben", "die Post"),
    ("werfen", "werfe", "wirfst", "wirft", "warf", "geworfen", "haben", "den Ball"),
    ("tragen", "trage", "trägst", "trägt", "trug", "getragen", "haben", "die Tasche"),
    ("waschen", "wasche", "wäschst", "wäscht", "wusch", "gewaschen", "haben", "das Auto"),
    ("rufen", "rufe", "rufst", "ruft", "rief", "gerufen", "haben", "den Hund"),
    ("springen", "springe", "springst", "springt", "sprang", "gesprungen", "sein", "ins Wasser"),
    ("klettern", "klettere", "kletterst", "klettert", "kletterte", "geklettert", "sein", "auf den Baum"),
    ("fallen", "falle", "fällst", "fällt", "fiel", "gefallen", "sein", "in den Schnee"),
    ("sitzen", "sitze", "sitzt", "sitzt", "saß", "gesessen", "haben", "auf dem Sofa"),
    ("stehen", "stehe", "stehst", "steht", "stand", "gestanden", "haben", "an der Tür"),
    ("wohnen", "wohne", "wohnst", "wohnt", "wohnte", "gewohnt", "haben", "in Köln"),
    ("fangen", "fange", "fängst", "fängt", "fing", "gefangen", "haben", "den Ball"),
    ("backen", "backe", "backst", "backt", "backte", "gebacken", "haben", "einen Kuchen"),
    ("rechnen", "rechne", "rechnest", "rechnet", "rechnete", "gerechnet", "haben", "eine Aufgabe"),
    ("schneiden", "schneide", "schneidest", "schneidet", "schnitt", "geschnitten", "haben", "das Brot"),
    ("ziehen", "ziehe", "ziehst", "zieht", "zog", "gezogen", "haben", "den Schlitten"),
    ("vergessen", "vergesse", "vergisst", "vergisst", "vergaß", "vergessen", "haben", "das Heft"),
]
STARK = {v[0] for v in VERBEN if not v[4].endswith("te")}


def prat_pl(v):
    """Präteritum wir/sie: ging → gingen, spielte → spielten"""
    p = v[4]
    return p + "n" if p.endswith("e") else p + "en"


def aux(v, form):
    return {"sein": {"ich": "bin", "du": "bist", "er": "ist", "wir": "sind"},
            "haben": {"ich": "habe", "du": "hast", "er": "hat", "wir": "haben"}}[v[6]][form]


def aux_prat(v):
    return "war" if v[6] == "sein" else "hatte"


# Adjektive: (Grundstufe, Komparativ, Superlativ ohne „am“)
ADJ = [
    ("klein", "kleiner", "kleinsten"), ("groß", "größer", "größten"), ("alt", "älter", "ältesten"), ("jung", "jünger", "jüngsten"),
    ("lang", "länger", "längsten"), ("kurz", "kürzer", "kürzesten"), ("schnell", "schneller", "schnellsten"), ("langsam", "langsamer", "langsamsten"),
    ("hoch", "höher", "höchsten"), ("warm", "wärmer", "wärmsten"), ("kalt", "kälter", "kältesten"), ("stark", "stärker", "stärksten"),
    ("schwach", "schwächer", "schwächsten"), ("gut", "besser", "besten"), ("viel", "mehr", "meisten"), ("nah", "näher", "nächsten"),
    ("dunkel", "dunkler", "dunkelsten"), ("teuer", "teurer", "teuersten"), ("billig", "billiger", "billigsten"), ("laut", "lauter", "lautesten"),
    ("leise", "leiser", "leisesten"), ("schön", "schöner", "schönsten"), ("klug", "klüger", "klügsten"), ("dick", "dicker", "dicksten"),
    ("dünn", "dünner", "dünnsten"), ("weit", "weiter", "weitesten"), ("hell", "heller", "hellsten"), ("schwer", "schwerer", "schwersten"),
    ("leicht", "leichter", "leichtesten"), ("süß", "süßer", "süßesten"), ("breit", "breiter", "breitesten"), ("arm", "ärmer", "ärmsten"),
    ("gern", "lieber", "liebsten"), ("früh", "früher", "frühesten"), ("spät", "später", "spätesten"), ("hart", "härter", "härtesten"),
]
UML = {"a": "ä", "o": "ö", "u": "ü", "au": "äu"}


def umlaut(w):
    for k in ("au", "a", "o", "u"):
        i = w.rfind(k)
        if i >= 0:
            return w[:i] + UML[k] + w[i + len(k):]
    return w


GIRLS = ["Emma", "Mia", "Hannah", "Lena", "Marie", "Anna", "Lina", "Clara", "Ida", "Paula", "Aylin", "Frieda", "Leni", "Sophie", "Nora", "Mila"]
BOYS = ["Ben", "Paul", "Leon", "Finn", "Elias", "Felix", "Jonas", "Emil", "Max", "Anton", "Theo", "Moritz", "Yusuf", "Luca", "Noah", "Jakob"]
NAMES = GIRLS + BOYS
