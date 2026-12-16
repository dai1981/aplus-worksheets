# -*- coding: utf-8 -*-
"""Units van het eindexamen voor nl_exam.py: U(slug, dom, title, short, kb, ks, std, what, src[, tab]).
src: [(soort, grade, slug)]  m = nl_run (rekenen), s = nl_sci, l = nl_ned, e = en_nl_<grade>, x = nl_exam_own (gewicht)."""


def U(slug, dom, title, short, kb, ks, std, what, src, tab=None):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src, tab=tab)


def m(g, *slugs):
    return [("m", g, s) for s in slugs]


def s(g, *slugs):
    return [("s", g, x) for x in slugs]


def l(g, *slugs):  # noqa: E741
    return [("l", g, x) for x in slugs]


def e(g, *slugs):
    return [("e", g, x) for x in slugs]


def x(w, *names):
    return [("x", w, n) for n in names]


WA, WB, K3 = "wiskunde-a", "wiskunde-b", "klas-3"

WISKUNDE_A = [
    U("algebra-en-formules", "Algebraïsche vaardigheden", "Formules en algebraïsche vaardigheden", "Formules en algebra",
      "Wat je links doet, doe je ook rechts.",
      "Formules herleiden en invullen, haakjes wegwerken, ontbinden in factoren en vergelijkingen oplossen.",
      "De kandidaat herleidt formules, werkt met haakjes en lost vergelijkingen op.",
      "formules, haakjes, ontbinden, vergelijkingen",
      m(WA, "formules-herleiden") + m(K3, "merkwaardige-producten", "ontbinden-in-factoren", "kwadratische-vergelijkingen")),
    U("telproblemen-en-kansen", "Statistiek en kansrekening", "Telproblemen en kansrekening", "Telproblemen en kansen",
      "P(gebeurtenis) = gunstig : mogelijk.",
      "Boomdiagrammen, permutaties en combinaties, kansen bij trekken met en zonder terugleggen, complementregel en somregel.",
      "De kandidaat telt mogelijkheden en berekent kansen.",
      "tellen, permutaties, combinaties, kansregels",
      m(WA, "telproblemen", "kansrekening")),
    U("lineaire-en-exponentiele-verbanden", "Verbanden", "Lineaire en exponentiële verbanden", "Lineair en exponentieel",
      "Lineair: steeds + a; exponentieel: steeds × g.",
      "Lineaire formules en grafieken, groeifactor en groeipercentage, exponentiële groei en verval, verdubbelings- en halveringstijd.",
      "De kandidaat herkent lineaire en exponentiële verbanden en rekent met groeifactoren.",
      "lineair, groeifactor, groeipercentage, exponentiële groei",
      m(WA, "lineaire-en-exponentiele-verbanden") + m(K3, "exponentiele-groei")),
    U("machtsverbanden-en-logaritmen", "Verbanden", "Machtsverbanden en logaritmen", "Machten en logaritmen",
      "ᵍlog(a) = b betekent gᵇ = a.",
      "Rekenregels voor machten, machtsverbanden, logaritmen en exponentiële vergelijkingen oplossen.",
      "De kandidaat rekent met machten en logaritmen en lost exponentiële vergelijkingen op.",
      "machten, machtsverbanden, logaritmen, exponentiële vergelijkingen",
      m(WA, "machtsverbanden-en-logaritmen") + m(K3, "wetenschappelijke-notatie")),
    U("veranderingen-en-afgeleide", "Veranderingen", "Veranderingen en de afgeleide", "Veranderingen",
      "Helling van de grafiek = snelheid van verandering.",
      "Toenamediagrammen, gemiddelde en momentane verandering, differentiequotiënt, afgeleide en extremen.",
      "De kandidaat beschrijft veranderingen en berekent hellingen met de afgeleide.",
      "toename, differentiequotiënt, afgeleide, extremen",
      m(WA, "veranderingen-en-afgeleide")),
    U("statistiek", "Statistiek en kansrekening", "Beschrijvende statistiek", "Statistiek",
      "Gemiddelde, mediaan en modus vat je data samen.",
      "Centrummaten, spreidingsmaten, kwartielen en boxplots, frequentieverdelingen en standaardafwijking.",
      "De kandidaat vat data samen met centrum- en spreidingsmaten en vergelijkt verdelingen.",
      "gemiddelde, mediaan, kwartielen, boxplot, standaardafwijking",
      m(WA, "centrum-en-spreiding") + m(K3, "kwartielen-en-boxplots")),
    U("binomiale-verdeling", "Statistiek en kansrekening", "De binomiale verdeling", "Binomiale verdeling",
      "P(X = k) = (n boven k) · pᵏ · (1 − p)ⁿ⁻ᵏ.",
      "Binomiale kansexperimenten, kansen berekenen, verwachtingswaarde n · p en toetsen.",
      "De kandidaat herkent een binomiaal kansexperiment en berekent kansen en verwachtingen.",
      "binomiaal, kansen, verwachtingswaarde",
      m(WA, "binomiale-verdeling", "kansrekening")),
    U("normale-verdeling", "Statistiek en kansrekening", "De normale verdeling", "Normale verdeling",
      "Binnen μ ± σ ligt ongeveer 68% van de waarnemingen.",
      "Klokvorm, gemiddelde en standaardafwijking, vuistregels 68% en 95%, kansen en grenzen berekenen.",
      "De kandidaat rekent met de normale verdeling en de vuistregels.",
      "klokvorm, μ en σ, vuistregels, kansen",
      m(WA, "normale-verdeling", "centrum-en-spreiding")),
]

WISKUNDE_B = [
    U("vergelijkingen-en-ongelijkheden", "Algebraïsche vaardigheden", "Vergelijkingen en ongelijkheden", "Vergelijkingen",
      "Eerst gelijkstellen, dan met de grafiek het interval kiezen.",
      "Kwadratische, wortel- en gebroken vergelijkingen, ongelijkheden en stelsels oplossen.",
      "De kandidaat lost vergelijkingen en ongelijkheden algebraïsch en met grafieken op.",
      "vergelijkingen, ongelijkheden, stelsels",
      m(WB, "vergelijkingen-en-ongelijkheden") + m(K3, "kwadratische-vergelijkingen", "ongelijkheden", "stelsels-van-vergelijkingen")),
    U("functies-en-transformaties", "Functies en grafieken", "Functies, grafieken en transformaties", "Functies",
      "f(x − a) schuift a naar rechts; f(x) + b schuift b omhoog.",
      "Standaardfuncties, domein en bereik, translaties, vermenigvuldigen ten opzichte van de assen en parabolen.",
      "De kandidaat herkent standaardfuncties en beschrijft transformaties van grafieken.",
      "standaardfuncties, domein, translatie, vermenigvuldiging",
      m(WB, "functies-en-transformaties") + m(K3, "parabolen")),
    U("exponentiele-functies-en-logaritmen", "Functies en grafieken", "Exponentiële functies en logaritmen", "Exponenten en logaritmen",
      "ln(eˣ) = x en eˡⁿ ˣ = x.",
      "Exponentiële functies, het getal e, logaritmen en rekenregels, exponentiële en logaritmische vergelijkingen.",
      "De kandidaat werkt met exponentiële en logaritmische functies en lost vergelijkingen op.",
      "eˣ, ln, rekenregels, vergelijkingen",
      m(WB, "exponentiele-functies-en-logaritmen")),
    U("differentieren", "Differentiaal- en integraalrekening", "Differentiëren", "Differentiëren",
      "(xⁿ)′ = n · xⁿ⁻¹; kettingregel: f′(g(x)) · g′(x).",
      "Afgeleide functies, somregel, productregel, quotiëntregel en kettingregel.",
      "De kandidaat differentieert functies met de rekenregels.",
      "afgeleide, productregel, quotiëntregel, kettingregel",
      m(WB, "differentieren")),
    U("raaklijnen-en-extremen", "Differentiaal- en integraalrekening", "Raaklijnen, extremen en optimaliseren", "Raaklijnen en extremen",
      "Extreem: f′(x) = 0 en f′ wisselt van teken.",
      "Raaklijnen opstellen, toppen en buigpunten, extremen berekenen en optimaliseringsproblemen.",
      "De kandidaat gebruikt de afgeleide voor raaklijnen, extremen en optimaliseren.",
      "raaklijn, top, buigpunt, optimaliseren",
      m(WB, "raaklijnen-en-extremen", "differentieren")),
    U("integreren-en-oppervlakte", "Differentiaal- en integraalrekening", "Integreren, oppervlakte en inhoud", "Integreren",
      "∫ xⁿ dx = xⁿ⁺¹ : (n + 1) + c.",
      "Primitieven, bepaalde integralen, oppervlakte onder en tussen grafieken en inhoud van omwentelingslichamen.",
      "De kandidaat bepaalt primitieven en berekent oppervlakten met integralen.",
      "primitieve, bepaalde integraal, oppervlakte",
      m(WB, "integreren-en-oppervlakte") + x(60, "w_int")),
    U("goniometrische-functies", "Goniometrie", "Goniometrische functies", "Goniometrische functies",
      "y = a sin(b(x − c)) + d: periode 2π : b.",
      "Eenheidscirkel en radialen, sinus en cosinus, periode, amplitude, evenwichtsstand en sinusoïden.",
      "De kandidaat beschrijft sinusoïden met periode, amplitude en evenwichtsstand.",
      "radialen, eenheidscirkel, periode, amplitude",
      m(WB, "goniometrische-functies") + m(K3, "sinus-cosinus-en-tangens")),
    U("goniometrische-vergelijkingen", "Goniometrie", "Goniometrische vergelijkingen en formules", "Goniometrische vergelijkingen",
      "sin(A) = sin(B) → A = B + k · 2π of A = π − B + k · 2π.",
      "Exacte waarden, goniometrische vergelijkingen, somformules en verdubbelingsformules.",
      "De kandidaat lost goniometrische vergelijkingen exact op.",
      "exacte waarden, vergelijkingen, formules",
      m(WB, "goniometrische-vergelijkingen", "goniometrische-functies")),
    U("vectoren-en-hoeken", "Meetkunde met coördinaten", "Vectoren, hoeken en afstanden", "Vectoren",
      "a · b = |a| · |b| · cos φ; loodrecht als a · b = 0.",
      "Vectoren, inproduct, hoeken tussen lijnen, afstanden en vectorvoorstellingen.",
      "De kandidaat rekent met vectoren en het inproduct aan hoeken en afstanden.",
      "vectoren, inproduct, hoek, afstand",
      m(WB, "vectoren-en-hoeken") + m(K3, "gelijkvormigheid")),
    U("lijnen-en-cirkels", "Meetkunde met coördinaten", "Lijnen en cirkels", "Lijnen en cirkels",
      "Cirkel: (x − a)² + (y − b)² = r².",
      "Vergelijkingen van lijnen, snijpunten, afstanden, cirkelvergelijkingen en raaklijnen aan cirkels.",
      "De kandidaat werkt met vergelijkingen van lijnen en cirkels.",
      "lijnen, snijpunten, cirkels, raaklijnen",
      m(WB, "lijnen-en-cirkels", "vectoren-en-hoeken")),
]

K1, K2 = "klas-1", "klas-2"
BI, NA_, SK = "biologie", "natuurkunde", "scheikunde"

BIOLOGIE = [
    U("cellen-dna-en-erfelijkheid", "Erfelijkheid en evolutie", "Cellen, DNA en erfelijkheid", "DNA en erfelijkheid",
      "DNA → RNA → eiwit.",
      "Celbouw, DNA en eiwitsynthese, celdeling, kruisingen, X-chromosomale overerving en populatiegenetica.",
      "De kandidaat legt eiwitsynthese uit en voorspelt de uitkomst van kruisingen.",
      "cel, DNA, eiwitsynthese, kruisingen, Hardy-Weinberg",
      s(BI, "dna-en-eiwitsynthese", "genetica-en-kruisingen") + s(K3, "erfelijkheid-en-dna", "evolutie") + s(K1, "cellen-en-de-microscoop") +
      x(60, "b_dna", "b_kruising", "g_cel", "b_tf") + x(30, "b_populatie")),
    U("stofwisseling-en-ecologie", "Ecologie en stofwisseling", "Stofwisseling en ecologie", "Stofwisseling en ecologie",
      "Fotosynthese legt energie vast; dissimilatie geeft die vrij.",
      "Enzymen, fotosynthese en dissimilatie, voedselketens en -piramides, kringlopen en populaties.",
      "De kandidaat beschrijft de stofwisseling van organismen en de energiestroom in ecosystemen.",
      "enzymen, fotosynthese, dissimilatie, voedselweb, populaties",
      s(BI, "stofwisseling-en-enzymen", "ecologie-en-populaties") + s(K1, "ecosystemen-en-voedselwebben", "ordenen-van-organismen") +
      x(60, "g_eco", "g_cel", "b_populatie", "b_tf")),
    U("regeling-en-zintuigen", "Regeling", "Hormonen, zenuwstelsel en homeostase", "Regeling",
      "Negatieve terugkoppeling houdt het interne milieu stabiel.",
      "Homeostase, hormonen en terugkoppeling, het zenuwstelsel, reflexen en zintuigen.",
      "De kandidaat legt uit hoe hormonen en het zenuwstelsel het lichaam regelen.",
      "homeostase, hormonen, terugkoppeling, zenuwstelsel, zintuigen",
      s(BI, "homeostase-en-hormonen", "zenuwstelsel-en-zintuigen") + s(K2, "zintuigen-en-zenuwstelsel") + x(60, "g_mens", "b_tf")),
    U("mens-gezondheid-en-afweer", "Mens en gezondheid", "Afweer, voeding en bloedsomloop", "Afweer en gezondheid",
      "Geheugencellen zorgen voor immuniteit.",
      "Aspecifieke en specifieke afweer, vaccinatie, vertering, bloedsomloop en ademhaling.",
      "De kandidaat beschrijft de afweer, de vertering en de bloedsomloop van de mens.",
      "afweer, vaccinatie, vertering, bloedsomloop, ademhaling",
      s(BI, "afweer-en-immuunsysteem") + s(K2, "voeding-en-vertering", "bloedsomloop-en-ademhaling") + x(60, "g_mens", "b_tf", "b_populatie")),
]

NATUURKUNDE = [
    U("mechanica", "Mechanica", "Beweging, krachten en energie", "Mechanica",
      "F_res = m · a; energie blijft behouden.",
      "Snelheid en versnelling, vrije val, de wetten van Newton, arbeid, energie, vermogen en cirkelbeweging.",
      "De kandidaat beschrijft bewegingen en rekent met krachten, arbeid en energie.",
      "snelheid, versnelling, Newton, arbeid, energie, cirkelbeweging",
      s(NA_, "beweging-en-krachten", "arbeid-en-energie", "cirkelbeweging-en-gravitatie") + s(K2, "krachten-en-beweging") + s(K3, "snelheid-en-beweging", "energie-en-vermogen") +
      x(60, "n_beweging", "n_kracht", "n_energie", "n_cirkel", "g_natuurkunde", "n_tf")),
    U("elektriciteit", "Elektriciteit", "Elektrische schakelingen", "Elektriciteit",
      "U = I · R en P = U · I.",
      "Spanning, stroom en weerstand, serie- en parallelschakelingen, vermogen, energie in kWh en lading.",
      "De kandidaat rekent aan elektrische schakelingen en energieverbruik.",
      "spanning, stroom, weerstand, serie, parallel, vermogen",
      s(NA_, "elektrische-schakelingen") + s(K2, "elektrische-schakelingen") + x(60, "n_elek", "g_natuurkunde", "n_tf")),
    U("trillingen-golven-en-straling", "Golven en straling", "Trillingen, golven en straling", "Golven en straling",
      "v = f · λ; na elke halveringstijd blijft de helft over.",
      "Trillingen, golven en geluid, licht, ioniserende straling, halveringstijd en bescherming.",
      "De kandidaat rekent met golven en beschrijft ioniserende straling en halveringstijd.",
      "trilling, frequentie, golflengte, geluid, straling, halveringstijd",
      s(NA_, "trillingen-en-golven", "ioniserende-straling") + s(K2, "geluid-en-trillingen") + s(K1, "licht-en-spiegels") +
      x(60, "n_golf", "n_straling", "g_natuurkunde", "n_tf")),
    U("warmte-en-materie", "Materie en warmte", "Warmte, druk en gassen", "Warmte en gassen",
      "Q = c · m · ΔT en p · V = constant (bij gelijke T).",
      "Dichtheid, druk, warmte en soortelijke warmte, faseovergangen, gaswetten en het deeltjesmodel.",
      "De kandidaat rekent met dichtheid, druk, warmte en gaswetten.",
      "dichtheid, druk, soortelijke warmte, faseovergangen, gassen",
      s(NA_, "gassen-en-warmte") + s(K1, "faseovergangen-en-temperatuur", "massa-volume-en-dichtheid") + x(60, "n_warmte", "n_kracht", "g_natuurkunde", "n_tf")),
]

SCHEIKUNDE = [
    U("atoombouw-en-bindingen", "Stoffen en deeltjes", "Atoombouw, periodiek systeem en bindingen", "Atoombouw en bindingen",
      "Atoomnummer = aantal protonen.",
      "Protonen, neutronen en elektronen, isotopen, ionen, het periodiek systeem en atoom-, ion-, metaal- en molecuulbindingen.",
      "De kandidaat beschrijft de bouw van atomen en verklaart stofeigenschappen uit bindingen.",
      "atoombouw, isotopen, ionen, periodiek systeem, bindingen",
      s(SK, "atoombouw-en-periodiek-systeem", "bindingen-en-stofeigenschappen") + s(K3, "atomen-en-moleculen") + x(60, "c_atoom", "g_scheikunde", "c_tf")),
    U("chemisch-rekenen", "Reacties", "Chemisch rekenen en reacties", "Chemisch rekenen",
      "n = m : M en c = n : V.",
      "Reactievergelijkingen, molaire massa, mol, molariteit, massapercentage en rendement.",
      "De kandidaat rekent met de mol bij chemische reacties.",
      "reactievergelijking, mol, molaire massa, molariteit, rendement",
      s(SK, "rekenen-met-de-mol") + s(K3, "chemische-reacties") + x(60, "c_mol", "c_rend", "g_scheikunde", "c_tf")),
    U("zuren-basen-en-redox", "Reacties", "Zuren, basen en redoxreacties", "Zuren, basen en redox",
      "pH = −log [H₃O⁺]; een reductor staat elektronen af.",
      "Zuren en basen, pH-berekeningen, zuur-basereacties, oxidatoren en reductoren, oxidatiegetallen en elektrochemische cellen.",
      "De kandidaat rekent met de pH en stelt zuur-base- en redoxreacties op.",
      "zuren, basen, pH, oxidator, reductor, oxidatiegetal",
      s(SK, "zuren-en-basen", "redoxreacties") + x(60, "c_ph", "c_ox", "g_scheikunde", "c_tf")),
    U("evenwicht-en-koolstofchemie", "Reacties en koolstofchemie", "Reactiesnelheid, evenwicht en koolstofchemie", "Evenwicht en koolstofchemie",
      "Alkanen: CₙH₂ₙ₊₂.",
      "Reactiesnelheid, katalysatoren, chemisch evenwicht, koolwaterstoffen, functionele groepen, naamgeving en polymeren.",
      "De kandidaat verklaart reactiesnelheid en evenwicht en benoemt organische stoffen.",
      "reactiesnelheid, evenwicht, alkanen, functionele groepen, polymeren",
      s(SK, "reactiesnelheid-en-evenwicht", "koolstofchemie-en-polymeren") + x(60, "c_organisch", "g_scheikunde", "c_tf")),
]

K1n, K2n, K3n, G6, G7, G8 = "klas-1", "klas-2", "klas-3", "groep-6", "groep-7", "groep-8"

NEDERLANDS = [
    U("leesvaardigheid-en-tekstbegrip", "Leesvaardigheid", "Leesvaardigheid en tekstbegrip", "Leesvaardigheid",
      "Kernzinnen en signaalwoorden laten de opbouw zien.",
      "Tekstdoel en tekstsoort, kernzinnen, hoofdgedachte, signaalwoorden, verbanden en tekststructuren.",
      "De kandidaat bepaalt hoofdgedachte, opbouw en verbanden in zakelijke teksten.",
      "tekstdoel, kernzinnen, signaalwoorden, tekststructuren",
      l(K3n, "tekststructuren") + l(K1n, "kernzinnen-en-samenvatten") + l(G7, "signaalwoorden", "tekstsoorten-en-tekstdoelen", "verwijswoorden") + x(45, "g_taal")),
    U("argumentatie", "Argumentatieve vaardigheden", "Argumentatie en betogen", "Argumentatie",
      "Standpunt + argumenten; let op drogredenen.",
      "Standpunt en argumenten, feiten en meningen, argumentatiestructuren, drogredenen en de formele brief.",
      "De kandidaat herkent standpunten en argumenten en beoordeelt de argumentatie.",
      "standpunt, argumenten, feit en mening, drogredenen",
      l(K2n, "betogen-en-drogredenen") + l(G8, "feit-en-mening") + l(K3n, "formele-brief-en-e-mail", "stijl-en-register") + x(45, "g_taal")),
    U("spelling-en-taalverzorging", "Taalverzorging", "Werkwoordspelling en taalverzorging", "Spelling",
      "’t kofschip bepaalt -te of -de.",
      "Werkwoordspelling (tegenwoordige tijd, verleden tijd, voltooid deelwoord), d of t, trema, koppelteken, hoofdletters en leestekens.",
      "De kandidaat spelt werkwoorden en gebruikt leestekens correct.",
      "werkwoordspelling, d of t, trema, leestekens",
      l(G8, "werkwoordspelling-alles-op-een-rij") + l(K2n, "werkwoordspelling-lastige-gevallen", "komma-en-leestekens") + l(G7, "d-of-t") +
      l(K1n, "trema-koppelteken-en-hoofdletters") + x(45, "l_ww")),
    U("grammatica-en-zinsbouw", "Taalverzorging", "Grammatica en zinsbouw", "Grammatica",
      "De persoonsvorm verandert mee met de tijd.",
      "Woordsoorten, zinsdelen, hoofd- en bijzinnen, naamwoordelijk gezegde en verwijswoorden.",
      "De kandidaat benoemt woordsoorten en zinsdelen en bouwt correcte zinnen.",
      "woordsoorten, persoonsvorm, onderwerp, voorwerpen, bijzinnen",
      l(K1n, "woordsoorten-en-voornaamwoorden", "zinsontleding") + l(K2n, "naamwoordelijk-gezegde") + l(G8, "hoofdzinnen-en-bijzinnen") +
      l(G7, "lijdend-en-meewerkend-voorwerp") + l(G6, "persoonsvorm-onderwerp-gezegde") + x(45, "g_taal")),
    U("taal-stijl-en-literatuur", "Literatuur", "Stijl, beeldspraak en literatuur", "Stijl en literatuur",
      "Een metafoor vergelijkt zonder ‘als’.",
      "Stijlfiguren en beeldspraak, poëzie, vertelperspectief, literatuurgeschiedenis, taalvariatie en spreekwoorden.",
      "De kandidaat herkent stijlfiguren en plaatst teksten in de literatuurgeschiedenis.",
      "beeldspraak, poëzie, perspectief, literatuurgeschiedenis",
      l(K3n, "literatuurgeschiedenis", "taalvariatie-en-leenwoorden") + l(K2n, "poezie") + l(G8, "beeldspraak", "voorvoegsels-en-achtervoegsels") +
      l(K1n, "vertelperspectief-en-verhaalopbouw") + l(G6, "spreekwoorden-en-gezegden")),
]

K4, K5, K6 = "klas-4", "klas-5", "klas-6"

ENGELS = [
    U("tijden-en-if-zinnen", "Grammatica", "Tijden en if-zinnen", "Tijden en if-zinnen",
      "If + past perfect → would have + 3e vorm.",
      "Alle tijden, future perfect en continuous, if-zinnen type 1 tot en met 3 en gemengde if-zinnen.",
      "De kandidaat begrijpt en gebruikt de Engelse tijden en if-zinnen.",
      "tijden, future perfect, if-zinnen",
      e(K6, "tijden-en-if-zinnen-voor-het-examen") + e(K5, "alle-tijden-op-een-rij", "if-zinnen-op-een-rij", "gemengde-if-zinnen", "future-perfect-en-future-continuous") +
      e(K4, "if-zinnen-type-3")),
    U("passive-en-reported-speech", "Grammatica", "Passive en reported speech", "Passive en reported speech",
      "He said he was tired: de tijd gaat een stap terug.",
      "Passive in alle tijden, passive met reporting verbs, indirecte rede, indirecte vragen en verzoeken.",
      "De kandidaat herkent en gebruikt de passive en de indirecte rede.",
      "passive, reporting verbs, indirecte rede",
      e(K6, "passive-met-reporting-verbs", "reported-speech-en-passive-voor-het-examen") + e(K5, "reporting-verbs") +
      e(K4, "passive-in-alle-tijden", "indirecte-vragen-en-verzoeken")),
    U("modale-werkwoorden-en-wensen", "Grammatica", "Modale werkwoorden en wensen", "Modals en wensen",
      "must have + 3e vorm: vermoeden over het verleden.",
      "Modale werkwoorden in het verleden, I wish en if only, it’s time, I’d rather en had better.",
      "De kandidaat drukt vermoedens, spijt en voorkeur uit met modale werkwoorden.",
      "must have, should have, I wish, had better",
      e(K5, "modale-werkwoorden-in-het-verleden", "i-wish-en-if-only", "it-s-time-i-d-rather-en-had-better")),
    U("zinsbouw-en-verbindingswoorden", "Grammatica", "Zinsbouw, inversie en verbindingswoorden", "Zinsbouw",
      "Although + zin; despite + zelfstandig naamwoord.",
      "Verbindingswoorden, deelwoordconstructies, inversie, cleft sentences en stijl.",
      "De kandidaat begrijpt de opbouw van complexe Engelse zinnen en de verbanden in teksten.",
      "verbindingswoorden, deelwoorden, inversie, cleft sentences",
      e(K6, "inversie", "nadruk-met-cleft-sentences", "zinsbouw-en-stijl") + e(K5, "verbindingswoorden-in-een-betoog") +
      e(K4, "verbindingswoorden", "deelwoordconstructies", "indirecte-vragen-en-verzoeken", "formele-brieven-en-e-mails") + e(K5, "typische-fouten-van-nederlandstaligen", "mediatie-en-formele-taal")),
    U("woordenschat", "Woordenschat", "Woordenschat en woordvorming", "Woordenschat",
      "Voor- en achtervoegsels veranderen betekenis en woordsoort.",
      "Woordvorming, phrasal verbs, collocaties en woordenschat over werk, techniek, economie en globalisering.",
      "De kandidaat leidt de betekenis van onbekende woorden af uit vorm en context.",
      "woordvorming, phrasal verbs, collocaties, thematische woordenschat",
      e(K6, "woordenschat-voor-het-examen", "woordenschat-economie-en-werk") + e(K5, "collocaties-en-phrasal-verbs", "woordenschat-techniek-en-maatschappij", "woordenschat-globalisering-en-migratie") +
      e(K4, "woordvorming", "phrasal-verbs", "woordenschat-werk-en-maatschappij")),
    U("leesvaardigheid", "Leesvaardigheid", "Leesvaardigheid Engels", "Leesvaardigheid",
      "Zoek in de tekst de zin die het antwoord onderbouwt.",
      "Hoofdgedachte, specifieke informatie, betekenis uit de context, tekstverbanden en de mening van de schrijver.",
      "De kandidaat begrijpt Engelse zakelijke en betogende teksten.",
      "hoofdgedachte, details, context, tekstverbanden",
      e(K6, "leesvaardigheid-complexe-teksten") + e(K5, "leesvaardigheid-betoog-en-mening") + e(K4, "leesvaardigheid")),
    U("typische-fouten-en-formele-taal", "Schrijfvaardigheid", "Typische fouten en formele taal", "Fouten en formele taal",
      "Let op: Dutch-English en valse vrienden.",
      "Typische fouten van Nederlandstaligen, formeel en informeel Engels, formele brieven en e-mails en mediatie.",
      "De kandidaat vermijdt typische fouten en kiest het juiste register.",
      "typische fouten, valse vrienden, formeel register, mediatie",
      e(K6, "typische-fouten-op-het-examen", "mediatie-en-formele-teksten", "mediatie-en-schrijven-voor-het-examen") +
      e(K5, "typische-fouten-van-nederlandstaligen", "mediatie-en-formele-taal", "alle-tijden-op-een-rij") + e(K4, "formele-brieven-en-e-mails", "indirecte-vragen-en-verzoeken")),
]


def _tab():
    for us in (BIOLOGIE, NATUURKUNDE, SCHEIKUNDE, NEDERLANDS):
        for u in us:
            u["tab"] = (0.12, 0.14)


_tab()

UNITS = {"nederlands": NEDERLANDS, "engels": ENGELS, "wiskunde-a": WISKUNDE_A, "wiskunde-b": WISKUNDE_B,
         "biologie": BIOLOGIE, "natuurkunde": NATUURKUNDE, "scheikunde": SCHEIKUNDE}
