# -*- coding: utf-8 -*-
"""Nederland / mens en natuur onderbouw vo (klas 1–3): biologie, natuurkunde en scheikunde (nask)."""
from nl_sci import H, nq, num

F = "Wat hoort bij ‘{k}’?"
B = "Waarbij hoort ‘{v}’?"


# ------------------------------------------------------------ rekenopgaven
def c_dichtheid(R):
    stof, rho = R.choice([("ijzer", 7.87), ("aluminium", 2.70), ("koper", 8.96), ("hout (eiken)", 0.75), ("ijs", 0.92), ("glas", 2.50), ("goud", 19.3), ("lood", 11.3)])
    r = R.random()
    if r < 0.4:
        V = R.choice([5, 10, 20, 25, 40, 50, 80, 100, 120, 200])
        m = rho * V
        return nq("Een blok %s heeft een volume van %d cm³. De dichtheid is %s g/cm³. Wat is de massa?" % (stof, V, num(rho)), m, [V / rho, rho + V, m / 10], "g",
                  "m = ρ × V = %s × %d = <b>%s g</b>." % (num(rho), V, num(m)))
    if r < 0.7:
        m = R.choice([54, 135, 270, 540, 79, 158, 395, 92, 46, 500, 250])
        V = m / rho
        return nq("Een voorwerp van %s heeft een massa van %d g. De dichtheid is %s g/cm³. Wat is het volume?" % (stof, m, num(rho)), V, [m * rho, m - rho, V * 10], "cm³",
                  "V = m : ρ = %d : %s = <b>%s cm³</b>." % (m, num(rho), num(V)))
    m = R.randint(20, 400)
    V = R.choice([10, 20, 25, 40, 50, 100])
    return nq("Een voorwerp heeft een massa van %d g en een volume van %d cm³. Wat is de dichtheid?" % (m, V), m / V, [V / m, m * V, m - V], "g/cm³",
              "ρ = m : V = %d : %d = <b>%s g/cm³</b>." % (m, V, num(m / V)))


def c_snelheid(R):
    r = R.random()
    if r < 0.35:
        s, t = R.choice([100, 200, 400, 800, 1500, 3000, 5000, 42000]), R.choice([10, 20, 25, 40, 50, 100, 120, 200, 300])
        v = s / t
        return nq("Een loper legt %s m af in %d s. Wat is de gemiddelde snelheid?" % (num(s), t), v, [t / s, s * t, v * 3.6], "m/s",
                  "v = s : t = %s : %d = <b>%s m/s</b>." % (num(s), t, num(v)))
    if r < 0.7:
        v, t = R.choice([30, 50, 60, 80, 90, 100, 120]), R.choice([0.5, 1.5, 2, 2.5, 3, 0.25, 4])
        s = v * t
        return nq("Een auto rijdt %d km/h. Hoe ver komt hij in %s uur?" % (v, num(t)), s, [v / t, v + t, s * 60], "km",
                  "s = v × t = %d × %s = <b>%s km</b>." % (v, num(t), num(s)))
    v = R.choice([5, 10, 12, 15, 20, 25, 30, 36])
    return nq("Hoeveel km/h is %d m/s?" % v, v * 3.6, [v / 3.6, v * 60, v * 1000], "km/h", "Keer 3,6: %d × 3,6 = <b>%s km/h</b>." % (v, num(v * 3.6)))


def c_kracht(R):
    r = R.random()
    if r < 0.5:
        m = R.choice([0.5, 1, 2, 2.5, 5, 10, 20, 40, 50, 60, 75])
        g = 9.81
        return nq("Hoe groot is de zwaartekracht op een voorwerp van %s kg? Gebruik g = 9,81 N/kg." % num(m), m * g, [m, m / g, m * 10 * 10], "N",
                  "Fz = m × g = %s × 9,81 = <b>%s N</b>." % (num(m), num(m * g)))
    a, b = R.randint(5, 80), R.randint(5, 80)
    if R.random() < 0.5:
        return nq("Twee mensen duwen in dezelfde richting tegen een kast: %d N en %d N. Hoe groot is de totale kracht?" % (a, b), a + b, [abs(a - b) if a != b else a, a * b, (a + b) / 2], "N",
                  "Zelfde richting: optellen. %d + %d = <b>%d N</b>." % (a, b, a + b))
    if a == b:
        return None
    return nq("Bij touwtrekken trekt de ene groep met %d N en de andere met %d N, in tegengestelde richting. Hoe groot is de resulterende kracht?" % (a, b), abs(a - b), [a + b, (a + b) / 2, max(a, b)], "N",
              "Tegengestelde richting: aftrekken. %d − %d = <b>%d N</b>." % (max(a, b), min(a, b), abs(a - b)))


def c_elektro(R):
    r = R.random()
    if r < 0.4:
        I, Rw = R.choice([0.1, 0.2, 0.25, 0.5, 1, 1.5, 2, 3]), R.choice([4, 6, 10, 12, 20, 24, 40, 50, 100])
        U = I * Rw
        return nq("Door een weerstand van %d Ω loopt een stroom van %s A. Hoe groot is de spanning?" % (Rw, num(I)), U, [Rw / I, I / Rw, U * 10], "V",
                  "U = I × R = %s × %d = <b>%s V</b>." % (num(I), Rw, num(U)))
    if r < 0.7:
        U, Rw = R.choice([1.5, 3, 4.5, 6, 9, 12, 24, 230]), R.choice([2, 3, 5, 6, 10, 15, 20, 30, 100])
        I = U / Rw
        return nq("Een lampje met een weerstand van %d Ω is aangesloten op %s V. Hoe groot is de stroom?" % (Rw, num(U)), I, [U * Rw, Rw / U, I * 10], "A",
                  "I = U : R = %s : %d = <b>%s A</b>." % (num(U), Rw, num(I)))
    U = R.choice([6, 12, 230])
    I = R.choice([0.5, 1, 2, 2.5, 4, 5, 8, 10])
    return nq("Een apparaat werkt op %d V en gebruikt een stroom van %s A. Hoe groot is het vermogen?" % (U, num(I)), U * I, [U / I, U + I, U * I / 1000], "W",
              "P = U × I = %d × %s = <b>%s W</b>." % (U, num(I), num(U * I)))


def c_energie(R):
    r = R.random()
    if r < 0.4:
        P = R.choice([5, 10, 40, 60, 100, 500, 1000, 1500, 2000, 2200])
        t = R.choice([0.5, 1, 2, 3, 4, 5, 8, 10])
        E = P * t / 1000
        return nq("Een apparaat van %s W staat %s uur aan. Hoeveel energie gebruikt het in kWh?" % (num(P), num(t)), E, [P * t, P / t / 1000, E * 10], "kWh",
                  "E = P × t = %s kW × %s h = <b>%s kWh</b>." % (num(P / 1000), num(t), num(E)))
    if r < 0.7:
        E = R.choice([2, 5, 10, 20, 50, 100, 150, 300])
        p = R.choice([0.25, 0.30, 0.35, 0.40])
        return nq("Je gebruikt %d kWh en 1 kWh kost € %s. Wat kost dat?" % (E, num(p).replace(".", ",")), E * p, [E / p, E + p, E * p * 10], "euro",
                  "%d × %s = <b>%s euro</b>." % (E, num(p), num(E * p)))
    nut, tot = R.choice([(20, 100), (30, 100), (45, 50), (90, 100), (60, 200), (25, 40), (80, 100), (35, 50)])
    return nq("Een lamp krijgt %d J elektrische energie en geeft %d J licht. Hoe groot is het rendement?" % (tot, nut), 100 * nut / tot, [100 * (tot - nut) / tot, nut, tot / nut], "%",
              "Rendement = nuttig : totaal × 100%% = %d : %d × 100%% = <b>%s%%</b>." % (nut, tot, num(100 * nut / tot)))


def c_temp(R):
    r = R.random()
    if r < 0.5:
        c = R.randint(-40, 120)
        return nq("Hoeveel kelvin is %s °C?" % num(c), c + 273, [c - 273, c, c + 100], "K", "T = %s + 273 = <b>%s K</b>." % (num(c), num(c + 273)))
    a, b = R.randint(-10, 30), R.randint(40, 100)
    return nq("Water wordt verwarmd van %s °C tot %d °C. Hoeveel graden stijgt de temperatuur?" % (num(a), b), b - a, [b + a if b + a != b - a else b, b, a + 10 if a + 10 != b - a else b + 1], "°C",
              "%d − %s = <b>%s °C</b>." % (b, "(%s)" % num(a) if a < 0 else num(a), num(b - a)))


def c_atoom(R):
    rows = [("H₂O", "2 waterstofatomen en 1 zuurstofatoom", 3), ("CO₂", "1 koolstofatoom en 2 zuurstofatomen", 3), ("CH₄", "1 koolstofatoom en 4 waterstofatomen", 5),
            ("NH₃", "1 stikstofatoom en 3 waterstofatomen", 4), ("C₆H₁₂O₆", "6 koolstof-, 12 waterstof- en 6 zuurstofatomen", 24), ("O₂", "2 zuurstofatomen", 2),
            ("C₂H₅OH", "2 koolstof-, 6 waterstof- en 1 zuurstofatoom", 9), ("NaCl", "1 natriumatoom en 1 chlooratoom", 2), ("H₂SO₄", "2 waterstof-, 1 zwavel- en 4 zuurstofatomen", 7),
            ("C₃H₈", "3 koolstofatomen en 8 waterstofatomen", 11), ("CaCO₃", "1 calcium-, 1 koolstof- en 3 zuurstofatomen", 5), ("HCl", "1 waterstofatoom en 1 chlooratoom", 2)]
    f, d, n = R.choice(rows)
    k = R.choice([1, 2, 3, 4, 5])
    if k == 1:
        return nq("Hoeveel atomen zitten er in één molecuul %s?" % f, n, [n + 1, n - 1 if n > 2 else n + 2, n * 2], "",
                  "%s bestaat uit %s: samen <b>%d atomen</b>." % (f, d, n))
    return nq("Hoeveel atomen zitten er in %d moleculen %s?" % (k, f), n * k, [n + k, n, n * k + k], "", "Eén molecuul heeft %d atomen. %d × %d = <b>%d</b>." % (n, k, n, n * k))


def c_massa(R):
    a, b = R.randint(5, 80), R.randint(5, 80)
    r = R.random()
    if r < 0.5:
        return nq("Bij een reactie in een gesloten vat reageert %d g stof A met %d g stof B. Hoeveel gram reactieproduct ontstaat?" % (a, b), a + b, [abs(a - b) if a != b else a, a * b, (a + b) / 2], "g",
                  "Wet van behoud van massa: %d + %d = <b>%d g</b>." % (a, b, a + b))
    t = a + b
    return nq("Bij een reactie ontstaat %d g product uit stof A en stof B. Er reageerde %d g stof A. Hoeveel gram stof B reageerde?" % (t, a), b, [t + a, a, t], "g",
              "Behoud van massa: %d − %d = <b>%d g</b>." % (t, a, b))


def c_erf(R):
    rows = [("Aa × Aa", {"AA": 25, "Aa": 50, "aa": 25}), ("Aa × aa", {"Aa": 50, "aa": 50}), ("AA × aa", {"Aa": 100}), ("AA × Aa", {"AA": 50, "Aa": 50})]
    cross, d = R.choice(rows)
    g = R.choice(["AA", "Aa", "aa"])
    p = d.get(g, 0)
    if R.random() < 0.5:
        return nq("Bij de kruising %s: hoe groot is de kans op een nakomeling met genotype %s?" % (cross, g), p, [p + 25 if p <= 75 else p - 25, 100 - p if 100 - p != p else 75, 50 if p != 50 else 25, 0 if p else 100], "%",
                  "Maak een kruisingsschema met 4 vakjes. Genotype %s komt in %d van de 4 vakjes voor: <b>%d%%</b>." % (g, p // 25, p))
    n = R.choice([8, 12, 20, 40, 60, 80, 100, 120, 200])
    v = n * p // 100
    return nq("Bij de kruising %s krijg je %d nakomelingen. Hoeveel verwacht je er met genotype %s?" % (cross, n, g), v, [n // 2 if v != n // 2 else n // 4, n // 4 if v != n // 4 else n * 3 // 4, n - v if n - v != v else n, n * 3 // 4], "",
              "De kans op %s is %d%%. %d%% van %d = <b>%d</b>." % (g, p, p, n, v))


def UNITS(grade):
    if grade == "klas-1":
        return K1()
    if grade == "klas-2":
        return K2()
    return K3()


# ============================================================ klas 1
def K1():
    return [
        H("BI", "cellen-en-de-microscoop", "Cellen en de microscoop", "Cellen",
          "Organismen zijn opgebouwd uit cellen. De delen van plantaardige en dierlijke cellen en hun functie kennen, en werken met een microscoop.",
          "de delen van een cel, plant- en diercellen en de microscoop",
          "Alle organismen bestaan uit cellen", "Een plantencel heeft een celwand en bladgroenkorrels, een dierlijke cel niet.",
          ["Alle levende wezens bestaan uit cellen. Een cel is de kleinste levende eenheid.",
           "Elke cel heeft een celmembraan, cytoplasma en meestal een celkern. Plantencellen hebben ook een celwand, een vacuole en bladgroenkorrels.",
           "Met een microscoop zie je cellen vergroot. De vergroting is de vergroting van het oculair keer die van het objectief."],
          [("Welke delen heeft een plantencel extra?", ["Vergelijk met een dierlijke cel."], "celwand, vacuole en bladgroenkorrels"),
           ("Oculair 10×, objectief 40×", ["10 × 40."], "400 keer vergroot")],
          [("Een dierlijke cel heeft een celwand", "Alleen plantencellen (en schimmels en bacteriën) hebben een celwand"), ("De celkern maakt suiker", "Suiker wordt gemaakt in de bladgroenkorrels")],
          [("Waarom heeft een plantencel een celwand?", "De stevige celwand geeft steun. Zo kan een plant rechtop staan zonder skelet."),
           ("Hoe maak je een preparaat?", "Leg een dun stukje (bijvoorbeeld uienvlies) in een druppel water op een objectglaasje en leg er voorzichtig een dekglaasje op.")],
          [("Delen van een cel",
            [("celkern", "regelt wat er in de cel gebeurt"), ("celmembraan", "laat stoffen de cel in en uit"), ("celwand", "geeft een plantencel stevigheid"),
             ("bladgroenkorrel", "maakt suiker met licht"), ("vacuole", "bevat celvocht"), ("cytoplasma", "de vloeistof waarin alles drijft"), ("mitochondrium", "zet suiker om in energie")],
            "Wat is de functie van de ‘{k}’?", "Welk deel van de cel ‘{v}’?", (), True),
           ("Gespecialiseerde cellen",
            [("spiercel", "kan samentrekken"), ("zenuwcel", "geeft signalen door"), ("rode bloedcel", "vervoert zuurstof"), ("huidcel", "beschermt het lichaam"),
             ("zaadcel", "zwemt met een staart"), ("eicel", "grote cel met reservevoedsel"), ("bladcel", "bevat veel bladgroenkorrels"), ("wortelhaarcel", "neemt water op uit de bodem")],
            "Wat is de taak van een ‘{k}’?", "Welke cel ‘{v}’?"),
           ("De microscoop",
            [("oculair", "de lens waar je doorheen kijkt"), ("objectief", "de lens vlak boven het preparaat"), ("objecttafel", "hier leg je het preparaat op"),
             ("lamp", "geeft licht door het preparaat"), ("grote stelschroef", "stelt grof scherp"), ("kleine stelschroef", "stelt fijn scherp"), ("diafragma", "regelt hoeveel licht er doorkomt")],
            "Wat is de functie van dit deel van de microscoop: ‘{k}’?", "Welk deel van de microscoop: ‘{v}’?", (), True)],
          ["Alle organismen bestaan uit cellen.", "Een plantencel heeft een celwand.", "Bladgroenkorrels maken suiker met behulp van licht.", "De celkern regelt de cel.",
           "Een dierlijke cel heeft geen celwand.", "De vergroting is oculair keer objectief.", "Een bacterie is één cel.", "Het celmembraan laat stoffen door."],
          [("Een dierlijke cel heeft bladgroenkorrels.", "Alleen plantencellen hebben bladgroenkorrels."), ("Cellen zie je zonder microscoop.", "De meeste cellen zijn te klein om zonder microscoop te zien."),
           ("De celwand regelt wat er in de cel gebeurt.", "Dat doet de celkern."), ("Een mens bestaat uit één cel.", "Een mens bestaat uit miljarden cellen."),
           ("Oculair 10× en objectief 10× geeft 20× vergroting.", "10 × 10 = 100× vergroting."), ("Een plantencel heeft geen celkern.", "Een plantencel heeft wel een celkern."),
           ("De vacuole maakt suiker.", "Suiker wordt in de bladgroenkorrels gemaakt."), ("Stenen bestaan uit cellen.", "Alleen levende organismen bestaan uit cellen.")],
          "cellen", "living-things-and-ecosystems"),
        H("BI", "ordenen-van-organismen", "Organismen ordenen en determineren", "Organismen ordenen",
          "Organismen indelen in rijken en groepen op grond van kenmerken, de groepen gewervelde dieren kennen en een determineertabel gebruiken.",
          "rijken, gewervelde dieren, ongewervelden en determineren",
          "Indelen op kenmerken", "Gewervelde dieren: vissen, amfibieën, reptielen, vogels en zoogdieren.",
          ["Organismen worden ingedeeld in rijken: dieren, planten, schimmels, bacteriën en protisten.",
           "Gewervelde dieren hebben een wervelkolom. Er zijn vijf groepen: vissen, amfibieën, reptielen, vogels en zoogdieren.",
           "Met een determineertabel vind je de naam van een organisme door steeds een keuze te maken tussen twee kenmerken."],
          [("Een dier met veren en een snavel", ["Veren hebben alleen vogels."], "een vogel"),
           ("Een dier met zes poten", ["Insecten hebben zes poten."], "een insect")],
          [("Een walvis is een vis", "Een walvis is een zoogdier: hij ademt met longen en zoogt zijn jongen"), ("Een spin is een insect", "Een spin heeft acht poten: het is een spinachtige")],
          [("Waarom ordenen biologen organismen?", "Er zijn miljoenen soorten. Door ze in groepen te verdelen kun je ze vergelijken, herkennen en er afspraken over maken."),
           ("Wat is een soort?", "Een groep organismen die samen vruchtbare nakomelingen kan krijgen, zoals alle honden of alle mensen.")],
          [("Kenmerken van gewervelde dieren",
            [("vissen", "kieuwen en schubben"), ("amfibieën", "een vochtige, kale huid"), ("reptielen", "droge schubben op het land"), ("vogels", "veren en een snavel"),
             ("zoogdieren", "haren en zogen hun jongen")], "Welk kenmerk hoort bij ‘{k}’?", "Welke groep heeft ‘{v}’?"),
           ("Welke groep?", {"zoogdieren": ["walvis", "vleermuis", "egel", "mens", "dolfijn", "kat"], "vogels": ["pinguïn", "struisvogel", "mus", "uil", "kip", "meeuw"],
                             "reptielen": ["hagedis", "slang", "schildpad", "krokodil", "kameleon"], "amfibieën": ["kikker", "pad", "salamander", "watersalamander"],
                             "vissen": ["haring", "haai", "zalm", "kabeljauw", "goudvis"]}),
           ("Ongewervelde dieren",
            [("insecten", "zes poten en drie lichaamsdelen"), ("spinachtigen", "acht poten"), ("kreeftachtigen", "een harde schaal en veel poten, vaak in water"),
             ("weekdieren", "een zacht lichaam, vaak met een schelp"), ("wormen", "een lang lichaam zonder poten"), ("duizendpoten", "heel veel poten aan elk segment")],
            "Welk kenmerk hoort bij ‘{k}’?", "Welke groep heeft ‘{v}’?")],
          ["Een walvis is een zoogdier.", "Een spin heeft acht poten.", "Een kikker is een amfibie.", "Vogels hebben veren.", "Een slang is een reptiel.",
           "Een paddenstoel hoort bij de schimmels.", "Een slak is een weekdier.", "Een vleermuis is een zoogdier."],
          [("Een vleermuis is een vogel.", "Een vleermuis is een zoogdier."), ("Een spin is een insect.", "Een spin is een spinachtige."), ("Een dolfijn is een vis.", "Een dolfijn is een zoogdier."),
           ("Een paddenstoel is een plant.", "Een paddenstoel is een schimmel."), ("Een kikker is een reptiel.", "Een kikker is een amfibie."), ("Insecten hebben acht poten.", "Insecten hebben zes poten."),
           ("Een pinguïn is een zoogdier.", "Een pinguïn is een vogel."), ("Een slak is een insect.", "Een slak is een weekdier.")],
          "het ordenen van organismen", "living-things-and-ecosystems"),
        H("BI", "ecosystemen-en-voedselwebben", "Ecosystemen en voedselwebben", "Ecosystemen",
          "Een ecosysteem beschrijven met biotische en abiotische factoren, voedselketens en voedselwebben opstellen en de rol van producenten, consumenten en reducenten kennen.",
          "biotische en abiotische factoren, voedselketens en kringlopen",
          "Producenten, consumenten en reducenten", "Planten maken voedsel, dieren eten het, reducenten ruimen op.",
          ["Een ecosysteem bestaat uit levende (biotische) en niet-levende (abiotische) factoren, zoals licht, water en temperatuur.",
           "In een voedselketen staat een producent (plant) vooraan. Daarna komen consumenten: planteneters, vleeseters.",
           "Reducenten (bacteriën en schimmels) breken dode resten af tot stoffen die planten weer opnemen."],
          [("gras → konijn → vos", ["Gras is de producent."], "konijn is een consument van de eerste orde"),
           ("Is temperatuur biotisch of abiotisch?", ["Temperatuur leeft niet."], "abiotisch")],
          [("De pijl wijst naar wie wordt gegeten", "De pijl wijst naar wie eet: gras → konijn"), ("Schimmels zijn producenten", "Schimmels zijn reducenten")],
          [("Wat gebeurt er als één soort verdwijnt?", "Dan verandert het hele voedselweb. Dieren die die soort aten, krijgen minder voedsel; de prooi ervan kan juist toenemen."),
           ("Waarom zijn reducenten belangrijk?", "Zonder reducenten zouden dode planten en dieren blijven liggen en zouden voedingsstoffen niet terugkomen in de bodem.")],
          [("Rollen in het ecosysteem",
            [("producent", "maakt zelf voedsel met zonlicht"), ("consument van de eerste orde", "eet planten"), ("consument van de tweede orde", "eet planteneters"),
             ("reducent", "breekt dode resten af"), ("roofdier", "jaagt op andere dieren"), ("aaseter", "eet dode dieren")], "Wat doet een ‘{k}’?", "Hoe heet een organisme dat ‘{v}’?"),
           ("Biotisch of abiotisch?", {"biotische factoren": ["konijnen", "gras", "bacteriën", "vossen", "schimmels", "regenwormen"],
                                       "abiotische factoren": ["licht", "temperatuur", "regenval", "zuurgraad van de bodem", "wind", "zoutgehalte van het water"]}),
           ("Planteneter, vleeseter of alleseter?", {"planteneters": ["konijn", "koe", "rups", "bladluis", "ree", "slak"],
                                                     "vleeseters": ["vos", "sperwer", "spin", "reiger", "uil", "lieveheersbeestje"],
                                                     "alleseters": ["mens", "merel", "varken", "das", "bruine rat", "kraai"]})],
          ["Planten zijn producenten.", "Schimmels zijn reducenten.", "Licht is een abiotische factor.", "In een voedselketen wijst de pijl naar de eter.", "Een vos is een vleeseter.",
           "Reducenten breken dode resten af.", "Een voedselweb bestaat uit meerdere voedselketens.", "Zonder planten is er geen voedsel voor de andere organismen."],
          [("Een konijn is een producent.", "Een konijn is een consument."), ("Temperatuur is een biotische factor.", "Temperatuur is abiotisch."),
           ("Schimmels maken voedsel met zonlicht.", "Schimmels zijn reducenten."), ("De pijl wijst naar het dier dat wordt gegeten.", "De pijl wijst naar het dier dat eet."),
           ("Een voedselketen begint met een vleeseter.", "Een voedselketen begint met een producent."), ("Bacteriën zijn abiotisch.", "Bacteriën leven: ze zijn biotisch."),
           ("Een vos eet gras.", "Een vos is een vleeseter."), ("Dode bladeren blijven altijd liggen.", "Reducenten breken ze af.")],
          "ecosystemen", "living-things-and-ecosystems"),
        H("NK", "faseovergangen-en-temperatuur", "Fasen, faseovergangen en temperatuur", "Faseovergangen",
          "De drie fasen van stoffen (vast, vloeibaar, gas) beschrijven met het molecuulmodel, de faseovergangen benoemen en rekenen met temperatuur in °C en kelvin.",
          "vast, vloeibaar en gas, smelten en verdampen, °C en kelvin",
          "Smelten, stollen, verdampen, condenseren", "Bij verwarmen bewegen moleculen sneller.",
          ["Een stof kan vast, vloeibaar of een gas zijn. In een vaste stof zitten de moleculen dicht op elkaar en trillen ze op hun plek.",
           "Faseovergangen: smelten (vast → vloeibaar), stollen (vloeibaar → vast), verdampen (vloeibaar → gas), condenseren (gas → vloeibaar), sublimeren en rijpen.",
           "Water smelt bij 0 °C en kookt bij 100 °C. In kelvin tel je 273 op: 0 °C = 273 K."],
          [("Ijs wordt water", ["Van vast naar vloeibaar."], "smelten"), ("20 °C in kelvin", ["20 + 273."], "293 K")],
          [("Bij condenseren wordt een stof een gas", "Bij condenseren wordt een gas vloeibaar"), ("Moleculen worden groter bij verwarmen", "Ze bewegen sneller en verder uit elkaar")],
          [("Waarom beslaat een koude fles?", "Waterdamp uit de lucht koelt af tegen de fles en condenseert tot kleine druppels water."),
           ("Wat is het absolute nulpunt?", "−273 °C of 0 K: de laagste temperatuur die bestaat. Moleculen bewegen dan bijna niet meer.")],
          [("Faseovergangen",
            [("smelten", "van vast naar vloeibaar"), ("stollen", "van vloeibaar naar vast"), ("verdampen", "van vloeibaar naar gas"), ("condenseren", "van gas naar vloeibaar"),
             ("sublimeren", "van vast direct naar gas"), ("rijpen", "van gas direct naar vast")], "Wat gebeurt er bij ‘{k}’?", "Hoe heet de faseovergang ‘{v}’?"),
           ("Molecuulmodel", {"vaste stof": ["moleculen trillen op hun plek", "vaste vorm", "moleculen zitten dicht op elkaar in een rooster"],
                              "vloeistof": ["moleculen schuiven langs elkaar", "neemt de vorm van het vat aan, maar heeft een vast volume", "moleculen zitten dicht bij elkaar maar niet op een vaste plek"],
                              "gas": ["moleculen bewegen vrij en ver uit elkaar", "vult de hele ruimte", "is goed samen te drukken"]}),
           ("Welke faseovergang zie je?",
            [("een plas droogt op in de zon", "verdampen"), ("een ijsje druipt", "smelten"), ("een raam beslaat in de badkamer", "condenseren"), ("water bevriest in de vriezer", "stollen"),
             ("rijp op het gras in de winter", "rijpen"), ("kaarsvet wordt hard", "stollen"), ("natte was droogt aan de lijn", "verdampen"), ("boter wordt zacht in de pan", "smelten")],
            "Welke faseovergang hoort bij: ‘{k}’?", "Waar zie je ‘{v}’?", (), True)],
          ["Water kookt bij 100 °C.", "Bij smelten wordt een vaste stof vloeibaar.", "0 °C is 273 K.", "In een gas bewegen de moleculen vrij.", "Een beslagen raam ontstaat door condenseren.",
           "Bij verwarmen bewegen moleculen sneller.", "Ijs smelt bij 0 °C.", "Een gas kun je samendrukken."],
          [("Water kookt bij 0 °C.", "Water kookt bij 100 °C."), ("Bij stollen wordt een stof een gas.", "Bij stollen wordt een vloeistof vast."), ("0 °C is 0 K.", "0 °C is 273 K."),
           ("In een vaste stof bewegen moleculen vrij rond.", "Ze trillen op hun plek."), ("Moleculen worden groter bij verwarmen.", "Ze bewegen sneller en verder uit elkaar."),
           ("Verdampen is van gas naar vloeibaar.", "Verdampen is van vloeibaar naar gas."), ("Een vloeistof heeft een vaste vorm.", "Een vloeistof neemt de vorm van het vat aan."),
           ("Rijpen is van vast naar vloeibaar.", "Rijpen is van gas direct naar vast.")],
          "fasen en faseovergangen", "matter", calc=c_temp),
        H("NK", "massa-volume-en-dichtheid", "Massa, volume en dichtheid", "Dichtheid",
          "Massa en volume meten en de dichtheid berekenen met ρ = m : V; verklaren waarom voorwerpen drijven of zinken.",
          "massa, volume, dichtheid en drijven",
          "ρ = m : V", "Een stof met een kleinere dichtheid dan water drijft.",
          ["Massa meet je met een balans in gram of kilogram. Volume meet je met een maatcilinder (ml) of reken je uit (cm³). 1 ml = 1 cm³.",
           "Dichtheid is massa per volume-eenheid: ρ = m : V. Water heeft een dichtheid van 1,0 g/cm³.",
           "Een voorwerp met een kleinere dichtheid dan water drijft, met een grotere dichtheid zinkt het."],
          [("m = 270 g, V = 100 cm³", ["270 : 100."], "2,7 g/cm³ (aluminium)"), ("Drijft ijs (0,92 g/cm³)?", ["0,92 is kleiner dan 1,0."], "ja")],
          [("Zware dingen zinken altijd", "Het gaat om de dichtheid: een groot stuk hout drijft"), ("Dichtheid = volume : massa", "Dichtheid = massa : volume")],
          [("Waarom drijft een stalen schip?", "Het schip is hol en zit vol lucht. De gemiddelde dichtheid van schip plus lucht is kleiner dan die van water."),
           ("Hoe meet je het volume van een steen?", "Met de onderdompelmethode: hoeveel stijgt het water in een maatcilinder als je de steen erin legt?")],
          [("Grootheden en eenheden",
            [("massa", "gram (g)"), ("volume", "kubieke centimeter (cm³)"), ("dichtheid", "gram per kubieke centimeter (g/cm³)"), ("lengte", "meter (m)"),
             ("tijd", "seconde (s)"), ("temperatuur", "graden Celsius (°C)"), ("kracht", "newton (N)")], "In welke eenheid meet je ‘{k}’?", "Welke grootheid meet je in ‘{v}’?"),
           ("Drijven of zinken in water?", {"drijft in water (ρ kleiner dan 1,0 g/cm³)": ["kurk", "ijs", "eikenhout", "olie", "piepschuim", "kaarsvet"],
                                            "zinkt in water (ρ groter dan 1,0 g/cm³)": ["ijzer", "aluminium", "glas", "koper", "steen", "lood"]}),
           ("Meetinstrumenten",
            [("balans", "massa"), ("maatcilinder", "volume van een vloeistof"), ("liniaal", "lengte"), ("thermometer", "temperatuur"), ("stopwatch", "tijd"), ("veerunster", "kracht")],
            "Wat meet je met een ‘{k}’?", "Waarmee meet je ‘{v}’?")],
          ["Water heeft een dichtheid van 1,0 g/cm³.", "1 ml is 1 cm³.", "Ijs drijft op water.", "Dichtheid is massa gedeeld door volume.", "Een maatcilinder meet volume.",
           "IJzer zinkt in water.", "Olie drijft op water.", "Massa meet je met een balans."],
          [("Zware dingen zinken altijd.", "Het hangt af van de dichtheid."), ("Dichtheid is volume gedeeld door massa.", "Dichtheid is massa gedeeld door volume."),
           ("1 ml is 10 cm³.", "1 ml is 1 cm³."), ("Ijs zinkt in water.", "Ijs heeft een kleinere dichtheid en drijft."), ("Met een liniaal meet je massa.", "Met een liniaal meet je lengte."),
           ("Olie zinkt in water.", "Olie drijft op water."), ("Een stalen schip zinkt altijd.", "Een hol schip met lucht drijft."), ("Volume meet je in gram.", "Volume meet je in cm³ of ml.")],
          "dichtheid", "matter", calc=c_dichtheid),
        H("NK", "licht-en-spiegels", "Licht, spiegels en schaduw", "Licht en spiegels",
          "Lichtbronnen en voorwerpen die licht weerkaatsen onderscheiden, de terugkaatsingswet gebruiken, schaduw verklaren en breking en kleuren beschrijven.",
          "lichtbronnen, terugkaatsing, schaduw, breking en kleuren",
          "Hoek van inval = hoek van terugkaatsing", "Licht gaat rechtdoor tot het ergens op valt.",
          ["Een lichtbron geeft zelf licht, zoals de zon of een lamp. De meeste dingen zie je doordat ze licht weerkaatsen.",
           "Licht gaat in een rechte lijn. Achter een voorwerp ontstaat een schaduw.",
           "Bij een spiegel is de hoek van inval gelijk aan de hoek van terugkaatsing. Bij de overgang van lucht naar water breekt licht."],
          [("Invalshoek 35° bij een spiegel", ["Hoek van terugkaatsing is gelijk."], "35°"), ("Is de maan een lichtbron?", ["De maan weerkaatst zonlicht."], "nee")],
          [("De maan geeft zelf licht", "De maan weerkaatst licht van de zon"), ("Een schaduw is altijd even groot", "Hoe dichter bij de lamp, hoe groter de schaduw")],
          [("Waarom is een rietje in een glas water ‘geknakt’?", "Licht breekt als het van water naar lucht gaat. Daardoor lijkt het rietje op een andere plek te zitten."),
           ("Waarom is een rode appel rood?", "Wit licht bestaat uit alle kleuren. De appel weerkaatst vooral rood licht en neemt de andere kleuren op.")],
          [("Begrippen bij licht",
            [("lichtbron", "geeft zelf licht"), ("schaduw", "plek waar geen licht komt"), ("terugkaatsing", "licht kaatst terug van een spiegel"), ("breking", "licht verandert van richting in water of glas"),
             ("normaal", "lijn loodrecht op de spiegel"), ("spectrum", "de kleuren van de regenboog"), ("lens", "stuk glas dat licht breekt")], "Wat betekent ‘{k}’?", "Hoe heet ‘{v}’?"),
           ("Lichtbron of niet?", {"lichtbronnen": ["de zon", "een kaars", "een zaklamp", "een vuurvlieg", "een tv-scherm", "een ster"],
                                   "geen lichtbron (weerkaatst licht)": ["de maan", "een spiegel", "een fietsreflector", "een wit blad", "een planeet", "een boom"]}),
           ("Kleuren en licht",
            [("een rode appel", "weerkaatst rood licht"), ("een wit blad", "weerkaatst alle kleuren"), ("een zwarte trui", "neemt bijna al het licht op"),
             ("een prisma", "splitst wit licht in kleuren"), ("een groen blad", "weerkaatst vooral groen licht"), ("een regenboog", "ontstaat door breking in regendruppels")],
            "Wat gebeurt er bij ‘{k}’?", "Wat ‘{v}’?", (), True)],
          ["Licht gaat in een rechte lijn.", "De zon is een lichtbron.", "De maan weerkaatst zonlicht.", "Bij een spiegel is de hoek van inval gelijk aan de hoek van terugkaatsing.",
           "Wit licht bestaat uit alle kleuren.", "Een zwarte trui wordt in de zon sneller warm.", "Licht breekt bij de overgang van lucht naar water.", "Achter een voorwerp ontstaat schaduw."],
          [("De maan is een lichtbron.", "De maan weerkaatst licht van de zon."), ("Licht gaat om hoeken heen.", "Licht gaat in een rechte lijn."),
           ("Een rode appel weerkaatst blauw licht.", "Hij weerkaatst rood licht."), ("Wit licht is één kleur.", "Wit licht bestaat uit alle kleuren."),
           ("De hoek van terugkaatsing is altijd 90°.", "Die is gelijk aan de hoek van inval."), ("Een spiegel geeft zelf licht.", "Een spiegel weerkaatst licht."),
           ("Licht breekt nooit.", "Licht breekt bij de overgang naar water of glas."), ("Zwart weerkaatst al het licht.", "Zwart neemt bijna al het licht op.")],
          "licht", "waves-and-light"),
    ]


# ============================================================ klas 2
def K2():
    return [
        H("BI", "voeding-en-vertering", "Voeding en vertering", "Voeding en vertering",
          "Voedingsstoffen en hun functie kennen, de organen van het verteringsstelsel en hun taak beschrijven en gezonde voeding kiezen met de Schijf van Vijf.",
          "voedingsstoffen, het verteringsstelsel en de Schijf van Vijf",
          "Vertering: groot wordt klein", "Enzymen knippen voedsel in kleine stukjes die je bloed opneemt.",
          ["Voedingsstoffen: koolhydraten en vetten (energie), eiwitten (bouwstof), vitamines en mineralen (gezond blijven), water en vezels.",
           "Bij de vertering wordt voedsel kleiner gemaakt: eerst door kauwen en de maag, daarna door enzymen.",
           "In de dunne darm gaan de verteerde voedingsstoffen naar het bloed. In de dikke darm wordt water teruggenomen."],
          [("Waar gaan voedingsstoffen het bloed in?", ["De wand heeft veel darmvlokken."], "in de dunne darm"), ("Welke voedingsstof is een bouwstof?", ["Spieren groeien ervan."], "eiwit")],
          [("Vertering begint in de maag", "Vertering begint al in de mond met kauwen en speeksel"), ("Vezels geven veel energie", "Vezels zijn goed voor de darmwerking")],
          [("Wat is de Schijf van Vijf?", "Een schema van het Voedingscentrum met vijf groepen gezond eten: groente en fruit; brood en graanproducten; zuivel, vlees, vis en eieren; smeer- en bereidingsvetten; dranken."),
           ("Wat doen enzymen?", "Enzymen zijn eiwitten die grote voedselmoleculen in kleinere stukjes knippen, zoals zetmeel in suiker.")],
          [("Voedingsstoffen",
            [("koolhydraten", "snelle energie, zoals in brood en pasta"), ("vetten", "energie en reserve, zoals in boter en noten"), ("eiwitten", "bouwstof voor spieren, zoals in vlees en bonen"),
             ("vitamines", "nodig om gezond te blijven, zoals in fruit"), ("mineralen", "zoals calcium voor sterke botten"), ("vezels", "goed voor de darmen, zoals in volkorenbrood"),
             ("water", "transport en temperatuur regelen")], "Waarvoor heb je ‘{k}’ nodig?", "Welke voedingsstof: ‘{v}’?", (), True),
           ("Organen van de vertering",
            [("mond", "kauwen en speeksel"), ("slokdarm", "brengt voedsel naar de maag"), ("maag", "maagsap met zuur doodt bacteriën"), ("dunne darm", "voedingsstoffen gaan naar het bloed"),
             ("dikke darm", "neemt water terug"), ("lever", "maakt gal voor het verteren van vet"), ("alvleesklier", "maakt verteringssappen")], "Wat is de taak van ‘{k}’?", "Welk orgaan: ‘{v}’?", (), True),
           ("Schijf van Vijf", {"past in de Schijf van Vijf": ["volkorenbrood", "appel", "kaas", "zilvervliesrijst", "linzen", "magere yoghurt", "ongezouten noten"],
                                "past niet in de Schijf van Vijf": ["chips", "frisdrank", "snoep", "koekjes", "patat", "worstenbroodje"]})],
          ["Vertering begint in de mond.", "In de dunne darm gaan voedingsstoffen naar het bloed.", "Eiwitten zijn bouwstoffen.", "De dikke darm neemt water terug.",
           "Enzymen knippen voedsel in kleine stukjes.", "Koolhydraten geven energie.", "De lever maakt gal.", "Maagsap is zuur."],
          [("Vertering begint pas in de maag.", "Vertering begint al in de mond."), ("De dikke darm neemt voedingsstoffen op.", "Dat gebeurt vooral in de dunne darm."),
           ("Vezels geven veel energie.", "Vezels zijn goed voor de darmen."), ("Vetten zijn bouwstoffen.", "Eiwitten zijn bouwstoffen; vet is brandstof."),
           ("Snoep hoort in de Schijf van Vijf.", "Snoep hoort er niet in."), ("De slokdarm verteert voedsel.", "De slokdarm brengt voedsel naar de maag."),
           ("Maagsap is basisch.", "Maagsap is zuur."), ("De lever maakt speeksel.", "De lever maakt gal.")],
          "voeding en vertering", "living-things-and-ecosystems"),
        H("BI", "bloedsomloop-en-ademhaling", "Bloedsomloop en ademhaling", "Bloed en ademhaling",
          "De bouw en werking van hart, bloedvaten en bloed beschrijven, de ademhaling en de gaswisseling in de longen uitleggen.",
          "hart, bloedvaten, bloed, longen en gaswisseling",
          "Zuurstof erin, koolstofdioxide eruit", "In de longblaasjes gaat zuurstof het bloed in.",
          ["Het hart pompt bloed door de bloedvaten. Slagaders vervoeren bloed van het hart af, aders terug naar het hart, haarvaten zitten daartussen.",
           "Het bloed bestaat uit bloedplasma, rode bloedcellen (zuurstof), witte bloedcellen (afweer) en bloedplaatjes (stolling).",
           "Bij inademen gaat lucht via de luchtpijp naar de longblaasjes. Daar gaat zuurstof het bloed in en koolstofdioxide eruit."],
          [("Welke bloedcellen vervoeren zuurstof?", ["Ze bevatten hemoglobine."], "rode bloedcellen"), ("Waar vindt de gaswisseling plaats?", ["In de longen."], "in de longblaasjes")],
          [("Aders vervoeren altijd zuurstofrijk bloed", "Aders gaan naar het hart; de longader vervoert wel zuurstofrijk bloed"), ("Je ademt alleen zuurstof in", "Lucht is vooral stikstof; ongeveer 21% is zuurstof")],
          [("Waarom heeft het hart twee helften?", "De rechterhelft pompt bloed naar de longen, de linkerhelft naar de rest van het lichaam. Zo heb je twee bloedsomlopen: de kleine en de grote."),
           ("Waarom ga je sneller ademen bij sporten?", "Je spieren hebben meer zuurstof nodig en maken meer koolstofdioxide. Je ademt en je hart klopt sneller.")],
          [("Delen van het bloed",
            [("rode bloedcellen", "vervoeren zuurstof"), ("witte bloedcellen", "ruimen ziekteverwekkers op"), ("bloedplaatjes", "zorgen dat een wond dichtgaat"),
             ("bloedplasma", "vloeistof die voedingsstoffen vervoert"), ("hemoglobine", "rode stof die zuurstof bindt")], "Wat doen ‘{k}’?", "Welk deel van het bloed: ‘{v}’?", (), True),
           ("Bloedvaten en hart",
            [("slagader", "vervoert bloed van het hart af"), ("ader", "vervoert bloed naar het hart"), ("haarvaten", "heel dunne vaatjes waar stoffen worden uitgewisseld"),
             ("hartkleppen", "zorgen dat bloed één kant op stroomt"), ("linkerkamer", "pompt bloed naar het hele lichaam"), ("rechterkamer", "pompt bloed naar de longen")],
            "Wat is de functie van: ‘{k}’?", "Welk deel: ‘{v}’?", (), True),
           ("Ademhaling",
            [("neus", "verwarmt en filtert de lucht"), ("luchtpijp", "brengt lucht naar de longen"), ("bronchiën", "vertakkingen naar beide longen"), ("longblaasjes", "hier gaat zuurstof het bloed in"),
             ("middenrif", "spier die zakt bij inademen"), ("strottenklepje", "sluit de luchtpijp bij slikken")], "Wat is de functie van: ‘{k}’?", "Welk deel: ‘{v}’?", (), True)],
          ["Het hart pompt bloed rond.", "Rode bloedcellen vervoeren zuurstof.", "In de longblaasjes gaat zuurstof het bloed in.", "Slagaders vervoeren bloed van het hart af.",
           "Bloedplaatjes helpen een wond te sluiten.", "Bij inademen zakt het middenrif.", "Witte bloedcellen helpen tegen ziekte.", "Uitgeademde lucht bevat meer koolstofdioxide."],
          [("Aders vervoeren bloed van het hart af.", "Aders vervoeren bloed naar het hart."), ("Witte bloedcellen vervoeren zuurstof.", "Dat doen rode bloedcellen."),
           ("Je ademt zuivere zuurstof in.", "Lucht is maar voor 21% zuurstof."), ("Het hart heeft één kamer.", "Het hart heeft twee kamers en twee boezems."),
           ("De gaswisseling gebeurt in de luchtpijp.", "Die gebeurt in de longblaasjes."), ("Bloedplaatjes bestrijden bacteriën.", "Bloedplaatjes zorgen voor bloedstolling."),
           ("Bij inademen gaat het middenrif omhoog.", "Bij inademen zakt het middenrif."), ("De linkerkamer pompt bloed naar de longen.", "Dat doet de rechterkamer.")],
          "bloed en ademhaling", "living-things-and-ecosystems"),
        H("BI", "zintuigen-en-zenuwstelsel", "Zintuigen en zenuwstelsel", "Zintuigen en zenuwen",
          "De bouw en werking van zintuigen (oog, oor, huid) beschrijven, de weg van prikkel naar reactie via het zenuwstelsel uitleggen en een reflex herkennen.",
          "het oog, het oor, prikkels, zenuwen en reflexen",
          "Prikkel → zintuig → zenuw → hersenen → spier", "Een reflex gaat buiten je hersenen om.",
          ["Een zintuig vangt prikkels op: het oog licht, het oor geluid, de huid druk en warmte.",
           "Zenuwcellen geven impulsen door. Gevoelszenuwen gaan naar het ruggenmerg en de hersenen, bewegingszenuwen naar de spieren.",
           "Een reflex is een snelle, vanzelf gaande reactie die via het ruggenmerg loopt, zoals je hand terugtrekken van iets heets."],
          [("Welk deel van het oog laat licht door?", ["Het zit in het midden."], "de pupil"), ("Is knipperen bij een stofje een reflex?", ["Je doet het zonder na te denken."], "ja")],
          [("Je ziet met je hersenen niets", "Je ogen vangen licht op, je hersenen maken er een beeld van"), ("Bij een reflex denk je eerst na", "Een reflex gaat vanzelf, via het ruggenmerg")],
          [("Waarom wordt je pupil klein in fel licht?", "Dat is een reflex die je netvlies beschermt tegen te veel licht. In het donker wordt de pupil groot."),
           ("Wat doet het slakkenhuis?", "In het slakkenhuis in je binnenoor zitten zintuigcellen die trillingen omzetten in impulsen naar de hersenen.")],
          [("Delen van het oog",
            [("hoornvlies", "doorzichtig laagje voor op het oog"), ("pupil", "opening die licht doorlaat"), ("iris", "gekleurde ring die de pupil groter en kleiner maakt"), ("lens", "breekt het licht"),
             ("netvlies", "lichtgevoelige zintuigcellen"), ("oogzenuw", "brengt impulsen naar de hersenen")], "Wat is de functie van ‘{k}’?", "Welk deel van het oog: ‘{v}’?", (), True),
           ("Delen van het oor",
            [("oorschelp", "vangt geluid op"), ("trommelvlies", "gaat trillen door geluid"), ("gehoorbeentjes", "geven trillingen door"), ("slakkenhuis", "zet trillingen om in impulsen"),
             ("evenwichtsorgaan", "merkt de stand van je hoofd"), ("gehoorzenuw", "brengt impulsen naar de hersenen")], "Wat is de functie van ‘{k}’?", "Welk deel van het oor: ‘{v}’?", (), True),
           ("Reflex of bewuste reactie?", {"reflex": ["knipperen bij een stofje", "hand terugtrekken van een hete pan", "niezen", "pupil wordt klein in fel licht", "kniepeesreflex", "kokhalzen"],
                                           "bewuste reactie": ["een bal vangen", "een sms typen", "antwoord geven op een vraag", "fietsen naar school", "je hand opsteken", "een boek pakken"]})],
          ["Het netvlies bevat lichtgevoelige cellen.", "Een reflex loopt via het ruggenmerg.", "Het trommelvlies trilt door geluid.", "De iris regelt de grootte van de pupil.",
           "Bewegingszenuwen gaan naar de spieren.", "In fel licht wordt de pupil kleiner.", "Het slakkenhuis zet trillingen om in impulsen.", "Je hersenen verwerken de impulsen."],
          [("Bij een reflex denk je eerst na.", "Een reflex gaat vanzelf."), ("De lens is gekleurd.", "De iris is gekleurd; de lens is doorzichtig."),
           ("In het donker wordt de pupil kleiner.", "In het donker wordt de pupil groter."), ("Het slakkenhuis zit in je neus.", "Het slakkenhuis zit in je binnenoor."),
           ("Gevoelszenuwen gaan naar de spieren.", "Gevoelszenuwen gaan naar het ruggenmerg en de hersenen."), ("Het trommelvlies zit in het oog.", "Het trommelvlies zit in het oor."),
           ("Een bal vangen is een reflex.", "Dat is een bewuste reactie."), ("Het netvlies breekt het licht.", "De lens breekt het licht; het netvlies vangt het op.")],
          "zintuigen en zenuwen", "living-things-and-ecosystems"),
        H("NK", "krachten-en-beweging", "Krachten en beweging", "Krachten",
          "Soorten krachten herkennen, krachten tekenen en optellen, rekenen met zwaartekracht (Fz = m × g) en snelheid, en het verband tussen kracht en beweging beschrijven.",
          "soorten krachten, zwaartekracht, resulterende kracht en snelheid",
          "Fz = m × g en v = s : t", "Een kracht kan iets laten versnellen, afremmen of vervormen.",
          ["Een kracht kan de snelheid, de richting of de vorm van een voorwerp veranderen. Kracht meet je in newton (N) met een veerunster.",
           "De zwaartekracht op een voorwerp is Fz = m × g, met g = 9,81 N/kg op aarde.",
           "Werken krachten in dezelfde richting, dan tel je ze op; tegengesteld trek je ze af. Gemiddelde snelheid: v = s : t."],
          [("Zwaartekracht op 2 kg", ["2 × 9,81."], "19,6 N"), ("100 m in 20 s", ["100 : 20."], "5 m/s")],
          [("Massa en gewicht zijn hetzelfde", "Massa in kg; zwaartekracht in newton"), ("Zonder kracht staat alles stil", "Zonder resulterende kracht beweegt iets met constante snelheid door")],
          [("Waarom val je op de maan langzamer?", "De maan trekt minder hard: g is daar ongeveer 1,6 N/kg in plaats van 9,81 N/kg. Je massa blijft gelijk, je gewicht niet."),
           ("Wat doet wrijving?", "Wrijving werkt tegen de beweging in. Zonder wrijving zou je niet kunnen lopen of remmen.")],
          [("Soorten krachten",
            [("zwaartekracht", "trekt alles naar de aarde"), ("wrijvingskracht", "remt een beweging af"), ("spankracht", "kracht in een touw of veer"), ("normaalkracht", "duwt van de ondergrond omhoog"),
             ("magnetische kracht", "trekt ijzer aan"), ("luchtweerstand", "remt af in de lucht"), ("spierkracht", "duwen of trekken met je spieren")], "Wat is ‘{k}’?", "Welke kracht ‘{v}’?"),
           ("Wat doet de kracht?", {"verandert de snelheid": ["een fietser trapt harder", "een auto remt af", "een bal wordt weggeschopt", "een raket stijgt op"],
                                    "verandert de richting": ["een bal kaatst tegen de muur", "een fietser stuurt de bocht om", "een tennisbal wordt teruggeslagen"],
                                    "verandert de vorm": ["klei wordt platgedrukt", "een veer wordt uitgerekt", "een blikje wordt geplet"]}),
           ("Eenheden en meters",
            [("kracht", "newton"), ("massa", "kilogram"), ("snelheid", "meter per seconde"), ("afstand", "meter"), ("tijd", "seconde"), ("valversnelling", "newton per kilogram")],
            "In welke eenheid meet je ‘{k}’?", "Welke grootheid meet je in ‘{v}’?")],
          ["Kracht meet je in newton.", "Wrijving remt een beweging af.", "Op aarde is g ongeveer 9,81 N/kg.", "Krachten in dezelfde richting tel je op.", "Een kracht kan een vorm veranderen.",
           "Op de maan is je massa even groot als op aarde.", "Met een veerunster meet je kracht.", "Luchtweerstand werkt tegen de beweging in."],
          [("Massa meet je in newton.", "Massa meet je in kilogram."), ("Op de maan is je massa kleiner.", "Je massa blijft gelijk; de zwaartekracht is kleiner."),
           ("Tegengestelde krachten tel je op.", "Die trek je van elkaar af."), ("Wrijving maakt alles sneller.", "Wrijving remt af."), ("g is op aarde 1 N/kg.", "g is ongeveer 9,81 N/kg."),
           ("Zonder kracht stopt alles direct.", "Zonder resulterende kracht beweegt iets gewoon door."), ("Snelheid is tijd gedeeld door afstand.", "Snelheid is afstand gedeeld door tijd."),
           ("Een kracht kan alleen duwen.", "Een kracht kan ook trekken.")],
          "krachten", "forces-and-motion", calc=c_kracht),
        H("NK", "elektrische-schakelingen", "Elektrische schakelingen", "Elektriciteit",
          "Serie- en parallelschakelingen bouwen en beschrijven, spanning en stroom meten, rekenen met U = I × R en P = U × I, en veilig omgaan met elektriciteit.",
          "serie en parallel, spanning, stroom, weerstand en vermogen",
          "U = I × R", "Spanning in volt, stroom in ampère, weerstand in ohm.",
          ["Stroom loopt alleen in een gesloten kring. In een serieschakeling is er één weg, in een parallelschakeling meerdere.",
           "Spanning (U) meet je in volt met een voltmeter, parallel geschakeld. Stroom (I) meet je in ampère met een ampèremeter, in serie.",
           "Weerstand: R = U : I in ohm (Ω). Vermogen: P = U × I in watt (W)."],
          [("U = 6 V, R = 12 Ω", ["I = 6 : 12."], "0,5 A"), ("230 V en 2 A", ["P = 230 × 2."], "460 W")],
          [("In een serieschakeling blijven de andere lampjes branden als er één kapot is", "In serie gaan ze allemaal uit; in parallel blijven de andere branden"),
           ("Een ampèremeter zet je parallel", "Een ampèremeter zet je in serie")],
          [("Waarom zijn de lampen in huis parallel geschakeld?", "Dan krijgt elke lamp de volle 230 V en kun je ze los aan- en uitzetten. Gaat er één kapot, dan werken de andere nog."),
           ("Waarom is elektriciteit gevaarlijk?", "Een stroom door je lichaam kan je hart verstoren. Werk nooit met 230 V en houd water uit de buurt van stopcontacten.")],
          [("Grootheden en eenheden",
            [("spanning", "volt (V)"), ("stroomsterkte", "ampère (A)"), ("weerstand", "ohm (Ω)"), ("vermogen", "watt (W)"), ("energie", "kilowattuur (kWh)")], "In welke eenheid meet je ‘{k}’?", "Welke grootheid meet je in ‘{v}’?", ("seconde (s)", "newton (N)")),
           ("Serie of parallel?", {"serieschakeling": ["één weg voor de stroom", "gaat één lampje kapot, dan gaan ze allemaal uit", "de spanning wordt verdeeld over de lampjes", "ouderwetse kerstverlichting", "één schakelaar zet alles tegelijk uit", "meer lampjes erbij: ze branden zwakker"],
                                   "parallelschakeling": ["meerdere wegen voor de stroom", "gaat één lampje kapot, dan blijven de andere branden", "elk lampje krijgt de volle spanning", "lampen in een huis", "elk apparaat kan apart aan en uit", "stopcontacten in een kamer"]}),
           ("Onderdelen en meters",
            [("batterij", "levert spanning"), ("schakelaar", "maakt de kring open of dicht"), ("voltmeter", "meet spanning, parallel geschakeld"), ("ampèremeter", "meet stroom, in serie geschakeld"),
             ("zekering", "onderbreekt de stroom als die te groot wordt"), ("geleider", "materiaal dat stroom goed doorlaat"), ("isolator", "materiaal dat geen stroom doorlaat")],
            "Wat is de functie van een ‘{k}’?", "Wat ‘{v}’?", (), True)],
          ["Stroom loopt alleen in een gesloten kring.", "Een voltmeter schakel je parallel.", "Een ampèremeter schakel je in serie.", "U = I × R.", "Lampen in huis zijn parallel geschakeld.",
           "Koper is een goede geleider.", "Een zekering beschermt tegen te grote stroom.", "Vermogen meet je in watt."],
          [("Een ampèremeter schakel je parallel.", "Die schakel je in serie."), ("Plastic is een goede geleider.", "Plastic is een isolator."), ("Spanning meet je in ampère.", "Spanning meet je in volt."),
           ("In een parallelschakeling is er maar één weg.", "Er zijn meerdere wegen."), ("Een open schakelaar laat stroom door.", "Een open schakelaar onderbreekt de stroom."),
           ("U = I : R.", "U = I × R."), ("Vermogen meet je in ohm.", "Vermogen meet je in watt."), ("In serie blijven de andere lampjes branden als er één kapot is.", "In serie gaan ze allemaal uit.")],
          "elektriciteit", "energy", calc=c_elektro),
        H("NK", "geluid-en-trillingen", "Geluid en trillingen", "Geluid",
          "Geluid beschrijven als trillingen die zich voortplanten, toonhoogte en frequentie, geluidssterkte in decibel en geluidshinder en gehoorbescherming.",
          "trillingen, frequentie, decibel en geluidshinder",
          "Geluid is trillende lucht", "Hoe hoger de frequentie, hoe hoger de toon.",
          ["Geluid ontstaat door trillingen. Die trillingen gaan door de lucht (of water, of een vaste stof) naar je oor.",
           "De frequentie (in hertz, Hz) is het aantal trillingen per seconde. Hoe hoger de frequentie, hoe hoger de toon.",
           "Geluidssterkte meet je in decibel (dB). Boven 80 dB kan langdurig luisteren je gehoor beschadigen."],
          [("Geluid in de ruimte", ["Er is daar geen lucht."], "geen geluid"), ("440 trillingen per seconde", ["Frequentie in Hz."], "440 Hz")],
          [("Geluid gaat ook door vacuüm", "Geluid heeft een stof nodig om zich voort te planten"), ("Hard geluid is altijd hoog", "Hard en hoog zijn verschillend: sterkte (dB) en toonhoogte (Hz)")],
          [("Waarom zie je de bliksem eerder dan je de donder hoort?", "Licht gaat bijna een miljoen keer sneller dan geluid. Geluid legt ongeveer 340 meter per seconde af."),
           ("Hoe bescherm je je gehoor?", "Gebruik oordoppen bij concerten, houd afstand tot speakers en zet je oortjes niet te hard.")],
          [("Begrippen bij geluid",
            [("frequentie", "aantal trillingen per seconde"), ("toonhoogte", "hoe hoog of laag een toon klinkt"), ("amplitude", "hoe groot de trilling is"), ("decibel", "eenheid van geluidssterkte"),
             ("hertz", "eenheid van frequentie"), ("echo", "geluid dat terugkaatst"), ("gehoorgrens", "frequenties die je nog net kunt horen")], "Wat betekent ‘{k}’?", "Welk begrip: ‘{v}’?"),
           ("Geluidssterkte", {"zacht (minder dan 40 dB)": ["fluisteren", "vallend blad", "stille bibliotheek", "ademhaling"],
                               "gemiddeld (40 tot 80 dB)": ["gewoon praten", "druk klaslokaal", "stofzuiger", "verkeer in de straat"],
                               "hard en schadelijk (meer dan 80 dB)": ["popconcert", "drilboor", "opstijgend vliegtuig", "vuurwerk vlakbij"]}),
           ("Bronnen van geluid",
            [("gitaar", "trillende snaren"), ("trommel", "een trillend vel"), ("fluit", "trillende lucht in de buis"), ("stem", "trillende stembanden"),
             ("luidspreker", "een trillend conusje"), ("krekel", "over elkaar wrijvende vleugels"), ("stemvork", "trillende tanden van metaal"), ("bij", "snel bewegende vleugels")],
            "Wat trilt er bij een ‘{k}’?", "Waarbij ontstaat geluid door ‘{v}’?")],
          ["Geluid ontstaat door trillingen.", "Geluid kan niet door vacuüm.", "Hoe hoger de frequentie, hoe hoger de toon.", "Geluidssterkte meet je in decibel.", "Een echo is teruggekaatst geluid.",
           "Geluid gaat sneller door water dan door lucht.", "Langdurig geluid boven 80 dB kan je gehoor beschadigen.", "Frequentie meet je in hertz."],
          [("Geluid gaat door vacuüm.", "Geluid heeft een stof nodig."), ("Een hoge toon heeft een lage frequentie.", "Een hoge toon heeft een hoge frequentie."),
           ("Geluid gaat sneller dan licht.", "Licht is veel sneller."), ("Frequentie meet je in decibel.", "Frequentie meet je in hertz."), ("Fluisteren is ongeveer 100 dB.", "Fluisteren is ongeveer 30 dB."),
           ("Geluid gaat het snelst door lucht.", "In vaste stoffen gaat het sneller."), ("Een echo ontstaat door breking.", "Een echo is teruggekaatst geluid."), ("Oordoppen maken geluid harder.", "Oordoppen dempen geluid.")],
          "geluid", "waves-and-light"),
    ]


# ============================================================ klas 3
def K3():
    return [
        H("BI", "erfelijkheid-en-dna", "Erfelijkheid en DNA", "Erfelijkheid",
          "Uitleggen hoe eigenschappen worden doorgegeven via chromosomen, genen en DNA, dominante en recessieve allelen gebruiken en eenvoudige kruisingen maken.",
          "DNA, genen, chromosomen, dominant en recessief, kruisingsschema",
          "Van elke ouder één allel", "Een dominant allel (A) wint van een recessief allel (a).",
          ["In de celkern zitten chromosomen, gemaakt van DNA. Een gen is een stukje DNA voor één eigenschap.",
           "Van elk gen heb je twee varianten (allelen): één van je vader en één van je moeder.",
           "Een dominant allel (hoofdletter) komt altijd tot uiting. Een recessief allel (kleine letter) alleen als je er twee hebt: aa."],
          [("Aa × Aa, kans op aa", ["Kruisingsschema: AA, Aa, Aa, aa."], "25%"), ("Hoeveel chromosomen heeft een mens?", ["23 paar."], "46")],
          [("Een recessieve eigenschap komt nooit voor", "Bij aa komt de recessieve eigenschap wel voor"), ("Je krijgt al je genen van je moeder", "De helft van je vader, de helft van je moeder")],
          [("Wat is het verschil tussen genotype en fenotype?", "Het genotype zijn de allelen (bijvoorbeeld Aa). Het fenotype is wat je ziet (bijvoorbeeld bruine ogen)."),
           ("Waarom lijken broers en zussen niet precies op elkaar?", "Elk kind krijgt een andere combinatie van allelen van de ouders. Alleen eeneiige tweelingen hebben hetzelfde DNA.")],
          [("Begrippen",
            [("chromosoom", "draad van DNA in de celkern"), ("gen", "stukje DNA voor één eigenschap"), ("allel", "variant van een gen"), ("genotype", "de combinatie van allelen, zoals Aa"),
             ("fenotype", "de eigenschap die je ziet"), ("homozygoot", "twee dezelfde allelen"), ("heterozygoot", "twee verschillende allelen")], "Wat betekent ‘{k}’?", "Welk begrip: ‘{v}’?"),
           ("Erfelijk of niet?", {"erfelijk": ["bloedgroep", "oogkleur", "haarkleur", "vorm van je oorlel", "aanleg voor kleurenblindheid", "natuurlijke krullen", "vorm van je neus"],
                                  "niet erfelijk": ["een litteken", "de taal die je spreekt", "een gebruinde huid", "kunnen fietsen", "geverfd haar", "spieren door training", "een gebroken been"]}),
           ("Mendel en kruisingen",
            [("P-generatie", "de ouders in een kruising"), ("F1-generatie", "de eerste generatie nakomelingen"), ("F2-generatie", "nakomelingen van de F1"),
             ("kruisingsschema", "vierkant met alle combinaties van allelen"), ("Gregor Mendel", "deed kruisingsproeven met erwten"), ("geslachtschromosomen", "XX bij een vrouw, XY bij een man"),
             ("mutatie", "toevallige verandering in het DNA")], "Wat betekent ‘{k}’?", "Wat past bij ‘{v}’?")],
          ["Een mens heeft 46 chromosomen.", "Een gen is een stukje DNA.", "Je krijgt van elke ouder één allel.", "Bij aa zie je de recessieve eigenschap.", "Aa is heterozygoot.",
           "Bloedgroep is erfelijk.", "Een litteken is niet erfelijk.", "Eeneiige tweelingen hebben hetzelfde DNA."],
          [("Een mens heeft 23 chromosomen.", "Een mens heeft 23 paar, dus 46."), ("Bij Aa zie je de recessieve eigenschap.", "Bij Aa zie je de dominante eigenschap."),
           ("Een gen is een hele celkern.", "Een gen is een stukje DNA."), ("AA is heterozygoot.", "AA is homozygoot."), ("Je krijgt al je genen van je vader.", "De helft van elke ouder."),
           ("Een litteken erf je van je ouders.", "Een litteken komt door het milieu."), ("Het fenotype zijn de allelen.", "Het fenotype is wat je ziet."), ("DNA zit in het cytoplasma.", "DNA zit in de celkern.")],
          "erfelijkheid", "living-things-and-ecosystems", calc=c_erf),
        H("BI", "evolutie", "Evolutie en natuurlijke selectie", "Evolutie",
          "Uitleggen hoe soorten veranderen door variatie, natuurlijke selectie en erfelijkheid, en welke aanwijzingen er zijn voor evolutie (fossielen, verwantschap).",
          "variatie, natuurlijke selectie, fossielen en verwantschap",
          "Wie het best past, overleeft vaker", "Variatie + selectie + erfelijkheid = evolutie.",
          ["Binnen een soort verschillen individuen van elkaar: dat heet variatie.",
           "Individuen die beter passen bij hun omgeving overleven vaker en krijgen meer nakomelingen. Dat heet natuurlijke selectie.",
           "Zo veranderen soorten over heel veel generaties. Fossielen en DNA laten zien welke soorten verwant zijn."],
          [("Witte hazen in de sneeuw", ["Ze vallen minder op voor roofdieren."], "overleven vaker"), ("Wie bedacht natuurlijke selectie?", ["Een Engelse bioloog."], "Charles Darwin")],
          [("Een dier past zich tijdens zijn leven aan en geeft dat door", "Alleen erfelijke verschillen worden doorgegeven"), ("De mens stamt af van de chimpansee", "Mens en chimpansee hebben een gemeenschappelijke voorouder")],
          [("Hoe ontstaan nieuwe soorten?", "Als groepen van één soort lang gescheiden leven, bijvoorbeeld op eilanden, worden ze steeds verschillender tot ze niet meer samen nakomelingen krijgen."),
           ("Wat is resistentie bij bacteriën?", "Bij antibioticagebruik overleven de bacteriën die er toevallig tegen bestand zijn. Zij vermenigvuldigen zich, zodat het middel minder werkt.")],
          [("Begrippen",
            [("variatie", "verschillen tussen individuen van één soort"), ("natuurlijke selectie", "best passende individuen overleven vaker"), ("mutatie", "verandering in het DNA"),
             ("fossiel", "overblijfsel van een organisme uit het verleden"), ("soort", "groep die samen vruchtbare nakomelingen krijgt"), ("adaptatie", "eigenschap die helpt in een omgeving"),
             ("uitsterven", "een soort verdwijnt helemaal")], "Wat betekent ‘{k}’?", "Welk begrip: ‘{v}’?"),
           ("Aanpassingen", {"aanpassing aan kou": ["dikke vacht", "speklaag", "kleine oren", "witte schutkleur in de sneeuw"],
                              "aanpassing aan droogte": ["dikke opslagstam (cactus)", "bladeren als stekels", "lange wortels", "bult met vetreserve (kameel)"],
                              "aanpassing aan water": ["zwemvliezen", "gestroomlijnd lichaam", "kieuwen", "vinnen"]}),
           ("Aanwijzingen voor evolutie",
            [("fossielen", "laten zien hoe organismen vroeger leefden"), ("overeenkomsten in DNA", "hoe meer gelijk, hoe nauwer verwant"), ("bouw van ledematen", "arm, vleugel en vin hebben dezelfde botten"),
             ("antibioticaresistentie", "je ziet selectie bij bacteriën gebeuren"), ("Darwinvinken", "verschillende snavels per eiland")], "Wat laat ‘{k}’ zien?", "Welke aanwijzing: ‘{v}’?", (), True)],
          ["Binnen een soort is er variatie.", "Natuurlijke selectie werkt over vele generaties.", "Fossielen laten zien hoe organismen vroeger waren.", "Mutaties zijn veranderingen in het DNA.",
           "Een dikke vacht is een aanpassing aan kou.", "Charles Darwin beschreef natuurlijke selectie.", "Mens en chimpansee hebben een gemeenschappelijke voorouder.", "Bacteriën kunnen resistent worden."],
          [("Een individu evolueert tijdens zijn leven.", "Soorten veranderen over vele generaties."), ("De mens stamt af van de chimpansee.", "Ze hebben een gemeenschappelijke voorouder."),
           ("Alle individuen van een soort zijn gelijk.", "Er is altijd variatie."), ("Aangeleerde eigenschappen erf je.", "Alleen erfelijke eigenschappen worden doorgegeven."),
           ("Fossielen zijn levende dieren.", "Fossielen zijn overblijfselen uit het verleden."), ("Kieuwen zijn een aanpassing aan droogte.", "Kieuwen zijn een aanpassing aan water."),
           ("Mutaties komen nooit voor.", "Mutaties komen voortdurend voor."), ("Darwin ontdekte het DNA.", "Darwin beschreef natuurlijke selectie.")],
          "evolutie", "living-things-and-ecosystems"),
        H("SK", "atomen-en-moleculen", "Atomen, moleculen en stoffen", "Atomen en moleculen",
          "Stoffen beschrijven met atomen en moleculen, elementen en verbindingen onderscheiden, het periodiek systeem gebruiken en molecuulformules lezen.",
          "atomen, moleculen, elementen, verbindingen en molecuulformules",
          "Moleculen zijn opgebouwd uit atomen", "H₂O: 2 waterstofatomen en 1 zuurstofatoom.",
          ["Alle stoffen bestaan uit deeltjes: moleculen. Moleculen zijn opgebouwd uit atomen.",
           "Een element bestaat uit één soort atomen (zoals zuurstof O₂). Een verbinding bestaat uit verschillende soorten atomen (zoals water H₂O).",
           "In een molecuulformule staat welke atomen en hoeveel: CO₂ is 1 koolstofatoom en 2 zuurstofatomen."],
          [("Hoeveel atomen in CH₄?", ["1 C en 4 H."], "5"), ("Is O₂ een element of een verbinding?", ["Alleen zuurstofatomen."], "een element")],
          [("Een molecuul is hetzelfde als een atoom", "Een molecuul bestaat uit atomen"), ("CO₂ heeft 2 koolstofatomen", "Het getal hoort bij de O: 1 C en 2 O")],
          [("Wat is het periodiek systeem?", "Een tabel met alle elementen, geordend op atoomnummer. Elementen in dezelfde kolom hebben vergelijkbare eigenschappen."),
           ("Hoe klein is een atoom?", "Ongeveer 0,1 nanometer. Op de dikte van een haar passen zo’n half miljoen atomen naast elkaar.")],
          [("Symbolen van elementen",
            [("H", "waterstof"), ("O", "zuurstof"), ("C", "koolstof"), ("N", "stikstof"), ("Na", "natrium"), ("Cl", "chloor"), ("Fe", "ijzer"), ("Cu", "koper"), ("Ca", "calcium"), ("S", "zwavel")],
            "Welk element heeft het symbool ‘{k}’?", "Wat is het symbool van ‘{v}’?"),
           ("Element of verbinding?", {"element": ["zuurstof (O₂)", "ijzer (Fe)", "stikstof (N₂)", "koper (Cu)", "waterstof (H₂)", "goud (Au)"],
                                       "verbinding": ["water (H₂O)", "koolstofdioxide (CO₂)", "keukenzout (NaCl)", "suiker (C₁₂H₂₂O₁₁)", "ammoniak (NH₃)", "methaan (CH₄)"]}),
           ("Stoffen en formules",
            [("water", "H₂O"), ("koolstofdioxide", "CO₂"), ("methaan", "CH₄"), ("ammoniak", "NH₃"), ("keukenzout", "NaCl"), ("glucose", "C₆H₁₂O₆"), ("zuurstof", "O₂"), ("alcohol", "C₂H₅OH")],
            "Wat is de formule van ‘{k}’?", "Welke stof heeft de formule ‘{v}’?")],
          ["Moleculen bestaan uit atomen.", "Water heeft de formule H₂O.", "O₂ is een element.", "Een verbinding bestaat uit verschillende soorten atomen.", "Fe is het symbool van ijzer.",
           "CO₂ heeft drie atomen per molecuul.", "Het periodiek systeem ordent de elementen.", "Atomen zijn te klein om met een gewone microscoop te zien."],
          [("Water is een element.", "Water is een verbinding."), ("CO₂ heeft twee koolstofatomen.", "CO₂ heeft één koolstofatoom."), ("Fe is het symbool van fluor.", "Fe is ijzer."),
           ("Een atoom bestaat uit moleculen.", "Een molecuul bestaat uit atomen."), ("O₂ is een verbinding.", "O₂ is een element."), ("Na is het symbool van stikstof.", "Na is natrium, N is stikstof."),
           ("In H₂O zitten twee zuurstofatomen.", "Er zitten twee waterstofatomen en één zuurstofatoom in."), ("Alle moleculen zijn even groot.", "Moleculen verschillen in grootte.")],
          "atomen en moleculen", "matter", calc=c_atoom),
        H("SK", "chemische-reacties", "Chemische reacties", "Chemische reacties",
          "Chemische reacties herkennen aan kenmerken, beginstoffen en reactieproducten benoemen, verbranding beschrijven en rekenen met behoud van massa.",
          "kenmerken van reacties, verbranding, beginstoffen en behoud van massa",
          "Bij een reactie ontstaan nieuwe stoffen", "De totale massa blijft gelijk.",
          ["Bij een chemische reactie verdwijnen beginstoffen en ontstaan nieuwe stoffen (reactieproducten). Je ziet bijvoorbeeld een kleurverandering, gasbelletjes of warmte.",
           "Bij verbranding reageert een brandstof met zuurstof. Je hebt nodig: brandstof, zuurstof en de ontbrandingstemperatuur (de branddriehoek).",
           "Wet van behoud van massa: de massa van de beginstoffen is gelijk aan de massa van de reactieproducten."],
          [("Smelten van ijs", ["Er ontstaat geen nieuwe stof."], "geen chemische reactie"), ("40 g + 60 g reageert", ["Behoud van massa."], "100 g reactieproduct")],
          [("Oplossen van suiker is een reactie", "Bij oplossen ontstaat geen nieuwe stof"), ("Bij verbranden verdwijnt massa", "De massa gaat in gassen zoals CO₂ en waterdamp zitten")],
          [("Hoe blus je een brand?", "Haal een hoek van de branddriehoek weg: koel af (water), sluit zuurstof af (blusdeken) of haal de brandstof weg."),
           ("Wat ontstaat er bij verbranding van aardgas?", "Koolstofdioxide en water. Bij te weinig zuurstof ontstaat ook het giftige koolmonoxide.")],
          [("Reactie of geen reactie?", {"chemische reactie": ["hout verbrandt", "ijzer roest", "brood wordt bruin in de oven", "melk wordt zuur", "een bruistablet in water", "vuurwerk ontploft"],
                                         "geen chemische reactie": ["ijs smelt", "suiker lost op in thee", "water verdampt", "glas breekt", "boter wordt zacht", "zout mengen met peper"]}),
           ("De branddriehoek", {"blussen door de zuurstof af te sluiten": ["een blusdeken op een pan", "een deksel op een brandende pan", "zand op een vuurtje", "een glas over een kaars", "een CO₂-blusser"],
                                 "blussen door de brandstof weg te halen": ["de gaskraan dichtdraaien", "een brandgang in een bos", "brandbare spullen weghalen", "de stekker uit een apparaat trekken"],
                                 "blussen door af te koelen": ["water op een kampvuur", "koelen met een brandslang", "een sprinklerinstallatie", "nat zand op gloeiende houtskool"]}),
           ("Begrippen",
            [("beginstof", "stof die verdwijnt bij een reactie"), ("reactieproduct", "nieuwe stof die ontstaat"), ("verbranding", "reactie met zuurstof"), ("ontbrandingstemperatuur", "temperatuur waarbij een stof gaat branden"),
             ("exotherm", "er komt warmte vrij"), ("endotherm", "er is warmte nodig"), ("katalysator", "versnelt een reactie zonder op te raken")], "Wat betekent ‘{k}’?", "Welk begrip: ‘{v}’?")],
          ["Bij een chemische reactie ontstaan nieuwe stoffen.", "Roesten is een chemische reactie.", "Bij verbranding is zuurstof nodig.", "De totale massa blijft gelijk bij een reactie.",
           "Een blusdeken sluit de zuurstof af.", "Bij een exotherme reactie komt warmte vrij.", "Smelten is geen chemische reactie.", "Bij verbranding van aardgas ontstaat koolstofdioxide."],
          [("Smelten is een chemische reactie.", "Bij smelten ontstaat geen nieuwe stof."), ("Bij verbranden verdwijnt massa.", "De massa gaat in de gassen zitten."), ("Voor verbranding is geen zuurstof nodig.", "Zuurstof is nodig."),
           ("Oplossen van suiker is een reactie.", "Er ontstaat geen nieuwe stof."), ("Een katalysator raakt op.", "Een katalysator raakt niet op."), ("Bij een endotherme reactie komt warmte vrij.", "Daar is warmte nodig."),
           ("Water op een vlam haalt de brandstof weg.", "Water koelt af onder de ontbrandingstemperatuur."), ("Roesten is een faseovergang.", "Roesten is een chemische reactie.")],
          "chemische reacties", "matter", calc=c_massa),
        H("NK", "energie-en-vermogen", "Energie, vermogen en rendement", "Energie en vermogen",
          "Energiesoorten en energieomzettingen beschrijven, rekenen met vermogen en energie in kWh, energiekosten en rendement, en duurzame energiebronnen vergelijken.",
          "energiesoorten, kWh, kosten, rendement en duurzame energie",
          "E = P × t", "Rendement = nuttige energie : totale energie × 100%.",
          ["Energie kan van vorm veranderen: chemische energie in voedsel wordt bewegingsenergie en warmte. Energie gaat nooit verloren.",
           "Vermogen is energie per seconde, in watt. Energie in kilowattuur: E = P (kW) × t (h).",
           "Het rendement zegt hoeveel van de energie nuttig wordt gebruikt. Een ledlamp heeft een hoger rendement dan een gloeilamp."],
          [("2000 W, 3 uur", ["2 kW × 3 h."], "6 kWh"), ("100 J in, 30 J licht", ["30 : 100 × 100%."], "30%")],
          [("Energie raakt op", "Energie wordt omgezet in andere vormen, vaak warmte"), ("Vermogen = energie", "Vermogen is energie per tijd")],
          [("Waarom is een ledlamp zuiniger?", "Een ledlamp zet een groter deel van de energie om in licht. Een gloeilamp maakt vooral warmte."),
           ("Wat zijn duurzame energiebronnen?", "Bronnen die niet opraken, zoals zon, wind en water. Ze stoten bij gebruik geen CO₂ uit.")],
          [("Energieomzettingen",
            [("zonnepaneel", "stralingsenergie → elektrische energie"), ("windmolen", "bewegingsenergie → elektrische energie"), ("gloeilamp", "elektrische energie → licht en veel warmte"),
             ("batterij", "chemische energie → elektrische energie"), ("fietsdynamo", "bewegingsenergie → elektrische energie"), ("elektromotor", "elektrische energie → bewegingsenergie"),
             ("gaskachel", "chemische energie → warmte")], "Welke energieomzetting gebeurt in een ‘{k}’?", "Waar zie je ‘{v}’?", (), True),
           ("Duurzaam of fossiel?", {"duurzame energiebron": ["zonne-energie", "windenergie", "waterkracht", "aardwarmte", "biomassa", "getijdenenergie", "zonnewarmte"],
                                     "fossiele brandstof": ["aardgas", "steenkool", "aardolie", "bruinkool", "benzine", "diesel", "kerosine"]}),
           ("Grootheden",
            [("energie", "joule (J) of kilowattuur (kWh)"), ("vermogen", "watt (W)"), ("rendement", "procent (%)"), ("tijd", "seconde (s) of uur (h)"),
             ("spanning", "volt (V)"), ("stroomsterkte", "ampère (A)"), ("kracht", "newton (N)"), ("massa", "kilogram (kg)")], "In welke eenheid meet je ‘{k}’?", "Welke grootheid meet je in ‘{v}’?")],
          ["Energie kan niet verloren gaan.", "Vermogen meet je in watt.", "1 kWh is het verbruik van 1000 W gedurende 1 uur.", "Een windmolen zet bewegingsenergie om in elektrische energie.",
           "Aardgas is een fossiele brandstof.", "Een ledlamp heeft een hoger rendement dan een gloeilamp.", "Zonne-energie is duurzaam.", "Een batterij bevat chemische energie."],
          [("Energie raakt op als je het gebruikt.", "Energie wordt omgezet in andere vormen."), ("Vermogen meet je in kilowattuur.", "Vermogen meet je in watt; kWh is energie."),
           ("Aardgas is duurzaam.", "Aardgas is fossiel."), ("Een gloeilamp maakt vooral licht.", "Een gloeilamp maakt vooral warmte."), ("Rendement kan meer dan 100% zijn.", "Rendement is altijd hoogstens 100%."),
           ("Een zonnepaneel maakt chemische energie.", "Een zonnepaneel maakt elektrische energie."), ("Windenergie stoot veel CO₂ uit.", "Windenergie stoot bij gebruik geen CO₂ uit."),
           ("Een elektromotor maakt elektrische energie.", "Een elektromotor maakt bewegingsenergie.")],
          "energie", "energy", calc=c_energie),
        H("NK", "snelheid-en-beweging", "Snelheid, versnelling en grafieken", "Snelheid en beweging",
          "Bewegingen beschrijven met afstand, tijd en snelheid, rekenen met v = s : t en km/h en m/s, en eenparige en versnelde bewegingen herkennen in grafieken.",
          "gemiddelde snelheid, km/h en m/s, eenparig en versneld",
          "v = s : t", "Van m/s naar km/h: keer 3,6.",
          ["De gemiddelde snelheid is afstand gedeeld door tijd: v = s : t.",
           "1 m/s = 3,6 km/h. Van m/s naar km/h vermenigvuldig je met 3,6; terug deel je door 3,6.",
           "Bij een eenparige beweging blijft de snelheid gelijk. Bij een versnelde beweging wordt de snelheid groter, bij een vertraagde kleiner."],
          [("150 km in 2 uur", ["150 : 2."], "75 km/h"), ("20 m/s in km/h", ["20 × 3,6."], "72 km/h")],
          [("km/h naar m/s: keer 3,6", "km/h naar m/s: delen door 3,6"), ("Een rechte lijn in een (s,t)-grafiek is versneld", "Een rechte lijn in een (s,t)-grafiek is eenparig")],
          [("Wat is de remweg?", "De afstand die een auto aflegt tijdens het remmen. Bij twee keer zo hoge snelheid wordt de remweg ongeveer vier keer zo lang."),
           ("Wat is het verschil tussen snelheid en versnelling?", "Snelheid is hoe snel iets gaat. Versnelling is hoe snel die snelheid verandert.")],
          [("Soorten bewegingen",
            [("eenparige beweging", "snelheid blijft gelijk"), ("versnelde beweging", "snelheid wordt steeds groter"), ("vertraagde beweging", "snelheid wordt steeds kleiner"),
             ("stilstand", "snelheid is nul"), ("vrije val", "versnelde beweging door de zwaartekracht")], "Wat gebeurt er bij een ‘{k}’?", "Welke beweging: ‘{v}’?", (), True),
           ("Grafieken", {"eenparige beweging": ["rechte schuine lijn in een (s,t)-grafiek", "horizontale lijn in een (v,t)-grafiek", "een auto met cruise control op de snelweg"],
                          "versnelde beweging": ["steeds steilere kromme in een (s,t)-grafiek", "stijgende lijn in een (v,t)-grafiek", "een appel die uit een boom valt"],
                          "stilstand": ["horizontale lijn in een (s,t)-grafiek", "lijn op v = 0 in een (v,t)-grafiek", "een geparkeerde auto"]}),
           ("Snelheden in het dagelijks leven",
            [("lopen", "ongeveer 5 km/h"), ("fietsen", "ongeveer 15 km/h"), ("auto in de bebouwde kom", "50 km/h"), ("auto op de snelweg", "100 km/h"),
             ("hogesnelheidstrein", "300 km/h"), ("geluid in lucht", "ongeveer 1200 km/h")], "Wat is een normale snelheid bij ‘{k}’?", "Waarbij hoort ‘{v}’?", (), True)],
          ["Snelheid is afstand gedeeld door tijd.", "1 m/s is 3,6 km/h.", "Bij een eenparige beweging blijft de snelheid gelijk.", "Een vallende appel versnelt.",
           "In een (v,t)-grafiek is eenparig een horizontale lijn.", "Fietsen gaat ongeveer 15 km/h.", "Bij remmen is de beweging vertraagd.", "Stilstand betekent snelheid nul."],
          [("Snelheid is tijd gedeeld door afstand.", "Snelheid is afstand gedeeld door tijd."), ("Van km/h naar m/s vermenigvuldig je met 3,6.", "Dan deel je door 3,6."),
           ("Bij een eenparige beweging versnel je.", "De snelheid blijft gelijk."), ("Een vallende appel heeft een constante snelheid.", "Een vallende appel versnelt."),
           ("Lopen gaat ongeveer 50 km/h.", "Lopen gaat ongeveer 5 km/h."), ("Een horizontale lijn in een (s,t)-grafiek is versneld.", "Dat is stilstand."),
           ("Bij remmen wordt de snelheid groter.", "Bij remmen wordt de snelheid kleiner."), ("1 m/s is 1 km/h.", "1 m/s is 3,6 km/h.")],
          "snelheid en beweging", "forces-and-motion", calc=c_snelheid),
    ]
