# -*- coding: utf-8 -*-
"""Sverige / biologi, fysik och kemi årskurs 7（Lgr22, årskurs 7–9）"""
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"


def f_dens(R):
    k = R.choice(["rho", "m", "V", "p", "F", "flyt"])
    if k == "rho":
        m, V = R.choice([(270, 100), (790, 100), (1130, 100), (54, 20), (390, 50), (96, 120), (500, 625), (19.3, 1), (3600, 400)])
        return nq("Ett föremål har massan %s g och volymen %s cm³. Vilken är densiteten?" % (num(m), num(V)), m / V, [m * V, V / m, m - V, m / V * 10], "g/cm³",
                  "ρ = m ÷ V = %s ÷ %s = %s g/cm³." % (num(m), num(V), num(m / V)))
    if k == "m":
        rho, V = R.choice([(2.7, 10), (7.9, 20), (1, 250), (0.9, 100), (11.3, 5), (8.9, 10), (0.5, 300)])
        return nq("Ett ämne har densiteten %s g/cm³. Vilken massa har %s cm³ av ämnet?" % (num(rho), num(V)), rho * V, [rho / V, V / rho, rho + V, rho * V * 10], "g",
                  "m = ρ · V = %s · %s = %s g." % (num(rho), num(V), num(rho * V)))
    if k == "V":
        m, rho = R.choice([(54, 2.7), (158, 7.9), (450, 0.9), (113, 11.3), (178, 8.9), (100, 0.5), (39.5, 7.9)])
        return nq("Ett föremål väger %s g och har densiteten %s g/cm³. Vilken volym har det?" % (num(m), num(rho)), m / rho, [m * rho, rho / m, m - rho, m / rho / 2], "cm³",
                  "V = m ÷ ρ = %s ÷ %s = %s cm³." % (num(m), num(rho), num(m / rho)))
    if k == "p":
        F, A = R.choice([(600, 0.04), (800, 0.02), (500, 0.25), (1200, 0.3), (50, 0.01), (700, 0.5), (900, 0.03)])
        return nq("En kraft på %s N verkar på arean %s m². Vilket tryck blir det?" % (num(F), num(A)), F / A, [F * A, A / F, F - A, F / A / 100], "Pa",
                  "p = F ÷ A = %s ÷ %s = %s Pa." % (num(F), num(A), num(F / A)))
    if k == "F":
        p, A = R.choice([(2000, 0.5), (10000, 0.02), (5000, 0.1), (100000, 0.01), (3000, 0.2), (40000, 0.05)])
        return nq("Trycket är %s Pa på en yta som är %s m². Hur stor är kraften?" % (num(p), num(A)), p * A, [p / A, A / p, p + A, p * A * 10], "N",
                  "F = p · A = %s · %s = %s N." % (num(p), num(A), num(p * A)))
    rho = R.choice([0.5, 0.7, 0.9, 1.1, 2.7, 7.9, 0.2, 1.3, 11.3, 0.8])
    ans = "det flyter" if rho < 1 else "det sjunker"
    return it("Ett ämne har densiteten %s g/cm³. Vad händer om det läggs i vatten (1 g/cm³)?" % num(rho), ans,
              [x for x in ["det flyter", "det sjunker", "det löser sig alltid", "det svävar alltid mitt i vattnet"] if x != ans],
              "Lägre densitet än vatten flyter, högre sjunker. %s g/cm³: %s." % (num(rho), ans))


def f_move(R):
    k = R.choice(["v", "kmh", "a", "s", "ljud"])
    if k == "v":
        s, t = R.choice([(100, 12.5), (400, 50), (1500, 300), (42195, 7200), (200, 25), (800, 160), (50, 8)])
        return nq("En löpare springer %s m på %s s. Vilken är medelhastigheten?" % (num(s), num(t)), s / t, [s * t, t / s, s - t, s / t * 3.6], "m/s",
                  "v = s ÷ t = %s ÷ %s = %s m/s." % (num(s), num(t), num(s / t)))
    if k == "kmh":
        v = R.choice([10, 15, 20, 25, 30, 5, 12])
        return nq("Hur mycket är %d m/s i km/h?" % v, v * 3.6, [v / 3.6, v * 60, v * 1000, v * 36], "km/h", "Multiplicera med 3,6: %d · 3,6 = %s km/h." % (v, num(v * 3.6)))
    if k == "a":
        v0, v1, t = R.choice([(0, 20, 5), (10, 30, 4), (0, 27, 9), (5, 25, 10), (0, 12, 3), (20, 0, 4), (30, 10, 5)])
        a = (v1 - v0) / t
        return nq("En bil ändrar hastigheten från %d m/s till %d m/s på %d s. Vilken är accelerationen?" % (v0, v1, t), a, [(v1 - v0) * t, v1 / t, (v1 + v0) / t, a * 2], "m/s²",
                  "a = Δv ÷ t = (%d − %d) ÷ %d = %s m/s²." % (v1, v0, t, num(a)), neg=True)
    if k == "s":
        v, t = R.choice([(90, 2), (60, 1.5), (110, 3), (50, 0.5), (80, 2.5), (120, 1.5), (70, 4)])
        return nq("Ett tåg kör med %d km/h i %s timmar. Hur långt kommer det?" % (v, num(t)), v * t, [v / t, t / v, v + t, v * t / 2], "km",
                  "s = v · t = %d · %s = %s km." % (v, num(t), num(v * t)))
    t = R.choice([2, 3, 4, 5, 6, 1.5, 8])
    return nq("Du ser blixten och hör åskan %s sekunder senare. Ljudet går 340 m/s. Hur långt bort slog blixten ner?" % num(t), 340 * t, [340 / t, t / 340, 340 + t, 340 * t / 2], "m",
              "s = v · t = 340 · %s = %s m." % (num(t), num(340 * t)))


def f_atom(R):
    k = R.choice(["n", "e", "skal", "ytter"])
    E = [("väte", 1, 1), ("helium", 2, 4), ("litium", 3, 7), ("kol", 6, 12), ("kväve", 7, 14), ("syre", 8, 16), ("natrium", 11, 23), ("magnesium", 12, 24),
         ("aluminium", 13, 27), ("svavel", 16, 32), ("klor", 17, 35), ("kalium", 19, 39), ("kalcium", 20, 40), ("neon", 10, 20), ("fluor", 9, 19)]
    nm, z, a = R.choice(E)
    if k == "n":
        return nq("En atom av %s har atomnummer %d och masstal %d. Hur många neutroner har den?" % (nm, z, a), a - z, [a, z, a + z, 2 * z if 2 * z != a - z else z + 1], "neutroner",
                  "Neutroner = masstal − atomnummer = %d − %d = %d." % (a, z, a - z))
    if k == "e":
        return nq("Hur många elektroner har en oladdad atom av %s (atomnummer %d)?" % (nm, z), z, [a, a - z if a - z != z else z + 2, z + 1, 2 * z], "elektroner",
                  "En oladdad atom har lika många elektroner som protoner: %d." % z)
    if k == "skal":
        if z > 18:
            nm, z, a = R.choice(E[:12])
        n = 1 if z <= 2 else (2 if z <= 10 else 3)
        return nq("Hur många elektronskal har en atom av %s (atomnummer %d)?" % (nm, z), n, [n + 1, z, n + 2, 4 if n != 4 else 5], "skal",
                  "Skalen fylls med 2, 8, 8 … elektroner. %d elektroner ger %d skal." % (z, n))
    while z > 18 or z <= 2:
        nm, z, a = R.choice(E)
    y = z - 2 if z <= 10 else z - 10
    return nq("Hur många valenselektroner (elektroner i yttersta skalet) har %s (atomnummer %d)?" % (nm, z), y, [z, 8 - y if 8 - y != y else y + 2, y + 1, 2], "elektroner",
              "Fördela %d elektroner: 2, 8, … Det yttersta skalet får %d." % (z, y))


def UNITS(grade):
    return [
        H("B", "BK", "cellen-och-mikroskopet", "Cellen och mikroskopet", "Cellen",
          "Celler som byggstenar i alla organismer, och hur celler kan undersökas med mikroskop. Skillnader mellan växtceller, djurceller och bakterier.",
          "cellens delar, växt- och djurceller, bakterier och mikroskopet",
          "Alla organismer består av celler", "Cellkärnan styr, cellmembranet släpper in och ut. Växtceller har cellvägg och kloroplaster.",
          ["Alla levande organismer består av en eller flera celler. Cellen är livets minsta byggsten.",
           "Alla celler har cellmembran och cytoplasma. Djur- och växtceller har cellkärna med arvsmassan. Mitokondrierna ger cellen energi genom cellandning.",
           "Växtceller har också cellvägg, kloroplaster och en stor vakuol. Bakterier har ingen cellkärna. Med ett mikroskop förstoras cellerna så att vi kan se dem."],
          [("Ett okular förstorar 10 gånger och objektivet 40 gånger. Hur mycket förstoras bilden?", ["Multiplicera förstoringarna.", "10 · 40 = 400."], "400 gånger.")],
          [("Bara djur består av celler.", "Alla organismer, även växter, svampar och bakterier, består av celler."),
           ("Djurceller har cellvägg.", "Cellväggen finns hos växter, svampar och bakterier, inte hos djur.")],
          [("Vem upptäckte cellerna?", "Robert Hooke såg celler i kork på 1600-talet och gav dem namnet celler."), ("Hur stor är en cell?", "De flesta är mellan 0,01 och 0,1 mm, alltså för små för blotta ögat.")],
          [("Cellens delar", [("cellkärnan", "innehåller arvsmassan och styr cellen"), ("cellmembranet", "styr vad som går in och ut"), ("cytoplasman", "geléaktig vätska där mycket av cellens arbete sker"),
                              ("mitokondrien", "ger cellen energi genom cellandning"), ("kloroplasten", "gör fotosyntes"), ("cellväggen", "ger stöd åt växtcellen"),
                              ("vakuolen", "stor blåsa med cellsaft"), ("ribosomen", "bygger proteiner")],
            "Vad gör {k}?", D),
           ("Vilken cell?", {"det som bara finns i växtceller": ["kloroplaster", "en stor vakuol med cellsaft", "en cellvägg av cellulosa", "klorofyll", "stärkelsekorn"],
                             "det som finns i både växt- och djurceller": ["cellkärna", "cellmembran", "mitokondrier", "cytoplasma", "ribosomer"],
                             "det som är typiskt för bakterier": ["ingen cellkärna", "en ring av arvsmassa", "ofta ett gissel för att röra sig", "mycket små celler", "kan dela sig var tjugonde minut"]}),
           ("Mikroskopet", [("okularet", "linsen man tittar i"), ("objektivet", "linsen nära preparatet"), ("objektbordet", "där preparatet ligger"), ("skruven för skärpa", "ställer in en skarp bild"),
                            ("ljuskällan", "lyser upp preparatet underifrån"), ("täckglaset", "tunt glas över preparatet"), ("preparatet", "det man undersöker")],
            "Vad är {k} på ett mikroskop?", D)],
          ["Alla organismer består av celler.", "Växtceller har kloroplaster.", "Djurceller saknar cellvägg.", "Bakterier har ingen cellkärna.", "Mitokondrierna ger cellen energi.",
           "Cellkärnan innehåller arvsmassan.", "Förstoringen är okularets förstoring gånger objektivets."],
          [("Djurceller har cellvägg.", "Djurceller saknar cellvägg."), ("Bakterier har en cellkärna.", "Bakterier saknar cellkärna."), ("Kloroplasterna finns i djurceller.", "De finns i växtceller."),
           ("Cellmembranet gör fotosyntes.", "Kloroplasterna gör fotosyntes."), ("Förstoringen är okularets plus objektivets.", "Man multiplicerar dem.")],
          "cellen", "living-things-and-ecosystems"),

        H("B", "NM", "ekosystem-och-kretslopp", "Ekosystem, energiflöde och kretslopp", "Ekosystem",
          "Lokala och globala ekosystem, energiflöden och kretslopp av materia, till exempel kolets kretslopp. Hur ekosystem påverkas av människan.",
          "energipyramider, kolets och vattnets kretslopp och hur ekosystem påverkas",
          "Energin flödar, materian går i kretslopp", "Energi kommer från solen och försvinner som värme. Kol, kväve och vatten går runt i kretslopp.",
          ["Energin i ett ekosystem kommer från solen. Producenterna binder energin och den förs vidare till konsumenterna.",
           "I varje led i näringskedjan förloras ungefär 90 procent av energin som värme. Därför blir det färre individer högre upp i energipyramiden.",
           "Materia går i kretslopp. Kolet binds i fotosyntesen och släpps ut i cellandning och förbränning. Nedbrytarna gör näringsämnena tillgängliga igen."],
          [("Gräset binder 10 000 kJ. Hur mycket når en hare ungefär?", ["Cirka 10 procent förs vidare.", "10 000 · 0,1 = 1 000."], "cirka 1 000 kJ.")],
          [("Energi går runt i ett kretslopp precis som kol.", "Energi flödar igenom och försvinner som värme; materia går i kretslopp."),
           ("Nedbrytarna är inte viktiga.", "Utan nedbrytare skulle näringsämnena inte komma tillbaka till jorden.")],
          [("Vad är övergödning?", "För mycket kväve och fosfor i vatten ger mycket alger och syrebrist."), ("Vad är en energipyramid?", "En bild som visar hur energin minskar i varje led i näringskedjan.")],
          [("Kolets kretslopp", [("fotosyntes", "koldioxid tas upp av växter"), ("cellandning", "koldioxid släpps ut av organismer"), ("förbränning av olja", "koldioxid släpps ut från fossilt kol"),
                                 ("nedbrytning", "döda organismer bryts ner och kol släpps ut"), ("havet", "löser och lagrar koldioxid"), ("fossila bränslen", "kol som lagrats i miljoner år"),
                                 ("skogen", "lagrar kol i ved och jord")],
            "Vilken roll har {k} i kolets kretslopp?", D),
           ("Ord", [("ekosystem", "organismer och deras miljö"), ("energipyramid", "visar att energin minskar i varje led"), ("trofinivå", "ett led i näringskedjan"),
                    ("övergödning", "för mycket näring i vatten ger algblomning"), ("kretslopp", "materia används om och om igen"), ("population", "individer av samma art i ett område"),
                    ("biotop", "en typ av livsmiljö, till exempel en myr")],
            "Vad betyder {k}?", D),
           ("Trofinivåer", [("granen", "producent"), ("barkborren", "konsument av första ordningen"), ("hackspetten", "konsument av andra ordningen"), ("duvhöken", "konsument av tredje ordningen"),
                            ("planktonalgerna", "producent"), ("hjärtmusslan", "konsument av första ordningen"), ("ejdern", "konsument av andra ordningen"), ("havsörnen", "konsument av tredje ordningen")],
            "Vilken trofinivå har {k} i kedjan: växt → växtätare → rovdjur → topprovdjur?", None, ("nedbrytare",), True, "{k}: {v}")],
          ["Energin i ekosystemet kommer från solen.", "Cirka 90 procent av energin förloras i varje led.", "Fotosyntesen tar upp koldioxid.", "Förbränning av olja ökar koldioxiden i luften.",
           "Övergödning kan ge syrebrist.", "Nedbrytare gör näringsämnen tillgängliga igen.", "Materia går i kretslopp."],
          [("Energin går runt i ett kretslopp.", "Energi flödar igenom ekosystemet."), ("Cirka 90 procent av energin förs vidare i varje led.", "Bara ungefär 10 procent förs vidare."),
           ("Fotosyntesen släpper ut koldioxid.", "Den tar upp koldioxid."), ("Det blir fler individer högre upp i pyramiden.", "Det blir färre."),
           ("Övergödning ger mer syre i sjön.", "Den ger syrebrist.")],
          "ekosystem", "living-things-and-ecosystems"),

        H("B", "BK", "virus-bakterier-och-antibiotika", "Virus, bakterier och antibiotika", "Smittor",
          "Virus, bakterier och andra mikroorganismer som orsakar sjukdom. Hur smitta sprids och kan förebyggas. Antibiotikaresistens.",
          "smittämnen, immunförsvaret, vaccin och antibiotikaresistens",
          "Antibiotika biter inte på virus", "Bakterier kan behandlas med antibiotika, virus inte. Vaccin tränar immunförsvaret.",
          ["Bakterier är encelliga organismer. De flesta är nyttiga, men vissa ger sjukdom, som halsfluss.",
           "Virus är mycket mindre och kan bara föröka sig inne i andra celler. Förkylning och influensa är virussjukdomar.",
           "Antibiotika dödar bakterier men inte virus. Om antibiotika används i onödan kan bakterierna bli resistenta. Vaccin tränar immunförsvaret att känna igen ett smittämne."],
          [("Kan antibiotika hjälpa mot förkylning?", ["Förkylning orsakas av virus.", "Antibiotika verkar bara mot bakterier."], "nej.")],
          [("Alla bakterier är farliga.", "De flesta bakterier är ofarliga eller nyttiga, som tarmbakterierna."), ("Virus är små bakterier.", "Virus är inte celler och kan inte föröka sig själva.")],
          [("Vad är antibiotikaresistens?", "Att bakterier inte längre dör av antibiotika."), ("Vad gör de vita blodkropparna?", "De försvarar kroppen mot smittämnen.")],
          [("Virus eller bakterie?", [("förkylning", "virus"), ("influensa", "virus"), ("covid-19", "virus"), ("mässling", "virus"), ("vattkoppor", "virus"),
                                     ("halsfluss", "bakterie"), ("lunginflammation av pneumokocker", "bakterie"), ("salmonellainfektion", "bakterie"), ("borrelia efter fästingbett", "bakterie"),
                                     ("stelkramp", "bakterie")],
            "Vad orsakar {k}?", "Vilken sjukdom orsakas av en {v}?", ("svamp",), True, "{k}: {v}"),
           ("Skydd", [("vaccin", "tränar immunförsvaret innan man blir smittad"), ("antibiotika", "dödar bakterier"), ("handtvätt", "tar bort smitta från händerna"),
                      ("antikroppar", "känner igen och binder till smittämnen"), ("vita blodkroppar", "angriper smittämnen"), ("feber", "kroppen höjer temperaturen för att bekämpa smitta"),
                      ("att hosta i armvecket", "minskar droppsmitta")],
            "Vad gör {k}?", D),
           ("Sant om mikroorganismer", {"det som gäller bakterier": ["är egna celler", "kan dödas av antibiotika", "kan bli resistenta", "finns i tarmen och hjälper till", "används för att göra yoghurt", "har ett eget cellmembran", "kan bilda tåliga sporer"],
                                        "det som gäller virus": ["förökar sig bara inne i celler", "är mycket mindre än bakterier", "påverkas inte av antibiotika", "orsakar förkylning", "är inte levande celler", "består av arvsmassa i ett proteinhölje", "kallas bakteriofager när de angriper bakterier"]})],
          ["Antibiotika verkar mot bakterier.", "Förkylning orsakas av virus.", "Vaccin tränar immunförsvaret.", "De flesta bakterier är ofarliga.", "Onödig antibiotika ökar resistensen.",
           "Virus förökar sig inne i celler.", "Handtvätt minskar smittspridning."],
          [("Antibiotika hjälper mot förkylning.", "Förkylning orsakas av virus."), ("Alla bakterier är farliga.", "De flesta är ofarliga eller nyttiga."), ("Virus är större än bakterier.", "Virus är mycket mindre."),
           ("Vaccin dödar bakterier.", "Vaccin tränar immunförsvaret."), ("Resistens betyder att kroppen tål antibiotika.", "Det betyder att bakterierna tål den.")],
          "smittämnen", "living-things-and-ecosystems"),

        H("F", "FN", "densitet-och-tryck", "Densitet och tryck", "Densitet och tryck",
          "En partikelmodell för materia, med begreppen tryck, volym, densitet och temperatur. Beräkningar med densitet och tryck.",
          "densitet, tryck, flyta och sjunka, och lufttryck",
          "ρ = m ÷ V och p = F ÷ A", "Densitet är massa per volym. Tryck är kraft per area och mäts i pascal.",
          ["Densitet beskriver hur mycket massa som finns i en viss volym: ρ = m ÷ V. Vatten har densiteten 1 g/cm³.",
           "Ett föremål med lägre densitet än vatten flyter. Ett med högre densitet sjunker.",
           "Tryck är kraft per area: p = F ÷ A. Enheten är pascal (Pa). Liten area ger stort tryck, därför sjunker man inte ner i snön med skidor."],
          [("En kloss väger 54 g och har volymen 20 cm³. Flyter den?", ["ρ = 54 ÷ 20 = 2,7 g/cm³.", "2,7 är mer än 1."], "nej, den sjunker.")],
          [("Tunga saker sjunker alltid.", "Det är densiteten, inte vikten, som avgör; ett stort fartyg flyter."), ("Tryck och kraft är samma sak.", "Tryck är kraft fördelad på en area.")],
          [("Varför har en kniv vass egg?", "Liten area ger stort tryck så att kniven skär."), ("Vad är lufttrycket vid havsytan?", "Ungefär 100 000 Pa, alltså 1 000 hPa.")],
          [("Densitet", [("vatten", "1 g/cm³"), ("is", "0,92 g/cm³"), ("aluminium", "2,7 g/cm³"), ("järn", "7,9 g/cm³"), ("bly", "11,3 g/cm³"), ("guld", "19,3 g/cm³"),
                         ("kork", "0,24 g/cm³"), ("luft", "0,0012 g/cm³")],
            "Ungefär vilken densitet har {k}?", "Vilket ämne har densiteten {v}?", (), True, "{k}: {v}"),
           ("Stort eller litet tryck?", {"det som ger stort tryck mot underlaget": ["en vass kniv", "en yxa", "en nål", "en spik som slås i", "en stiletto", "en isbrodd", "ett häftstift"],
                                         "det som ger litet tryck mot underlaget": ["skidor på snö", "en traktor med breda däck", "snöskor", "ett tjockt liggunderlag", "larvband på en bandvagn", "breda ryggsäcksremmar", "en luftmadrass"]}),
           ("Begrepp", [("densitet", "massa per volym"), ("tryck", "kraft per area"), ("pascal", "enheten för tryck"), ("lufttryck", "tryck från luften omkring oss"),
                        ("vattentryck", "ökar ju djupare man dyker"), ("volym", "hur mycket plats något tar"), ("massa", "mängden materia, i kilogram")],
            "Vad betyder {k}?", D)],
          ["Densitet är massa delat med volym.", "Vatten har densiteten 1 g/cm³.", "Is flyter på vatten.", "Tryck mäts i pascal.", "Skidor ger litet tryck mot snön.",
           "Vattentrycket ökar med djupet.", "Ett fartyg av stål kan flyta."],
          [("Tunga saker sjunker alltid.", "Densiteten avgör."), ("Tryck är massa delat med volym.", "Tryck är kraft delat med area."), ("Is har högre densitet än vatten.", "Is har lägre densitet."),
           ("Liten area ger litet tryck.", "Liten area ger stort tryck."), ("Vattentrycket minskar när man dyker djupare.", "Det ökar.")],
          "densitet och tryck", "matter", calc=f_dens, s4="Räkna med densitet och tryck"),

        H("F", "FN", "rorelse-och-hastighet", "Rörelse, hastighet och acceleration", "Rörelse",
          "Rörelser och hur de kan beskrivas med begreppen hastighet och acceleration. Beräkningar med mätvärden.",
          "medelhastighet, enheter, acceleration och sträcka–tid-diagram",
          "v = s ÷ t", "Hastighet är sträcka delat med tid. Acceleration är hur snabbt hastigheten ändras.",
          ["Medelhastighet är sträckan delat med tiden: v = s ÷ t. Från m/s till km/h multiplicerar man med 3,6.",
           "Acceleration är ändringen i hastighet delat med tiden: a = Δv ÷ t. En bromsande bil har negativ acceleration.",
           "I ett sträcka–tid-diagram visar en rak lutande linje konstant hastighet. Brantare linje betyder högre hastighet."],
          [("En bil kör 150 km på 2 timmar. Vilken medelhastighet?", ["v = s ÷ t.", "150 ÷ 2 = 75."], "75 km/h.")],
          [("km/h och m/s är lika stora enheter.", "1 m/s = 3,6 km/h."), ("Konstant hastighet betyder att föremålet står still.", "Det rör sig lika fort hela tiden.")],
          [("Vad är skillnaden på fart och hastighet?", "Hastighet har också en riktning."), ("Vad visar en horisontell linje i ett sträcka–tid-diagram?", "Att föremålet står still.")],
          [("Enheter", [("hastighet", "m/s"), ("acceleration", "m/s²"), ("sträcka", "m"), ("tid", "s"), ("kraft", "N"), ("massa", "kg"), ("tryck", "Pa")],
            "Vilken SI-enhet har {k}?", "Vilken storhet har enheten {v}?", (), True, "{k}: {v}"),
           ("Diagram", [("en horisontell linje i ett sträcka–tid-diagram", "föremålet står still"), ("en rak lutande linje i ett sträcka–tid-diagram", "konstant hastighet"),
                        ("en brantare linje i ett sträcka–tid-diagram", "högre hastighet"), ("en horisontell linje över noll i ett hastighet–tid-diagram", "konstant hastighet"),
                        ("en stigande linje i ett hastighet–tid-diagram", "ökande hastighet"), ("en sjunkande linje i ett hastighet–tid-diagram", "minskande hastighet")],
            "Vad visar {k}?", D),
           ("Ord", [("medelhastighet", "hela sträckan delat med hela tiden"), ("acceleration", "ändring av hastighet per sekund"), ("retardation", "när hastigheten minskar"),
                    ("referenspunkt", "det man mäter rörelsen i förhållande till"), ("momentanhastighet", "hastigheten precis i ett ögonblick"), ("fritt fall", "fall utan luftmotstånd"),
                    ("hastighetsmätare", "visar momentanhastigheten i en bil")],
            "Vad betyder {k}?", D)],
          ["Medelhastighet är sträcka delat med tid.", "1 m/s är 3,6 km/h.", "Acceleration mäts i m/s².", "En horisontell linje i ett sträcka–tid-diagram betyder stillastående.",
           "Bromsning är negativ acceleration.", "Hastighet har en riktning.", "Ljud går ungefär 340 m/s i luft."],
          [("1 m/s är 36 km/h.", "1 m/s är 3,6 km/h."), ("Acceleration mäts i m/s.", "Den mäts i m/s²."), ("En horisontell linje i ett sträcka–tid-diagram betyder hög hastighet.", "Den betyder stillastående."),
           ("Hastighet är tid delat med sträcka.", "Det är sträcka delat med tid."), ("Ljud går 300 000 km/s.", "Det är ljusets hastighet; ljud går cirka 340 m/s.")],
          "rörelse", "forces-and-motion", calc=f_move, s4="Räkna med rörelse"),

        H("F", "FN", "ljusets-brytning-och-ljud", "Ljusets reflektion och brytning, och ljud", "Ljus och ljud",
          "Hur ljus reflekteras och bryts, och hur linser fungerar. Hur ljud uppkommer, breder ut sig och registreras.",
          "reflektionslagen, brytning, linser, ljudvågor och hörsel",
          "Infallsvinkel = reflektionsvinkel", "Ljus bryts när det går in i ett annat ämne. Ljud är tryckvågor som behöver ett medium.",
          ["När ljus reflekteras är infallsvinkeln lika stor som reflektionsvinkeln. Vinklarna mäts mot normalen.",
           "När ljus går snett in i ett annat ämne, till exempel från luft till vatten, ändrar det riktning. Det kallas brytning. En samlingslins samlar ljuset i en brännpunkt.",
           "Ljud är tryckvågor. Frekvensen avgör tonhöjden och mäts i hertz (Hz). Ljudstyrka mäts i decibel (dB)."],
          [("Ljuset faller in mot en spegel med 35° mot normalen. Vilken är reflektionsvinkeln?", ["Reflektionslagen: lika stora vinklar.", "Båda mäts mot normalen."], "35°.")],
          [("Vinklarna mäts mot spegelytan.", "De mäts mot normalen, en linje vinkelrät mot ytan."), ("Hög ton betyder starkt ljud.", "Hög ton betyder hög frekvens; styrkan mäts i decibel.")],
          [("Varför ser ett sugrör knäckt ut i ett glas vatten?", "Ljuset bryts när det går från vatten till luft."), ("Vad hör människan?", "Ungefär 20 Hz till 20 000 Hz.")],
          [("Ljus", [("reflektion", "ljuset studsar mot en yta"), ("brytning", "ljuset ändrar riktning in i ett annat ämne"), ("normalen", "linjen vinkelrätt mot ytan"),
                     ("samlingslins", "samlar ljuset i en brännpunkt"), ("spridningslins", "sprider ut ljuset"), ("brännpunkt", "där ljusstrålarna möts efter linsen"),
                     ("prisma", "delar upp vitt ljus i färger")],
            "Vad är {k}?", D),
           ("Ljud", [("frekvens", "antalet svängningar per sekund"), ("hertz", "enheten för frekvens"), ("decibel", "enheten för ljudstyrka"), ("ultraljud", "ljud över 20 000 Hz"),
                     ("infraljud", "ljud under 20 Hz"), ("eko", "ljud som reflekteras"), ("amplitud", "hur stora svängningarna är")],
            "Vad betyder {k}?", D),
           ("Ljudnivåer", [("en viskning", "cirka 30 dB"), ("ett vanligt samtal", "cirka 60 dB"), ("en trafikerad gata", "cirka 80 dB"), ("en rockkonsert", "cirka 110 dB"),
                           ("ett jetplan som lyfter nära", "cirka 140 dB"), ("prasslande löv", "cirka 20 dB"), ("en dammsugare", "cirka 70 dB"), ("en motorsåg", "cirka 100 dB")],
            "Ungefär hur starkt är ljudet från {k}?", "Vad låter ungefär {v}?", (), True, "{k}: {v}")],
          ["Infallsvinkeln är lika stor som reflektionsvinkeln.", "Ljus bryts när det går in i vatten.", "En samlingslins samlar ljuset.", "Frekvens mäts i hertz.",
           "Ljud går inte i vakuum.", "Ljud går snabbare i vatten än i luft.", "Ljudstyrka mäts i decibel."],
          [("Vinklarna mäts mot spegelytan.", "De mäts mot normalen."), ("Ljud går fortare i luft än i stål.", "Ljud går fortare i stål."), ("Ljud kan gå i vakuum.", "Ljud behöver ett medium."),
           ("Hög frekvens ger låg ton.", "Hög frekvens ger hög ton."), ("En spridningslins samlar ljuset i en punkt.", "En samlingslins gör det.")],
          "ljus och ljud", "waves-and-light"),

        H("K", "KN", "amnen-och-separationsmetoder", "Rena ämnen, blandningar och separation", "Separation",
          "Partikelmodell för att beskriva och förklara blandningar och lösningar. Metoder för att separera ämnen ur blandningar.",
          "grundämnen, kemiska föreningar, blandningar och metoder för separation",
          "Blandningar kan separeras", "Filtrering, indunstning, destillation och kromatografi bygger på olika egenskaper.",
          ["Ett rent ämne är antingen ett grundämne, som syre, eller en kemisk förening, som vatten.",
           "En blandning består av flera ämnen som inte har reagerat med varandra. Den kan delas upp med fysikaliska metoder.",
           "Filtrering skiljer fasta partiklar från en vätska, indunstning tar fram ett löst ämne, destillation använder olika kokpunkter och kromatografi skiljer färgämnen."],
          [("Hur får man fram rent vatten ur saltvatten?", ["Värm så att vattnet kokar.", "Kyl ångan så att den blir vatten igen."], "genom destillation.")],
          [("Luft är ett grundämne.", "Luft är en blandning av gaser."), ("Vatten är ett grundämne.", "Vatten är en kemisk förening av väte och syre.")],
          [("Hur skiljer man olja från vatten?", "Med en separertratt, eftersom olja och vatten bildar två skikt."), ("Vad är kromatografi?", "En metod där färgämnen vandrar olika långt på ett papper.")],
          [("Separation", [("sand ur vatten", "filtrering"), ("salt ur saltvatten", "indunstning"), ("rent vatten ur saltvatten", "destillation"), ("färgämnen i en tusch", "kromatografi"),
                           ("järnspån ur svavel", "magnet"), ("olja från vatten", "separertratt"), ("etanol ur vin", "destillation"), ("kaffe från sump", "filtrering")],
            "Vilken metod används för att skilja {k}?", "Vad kan man skilja med {v}?", (), True, "{k}: {v}"),
           ("Sortera", {"grundämnena": ["syre", "järn", "guld", "kol", "kväve", "helium"],
                        "de kemiska föreningarna": ["vatten", "koldioxid", "koksalt", "socker", "ammoniak", "rost"],
                        "blandningarna": ["luft", "havsvatten", "mjölk", "granit", "saft", "jord"]}),
           ("Ord", [("grundämne", "består av bara ett slags atomer"), ("kemisk förening", "två eller flera grundämnen som har reagerat"), ("blandning", "flera ämnen som inte har reagerat"),
                    ("lösning", "ett ämne har löst sig jämnt i ett annat"), ("kokpunkt", "temperaturen där en vätska kokar"), ("indunstning", "vätskan avdunstar och det lösta ämnet blir kvar"),
                    ("destillation", "kokning och kylning för att skilja vätskor")],
            "Vad betyder {k}?", D)],
          ["Vatten är en kemisk förening.", "Luft är en blandning.", "Destillation bygger på olika kokpunkter.", "Filtrering skiljer fasta partiklar från vätska.", "Syre är ett grundämne.",
           "Kromatografi kan skilja färgämnen.", "En magnet kan skilja järn från svavel."],
          [("Vatten är ett grundämne.", "Vatten är en kemisk förening."), ("Luft är ett rent ämne.", "Luft är en blandning."), ("Filtrering skiljer salt från vatten.", "Saltet går igenom filtret; använd indunstning."),
           ("Destillation bygger på olika färg.", "Den bygger på olika kokpunkter."), ("Rost är ett grundämne.", "Rost är en kemisk förening.")],
          "ämnen och blandningar", "matter"),

        H("K", "KN", "atomer-och-periodiska-systemet", "Atomer och periodiska systemet", "Atomer",
          "Partikelmodell för att beskriva och förklara ämnens uppbyggnad. Atomens byggnad och periodiska systemet.",
          "protoner, neutroner, elektroner, elektronskal och periodiska systemet",
          "Atomnumret är antalet protoner", "Kärnan har protoner och neutroner. Elektronerna finns i skal runt kärnan.",
          ["En atom har en kärna med protoner (+) och neutroner (0). Runt kärnan rör sig elektroner (−) i skal.",
           "Atomnumret är antalet protoner. Masstalet är protoner plus neutroner. En oladdad atom har lika många elektroner som protoner.",
           "Periodiska systemet ordnar grundämnena efter atomnummer. Ämnen i samma grupp har lika många valenselektroner och liknande egenskaper."],
          [("Kol har atomnummer 6 och masstal 12. Hur många neutroner?", ["Neutroner = masstal − atomnummer.", "12 − 6 = 6."], "6 neutroner.")],
          [("Atomnumret är antalet neutroner.", "Atomnumret är antalet protoner."), ("Elektronerna sitter i kärnan.", "Elektronerna finns i skal runt kärnan.")],
          [("Vad är en isotop?", "Atomer av samma grundämne med olika antal neutroner."), ("Vilka är ädelgaserna?", "Grupp 18: helium, neon, argon med flera, som nästan inte reagerar.")],
          [("Atomens delar", [("protonen", "positivt laddad partikel i kärnan"), ("neutronen", "oladdad partikel i kärnan"), ("elektronen", "negativt laddad partikel i skalen"),
                              ("atomkärnan", "innehåller protoner och neutroner"), ("elektronskalet", "där elektronerna rör sig"), ("valenselektronen", "elektron i yttersta skalet"),
                              ("atomnumret", "antalet protoner"), ("masstalet", "protoner plus neutroner")],
            "Vad är {k}?", D),
           ("Grupper", [("natrium", "alkalimetall"), ("kalium", "alkalimetall"), ("litium", "alkalimetall"), ("klor", "halogen"), ("fluor", "halogen"), ("jod", "halogen"),
                        ("neon", "ädelgas"), ("helium", "ädelgas"), ("argon", "ädelgas"), ("kalcium", "alkalisk jordartsmetall"), ("magnesium", "alkalisk jordartsmetall")],
            "Vilken grupp hör {k} till?", "Vilket grundämne är en {v}?", (), True, "{k}: {v}"),
           ("Kemiska tecken", [("H", "väte"), ("O", "syre"), ("C", "kol"), ("N", "kväve"), ("Na", "natrium"), ("Fe", "järn"), ("Cu", "koppar"), ("Au", "guld"), ("Ag", "silver"),
                               ("Cl", "klor"), ("Ca", "kalcium")],
            "Vilket grundämne har tecknet {k}?", "Vilket kemiskt tecken har {v}?", (), True, "{k} är {v}")],
          ["Protonen är positivt laddad.", "Atomnumret är antalet protoner.", "Elektronerna finns i skal runt kärnan.", "Natrium är en alkalimetall.", "Ädelgaserna reagerar nästan inte.",
           "Fe är järn.", "Ämnen i samma grupp har lika många valenselektroner."],
          [("Neutronen är negativt laddad.", "Neutronen är oladdad."), ("Atomnumret är antalet neutroner.", "Det är antalet protoner."), ("Fe är fluor.", "Fe är järn."),
           ("Klor är en ädelgas.", "Klor är en halogen."), ("Elektronerna finns i kärnan.", "De finns i skal runt kärnan.")],
          "atomer", "matter", calc=f_atom, s4="Räkna med atomer"),

        H("K", "KN", "vatten-och-luft", "Vatten och luft", "Vatten och luft",
          "Vattnets och luftens egenskaper och kretslopp. Hur luft och vatten påverkas av föroreningar och hur de kan renas.",
          "vatten som lösningsmedel, vattenrening, luftens gaser och luftföroreningar",
          "Vatten löser mycket, luft är en gasblandning", "Vattenmolekylen är polär. Luften förorenas av avgaser och partiklar.",
          ["Vattenmolekylen, H₂O, har en positiv och en negativ sida. Därför löser vatten många ämnen och kallas ett bra lösningsmedel.",
           "Dricksvatten renas i reningsverk med silning, sedimentering, filtrering och ibland klor. Avloppsvatten renas så att det inte förorenar sjöar.",
           "Luft innehåller cirka 78 procent kväve, 21 procent syre och små mängder argon och koldioxid. Förbränning kan ge föroreningar som kväveoxider, svaveldioxid och partiklar."],
          [("Varför bildas surt regn?", ["Svaveldioxid och kväveoxider släpps ut.", "De reagerar med vatten och bildar syror."], "utsläpp av svaveldioxid och kväveoxider bildar syror i regnet.")],
          [("Kranvatten är rent H₂O.", "Kranvatten innehåller lösta mineraler och lite salter."), ("Koldioxid är den vanligaste gasen i luften.", "Det är kväve.")],
          [("Vad gör en katalysator i en bil?", "Den omvandlar giftiga avgaser till mindre farliga ämnen."), ("Vad är hårt vatten?", "Vatten med mycket kalcium och magnesium.")],
          [("Luftens innehåll", [("kväve", "cirka 78 procent"), ("syre", "cirka 21 procent"), ("argon", "knappt 1 procent"), ("koldioxid", "cirka 0,04 procent")],
            "Hur stor del av luften är {k}?", "Vilken gas utgör {v} av luften?", (), True, "{k}: {v}"),
           ("Föroreningar", [("svaveldioxid", "ger surt regn"), ("kväveoxider", "ger surt regn och övergödning"), ("koldioxid", "förstärker växthuseffekten"), ("kolmonoxid", "giftig gas från ofullständig förbränning"),
                             ("partiklar", "skadar lungorna"), ("freoner", "bryter ner ozonlagret"), ("fosfater i avlopp", "ger övergödning i sjöar")],
            "Vad orsakar {k}?", D),
           ("Vattenrening", [("silning", "tar bort grova föremål"), ("sedimentering", "partiklar sjunker till botten"), ("filtrering genom sand", "tar bort små partiklar"),
                             ("klorering", "dödar bakterier"), ("UV-ljus", "oskadliggör bakterier utan kemikalier"), ("biologisk rening", "bakterier bryter ner organiskt material"),
                             ("kemisk fällning", "tar bort fosfor")],
            "Vad gör {k} i ett reningsverk?", D)],
          ["Vatten är ett bra lösningsmedel.", "Luft innehåller cirka 21 procent syre.", "Svaveldioxid kan ge surt regn.", "Koldioxid förstärker växthuseffekten.",
           "Kolmonoxid bildas vid ofullständig förbränning.", "Reningsverk renar avloppsvatten.", "Vattenmolekylen har formeln H₂O."],
          [("Luft innehåller mest syre.", "Luft innehåller mest kväve."), ("Kranvatten är helt rent H₂O.", "Det innehåller lösta ämnen."), ("Freoner förstärker ozonlagret.", "De bryter ner det."),
           ("Koldioxid ger surt regn.", "Svaveldioxid och kväveoxider ger surt regn."), ("Vatten löser nästan inga ämnen.", "Vatten löser många ämnen.")],
          "vatten och luft", "earths-systems"),
    ]
