# -*- coding: utf-8 -*-
"""Sverige / biologi, fysik och kemi årskurs 8（Lgr22, årskurs 7–9）"""
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"


def f_newton(R):
    k = R.choice(["F", "a", "m", "tyngd", "res", "manen"])
    if k == "F":
        m, a = R.choice([(2, 3), (5, 2), (10, 1.5), (60, 2), (1200, 3), (0.5, 4), (80, 0.5), (1500, 2)])
        return nq("Vilken kraft krävs för att ge en massa på %s kg accelerationen %s m/s²?" % (num(m), num(a)), m * a, [m / a, a / m, m + a, m * a * 10], "N",
                  "F = m · a = %s · %s = %s N." % (num(m), num(a), num(m * a)))
    if k == "a":
        F, m = R.choice([(20, 4), (100, 25), (60, 12), (500, 250), (30, 6), (3000, 1500), (45, 9)])
        return nq("En resulterande kraft på %s N verkar på %s kg. Vilken blir accelerationen?" % (num(F), num(m)), F / m, [F * m, m / F, F - m, F / m * 2], "m/s²",
                  "a = F ÷ m = %s ÷ %s = %s m/s²." % (num(F), num(m), num(F / m)))
    if k == "m":
        F, a = R.choice([(40, 2), (90, 3), (120, 4), (300, 5), (20, 0.5), (600, 1.5), (250, 2.5)])
        return nq("En kraft på %s N ger accelerationen %s m/s². Vilken massa har föremålet?" % (num(F), num(a)), F / a, [F * a, a / F, F - a, F / a / 2], "kg",
                  "m = F ÷ a = %s ÷ %s = %s kg." % (num(F), num(a), num(F / a)))
    if k == "tyngd":
        m = R.choice([2, 5, 50, 60, 70, 0.5, 12, 45])
        return nq("Vilken tyngd har en kropp med massan %s kg på jorden? Använd g = 9,8 N/kg." % num(m), m * 9.8, [m, m / 9.8, m * 98, m + 9.8], "N",
                  "F = m · g = %s · 9,8 = %s N." % (num(m), num(m * 9.8)))
    if k == "manen":
        m = R.choice([6, 12, 30, 60, 90, 75, 45])
        return nq("På månen är g = 1,6 N/kg. Vilken tyngd har %d kg där?" % m, m * 1.6, [m * 9.8, m, m / 1.6, m * 16], "N",
                  "F = m · g = %d · 1,6 = %s N." % (m, num(m * 1.6)))
    f1, f2 = R.choice([(10, 4), (30, 12), (50, 20), (8, 3), (100, 45), (25, 10), (70, 35)])
    return nq("Två krafter på %d N och %d N drar åt motsatt håll i ett föremål. Hur stor är den resulterande kraften?" % (f1, f2), f1 - f2, [f1 + f2, f1 * f2, (f1 + f2) / 2, f2], "N",
              "Motsatt riktning: dra av. %d − %d = %d N." % (f1, f2, f1 - f2))


def f_ohm(R):
    k = R.choice(["U", "I", "Rr", "P", "serie", "par", "kwh"])
    if k == "U":
        Rr, I = R.choice([(10, 0.5), (20, 0.3), (100, 0.12), (5, 2), (50, 0.2), (12, 1.5), (220, 0.5)])
        return nq("Genom ett motstånd på %s Ω går strömmen %s A. Vilken är spänningen?" % (num(Rr), num(I)), Rr * I, [Rr / I, I / Rr, Rr + I, Rr * I * 10], "V",
                  "U = R · I = %s · %s = %s V." % (num(Rr), num(I), num(Rr * I)))
    if k == "I":
        U, Rr = R.choice([(12, 4), (9, 3), (230, 46), (6, 12), (4.5, 9), (24, 8), (230, 115)])
        return nq("Spänningen %s V ligger över ett motstånd på %s Ω. Hur stor är strömmen?" % (num(U), num(Rr)), U / Rr, [U * Rr, Rr / U, U - Rr, U / Rr * 2], "A",
                  "I = U ÷ R = %s ÷ %s = %s A." % (num(U), num(Rr), num(U / Rr)))
    if k == "Rr":
        U, I = R.choice([(12, 2), (9, 0.3), (230, 10), (6, 0.5), (4.5, 0.15), (24, 3)])
        return nq("Spänningen är %s V och strömmen %s A. Vilken resistans har komponenten?" % (num(U), num(I)), U / I, [U * I, I / U, U - I, U / I / 10], "Ω",
                  "R = U ÷ I = %s ÷ %s = %s Ω." % (num(U), num(I), num(U / I)))
    if k == "P":
        U, I = R.choice([(230, 2), (230, 5), (12, 3), (230, 10), (9, 0.5), (230, 0.3)])
        return nq("En apparat drar %s A vid %s V. Vilken effekt har den?" % (num(I), num(U)), U * I, [U / I, I / U, U + I, U * I * 10], "W",
                  "P = U · I = %s · %s = %s W." % (num(U), num(I), num(U * I)))
    if k == "serie":
        a, b = R.choice([(10, 20), (5, 15), (100, 220), (47, 33), (12, 8), (30, 60)])
        return nq("Två motstånd på %d Ω och %d Ω kopplas i serie. Vilken är den totala resistansen?" % (a, b), a + b, [a * b, a * b / (a + b), abs(a - b), (a + b) / 2], "Ω",
                  "I serie adderas resistanserna: %d + %d = %d Ω." % (a, b, a + b))
    if k == "par":
        a = R.choice([10, 20, 30, 50, 100, 60, 40])
        return nq("Två lika motstånd på %d Ω kopplas parallellt. Vilken är den totala resistansen?" % a, a / 2, [2 * a, a, a * a, a / 4], "Ω",
                  "Två lika motstånd parallellt ger halva resistansen: %d ÷ 2 = %s Ω." % (a, num(a / 2)))
    P, h, pris = R.choice([(2000, 3, 2), (1000, 5, 2), (1500, 2, 3), (60, 100, 2), (800, 10, 2), (2500, 4, 2), (100, 50, 3)])
    e = P * h / 1000
    return nq("En apparat på %s W används i %d timmar. Elen kostar %d kr per kWh. Vad kostar det?" % (num(P), h, pris), e * pris, [P * h * pris, e, e * pris * 10, P * pris / 1000], "kr",
              "E = %s kW · %d h = %s kWh. %s · %d = %s kr." % (num(P / 1000), h, num(e), num(e), pris, num(e * pris)))


def f_react(R):
    k = R.choice(["atomer", "massa", "ph", "neutr"])
    F = [("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2}), ("CH₄", {"C": 1, "H": 4}), ("NH₃", {"N": 1, "H": 3}), ("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}),
         ("H₂SO₄", {"H": 2, "S": 1, "O": 4}), ("NaCl", {"Na": 1, "Cl": 1}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}), ("C₂H₅OH", {"C": 2, "H": 6, "O": 1}), ("Al₂O₃", {"Al": 2, "O": 3})]
    if k == "atomer":
        f, d = R.choice(F)
        tot = sum(d.values())
        return nq("Hur många atomer finns det sammanlagt i en formelenhet %s?" % f, tot, [len(d), tot + 1, tot - 1 if tot > 2 else tot + 2, max(d.values())], "atomer",
                  "Räkna atomerna: %s, totalt %d." % (", ".join("%d %s" % (v, a) for a, v in d.items()), tot))
    if k == "massa":
        a, b = R.choice([(12, 32), (56, 32), (4, 32), (24, 16), (100, 0), (27, 24), (46, 71)])
        if b == 0:
            return nq("100 g kalksten (CaCO₃) hettas upp och 44 g koldioxid avgår. Hur mycket väger det som blir kvar?", 56, [144, 44, 100, 100 / 44], "g",
                      "Massan bevaras: 100 − 44 = 56 g.")
        return nq("%d g av ett ämne reagerar helt med %d g av ett annat. Hur mycket väger produkterna tillsammans?" % (a, b), a + b, [a * b, abs(a - b), max(a, b), (a + b) / 2], "g",
                  "Massan bevaras i en kemisk reaktion: %d + %d = %d g." % (a, b, a + b))
    if k == "ph":
        a, b = R.choice([(3, 4), (2, 5), (4, 6), (1, 3), (5, 6), (2, 4)])
        return nq("En lösning har pH %d och en annan pH %d. Hur många gånger fler vätejoner (oxoniumjoner) har lösningen med pH %d?" % (a, b, a), 10 ** (b - a), [b - a, 2 * (b - a), 10 * (b - a) if b - a > 1 else 5, b / a], "gånger",
                  "Ett steg på pH-skalan är en faktor 10. Skillnaden %d steg ger 10%s = %s gånger." % (b - a, str(b - a).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), num(10 ** (b - a))))
    s, b = R.choice([("saltsyra", "natriumhydroxid"), ("svavelsyra", "kaliumhydroxid"), ("salpetersyra", "natriumhydroxid"), ("saltsyra", "kaliumhydroxid")])
    salt = {("saltsyra", "natriumhydroxid"): "natriumklorid och vatten", ("svavelsyra", "kaliumhydroxid"): "kaliumsulfat och vatten",
            ("salpetersyra", "natriumhydroxid"): "natriumnitrat och vatten", ("saltsyra", "kaliumhydroxid"): "kaliumklorid och vatten"}[(s, b)]
    w = [x for x in ["natriumklorid och vatten", "kaliumsulfat och vatten", "natriumnitrat och vatten", "kaliumklorid och vatten", "vätgas och syrgas", "koldioxid och vatten"] if x != salt]
    return it("Vad bildas när %s neutraliseras med %s?" % (s, b), salt, R.sample(w, 3), "Syra + bas ger ett salt och vatten: %s." % salt)


def UNITS(grade):
    return [
        H("B", "BK", "matsmaltning-blod-och-andning", "Matsmältning, blodomlopp och andning", "Organsystem",
          "Celler och organsystem: hur matsmältningen, andningen och blodomloppet samverkar för att förse cellerna med näring och syre.",
          "enzymer, näringsupptag, gasutbyte i lungorna och blodets delar",
          "Organsystemen förser cellerna", "Matsmältningen ger näring, lungorna ger syre och blodet transporterar båda till cellerna.",
          ["I matsmältningen bryter enzymer ner maten till små molekyler: stärkelse till socker, proteiner till aminosyror och fett till fettsyror och glycerol.",
           "Näringen tas upp genom tunntarmens tarmludd. I lungblåsorna går syre över till blodet och koldioxid ut från blodet.",
           "Hjärtat har två halvor. Höger halva pumpar blod till lungorna, vänster halva ut i kroppen. Röda blodkroppar transporterar syre."],
          [("Varför har tunntarmen tarmludd?", ["Tarmludden ger stor yta.", "Stor yta gör att mer näring kan tas upp."], "för att få stor yta så att mycket näring kan tas upp.")],
          [("Venerna leder alltid syrefattigt blod.", "Lungvenerna leder syrerikt blod till hjärtat."), ("Maten bryts ner av magsyran ensam.", "Enzymer bryter ner maten i flera steg.")],
          [("Vad är ett enzym?", "Ett protein som gör att en kemisk reaktion går snabbare, till exempel nedbrytning av mat."), ("Vad gör blodplättarna?", "De hjälper blodet att levra sig när man skadar sig.")],
          [("Enzymer och näring", [("amylas", "bryter ner stärkelse"), ("pepsin", "bryter ner proteiner i magsäcken"), ("lipas", "bryter ner fett"), ("galla", "delar fett i små droppar"),
                                   ("aminosyror", "byggstenar i proteiner"), ("glukos", "socker som cellerna använder"), ("tarmludd", "ger tunntarmen stor yta")],
            "Vad stämmer om {k}?", D),
           ("Blodet", [("röda blodkroppar", "transporterar syre"), ("vita blodkroppar", "försvarar mot smitta"), ("blodplättar", "får blodet att levra sig"), ("blodplasma", "vätskan som transporterar näring"),
                       ("artärer", "leder blod från hjärtat"), ("vener", "leder blod till hjärtat"), ("kapillärer", "tunna kärl där ämnen byts med cellerna"), ("hemoglobin", "ämnet som binder syre")],
            "Vad gör {k}?", D),
           ("Vilket organ?", {"matsmältningsorganen": ["magsäcken", "tunntarmen", "bukspottkörteln", "levern", "tjocktarmen", "matstrupen"],
                              "andningsorganen": ["lungorna", "luftstrupen", "struphuvudet", "lungblåsorna", "bronkerna", "mellangärdet"],
                              "blodomloppets organ": ["hjärtat", "aortan", "hålvenen", "lungartären", "kranskärlen", "kapillärerna"]})],
          ["Enzymer bryter ner maten.", "Näringen tas upp i tunntarmen.", "Syre går över till blodet i lungblåsorna.", "Röda blodkroppar transporterar syre.",
           "Artärer leder blod från hjärtat.", "Höger kammare pumpar blod till lungorna.", "Blodplättar får blodet att levra sig."],
          [("Vener leder blod från hjärtat.", "Artärer gör det."), ("Näringen tas upp i magsäcken.", "Den tas upp i tunntarmen."), ("Vita blodkroppar transporterar syre.", "Röda blodkroppar gör det."),
           ("Amylas bryter ner fett.", "Amylas bryter ner stärkelse."), ("Gasutbytet sker i luftstrupen.", "Det sker i lungblåsorna.")],
          "organsystemen", "living-things-and-ecosystems"),

        H("B", "BK", "nervsystem-hormoner-och-stress", "Nervsystemet, hormoner och stress", "Nervsystemet",
          "Hur nervsystemet och hormonsystemet styr kroppen. Sinnena, reflexer, stress och hur levnadsvanor påverkar hälsan.",
          "hjärnan, nervceller, reflexer, hormoner och stress",
          "Nerver är snabba, hormoner är långsammare", "Nervsignaler går på bråkdelar av sekunder. Hormoner sprids med blodet och verkar längre.",
          ["Nervsystemet består av hjärnan, ryggmärgen och nerverna. Nervceller skickar elektriska signaler.",
           "En reflex går via ryggmärgen utan att hjärnan behöver tänka, till exempel när du drar bort handen från en het platta.",
           "Hormoner är signalämnen som körtlar släpper ut i blodet. Insulin sänker blodsockret. Vid stress frisätts adrenalin och kortisol. Lång stress, för lite sömn och droger påverkar hälsan negativt."],
          [("Varför drar du bort handen innan du känner smärtan?", ["Signalen går till ryggmärgen.", "Ryggmärgen skickar direkt en signal till musklerna."], "det är en reflex som går via ryggmärgen.")],
          [("Hormoner verkar lika snabbt som nerver.", "Hormoner sprids med blodet och verkar långsammare men längre."), ("All stress är farlig.", "Kort stress hjälper oss att prestera; långvarig stress är skadlig.")],
          [("Vad gör insulin?", "Det sänker blodsockret genom att få cellerna att ta upp glukos."), ("Vad är en synaps?", "Kontaktpunkten där en nervcell för över signalen till nästa.")],
          [("Hormoner", [("insulin", "sänker blodsockret"), ("glukagon", "höjer blodsockret"), ("adrenalin", "gör kroppen redo för fara"), ("kortisol", "stresshormon som verkar längre"),
                         ("tillväxthormon", "får kroppen att växa"), ("östrogen", "styr bland annat menstruationscykeln"), ("testosteron", "styr bland annat skäggväxt och mörk röst"),
                         ("melatonin", "gör oss sömniga när det blir mörkt")],
            "Vad gör {k}?", D),
           ("Nervsystemet", [("hjärnan", "tolkar signaler och fattar beslut"), ("ryggmärgen", "leder signaler och styr reflexer"), ("nervcellen", "skickar elektriska signaler"),
                             ("synapsen", "kopplingen mellan två nervceller"), ("lillhjärnan", "styr balans och koordination"), ("hjärnstammen", "styr andning och hjärtslag"),
                             ("storhjärnan", "tänkande, minne och medvetande")],
            "Vad gör {k}?", D),
           ("Bra eller dåligt för hjärnan?", {"det som är bra för hjärnan": ["att sova åtta till tio timmar", "att röra på sig", "att äta regelbundet", "att träffa vänner", "att vila från skärmar", "att dricka vatten", "att lära sig nya saker"],
                                             "det som är dåligt för hjärnan": ["att röka", "att dricka alkohol som ung", "lång stress utan vila", "att sova för lite varje natt", "att använda narkotika", "att snusa", "att hoppa över måltider ofta"]})],
          ["En reflex går via ryggmärgen.", "Insulin sänker blodsockret.", "Adrenalin frisätts vid fara.", "Hormoner sprids med blodet.", "Lillhjärnan styr balansen.",
           "Nervceller skickar elektriska signaler.", "Långvarig stress är skadlig."],
          [("Insulin höjer blodsockret.", "Insulin sänker blodsockret."), ("Hormoner verkar snabbare än nervsignaler.", "Nervsignaler är snabbare."),
           ("Alla reflexer styrs av storhjärnan.", "Många reflexer går via ryggmärgen."), ("Lillhjärnan styr andningen.", "Hjärnstammen styr andningen."),
           ("Sömn är oviktig för hjärnan.", "Sömn är mycket viktig.")],
          "nervsystemet och hormonerna", "living-things-and-ecosystems"),

        H("B", "BK", "sexualitet-och-reproduktion", "Sexualitet, reproduktion och hälsa", "Reproduktion",
          "Människans sexualitet och reproduktion: befruktning, graviditet, preventivmedel, sexuellt överförbara infektioner, och frågor om relationer och samtycke.",
          "menstruationscykeln, befruktning, preventivmedel, könssjukdomar och samtycke",
          "Kondom skyddar mot både graviditet och smitta", "Ägget kan befruktas vid ägglossningen. Sex ska alltid bygga på samtycke.",
          ["Ungefär varje månad mognar ett ägg i en äggstock. Det kallas ägglossning. Om ägget inte befruktas stöts livmoderns slemhinna ut som mens.",
           "Vid befruktning smälter en spermie och ett ägg samman i äggledaren. Det befruktade ägget fäster i livmodern och utvecklas till ett embryo och sedan ett foster.",
           "Preventivmedel skyddar mot graviditet. Bara kondom skyddar också mot sexuellt överförbara infektioner, som klamydia. Sex ska alltid vara frivilligt för alla."],
          [("Vilket preventivmedel skyddar också mot klamydia?", ["P-piller skyddar inte mot smitta.", "Kondom stoppar spermier och smittämnen."], "kondom.")],
          [("P-piller skyddar mot könssjukdomar.", "Bara kondom ger skydd mot smitta."), ("Klamydia ger alltid tydliga symtom.", "Ofta märks inget, därför är det viktigt att testa sig.")],
          [("Var kan man testa sig för klamydia?", "På ungdomsmottagningen eller vårdcentralen, ofta gratis."), ("Vad betyder samtycke?", "Att alla som deltar verkligen vill, och kan ändra sig när som helst.")],
          [("Kroppen", [("äggstocken", "här mognar äggen"), ("äggledaren", "här sker befruktningen"), ("livmodern", "här växer fostret"), ("moderkakan", "ger fostret syre och näring"),
                        ("testikeln", "här bildas spermier"), ("sädesledaren", "leder spermierna"), ("prostatan", "bildar en del av sädesvätskan")],
            "Vad stämmer om {k}?", D),
           ("Skydd", [("kondom", "skyddar mot graviditet och smitta"), ("p-piller", "hormoner som förhindrar ägglossning"), ("kopparspiral", "läggs i livmodern och hindrar befruktning"),
                      ("akut-p-piller", "kan tas efter oskyddat sex"), ("p-stav", "hormonstav som sätts in under huden"), ("femidom", "kondom som förs in i slidan")],
            "Vad stämmer om {k}?", D),
           ("Infektioner", [("klamydia", "en bakterie"), ("gonorré", "en bakterie"), ("syfilis", "en bakterie"), ("mykoplasma", "en bakterie"),
                            ("hiv", "ett virus"), ("kondylom", "ett virus"), ("herpes", "ett virus"), ("hepatit B", "ett virus")],
            "Vad orsakar {k}?", "Vilken infektion orsakas av {v}?", ("en svamp", "en parasit"), True, "{k} orsakas av {v}")],
          ["Befruktningen sker i äggledaren.", "Kondom skyddar mot klamydia.", "P-piller förhindrar ägglossning.", "Klamydia orsakas av en bakterie.", "Hiv orsakas av ett virus.",
           "Sex ska alltid bygga på samtycke.", "Moderkakan ger fostret näring."],
          [("P-piller skyddar mot klamydia.", "Bara kondom skyddar mot smitta."), ("Befruktningen sker i livmodern.", "Den sker i äggledaren."), ("Hiv orsakas av en bakterie.", "Hiv är ett virus."),
           ("Klamydia märks alltid.", "Den ger ofta inga symtom."), ("Samtycke en gång gäller för alltid.", "Man kan alltid ändra sig.")],
          "reproduktion och sexuell hälsa", "living-things-and-ecosystems"),

        H("F", "FN", "krafter-och-newtons-lagar", "Krafter och Newtons lagar", "Newtons lagar",
          "Krafter, rörelser och rörelseförändringar och hur de kan beskrivas med Newtons rörelselagar. Tyngd och massa.",
          "tröghet, F = m · a, kraft och motkraft, tyngd och massa",
          "F = m · a", "Newtons första lag: tröghet. Andra lagen: F = m · a. Tredje lagen: kraft och motkraft.",
          ["Newtons första lag: ett föremål fortsätter i samma rörelse om den resulterande kraften är noll. Det kallas tröghet.",
           "Newtons andra lag: F = m · a. Större kraft ger större acceleration, större massa ger mindre acceleration.",
           "Newtons tredje lag: om A påverkar B med en kraft påverkar B A med en lika stor kraft åt motsatt håll. Tyngd är kraften från jordens dragning: F = m · g, där g = 9,8 N/kg."],
          [("En bil på 1 000 kg accelererar 2 m/s². Hur stor är kraften?", ["F = m · a.", "1 000 · 2 = 2 000."], "2 000 N.")],
          [("Massa och tyngd är samma sak.", "Massa mäts i kg och är lika överallt; tyngd är en kraft i N som beror på g."),
           ("Ett föremål som rör sig behöver en kraft för att fortsätta.", "Utan friktion fortsätter det av sig självt.")],
          [("Varför ska man ha bilbälte?", "Kroppen vill fortsätta framåt när bilen tvärstannar, det är trögheten."), ("Hur fungerar en raket?", "Den trycker ut gas bakåt och gasen trycker raketen framåt, tredje lagen.")],
          [("Vilken lag?", [("passagerare kastas framåt när bussen bromsar", "första lagen"), ("ett föremål ligger still om inga krafter verkar", "första lagen"),
                            ("dubbel kraft ger dubbel acceleration", "andra lagen"), ("en tung kärra är svårare att sätta fart på", "andra lagen"),
                            ("raketen trycker gas bakåt och åker framåt", "tredje lagen"), ("du trycker på väggen och väggen trycker på dig", "tredje lagen"),
                            ("en simmare trycker vattnet bakåt", "tredje lagen")],
            "Vilken av Newtons lagar förklarar: {k}?", None, ("Ohms lag",), True, "{k}: {v}"),
           ("Begrepp", [("tröghet", "föremål vill behålla sin rörelse"), ("resulterande kraft", "summan av alla krafter"), ("massa", "mängd materia, mäts i kg"), ("tyngd", "kraften från gravitationen, mäts i N"),
                        ("motkraft", "lika stor kraft åt motsatt håll"), ("normalkraft", "kraften från underlaget uppåt"), ("gravitation", "dragningskraft mellan alla massor")],
            "Vad betyder {k}?", D),
           ("Massa eller tyngd?", {"det som gäller massa": ["mäts i kilogram", "är lika stor på månen som på jorden", "anger mängden materia", "mäts med balansvåg", "ändras inte i rymden", "anger hur trögt föremålet är", "är 70 kg för en vuxen person"],
                                   "det som gäller tyngd": ["mäts i newton", "är mindre på månen", "är en kraft", "beror på g", "mäts med dynamometer", "är riktad mot jordens mitt", "är ungefär 690 N för en vuxen person"]})],
          ["F = m · a.", "Tyngd mäts i newton.", "Massa är lika stor på månen.", "Bilbälte skyddar mot trögheten.", "Kraft och motkraft är lika stora.", "Tyngden är m · g.",
           "En raket fungerar enligt tredje lagen."],
          [("Massa mäts i newton.", "Massa mäts i kilogram."), ("Tyngden är lika stor på månen som på jorden.", "Den är mindre på månen."),
           ("Större massa ger större acceleration med samma kraft.", "Större massa ger mindre acceleration."), ("Motkraften är mindre än kraften.", "De är lika stora."),
           ("Ett föremål stannar av sig självt utan friktion.", "Det fortsätter i samma rörelse.")],
          "krafter och Newtons lagar", "forces-and-motion", calc=f_newton, s4="Räkna med krafter"),

        H("F", "FN", "elektricitet-och-ohms-lag", "Elektricitet och Ohms lag", "Ohms lag",
          "Elektriska kretsar med spänning, ström, resistans och effekt. Ohms lag, serie- och parallellkoppling och elektrisk energi.",
          "spänning, ström, resistans, effekt, kWh och kopplingar",
          "U = R · I", "Spänning i volt, ström i ampere, resistans i ohm. Effekt P = U · I.",
          ["Spänning (U) mäts i volt (V), ström (I) i ampere (A) och resistans (R) i ohm (Ω). Ohms lag: U = R · I.",
           "I en seriekoppling är strömmen lika överallt och resistanserna adderas. I en parallellkoppling är spänningen lika över alla grenar.",
           "Effekt är P = U · I och mäts i watt. Energin E = P · t mäts ofta i kilowattimmar (kWh)."],
          [("Spänningen är 12 V och resistansen 4 Ω. Vilken ström?", ["I = U ÷ R.", "12 ÷ 4 = 3."], "3 A.")],
          [("Strömmen förbrukas i lampan.", "Strömmen är lika stor före och efter lampan i en seriekoppling."), ("En voltmeter kopplas i serie.", "Voltmetern kopplas parallellt, amperemetern i serie.")],
          [("Vad gör en säkring?", "Den bryter strömmen om den blir för stor, så att ledningarna inte blir för varma."), ("Varför är jordade uttag viktiga?", "Vid fel leds strömmen bort via jordledningen.")],
          [("Storheter", [("spänning", "volt"), ("ström", "ampere"), ("resistans", "ohm"), ("effekt", "watt"), ("energi", "kilowattimme"), ("laddning", "coulomb")],
            "Vilken enhet har {k}?", "Vilken storhet mäts i {v}?", (), True, "{k}: {v}"),
           ("Mätinstrument och komponenter", [("amperemetern", "mäter ström och kopplas i serie"), ("voltmetern", "mäter spänning och kopplas parallellt"), ("säkringen", "bryter vid för stor ström"),
                                              ("resistorn", "begränsar strömmen"), ("lysdioden", "släpper bara igenom ström åt ett håll och lyser"), ("jordfelsbrytaren", "bryter strömmen om den läcker ut"),
                                              ("multimetern", "kan mäta både ström, spänning och resistans")],
            "Vad stämmer om {k}?", D),
           ("Serie eller parallell?", {"det som gäller seriekoppling": ["strömmen är lika stor överallt", "resistanserna adderas", "en trasig lampa bryter hela kretsen", "spänningen delas mellan komponenterna",
                                                                      "fler lampor ger svagare ljus", "det finns bara en väg för strömmen", "den totala spänningen är summan av delspänningarna"],
                                       "det som gäller parallellkoppling": ["spänningen är lika över varje gren", "strömmen delas mellan grenarna", "lamporna kan släckas var för sig", "så kopplas hemmets uttag",
                                                                            "den totala resistansen minskar när fler grenar kopplas in", "strömmen har flera vägar", "varje lampa lyser lika starkt som ensam"]})],
          ["U = R · I.", "Ström mäts i ampere.", "Amperemetern kopplas i serie.", "Effekt är spänning gånger ström.", "En säkring bryter vid för stor ström.",
           "I serie adderas resistanserna.", "Hemmets uttag är parallellkopplade."],
          [("Voltmetern kopplas i serie.", "Den kopplas parallellt."), ("Resistans mäts i watt.", "Resistans mäts i ohm."), ("Strömmen förbrukas i lampan.", "Strömmen är lika stor genom hela seriekretsen."),
           ("P = U ÷ I.", "P = U · I."), ("I en parallellkoppling är strömmen lika överallt.", "Det gäller seriekoppling.")],
          "elektricitet", "energy", calc=f_ohm, s4="Räkna med Ohms lag"),

        H("F", "FN", "magnetism-och-elektromagnetism", "Magnetism och elektromagnetism", "Magnetism",
          "Magnetism och elektromagnetism: magnetfält, elektromagneter, induktion, generatorer, motorer och transformatorer.",
          "magnetfält, kompassen, elektromagneter, generatorer och motorer",
          "Ström ger magnetfält, magnetfält kan ge ström", "En elektromagnet är en spole med ström. En generator gör el av rörelse.",
          ["En magnet har en nordpol och en sydpol. Lika poler stöter bort varandra, olika poler dras till varandra.",
           "Jorden är en stor magnet. Kompassnålens nordpol pekar mot den geografiska nordpolen. Runt en ledare med ström bildas ett magnetfält; i en spole blir det en elektromagnet.",
           "När en magnet rör sig i en spole induceras en spänning. Så fungerar en generator. En elmotor gör tvärtom: el blir rörelse."],
          [("Hur gör man en elektromagnet starkare?", ["Fler varv i spolen.", "Större ström och en järnkärna."], "fler varv, större ström och en järnkärna.")],
          [("Alla metaller dras till magneter.", "Bara järn, nickel och kobolt är tydligt magnetiska."), ("En generator skapar energi ur ingenting.", "Den omvandlar rörelseenergi till elenergi.")],
          [("Vad gör en transformator?", "Den ändrar spänningen i växelström, till exempel från 230 V till 12 V."), ("Var används elektromagneter?", "I skrotkranar, högtalare, elmotorer och dörrlås.")],
          [("Magnetiskt eller inte?", {"det som dras till en magnet": ["järn", "nickel", "kobolt", "stål", "ett gem", "en järnspik"],
                                       "det som inte dras till en magnet": ["koppar", "aluminium", "guld", "trä", "plast", "en silversked"]}),
           ("Apparater", [("generatorn", "omvandlar rörelse till el"), ("elmotorn", "omvandlar el till rörelse"), ("transformatorn", "ändrar spänningen"), ("elektromagneten", "magnet som kan slås av och på"),
                          ("kompassen", "visar riktning med jordens magnetfält"), ("högtalaren", "elektromagnet får ett membran att vibrera"), ("induktionshällen", "magnetfält värmer kastrullen")],
            "Vad gör {k}?", D),
           ("Begrepp", [("magnetfält", "området där magnetiska krafter verkar"), ("fältlinjer", "visar magnetfältets riktning"), ("spole", "en lindad ledning"),
                        ("induktion", "rörelse i ett magnetfält ger spänning"), ("nordpol", "den pol som pekar mot norr"), ("järnkärna", "förstärker en elektromagnet"),
                        ("växelström", "ström som byter riktning många gånger per sekund")],
            "Vad betyder {k}?", D)],
          ["Lika poler stöter bort varandra.", "Järn dras till magneter.", "En generator omvandlar rörelse till el.", "En elmotor omvandlar el till rörelse.", "Ström ger ett magnetfält.",
           "En järnkärna förstärker en elektromagnet.", "Jorden har ett magnetfält."],
          [("Olika poler stöter bort varandra.", "De dras till varandra."), ("Koppar dras till magneter.", "Koppar är inte magnetiskt."), ("En generator gör rörelse av el.", "Det gör en elmotor."),
           ("En elektromagnet fungerar utan ström.", "Den behöver ström."), ("Aluminium är starkt magnetiskt.", "Aluminium dras inte till magneter.")],
          "magnetism", "energy"),

        H("K", "KN", "kemiska-reaktioner-och-formler", "Kemiska reaktioner och formler", "Reaktioner",
          "Kemiska reaktioner och hur de kan beskrivas med formler och reaktionsformler. Massans bevarande. Jonföreningar och molekyler.",
          "kemiska formler, reaktionsformler, massans bevarande, joner och molekyler",
          "Atomer försvinner inte i en reaktion", "Massan bevaras. Reaktionsformler visar vad som reagerar och vad som bildas.",
          ["I en kemisk reaktion bildas nya ämnen. Atomerna försvinner inte, de byter partner. Därför bevaras massan.",
           "En kemisk formel visar vilka atomer ett ämne består av. H₂O har två väteatomer och en syreatom. En reaktionsformel visar reaktanter och produkter.",
           "Molekyler bildas när icke-metaller delar elektroner. Jonföreningar, som koksalt, bildas av positiva och negativa joner."],
          [("Hur många atomer finns i CO₂?", ["En kolatom.", "Två syreatomer."], "3 atomer.")],
          [("Massan minskar när ved brinner.", "Massan bevaras; gaser försvinner ut i luften."), ("H₂O betyder två syreatomer.", "Det betyder två väteatomer och en syreatom.")],
          [("Vad är en jon?", "En atom som har tagit upp eller lämnat ifrån sig elektroner och därför är laddad."), ("Vad är en katalysator?", "Ett ämne som gör att en reaktion går snabbare utan att självt förbrukas.")],
          [("Formler", [("H₂O", "vatten"), ("CO₂", "koldioxid"), ("NaCl", "natriumklorid"), ("CH₄", "metan"), ("NH₃", "ammoniak"), ("O₂", "syrgas"), ("C₆H₁₂O₆", "glukos"),
                        ("CaCO₃", "kalciumkarbonat"), ("H₂", "vätgas")],
            "Vilket ämne har formeln {k}?", "Vilken formel har {v}?", (), True, "{k} är {v}"),
           ("Reaktion eller inte?", {"de kemiska reaktionerna": ["ved brinner", "järn rostar", "mjölk surnar", "en tablett brusar i vatten", "bröd jäser", "fyrverkerier exploderar"],
                                     "de fysikaliska förändringarna": ["is smälter", "socker löser sig i te", "vatten kokar", "glas går sönder", "smör smälter i pannan", "salt kristalliseras"]}),
           ("Ord", [("reaktant", "ämne som reagerar"), ("produkt", "ämne som bildas"), ("molekyl", "atomer som delar elektroner"), ("jon", "laddad atom"), ("jonförening", "ämne av positiva och negativa joner"),
                    ("katalysator", "gör en reaktion snabbare"), ("reaktionsformel", "visar en kemisk reaktion med formler")],
            "Vad betyder {k}?", D)],
          ["Massan bevaras i en kemisk reaktion.", "H₂O består av tre atomer.", "Natriumklorid är en jonförening.", "Rost bildas i en kemisk reaktion.", "Is som smälter är en fysikalisk förändring.",
           "En katalysator förbrukas inte.", "CO₂ är koldioxid."],
          [("Atomer försvinner i en kemisk reaktion.", "De byter bara partner."), ("Is som smälter är en kemisk reaktion.", "Det är en fysikalisk förändring."), ("CH₄ är ammoniak.", "CH₄ är metan."),
           ("En katalysator förbrukas helt.", "Den förbrukas inte."), ("Natriumklorid är en molekyl av icke-metaller.", "Den är en jonförening.")],
          "kemiska reaktioner", "matter", calc=f_react, s4="Räkna med formler"),

        H("K", "KN", "syror-baser-och-ph", "Syror, baser och pH", "Syror och baser",
          "Syror och baser och deras egenskaper, pH-skalan, neutralisation och användning i vardagen och samhället.",
          "starka och svaga syror, baser, pH, indikatorer och neutralisation",
          "Syra + bas → salt + vatten", "Sura lösningar har pH under 7. Ett steg på pH-skalan är tio gånger.",
          ["Syror avger vätejoner (H⁺) till vatten. Baser ger hydroxidjoner (OH⁻). Ju lägre pH, desto surare.",
           "pH-skalan är logaritmisk: pH 3 är tio gånger surare än pH 4.",
           "När en syra och en bas blandas neutraliserar de varandra och det bildas ett salt och vatten. Indikatorer, som BTB och fenolftalein, visar om en lösning är sur eller basisk."],
          [("Vad bildas av saltsyra och natriumhydroxid?", ["Syra + bas ger salt och vatten.", "Na⁺ och Cl⁻ bildar natriumklorid."], "natriumklorid och vatten.")],
          [("pH 2 är dubbelt så surt som pH 4.", "Varje steg är en faktor tio, så det är hundra gånger surare."), ("Baser är ofarliga.", "Starka baser, som natriumhydroxid, är frätande.")],
          [("Varför kalkar man sura sjöar?", "Kalk är basiskt och höjer pH."), ("Hur ska man späda en syra?", "Häll syran i vattnet, aldrig vattnet i syran.")],
          [("Syror och baser", [("saltsyra", "en stark syra i magsaften"), ("ättiksyra", "en svag syra i ättika"), ("citronsyra", "en svag syra i citrusfrukter"), ("kolsyra", "finns i läsk"),
                                ("svavelsyra", "en stark syra i bilbatterier"), ("natriumhydroxid", "en stark bas i propplösare"), ("ammoniak", "en svag bas i fönsterputs"), ("kalciumhydroxid", "släckt kalk")],
            "Vad stämmer om {k}?", D),
           ("Indikatorer", [("BTB i en sur lösning", "gul"), ("BTB i en neutral lösning", "grön"), ("BTB i en basisk lösning", "blå"), ("fenolftalein i en basisk lösning", "rosa"),
                            ("fenolftalein i en sur lösning", "färglös"), ("rödkålssaft i en sur lösning", "röd"), ("rödkålssaft i en starkt basisk lösning", "gulgrön")],
            "Vilken färg får {k}?", None, ("svart", "silver"), True, "{k}: {v}"),
           ("Sur eller basisk?", {"de sura lösningarna": ["magsaft", "citronsaft", "vinäger", "cola", "surt regn", "sur mjölk"],
                                  "de basiska lösningarna": ["tvållösning", "propplösare", "bakpulver i vatten", "kalkvatten", "maskindiskmedel", "fönsterputs med ammoniak"]})],
          ["Syror har pH under 7.", "Syra och bas bildar salt och vatten.", "pH 3 är tio gånger surare än pH 4.", "BTB blir gult i sur lösning.", "Natriumhydroxid är en stark bas.",
           "Häll syran i vattnet när du späder.", "Kalk höjer pH i sjöar."],
          [("Syror har pH över 7.", "Syror har pH under 7."), ("pH 3 är dubbelt så surt som pH 4.", "Det är tio gånger surare."), ("BTB blir blått i sur lösning.", "BTB blir gult i sur lösning."),
           ("Häll vatten i koncentrerad syra.", "Häll syran i vattnet."), ("Syra och bas bildar syre.", "De bildar salt och vatten.")],
          "syror och baser", "matter"),

        H("K", "KN", "metaller-och-korrosion", "Metaller och korrosion", "Metaller",
          "Metaller och deras egenskaper, hur metaller utvinns ur malm, korrosion och hur metaller kan skyddas och återvinnas.",
          "metallers egenskaper, oxidation, rost, skydd mot korrosion och återvinning",
          "Rost är järn som reagerat med syre och vatten", "Oädla metaller reagerar lätt. Metaller kan skyddas med färg, zink eller legeringar.",
          ["Metaller leder ström och värme, är blanka och går att forma. De flesta metaller finns i naturen som malm och måste utvinnas.",
           "När en metall reagerar med syre kallas det oxidation. Järn rostar i fuktig luft. Korrosion betyder att metallen långsamt förstörs.",
           "Oädla metaller, som natrium och zink, reagerar lätt. Ädla metaller, som guld, reagerar nästan inte. Järn kan skyddas med färg, med zink (galvanisering) eller göras till rostfritt stål."],
          [("Varför rostar bilar mer där man saltar vägarna?", ["Rost kräver syre och vatten.", "Salt gör att reaktionen går snabbare."], "saltet gör att korrosionen går snabbare.")],
          [("Guld rostar lätt.", "Guld är en ädel metall som nästan inte reagerar."), ("Rost är ett grundämne.", "Rost är en förening av järn, syre och vatten.")],
          [("Vad är en legering?", "En blandning av en metall med andra ämnen, till exempel stål eller mässing."), ("Varför återvinna metaller?", "Det sparar energi och malm.")],
          [("Metaller", [("järn", "rostar i fuktig luft"), ("aluminium", "lätt metall i läskburkar"), ("koppar", "leder ström mycket bra och används i sladdar"), ("guld", "ädel metall som inte korroderar"),
                         ("zink", "skyddar järn mot rost"), ("kvicksilver", "flytande metall vid rumstemperatur"), ("natrium", "så oädel att den reagerar häftigt med vatten"), ("bly", "tung och giftig metall")],
            "Vad stämmer om {k}?", D),
           ("Legeringar", [("stål", "järn och lite kol"), ("rostfritt stål", "järn, krom och nickel"), ("mässing", "koppar och zink"), ("brons", "koppar och tenn"),
                           ("lod", "tenn och silver eller koppar"), ("vitguld", "guld och palladium eller silver")],
            "Vad består {k} av?", "Vilken legering består av {v}?", (), True, "{k}: {v}"),
           ("Ädel eller oädel?", {"de ädla metallerna": ["guld", "platina", "silver", "palladium", "iridium", "rodium", "osmium"],
                                  "de oädla metallerna": ["natrium", "kalium", "magnesium", "zink", "litium", "kalcium", "aluminium"]})],
          ["Järn rostar i fuktig luft.", "Guld är en ädel metall.", "Mässing är en legering.", "Zink kan skydda järn mot rost.", "Kvicksilver är flytande vid rumstemperatur.",
           "Metaller leder ström.", "Återvinning av metaller sparar energi."],
          [("Guld rostar lätt.", "Guld reagerar nästan inte."), ("Rost är ett grundämne.", "Rost är en förening."), ("Koppar leder ström dåligt.", "Koppar leder ström mycket bra."),
           ("Natrium är en ädel metall.", "Natrium är mycket oädel."), ("Stål är ett rent grundämne.", "Stål är en legering.")],
          "metaller", "matter"),
    ]
