# -*- coding: utf-8 -*-
"""
België / Belgique の共通部品。
・be-vl（Vlaanderen, Nederlands）は Nederland の単元（nl_run・nl_sci）、be-fr（Fédération Wallonie-Bruxelles, français）は France の単元
  （gen_fr_maths_*・fr_sci）を、新しい seed（random.Random の seed に OFF を足す）で動かし、出てきた単元をベルギー式に直して書く。
・Vlaanderen: 1ste–6de leerjaar, 1ste–3de jaar secundair, Vlaamse woorden（kwart na drie, voetpad, gsm, frietjes, kasticket …）,
  getallen vanaf 10 000 met spatie, Vlaamse steden.
・FWB: P1–P6, S1–S6, septante / nonante, déjeuner–dîner–souper, villes belges.
"""
import re

UPDATED = "2026-11-29"
NB = " "

# ------------------------------------------------------------ Vlaanderen
VL_STEDEN = {}   # Nederland の単元は文章題に都市を使わない（事実の文の Maastricht などは変えない）
VL_WOORDEN = [
    (r"\bbasisschool\b", "lagere school"), (r"\bBasisschool\b", "Lagere school"), (r"\bbasisscholen\b", "lagere scholen"),
    (r"\bpinpas\b", "bankkaart"), (r"\bpinnen\b", "met de bankkaart betalen"), (r"\bpint\b", "betaalt met de bankkaart"),
    (r"\bkassabon(netje)?\b", "kasticket"), (r"\bstoep\b", "voetpad"), (r"\bStoep\b", "Voetpad"), (r"\bmobieltje\b", "gsm"), (r"\bmobiel\b", "gsm"),
    (r"\bpatatjes\b", "frietjes"), (r"\bpatat\b", "frieten"), (r"\bschoolplein\b", "speelplaats"), (r"\bgymzaal\b", "turnzaal"),
    (r"\bgymles\b", "turnles"), (r"\bgymmen\b", "turnen"), (r"\brugtas\b", "boekentas"), (r"\bschooltas\b", "boekentas"),
    (r"\bmeester\b", "meester"), (r"\bboterham met hagelslag\b", "boterham met choco"), (r"\bhagelslag\b", "choco"),
    (r"\bKNMI\b", "KMI"), (r"\bNS-trein\b", "trein"), (r"\bNS\b", "NMBS"), (r"\bOV-chipkaart\b", "vervoersbewijs"),
    (r"\bKoningsdag\b", "de nationale feestdag"), (r"\bvakantie in de zomer\b", "grote vakantie"), (r"\bzomervakantie\b", "grote vakantie"),
    (r"\bNederlandse\b(?! taal)", "Belgische"), (r"\bin Nederland\b", "in België"), (r"\bvan Nederland\b", "van België"), (r"\bNederland\b", "België"),
    (r"\b12 provincies\b", "10 provincies"), (r"\brekenwerkbladen\b", "werkbladen wiskunde"), (r"\brekenwerkblad\b", "werkblad wiskunde"),
    (r"\bRekenen-wiskunde\b", "Wiskunde"), (r"\brekenen-wiskunde\b", "wiskunde"), (r"\bnatuurkunde\b", "fysica"), (r"\bNatuurkunde\b", "Fysica"),
    (r"\bscheikunde\b", "chemie"), (r"\bScheikunde\b", "Chemie"), (r"\bscheikundige\b", "chemische"), (r"\bnatuurkundige\b", "fysische"),
    (r"\bnask\b", "natuurwetenschappen"), (r"\bonderbouw van het voortgezet onderwijs\b", "eerste en tweede graad van het secundair onderwijs"),
    (r"\bonderbouw vo\b", "secundair onderwijs"), (r"\bvoortgezet onderwijs\b", "secundair onderwijs"), (r"\bmiddelbare school\b", "secundaire school"),
    (r"\bbrugklas\b", "1ste jaar"), (r"\bbovenbouw van havo en vwo\b", "derde graad van het secundair onderwijs"),
    (r"\bhavo en vwo\b", "het ASO"), (r"\bhavo/vwo\b", "ASO"), (r"\bkerndoelen\b", "minimumdoelen"), (r"\bKerndoelen\b", "Minimumdoelen"),
    (r"\bconceptkerndoelen\b", "eindtermen"), (r"\bexamenprogramma\b", "eindtermen"), (r"\bSLO\b", "Vlaamse overheid"),
    (r"\bAMS-IX\b", "BNIX"), (r"\bin Amsterdam\b", "in Brussel"), (r"\bAutoriteit Persoonsgegevens\b", "Gegevensbeschermingsautoriteit (GBA)"),
    (r"\bhet BSN\b", "het rijksregisternummer"), (r"\bJe BSN\b", "Je rijksregisternummer"), (r"\bBSN\b", "rijksregisternummer"),
    (r"\bde Auteurswet\b", "de wet op het auteursrecht"), (r"\bAuteurswet\b", "Wet op het auteursrecht"), (r"\bcomputervredebreuk\b", "hacking"),
    (r"\bklas 4 \(ASO\)", "het 4de jaar secundair"), (r"\bklas 4\b", "het 4de jaar"),
    (r"\bprimair onderwijs\b", "lager onderwijs"), (r"\bnatuur en techniek\b", "wetenschap en techniek"), (r"\bNatuur en techniek\b", "Wetenschap en techniek"),
]
_ORD = {1: "1ste", 2: "2de", 3: "3de", 4: "4de", 5: "5de", 6: "6de", 7: "7de", 8: "8ste"}
_TIJD = r"(vijf|tien|kwart|één|twee|drie|vier|zes|zeven|acht|negen|elf|twaalf|dertien|veertien|twintig|\d+)"


def _vl_groep(m):
    g = int(m.group(2))
    return m.group(1) + _ORD[g - 2] + " leerjaar"


VL_PRE = [
    ("Waarom stopt Nederland met aardgas uit Groningen?", "Waar komt windenergie in België vandaan?"),
    ("Door het oppompen van gas ontstonden aardbevingen in Groningen. Daarom is de gaswinning daar gestopt.",
     "Vooral van de windparken op de Noordzee voor de kust en van windmolens op land."),
    ("Heeft een Nederlander in de ruimte gevlogen?", "Heeft een Belg in de ruimte gevlogen?"),
    ("Ja, onder anderen André Kuipers. Hij was in 2004 en in 2011–2012 in het internationale ruimtestation ISS.",
     "Ja. Dirk Frimout vloog in 1992 mee met de spaceshuttle en Frank De Winne was in 2002 en in 2009 in het internationale ruimtestation ISS."),
    ("In Nederland is het hoge tarief 21% en het lage tarief 9% (bijvoorbeeld voor eten).",
     "In België is het normale tarief 21% en het verlaagde tarief 6% (bijvoorbeeld voor eten)."),
    ("(veel van Nederland ligt onder NAP)", "(zoals in sommige polders aan de kust)"),
    ("Waddenzee", "Noordzee"),
    ("Het AMS-IX in Amsterdam is een van de grootste internetknooppunten ter wereld.", "Het BNIX in Brussel verbindt de netwerken van Belgische providers met elkaar."),
    ("Een internetknooppunt in Amsterdam waar honderden netwerken", "Een internetknooppunt in Brussel waar tientallen netwerken"),
    ("anoniem bij de Kindertelefoon of bij Helpwanted.nl", "anoniem bij Awel (102) of bij Child Focus (116 000)"),
    ("bij de Fraudehelpdesk", "bij het Meldpunt van de FOD Economie"), ("Bij de Fraudehelpdesk", "Bij het Meldpunt van de FOD Economie"),
    ("Een groot deel van Nederland ligt onder zeeniveau.", "De kust en de polders liggen laag."),
    ("Bijvoorbeeld in krijtgroeves in Limburg.", "Bijvoorbeeld in de kleiputten van Boom en op het strand aan de kust (haaientanden)."),
    ("onder andere in Zuid-Limburg", "onder andere in de kleiputten van Boom"),
    ("Nederlanders vonden onder andere de microscoop, de slinger-klok, de cd en wifi-techniek mee uit.",
     "Belgen vonden onder andere de saxofoon (Adolphe Sax), bakeliet, het eerste kunststof (Leo Baekeland), en de dynamo (Zénobe Gramme) uit."),
]


VL_DROP = ["inwoners van Nederland", "Domtoren"]
FR_DROP = []
FR_PRE = [
    (r"En France, un jeune peut s’inscrire seul sur un réseau social à partir de 15 ans\.", "En Belgique, un jeune peut s’inscrire seul sur un réseau social à partir de 13 ans."),
    (r"En France, il faut avoir 15 ans pour s’inscrire seul sur un réseau social\.", "En Belgique, il faut avoir 13 ans pour s’inscrire seul sur un réseau social."),
    (r"la CNIL veille", "l’Autorité de protection des données (APD) veille"), (r"on appelle le 3018", "on appelle le 103 (Écoute-Enfants)"), (r"La CNIL protège", "L’Autorité de protection des données (APD) protège"),
    (r"\bla CNIL\b", "l’APD"), (r"\bCNIL\b", "APD"), (r"l’autorité française qui protège", "l’autorité belge qui protège"),
    (r"cybermalveillance\.gouv\.fr", "Safeonweb.be"), (r"education\.gouv\.fr", "enseignement.be"),
    (r"Le 3018 est le numéro national contre le cyberharcèlement\.", "Le 103 (Écoute-Enfants) aide les jeunes victimes de cyberharcèlement."),
    (r"appeler le 3018", "appeler le 103 (Écoute-Enfants)"), (r"\ben (?:NSI|SNT) \((seconde|première|terminale|S[4-6])\)", r"en informatique (\1)"),
    (r"personnes vivent en France", "personnes vivent dans un pays"), (r"utilisé chaque jour en France", "utilisé chaque jour dans ce pays"),
    (r"(trajet (?:en voiture )?de )Paris à Lyon( (?:fait|mesure)(?: environ)? )465", r"\1Bruxelles à Arlon\g<2>190"),
    (r"Paris a pour coordonnées environ 49° N, 2° E", "Bruxelles a pour coordonnées environ 51° N, 4° E"),
    (r"été chaud et sec en général à Marseille", "été chaud et sec en général au bord de la Méditerranée"),
    (r"pluies fréquentes en Bretagne depuis toujours", "pluies fréquentes en Ardenne depuis toujours"),
    (r"climat océanique de la Bretagne", "climat océanique de la Belgique"),
]
FR_CITY_ALL = ["Paris", "Lyon", "Marseille", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille", "Rennes",
               "Reims", "Toulon", "Grenoble", "Dijon", "Angers", "Brest", "Le Havre", "Rouen", "Tours", "Metz", "Caen", "Limoges", "Orléans", "Clermont-Ferrand"]


def fr_cities_to_letters(itm):
    """habitants の問題：実在の都市に実在しない人口を付けないよう、都市名を Ville A, B … にする"""
    q = itm["q"]
    found = []
    for m in re.finditer(r"(?<![\w-])(%s)(?![\w-])" % "|".join(sorted(map(re.escape, FR_CITY_ALL), key=len, reverse=True)), re.sub(r"<[^>]*>", " ", q)):
        if m.group(1) not in found:
            found.append(m.group(1))
    if not found:
        return itm
    sub = lambda t: re.sub(r"(?<![\w-])(%s)(?![\w-])" % "|".join(map(re.escape, found)), lambda m: "Ville " + "ABCDEFGH"[found.index(m.group(1))], t)
    itm = dict(itm)
    itm["q"], itm["e"] = sub(itm["q"]), sub(itm["e"])
    itm["c"] = [sub(c) for c in itm["c"]]
    return itm


def _vl_node(s):
    for a, b in VL_PRE:
        s = s.replace(a, b)
    s = re.sub(r"\b[Gg]roep 1[–-]2\b|\b[Gg]roep 1 en 2\b", "de kleuterklas", s)
    s = re.sub(r"\b(in |uit |voor |van )?[Gg]roep ([3-8])\b", lambda m: (m.group(1) or "") + ("het " if m.group(1) else "") + _ORD[int(m.group(2)) - 2] + " leerjaar", s)
    s = re.sub(r"\b(in |uit |voor |van )?[Kk]las ([1-3])\b(?! *[–-] *\d)", lambda m: (m.group(1) or "") + ("het " if m.group(1) else "") + _ORD[int(m.group(2))] + " jaar", s)
    s = re.sub(r"\b[Kk]las 1 t/m 3\b", "het 1ste tot 3de jaar", s)
    s = re.sub(_TIJD + r"( minuten?)? over (half )?", r"\1\2 na \3", s)
    s = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", NB, s)        # 12.000 → 12 000（Vlaanderen: spatie）
    for a, b in VL_STEDEN.items():
        s = re.sub(r"\b%s\b" % re.escape(a), b, s)
    for a, b in VL_WOORDEN:
        s = re.sub(a, b, s)
    return s


VL_LEAKS = ["Nederland", "groep 3", "groep 4", "groep 5", "groep 6", "groep 7", "groep 8", "Groep ", "havo", "vwo", "VWO", "HAVO", "CITO", "Cito",
            "eindtoets", "IJsselmeer", "Waddenzee", "Afsluitdijk", "Deltawerken", "Zuiderzee", "NAP", "polderwater", "Rijkswaterstaat",
            "Friesland", "AMS-IX", "Autoriteit Persoonsgegevens", "BSN", "Auteurswet", "computervredebreuk", "Kindertelefoon", "Fraudehelpdesk", "Helpwanted", "Gelderland", "Holland", "Zeeland", "Limburg (NL)", "Drenthe", "Overijssel", "Flevoland", "pinnen", "gulden", "kwartje", "dubbeltje"]


# ------------------------------------------------------------ Vlaanderen: Nederlands（nl_ned の単元。語の問題の答えを変えないよう、事実の文と地名だけを直す）
NED_PRE = [
    ("Nederlandse literatuurgeschiedenis", "Nederlandstalige literatuurgeschiedenis"), ("Nederlandse literatuur", "Nederlandstalige literatuur"),
    ("Nederland, Nederlandse, Zuid-Holland", "België, Belgische, West-Vlaanderen"),
    ("Koningsdag is het gezelligste feest", "De nationale feestdag is het gezelligste feest"), ("Op 27 april is het Koningsdag", "Op 21 juli is het de nationale feestdag"),
    ("Nederland ligt voor een groot deel onder zeeniveau. Daarom zijn er dijken en gemalen. Zonder die dijken zou veel land onder water staan.",
     "De Belgische kust ligt laag. Daarom zijn er duinen en dijken. Zonder die bescherming zouden de polders onder water staan."),
    ("Nederland ligt voor een groot deel onder zeeniveau.", "De Belgische kust ligt laag."), ("Daarom zijn er dijken en gemalen.", "Daarom zijn er duinen en dijken."),
    ("Zonder die dijken zou veel land onder water staan.", "Zonder die bescherming zouden de polders onder water staan."), ("Gemalen zijn molens.", "Duinen zijn van zand."),
    ("Het Waddengebied is uniek. Twee keer per dag valt de zeebodem droog. Daardoor leven er dieren die je nergens anders vindt.",
     "Het Zwin is uniek. Twee keer per dag stroomt er zeewater binnen. Daardoor leven er planten en vogels die je nergens anders vindt."),
    ("Het Waddengebied is uniek.", "Het Zwin is uniek."), ("Twee keer per dag valt de zeebodem droog.", "Twee keer per dag stroomt er zeewater binnen."),
    ("Daardoor leven er dieren die je nergens anders vindt.", "Daardoor leven er planten en vogels die je nergens anders vindt."),
    ("Zeehonden zijn schattig.", "Ooievaars zijn groot."), ("Je kunt er wadlopen.", "Je kunt er vogels kijken."),
    ("De Waddenzee: het ontstaan, de dieren, het toerisme en de bescherming.", "Het Zwin: het ontstaan, de vogels, het toerisme en de bescherming."),
    ("De Rijn stroomt door Nederland", "De Schelde stroomt door België"), ("De Rijn, een grote rivier, stroomt door Arnhem", "De Schelde, een grote rivier, stroomt door Antwerpen"),
    ("In 1940 viel Duitsland Nederland binnen, in 1945 werd het land bevrijd.", "In 1940 viel Duitsland België binnen, in 1944 werd het land bevrijd."),
    ("Volgens de GGD", "Volgens de Hoge Gezondheidsraad"),
    ("In Nederland spreken mensen ook dialecten en het Fries, een officiële taal in Friesland.",
     "In Vlaanderen spreken mensen ook dialecten, zoals het West-Vlaams. In België zijn Nederlands, Frans en Duits de officiële talen."),
    ("zoals Twents", "zoals West-Vlaams"), ("een officiële tweede taal in Nederland", "een van de drie officiële talen in België"),
    ("Fries is een officiële taal in Nederland.", "Duits is een officiële taal in België."), ("Fries is een dialect van het Nederlands.", "Duits is een dialect van het Nederlands."),
    ("Fries is een aparte taal.", "Duits is een aparte taal."), ("Fries is een aparte, officiële taal.", "Duits is een aparte, officiële taal in België."),
    ("Fries", "Duits"),
    ("Amsterdam is de mooiste stad van Nederland", "Brugge is de mooiste stad van België"), ("Amsterdam, de hoofdstad van Nederland", "Brussel, de hoofdstad van België"),
    ("Amsterdam is de hoofdstad van Nederland", "Brussel is de hoofdstad van België"), ("Amsterdam, de hoofdstad", "Brussel, de hoofdstad"),
    ("Zuid-Holland", "West-Vlaanderen"), ("zuid-Holland", "west-Vlaanderen"), ("Zuid Holland", "West Vlaanderen"), ("zuidholland", "westvlaanderen"),
    ("bij Texel", "bij Oostende"), ("op Texel", "in Oostende"), ("op Schiphol", "in Zaventem"), ("Schiphol", "Zaventem"),
    ("de doorstroomtoets", "de Vlaamse toetsen"), ("doorstroomtoets", "Vlaamse toetsen"), ("Cito-toets", "Vlaamse toets"),
]
NED_CITY = [(r"\bAmsterdam\b", "Brussel"), (r"\bUtrecht\b", "Leuven"), (r"\bGroningen\b", "Gent"), (r"\bRotterdam\b", "Antwerpen"), (r"\bArnhem\b", "Hasselt"),
            (r"\bDen Haag\b", "Brugge"), (r"\bEindhoven\b", "Mechelen")]
NED_DROP = ["Waddenzee", "Friesland", "Twente", "polderwater"]
NED_LEAKS = VL_LEAKS + ["Amsterdam", "Utrecht", "Groningen", "Rotterdam", "Texel", "Schiphol", "GGD", "Koningsdag", "doorstroomtoets", "Twents", "Fries", "Waddengebied", "Arnhem", "SLO"]


def _ned_node(s):
    for a, b in NED_PRE:
        s = s.replace(a, b)
    s = re.sub(r"\b[Gg]roep 1[–-]2\b|\b[Gg]roep 1 en 2\b", "de kleuterklas", s)
    s = re.sub(r"\b([Ii]n |[Uu]it |[Vv]oor |[Vv]an )?[Gg]roep ([3-8])\b", lambda m: (m.group(1) or "") + ("het " if m.group(1) else "") + _ORD[int(m.group(2)) - 2] + " leerjaar", s)
    s = re.sub(r"\b([Ii]n |[Uu]it |[Vv]oor |[Vv]an )?[Kk]las ([1-3])\b(?! *[–-] *\d)", lambda m: (m.group(1) or "") + ("het " if m.group(1) else "") + _ORD[int(m.group(2))] + " jaar", s)
    s = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", NB, s)
    for a, b in NED_CITY:
        s = re.sub(a, b, s)
    s = re.sub(r"\bin Nederland\b", "in België", s)
    s = re.sub(r"\bvan Nederland\b", "van België", s)
    s = re.sub(r"\bNederland\b", "België", s)
    for a, b in [(r"\bbasisschool\b", "lagere school"), (r"\bBasisschool\b", "Lagere school"), (r"\bprimair onderwijs\b", "lager onderwijs"),
                 (r"\bonderbouw van het voortgezet onderwijs\b", "eerste graad van het secundair onderwijs"), (r"\bonderbouw vo\b", "secundair onderwijs"),
                 (r"\bvoortgezet onderwijs\b", "secundair onderwijs"), (r"\bbrugklas\b", "1ste jaar"), (r"\bconceptkerndoelen\b", "eindtermen"),
                 (r"\bkerndoelen\b", "minimumdoelen"), (r"\bKerndoelen\b", "Minimumdoelen"), (r"\bSLO\b", "Vlaamse overheid")]:
        s = re.sub(a, b, s)
    return s


# ------------------------------------------------------------ Fédération Wallonie-Bruxelles
FR_VILLES = {"Paris": "Bruxelles", "Lyon": "Liège", "Marseille": "Charleroi", "Toulouse": "Namur", "Bordeaux": "Mons", "Lille": "Tournai",
             "Nantes": "Louvain-la-Neuve", "Strasbourg": "Arlon", "Nice": "Wavre", "Rennes": "Verviers", "Montpellier": "Mouscron",
             "Grenoble": "Seraing", "Dijon": "Nivelles", "Brest": "Ottignies", "Reims": "Dinant", "Le Havre": "Ath", "Toulon": "Huy",
             "Angers": "Spa", "Rouen": "Waterloo", "Tours": "Bastogne", "Limoges": "Durbuy", "Clermont-Ferrand": "Marche-en-Famenne", "Orléans": "Gembloux"}
FR_MOTS = [
    (r"\bÉducation nationale\b", "Fédération Wallonie-Bruxelles"), (r"\bécole élémentaire\b", "école primaire"),
    (r"\bau collège\b", "dans le secondaire"), (r"\bdu collège\b", "du secondaire"), (r"\bcollège\b", "secondaire"), (r"\bcollégiens\b", "élèves du secondaire"),
    (r"\bau lycée\b", "dans le secondaire supérieur"), (r"\bdu lycée\b", "du secondaire supérieur"), (r"\blycée\b", "secondaire supérieur"),
    (r"\bdiplôme national du brevet\b", "CE1D"), (r"\bbrevet\b", "CE1D"), (r"\bbaccalauréat\b", "CESS"), (r"\bbac\b", "CESS"),
    (r"\bSNCF\b", "SNCB"), (r"\bRATP\b", "STIB"), (r"\bMétéo-France\b", "IRM"), (r"\ben France\b", "en Belgique"), (r"\bEn France\b", "En Belgique"), (r"\bde France\b", "de Belgique"),
    (r"\bla France\b", "la Belgique"), (r"\bLa France\b", "La Belgique"), (r"\bfrançaise?s?\b(?= (?:de|des)? ?(?:ville|côte|pays|habitant))", "belge"),
    (r"\bTour de France\b", "Tour de Wallonie"), (r"\bboulangerie-pâtisserie\b", "boulangerie"), (r"\bpain au chocolat\b", "couque au chocolat"),
    (r"\bpains au chocolat\b", "couques au chocolat"), (r"\bserpillière\b", "torchon"), (r"\bfiches de maths\b", "fiches de mathématiques"),
    (r"\bFiches de maths\b", "Fiches de mathématiques"),
]
GRADE_FR = {"CP": "P1", "CE1": "P2", "CE2": "P3", "CM1": "P4", "CM2": "P5"}
_DIZ = {"onze": "et un", "douze": "-deux", "treize": "-trois", "quatorze": "-quatre", "quinze": "-cinq", "seize": "-six"}


def septante(s):
    """soixante-dix → septante, quatre-vingt-dix → nonante（Belgique）"""
    for base, new in (("soixante", "septante"), ("quatre-vingt", "nonante")):
        s = re.sub(base + r"(?:-| et )(onze|douze|treize|quatorze|quinze|seize)\b",
                   lambda m: new + (" et un" if m.group(1) == "onze" else _DIZ[m.group(1)]), s)
        s = re.sub(base + r"-dix-(sept|huit|neuf)\b", new + r"-\1", s)
        s = re.sub(base + r"-dix\b", new, s)
    return s


def _fr_node(s):
    for a, b in FR_PRE:
        s = re.sub(a, b, s)
    s = septante(s)
    s = re.sub(r"\bpetits?[- ]déjeuners?\b", lambda m: re.sub(r"^petits?[- ]", "", m.group(0)).replace("déjeuner", "PP_DEJ"), s)
    s = re.sub(r"\bdîner(s?)\b", r"souper\1", s)
    s = re.sub(r"\bdîne(nt|s)?\b", lambda m: "soupe" + (m.group(1) or ""), s)
    s = re.sub(r"\bdéjeuner(s?)\b", r"dîner\1", s)
    s = re.sub(r"\bdéjeune(nt|s)?\b", lambda m: "dîne" + (m.group(1) or ""), s)
    s = s.replace("PP_DEJ", "déjeuner")
    s = re.sub(r"\b(CP|CE1|CE2|CM1|CM2)\b", lambda m: GRADE_FR[m.group(1)], s)
    s = re.sub(r"\b(en|de|du|Maths|maths|SVT|Physique-chimie|élèves de) (6e|5e|4e|3e)\b(?! (?:terme|ligne|colonne|jour|place|rang|étage|fois|année|fraction|chiffre|position|nombre|côté|élève|tour|semaine|mois|heure|mot|case|carré|figure|personne|enfant|coureur|candidat))",
               lambda m: m.group(1) + " " + {"6e": "P6", "5e": "S1", "4e": "S2", "3e": "S3"}[m.group(2)], s)
    s = re.sub(r"\b(mathématiques|maths) (seconde|première|terminale) (sur|pour)\b", lambda m: "%s %s %s" % (m.group(1), {"seconde": "S4", "première": "S5", "terminale": "S6"}[m.group(2)], m.group(3)), s)
    s = re.sub(r"\((6e|5e|4e|3e|seconde|première|terminale)\)", lambda m: "(" + {"6e": "P6", "5e": "S1", "4e": "S2", "3e": "S3", "seconde": "S4", "première": "S5", "terminale": "S6"}[m.group(1)] + ")", s)
    s = re.sub(r"\ben Questionner le monde\b", "en éveil scientifique", s)
    s = re.sub(r"\bQuestionner le monde\b", "Éveil scientifique", s)
    s = re.sub(r"\ben Sciences et technologie\b", "en sciences", s)
    s = re.sub(r"\bSciences et technologie\b", "Sciences", s)
    s = re.sub(r"\b(en|de) (seconde|première|terminale)(?=\s*[,.;:)!?]|\s*$)",
               lambda m: m.group(1) + " " + {"seconde": "S4", "première": "S5", "terminale": "S6"}[m.group(2)], s)
    for a, b in FR_VILLES.items():
        s = re.sub(r"\b%s\b" % re.escape(a), b, s)
    for a, b in FR_MOTS:
        s = re.sub(a, b, s)
    return s


FR_LEAKS = ["3018", "NSI", "SNT", "CNIL", "Éducation nationale", "collège", "lycée", "brevet", "baccalauréat", " bac ", "France", "Français", "TVA", "SMIC", "Smic",
            "cycle 2", "cycle 3", "cycle 4", "BO ", "eduscol", "Eduscol", "académie", "Marseille", "département", "Paris",
            " CP", "CE1", "CE2", "CM1", "CM2", "soixante-dix", "quatre-vingt-dix", "soixante et onze", "SNCF", "La Poste", "francs"]


# Français（国語）：文学の事実（France・Paris など）は変えない。学年・試験の名前だけ
FRA_DROP = ["dictée au brevet", "points au brevet", "épreuve du brevet", "épreuve anticipée", "oral du bac", "écrit du bac", "coefficient"]
FRA_PRE = [(r"Combien de points vaut la dictée au brevet(\s?)\?", r"L’orthographe compte-t-elle au CE1D\1?"),
           (r"La dictée fait partie de l’épreuve de français", "Oui : l’orthographe fait partie de l’épreuve de français"),
           (r"\bau brevet\b", "au CE1D"), (r"\bdu brevet\b", "du CE1D"), (r"\ble brevet\b", "le CE1D"), (r"\bbrevet\b", "CE1D"),
           (r"\bau bac\b", "aux examens"), (r"\bdu bac\b", "des examens"), (r"\ble bac\b", "les examens"), (r"\bLe bac\b", "Les examens"),
           (r"\bAu bac\b", "Aux examens"), (r"\bbac de français\b", "examen de français"), (r"\bbac\b", "examens"),
           (r"\bprogramme de français du cycle [234]\b", "référentiel de français"), (r"\bau collège\b", "dans le secondaire"), (r"\bau lycée\b", "dans le secondaire supérieur"),
           (r"\bdu collège\b", "du secondaire"), (r"\bdu lycée\b", "du secondaire supérieur"), (r"\bcollégiens?\b", "élèves"), (r"\blycéens?\b", "élèves"),
           (r"\bcycle [234]\b", "tronc commun")]
FRA_LEAKS = ["Éducation nationale", "collège", "lycée", "brevet", "baccalauréat", " bac ", "cycle 2", "cycle 3", "cycle 4", "BO ", "eduscol", "Eduscol",
             " CP", "CE1", "CE2", "CM1", "CM2", "soixante-dix", "quatre-vingt-dix", "soixante et onze"]


def _fra_node(s):
    for a, b in FRA_PRE:
        s = re.sub(a, b, s)
    s = septante(s)
    s = re.sub(r"\bdîner(s?)\b", r"souper\1", s)
    s = re.sub(r"\b(CP|CE1|CE2|CM1|CM2)\b", lambda m: GRADE_FR[m.group(1)], s)
    s = re.sub(r"\((6e|5e|4e|3e|seconde|première|terminale)\)", lambda m: "(" + {"6e": "P6", "5e": "S1", "4e": "S2", "3e": "S3", "seconde": "S4", "première": "S5", "terminale": "S6"}[m.group(1)] + ")", s)
    s = re.sub(r"\b(en|de) (6e|5e|4e|3e)\b(?=\s*[,.;:)!?]|\s*$)", lambda m: m.group(1) + " " + {"6e": "P6", "5e": "S1", "4e": "S2", "3e": "S3"}[m.group(2)], s)
    s = re.sub(r"\b(en|de) (seconde|première|terminale)(?=\s*[,.;:)!?]|\s*$)",
               lambda m: m.group(1) + " " + {"seconde": "S4", "première": "S5", "terminale": "S6"}[m.group(2)], s)
    return s


# ------------------------------------------------------------ gemeinsam
def apply(s, node):
    if not isinstance(s, str):
        return s
    parts = re.split(r"(<[^>]*>)", s)
    out = []
    for p in parts:
        if p.startswith("<"):
            p = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % node(m.group(1)).replace("'", "’"), p)
            out.append(p)
        else:
            out.append(node(p))
    return "".join(out)


def strip_tags(s):
    return re.sub(r"<[^>]*>", " ", s)


def leaks(s, lst):
    t = " " + strip_tags(s) + " "
    out = []
    for w in lst:
        if w[:1].isalnum() and w[-1:].isalnum():
            if re.search(r"(?<!\w)%s(?!\w)" % re.escape(w), t):
                out.append(w)
        elif w in t:
            out.append(w)
    return out
