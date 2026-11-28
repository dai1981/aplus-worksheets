# -*- coding: utf-8 -*-
"""Sverige / biologi, fysik och kemi årskurs 9（Lgr22, årskurs 7–9）"""
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"


def f_gen(R):
    k = R.choice(["kors", "bas", "kromo", "prob"])
    if k == "kors":
        p = R.choice([("Aa", "Aa"), ("AA", "aa"), ("Aa", "aa"), ("AA", "Aa")])
        kids = [a + b for a in p[0] for b in p[1]]
        dom = sum(1 for x in kids if "A" in x)
        ans = "%d av 4" % dom
        w = [x for x in ["0 av 4", "1 av 4", "2 av 4", "3 av 4", "4 av 4"] if x != ans]
        return it("A (brun) är dominant över a (blå). Föräldrarna har genotyperna %s och %s. Hur många av 4 barn väntas få brun färg?" % p, ans, R.sample(w, 3),
                  "Korsningsschemat ger %s. %d av 4 har minst ett A." % (", ".join(sorted(kids)), dom))
    if k == "bas":
        b = R.choice(["A", "T", "C", "G"])
        par = {"A": "T", "T": "A", "C": "G", "G": "C"}[b]
        return it("I DNA binder basen %s alltid till en viss bas. Vilken?" % b, par, [x for x in "ATCG" if x != par], "A binder till T och C binder till G. %s binder till %s." % (b, par))
    if k == "kromo":
        c = R.choice([("en vanlig kroppscell", 46), ("en äggcell", 23), ("en spermie", 23), ("ett befruktat ägg", 46), ("en hudcell", 46), ("en nervcell", 46)])
        return nq("Hur många kromosomer finns det i %s hos människan?" % c[0], c[1], [92, 23 if c[1] == 46 else 46, 48, 22 if c[1] == 23 else 44], "kromosomer",
                  "Kroppsceller har 46 kromosomer (23 par). Könsceller har 23.")
    p = R.choice([("Aa", "Aa", "aa"), ("Aa", "aa", "aa"), ("AA", "aa", "aa"), ("Aa", "AA", "aa")])
    kids = [a + b for a in p[0] for b in p[1]]
    n = sum(1 for x in kids if x == "aa")
    ans = "%d %%" % (n * 25)
    w = [x for x in ["0 %", "25 %", "50 %", "75 %", "100 %"] if x != ans]
    return it("Föräldrarna har genotyperna %s och %s. Hur stor är sannolikheten att ett barn blir aa?" % (p[0], p[1]), ans, R.sample(w, 3),
              "Korsningsschemat ger %s. %d av 4 är aa, alltså %s." % (", ".join(sorted(kids)), n, ans))


def f_energy(R):
    k = R.choice(["verk", "nytta", "lage", "rorelse", "kwh"])
    if k == "verk":
        a, b = R.choice([(100, 35), (200, 90), (500, 150), (1000, 300), (80, 20), (400, 360), (250, 100)])
        return nq("En motor tillförs %s J och ger %s J nyttig energi. Vilken är verkningsgraden?" % (num(a), num(b)), 100 * b / a, [b / a, a / b, 100 * (a - b) / a, a - b], "%",
                  "Verkningsgrad = nyttig ÷ tillförd = %s ÷ %s = %s %%." % (num(b), num(a), num(100 * b / a)))
    if k == "nytta":
        a, e = R.choice([(1000, 30), (500, 90), (2000, 25), (800, 40), (300, 60), (1500, 80)])
        return nq("En apparat tillförs %s J och har verkningsgraden %d %%. Hur mycket energi blir nyttig?" % (num(a), e), a * e / 100, [a * e, a / e, a - e, a * (100 - e) / 100], "J",
                  "%s · %s = %s J." % (num(a), num(e / 100), num(a * e / 100)))
    if k == "lage":
        m, h = R.choice([(2, 10), (5, 3), (50, 2), (1, 100), (60, 5), (0.5, 20), (1000, 30)])
        return nq("Vilken lägesenergi får %s kg som lyfts %s m? Använd g = 9,8 N/kg." % (num(m), num(h)), m * 9.8 * h, [m * h, m * 9.8, m * h * 98, m * 9.8 / h], "J",
                  "W = m · g · h = %s · 9,8 · %s = %s J." % (num(m), num(h), num(m * 9.8 * h)))
    if k == "rorelse":
        m, v = R.choice([(2, 3), (1000, 10), (60, 5), (0.1, 20), (1200, 20), (5, 4), (80, 10)])
        return nq("Vilken rörelseenergi har %s kg som rör sig med %s m/s?" % (num(m), num(v)), m * v * v / 2, [m * v, m * v * v, m * v / 2, m * v * v * 2], "J",
                  "E = m · v² ÷ 2 = %s · %s ÷ 2 = %s J." % (num(m), num(v * v), num(m * v * v / 2)))
    P, h = R.choice([(2000, 3), (1500, 2), (800, 5), (3000, 4), (100, 24), (60, 50)])
    return nq("Ett element på %s W är på i %d timmar. Hur många kWh använder det?" % (num(P), h), P * h / 1000, [P * h, P / 1000, P * h / 100, h], "kWh",
              "E = P · t = %s kW · %d h = %s kWh." % (num(P / 1000), h, num(P * h / 1000)))


def f_half(R):
    k = R.choice(["kvar", "tid", "procent"])
    if k == "kvar":
        m, t, n = R.choice([(80, 8, 3), (100, 5, 2), (64, 2, 4), (200, 30, 2), (160, 12, 4), (48, 6, 3), (120, 10, 1), (40, 3, 2), (256, 4, 4), (90, 15, 1), (32, 20, 3)])
        return nq("Ett radioaktivt ämne har halveringstiden %d dygn. Hur mycket finns kvar av %d g efter %d dygn?" % (t, m, t * n), m / 2 ** n, [m / (2 * n), m - m / 2 ** n, m / 2 ** (n + 1), m / 2], "g",
                  "%d dygn är %d halveringstid%s. %d g halveras %d gång%s: %s g." % (t * n, n, "er" if n > 1 else "", m, n, "er" if n > 1 else "", num(m / 2 ** n)))
    if k == "tid":
        t, n = R.choice([(8, 3), (5, 2), (30, 2), (6, 4), (12, 3), (2, 5), (10, 2), (25, 3), (4, 4)])
        frac = {2: "en fjärdedel", 3: "en åttondel", 4: "en sextondel", 5: "en trettiotvåendel"}[n]
        return nq("Halveringstiden är %d år. Efter hur lång tid finns %s kvar?" % (t, frac), t * n, [t * 2, t / n, t * n * 2, t + n], "år",
                  "%s kvar betyder %d halveringar: %d · %d = %d år." % (frac[0].upper() + frac[1:], n, n, t, t * n))
    n = R.choice([1, 2, 3, 4])
    return nq("Hur många procent av ett radioaktivt ämne finns kvar efter %d halveringstider?" % n, 100 / 2 ** n, [100 - 100 / 2 ** n, 50 / n, 100 / (2 * n) if n != 2 else 20, 100 / 2 ** (n + 1)], "%",
              "100 %% halveras %d gånger: %s %%." % (n, num(100 / 2 ** n)))


def UNITS(grade):
    return [
        H("B", "NM", "genetik-dna-och-genteknik", "Genetik, DNA och genteknik", "Genetik",
          "Genetikens grunder: DNA, gener, kromosomer, nedärvning och mutationer. Genteknikens möjligheter och etiska frågor.",
          "DNA, gener, kromosomer, dominanta och recessiva anlag och genteknik",
          "Gener sitter i DNA på kromosomerna", "Vi får hälften av generna från varje förälder. Dominanta anlag syns över recessiva.",
          ["DNA är den molekyl som bär arvsmassan. Ett avsnitt av DNA som styr en egenskap kallas en gen. DNA är packat i kromosomer.",
           "Människan har 46 kromosomer, 23 från varje förälder. Ett dominant anlag (A) syns även om det bara finns ett. Ett recessivt anlag (a) syns bara om båda är recessiva (aa).",
           "En mutation är en förändring i DNA. Genteknik gör det möjligt att ändra gener, till exempel med gensaxen CRISPR, vilket väcker etiska frågor."],
          [("Båda föräldrarna är Aa. Hur stor chans att barnet blir aa?", ["Korsningsschemat: AA, Aa, Aa, aa.", "1 av 4 är aa."], "25 %.")],
          [("Ett recessivt anlag syns alltid.", "Det syns bara om individen har två recessiva anlag."), ("Alla mutationer är farliga.", "Många är harmlösa och några kan vara fördelaktiga.")],
          [("Vad är CRISPR?", "En gensax som kan klippa och ändra DNA på en exakt plats."), ("Vad är en genotyp?", "Vilka anlag en individ har, till exempel Aa.")],
          [("Begrepp", [("gen", "ett avsnitt av DNA som styr en egenskap"), ("kromosom", "hoppackat DNA"), ("allel", "en variant av en gen"), ("genotyp", "vilka anlag individen har"),
                        ("fenotyp", "hur egenskapen syns"), ("mutation", "en förändring i DNA"), ("homozygot", "två likadana anlag"), ("heterozygot", "två olika anlag")],
            "Vad betyder {k}?", D),
           ("Genteknik och arv", [("CRISPR", "gensax som ändrar DNA"), ("GMO", "genetiskt modifierad organism"), ("DNA-profil", "används för att identifiera personer"),
                                  ("insulin från bakterier", "människans gen flyttad till bakterier"), ("kloning", "en genetiskt identisk kopia skapas"), ("gentest", "visar risk för vissa ärftliga sjukdomar"),
                                  ("förädling", "människan väljer ut önskade egenskaper hos växter och djur")],
            "Vad stämmer om {k}?", D),
           ("Genotyper", [("AA", "homozygot dominant"), ("aa", "homozygot recessiv"), ("Aa", "heterozygot"), ("BB", "homozygot dominant"), ("bb", "homozygot recessiv"),
                          ("Bb", "heterozygot"), ("DD", "homozygot dominant"), ("dd", "homozygot recessiv"), ("Dd", "heterozygot")],
            "Vad kallas genotypen {k}?", "Vilken genotyp är {v}?", ("könsbunden",), True, "{k} är {v}")],
          ["DNA bär arvsmassan.", "Människan har 46 kromosomer.", "Ett dominant anlag syns även om det bara finns ett.", "aa visar den recessiva egenskapen.", "En mutation är en förändring i DNA.",
           "Vi får hälften av generna från varje förälder.", "CRISPR kan ändra DNA."],
          [("Människan har 23 kromosomer i varje kroppscell.", "Kroppscellerna har 46."), ("Ett recessivt anlag syns alltid.", "Det syns bara som aa."), ("Alla mutationer är farliga.", "Många är harmlösa."),
           ("Vi får alla gener från mamman.", "Hälften kommer från varje förälder."), ("Genotyp och fenotyp är samma sak.", "Fenotypen är hur det syns.")],
          "genetik", "living-things-and-ecosystems", calc=f_gen, s4="Korsningar och kromosomer"),

        H("B", "NM", "evolution-och-naturligt-urval", "Evolution och naturligt urval", "Evolution",
          "Evolutionens mekanismer: variation, naturligt urval och artbildning. Livets utveckling och belägg för evolution.",
          "variation, naturligt urval, artbildning, fossil och släktskap",
          "De bäst anpassade får flest avkommor", "Variation + urval + tid = evolution. Arter förändras över många generationer.",
          ["Inom en art finns variation. En del av variationen beror på gener som kan föras vidare.",
           "Individer med egenskaper som passar miljön överlever oftare och får fler avkommor. Det kallas naturligt urval och beskrevs av Charles Darwin.",
           "Över många generationer kan en population förändras så mycket att en ny art bildas. Fossil, DNA-jämförelser och likheter i byggnad visar att arter är släkt."],
          [("Bakterier blir resistenta mot antibiotika. Hur?", ["Några bakterier har en mutation som gör dem tåliga.", "De överlever och förökar sig."], "naturligt urval gynnar de tåliga bakterierna.")],
          [("Individer förändras för att de behöver det.", "Populationer förändras genom att vissa varianter överlever oftare."), ("Människan härstammar från dagens schimpanser.", "Vi har en gemensam förfader.")],
          [("Vad är en art?", "Individer som kan få fortplantningsdugliga avkommor med varandra."), ("Vad är konvergent evolution?", "När olika arter får liknande egenskaper, som vingar hos fåglar och fladdermöss.")],
          [("Begrepp", [("variation", "skillnader mellan individer"), ("naturligt urval", "de bäst anpassade får fler avkommor"), ("anpassning", "egenskap som ökar chansen att överleva"),
                        ("artbildning", "en ny art uppstår"), ("fossil", "lämningar av organismer från länge sedan"), ("mutation", "ny variant i DNA"), ("isolering", "populationer skiljs åt av ett hinder"),
                        ("gemensam förfader", "en art som två nutida arter härstammar från")],
            "Vad betyder {k}?", D),
           ("Belägg för evolution", [("fossil i olika jordlager", "visar hur livet förändrats över tid"), ("liknande skelett i armar och vingar", "visar släktskap"), ("DNA-jämförelser", "visar hur nära arter är släkt"),
                                     ("antibiotikaresistens", "visar urval som pågår i dag"), ("Darwins finkar", "visar anpassning av näbbar till olika föda"), ("rudimentära organ", "rester av organ som inte längre används")],
            "Vad visar {k}?", D),
           ("Exempel", {"exemplen på naturligt urval": ["resistenta bakterier", "insekter som tål gift", "björkmätare som blev mörka i sotiga skogar", "finkar med olika näbbar", "kamouflerade harar", "ogräs som tål ogräsmedel", "råttor som tål råttgift"],
                        "exemplen på avel styrd av människan": ["hundraser", "mjölkkor som ger mycket mjölk", "vete med stora ax", "duvraser", "kålsorter som broccoli och grönkål", "kycklingar som växer snabbt", "hästraser"]})],
          ["Variation finns inom en art.", "Naturligt urval beskrevs av Darwin.", "Fossil visar hur livet förändrats.", "Antibiotikaresistens är ett exempel på naturligt urval.",
           "Människan och schimpansen har en gemensam förfader.", "Isolering kan leda till nya arter.", "Evolution sker över många generationer."],
          [("Människan härstammar från schimpansen.", "Vi har en gemensam förfader."), ("Individer anpassar sig för att de vill.", "Urval verkar på populationer över generationer."),
           ("Hundraser är exempel på naturligt urval.", "Det är avel styrd av människan."), ("Evolution sker på några år för stora djur.", "Det tar oftast mycket lång tid."),
           ("Fossil säger inget om evolution.", "Fossil är viktiga belägg.")],
          "evolution", "living-things-and-ecosystems"),

        H("B", "NM", "biologisk-mangfald-och-ekosystemtjanster", "Biologisk mångfald och ekosystemtjänster", "Mångfald",
          "Biologisk mångfald, ekosystemtjänster och hur människan påverkar ekosystem lokalt och globalt. Hållbar utveckling.",
          "mångfald, ekosystemtjänster, hot mot arter och hur naturen kan skyddas",
          "Naturen ger oss tjänster gratis", "Pollinering, rent vatten och syre är ekosystemtjänster. Mångfald gör ekosystem tåliga.",
          ["Biologisk mångfald betyder variation av gener, arter och ekosystem.",
           "Ekosystemtjänster är det naturen ger oss: pollinering, rent vatten, bördig jord, syre och virke.",
           "Mångfalden hotas av att livsmiljöer försvinner, klimatförändringar, föroreningar och invasiva arter. Naturreservat, nationalparker och hållbart jordbruk skyddar den."],
          [("Varför är bin viktiga för oss?", ["Bin pollinerar blommor.", "Utan pollinering får vi mindre frukt och bär."], "de pollinerar många av våra grödor.")],
          [("Mångfald handlar bara om antalet arter.", "Den gäller också genetisk variation och olika ekosystem."), ("Invasiva arter är alltid ofarliga.", "De kan tränga undan inhemska arter.")],
          [("Vad är rödlistan?", "En lista som visar hur hotade olika arter är."), ("Vad är en invasiv art?", "En främmande art som sprider sig och skadar inhemska arter, till exempel blomsterlupin.")],
          [("Ekosystemtjänster", [("pollinering", "bin och humlor gör att växter får frukt"), ("vattenrening", "våtmarker filtrerar vattnet"), ("koldioxidupptag", "skogar binder kol"),
                                  ("jordbildning", "nedbrytare gör ny mylla"), ("skadedjursbekämpning", "fåglar äter insekter på grödorna"), ("översvämningsskydd", "våtmarker tar upp vatten vid skyfall"),
                                  ("rekreation", "människor mår bra av att vistas i naturen")],
            "Vad innebär ekosystemtjänsten {k}?", D),
           ("Hot och skydd", {"hoten mot mångfalden": ["avverkning av gammal skog", "utdikning av våtmarker", "invasiva arter", "övergödning", "klimatförändringar", "överfiske"],
                              "sätten att skydda mångfalden": ["naturreservat", "nationalparker", "ekologisk odling", "att lämna död ved i skogen", "fiskekvoter", "att anlägga våtmarker"]}),
           ("Ord", [("biologisk mångfald", "variation av gener, arter och ekosystem"), ("rödlistan", "visar hur hotade arter är"), ("invasiv art", "främmande art som sprider sig och gör skada"),
                    ("nyckelart", "art som många andra arter är beroende av"), ("habitat", "en arts livsmiljö"), ("hållbar utveckling", "att möta dagens behov utan att förstöra för framtiden"),
                    ("naturreservat", "skyddat område för natur")],
            "Vad betyder {k}?", D)],
          ["Pollinering är en ekosystemtjänst.", "Våtmarker renar vatten.", "Invasiva arter kan hota inhemska arter.", "Rödlistan visar hotade arter.", "Död ved gynnar många arter.",
           "Mångfald gör ekosystem tåligare.", "Överfiske hotar mångfalden i haven."],
          [("Mångfald gäller bara antal arter.", "Den gäller gener, arter och ekosystem."), ("Invasiva arter är alltid bra.", "De kan skada inhemska arter."),
           ("Död ved i skogen är skadligt för mångfalden.", "Den gynnar många arter."), ("Våtmarker förorenar vattnet.", "De renar vattnet."),
           ("Ekosystemtjänster kostar mycket pengar att få.", "Naturen ger dem gratis.")],
          "biologisk mångfald", "living-things-and-ecosystems"),

        H("F", "FN", "energi-och-energiomvandlingar", "Energi, energiomvandlingar och verkningsgrad", "Energi",
          "Energins flöde och oförstörbarhet, energikvalitet och verkningsgrad. Lägesenergi, rörelseenergi och elektrisk energi.",
          "energiprincipen, verkningsgrad, lägesenergi, rörelseenergi och energikvalitet",
          "Energi kan inte förstöras", "Verkningsgrad = nyttig energi ÷ tillförd energi. Energi omvandlas till sämre kvalitet, ofta värme.",
          ["Energiprincipen: energi kan inte skapas eller förstöras, bara omvandlas. Energi mäts i joule (J).",
           "Verkningsgrad visar hur stor del av den tillförda energin som blir nyttig. En LED-lampa har högre verkningsgrad än en glödlampa.",
           "Lägesenergi är m · g · h och rörelseenergi är m · v² ÷ 2. Energins kvalitet minskar vid varje omvandling: till slut blir den värme som är svår att använda."],
          [("En lampa får 100 J och ger 20 J ljus. Vilken verkningsgrad?", ["20 ÷ 100 = 0,2.", "0,2 = 20 %."], "20 %.")],
          [("Energi förbrukas och försvinner.", "Den omvandlas, ofta till värme."), ("Verkningsgraden kan vara över 100 %.", "Mer energi kan inte komma ut än som tillförs.")],
          [("Vad betyder energikvalitet?", "Hur användbar energin är; el har hög kvalitet, ljummet vatten låg."), ("Vad är effekt?", "Energi per tidsenhet, mäts i watt.")],
          [("Energiformer", [("lägesenergi", "energi hos något som är högt upp"), ("rörelseenergi", "energi hos något som rör sig"), ("kemisk energi", "energi lagrad i bränsle och mat"),
                             ("elektrisk energi", "energi som transporteras med ström"), ("strålningsenergi", "energi i ljus och annan strålning"), ("kärnenergi", "energi i atomkärnor"),
                             ("värmeenergi", "partiklarnas rörelse i ett ämne")],
            "Vad är {k}?", D),
           ("Omvandlingar", [("en elmotor", "elektrisk energi till rörelseenergi"), ("en generator", "rörelseenergi till elektrisk energi"), ("en solcell", "strålningsenergi till elektrisk energi"),
                             ("ett batteri som laddas ur", "kemisk energi till elektrisk energi"), ("en vattenkokare", "elektrisk energi till värmeenergi"), ("ett vattenkraftverk", "lägesenergi till elektrisk energi"),
                             ("en bil som bromsar", "rörelseenergi till värmeenergi"), ("ett kärnkraftverk", "kärnenergi till elektrisk energi")],
            "Vilken omvandling sker i {k}?", "Var sker omvandlingen från {v}?", (), True, "{k}: {v}"),
           ("Verkningsgrad", [("en elmotor", "cirka 90 procent"), ("en LED-lampa", "cirka 40 procent ljus"), ("en glödlampa", "cirka 5 procent ljus"), ("en bensinmotor", "cirka 25 procent"),
                              ("ett vattenkraftverk", "cirka 90 procent"), ("en solcell", "cirka 20 procent"), ("ett kolkraftverk", "cirka 40 procent")],
            "Ungefär vilken verkningsgrad har {k}?", None, ("cirka 150 procent",), True, "{k}: {v}")],
          ["Energi kan inte förstöras.", "Energi mäts i joule.", "En glödlampa har låg verkningsgrad.", "El har hög energikvalitet.", "Lägesenergi är m · g · h.",
           "Verkningsgraden kan aldrig vara över 100 %.", "Effekt mäts i watt."],
          [("Energi kan förstöras.", "Den omvandlas."), ("En glödlampa har högre verkningsgrad än en LED-lampa.", "LED-lampan har högre verkningsgrad."), ("Verkningsgraden kan vara 120 %.", "Den är alltid under 100 %."),
           ("Ljummet vatten har hög energikvalitet.", "Det har låg kvalitet."), ("Rörelseenergi är m · g · h.", "Det är lägesenergi; rörelseenergi är m · v² ÷ 2.")],
          "energi", "energy", calc=f_energy, s4="Räkna med energi"),

        H("F", "FN", "stralning-och-karnenergi", "Strålning och kärnenergi", "Strålning",
          "Partikelstrålning och elektromagnetisk strålning, deras användning och risker. Kärnkraft, fission och fusion. Halveringstid.",
          "joniserande strålning, alfa, beta, gamma, halveringstid, fission och fusion",
          "Halveringstiden är tiden tills hälften är kvar", "Alfa stoppas av papper, beta av aluminium och gamma av tjockt bly.",
          ["Radioaktiva ämnen har instabila atomkärnor som sönderfaller och sänder ut strålning: alfa, beta eller gamma.",
           "Halveringstiden är den tid det tar tills hälften av de radioaktiva kärnorna har sönderfallit.",
           "I ett kärnkraftverk klyvs urankärnor (fission) och energi frigörs. I solen slås vätekärnor ihop (fusion). Joniserande strålning kan skada celler men används också i sjukvården."],
          [("Halveringstiden är 8 dygn. Hur mycket av 80 g finns kvar efter 16 dygn?", ["16 dygn är 2 halveringstider.", "80 → 40 → 20."], "20 g.")],
          [("All strålning är radioaktiv.", "Synligt ljus och radiovågor är inte joniserande."), ("Efter två halveringstider är allt borta.", "Då finns en fjärdedel kvar.")],
          [("Vad är radon?", "En radioaktiv gas från marken som kan samlas i hus."), ("Vad mäter en geigermätare?", "Joniserande strålning.")],
          [("Strålningstyper", [("alfastrålning", "stoppas av ett papper"), ("betastrålning", "stoppas av några millimeter aluminium"), ("gammastrålning", "stoppas bara av tjockt bly eller betong"),
                                ("röntgenstrålning", "används för att se skelettet"), ("UV-strålning", "kan ge solbränna"), ("mikrovågor", "värmer mat"), ("radiovågor", "används för radio och mobiler")],
            "Vad stämmer om {k}?", D),
           ("Joniserande eller inte?", {"den joniserande strålningen": ["alfastrålning", "betastrålning", "gammastrålning", "röntgenstrålning", "strålning från radon", "strålning från uran", "kosmisk strålning"],
                                        "den icke joniserande strålningen": ["synligt ljus", "radiovågor", "mikrovågor", "infraröd strålning", "strålning från en mobiltelefon", "värmestrålning från ett element", "ljus från en LED-lampa"]}),
           ("Kärnfysik", [("fission", "tunga kärnor klyvs"), ("fusion", "lätta kärnor slås ihop"), ("halveringstid", "tid tills hälften av kärnorna sönderfallit"), ("isotop", "samma grundämne, olika antal neutroner"),
                          ("uran", "bränsle i kärnkraftverk"), ("kärnavfall", "måste förvaras säkert i mycket lång tid"), ("sievert", "enhet för stråldos")],
            "Vad betyder {k}?", D)],
          ["Alfastrålning stoppas av papper.", "I solen sker fusion.", "I kärnkraftverk sker fission.", "Radon är en radioaktiv gas.", "Efter en halveringstid är hälften kvar.",
           "Gammastrålning är svår att stoppa.", "Synligt ljus är inte joniserande."],
          [("I solen sker fission.", "I solen sker fusion."), ("Gammastrålning stoppas av papper.", "Det gör alfastrålning."), ("Efter två halveringstider är allt borta.", "En fjärdedel finns kvar."),
           ("Radiovågor är joniserande.", "De är inte joniserande."), ("Kärnavfall är ofarligt efter några dagar.", "Det måste förvaras i mycket lång tid.")],
          "strålning", "energy", calc=f_half, s4="Räkna med halveringstid"),

        H("F", "FN", "universum", "Universums uppkomst och utveckling", "Universum",
          "Universums uppkomst, uppbyggnad och utveckling, och människans sökande efter planeter och liv i universum.",
          "big bang, galaxer, stjärnors liv, ljusår och exoplaneter",
          "Universum är ungefär 13,8 miljarder år", "Det började med big bang. Stjärnor bildas i gasmoln och dör som vita dvärgar, neutronstjärnor eller svarta hål.",
          ["Universum började med big bang för ungefär 13,8 miljarder år sedan och har expanderat sedan dess.",
           "Stjärnor bildas när gasmoln dras ihop av gravitationen. I stjärnorna slås väte samman till helium. Tunga stjärnor slutar som supernova, neutronstjärna eller svart hål.",
           "Vår galax heter Vintergatan och innehåller hundratals miljarder stjärnor. Planeter runt andra stjärnor kallas exoplaneter. Avstånd mäts ofta i ljusår."],
          [("Hur lång tid tar ljuset från solen till jorden?", ["Avståndet är 150 miljoner km.", "Ljuset går 300 000 km/s."], "cirka 8 minuter.")],
          [("Ett ljusår är en tidsenhet.", "Ett ljusår är en sträcka: hur långt ljuset går på ett år."), ("Big bang var en explosion i ett tomt rum.", "Det var början på rummet självt, som sedan expanderat.")],
          [("Vad är ett svart hål?", "Ett område där gravitationen är så stark att inte ens ljus kommer ut."), ("Har man hittat liv på andra planeter?", "Nej, men tusentals exoplaneter har upptäckts.")],
          [("Himlakroppar", [("en stjärna", "en het boll av gas som lyser själv"), ("en planet", "går runt en stjärna och lyser inte själv"), ("en galax", "miljarder stjärnor som hålls ihop av gravitationen"),
                             ("en exoplanet", "planet runt en annan stjärna än solen"), ("en komet", "is och damm med en lång svans nära solen"), ("ett svart hål", "så stark gravitation att ljuset inte kommer ut"),
                             ("en nebulosa", "moln av gas och stoft där stjärnor kan födas"), ("en vit dvärg", "rest av en stjärna som solen")],
            "Vad är {k}?", D),
           ("Mått och tal", [("universums ålder", "cirka 13,8 miljarder år"), ("jordens ålder", "cirka 4,6 miljarder år"), ("ljusets hastighet", "300 000 km/s"),
                             ("avståndet jorden–solen", "cirka 150 miljoner km"), ("tiden för solljuset till jorden", "cirka 8 minuter"), ("Vintergatans diameter", "cirka 100 000 ljusår")],
            "Ungefär hur stor är {k}?", "Vad är ungefär {v}?", (), True, "{k}: {v}"),
           ("Stjärnans liv", [("gasmoln", "här börjar en stjärna att bildas"), ("huvudserien", "stjärnan omvandlar väte till helium"), ("röd jätte", "stjärnan sväller när vätet tar slut"),
                              ("supernova", "en tung stjärna exploderar"), ("neutronstjärna", "mycket kompakt rest efter en supernova"), ("vit dvärg", "solens slutstadium")],
            "Vad händer i stadiet {k}?", D)],
          ["Universum är cirka 13,8 miljarder år gammalt.", "Ett ljusår är en sträcka.", "Solljuset når jorden på cirka 8 minuter.", "Vintergatan är en galax.",
           "I stjärnor slås väte ihop till helium.", "Exoplaneter går runt andra stjärnor.", "Tunga stjärnor kan bli svarta hål."],
          [("Ett ljusår är en tidsenhet.", "Det är en sträcka."), ("Universum är 6 000 år gammalt.", "Det är cirka 13,8 miljarder år."), ("Solen kommer att bli ett svart hål.", "Solen blir en vit dvärg."),
           ("Solljuset når jorden på en sekund.", "Det tar cirka 8 minuter."), ("Man har hittat liv på Mars.", "Inget liv har hittats utanför jorden.")],
          "universum", "earth-and-space"),

        H("F", "FN", "vaxthuseffekten-och-klimatet", "Växthuseffekten och klimatet", "Klimatet",
          "Förklaringsmodeller för jordens strålningsbalans, växthuseffekten och klimatförändringar. Hur energiförsörjning påverkar klimatet.",
          "strålningsbalans, växthusgaser, förstärkt växthuseffekt och åtgärder",
          "Växthusgaser håller kvar värmen", "Utan växthuseffekt vore jorden cirka −18 °C. Mer koldioxid förstärker effekten.",
          ["Solens strålning värmer jorden. Jorden strålar ut värme som infraröd strålning. Balansen mellan in- och utstrålning avgör temperaturen.",
           "Växthusgaser, som vattenånga, koldioxid och metan, tar upp en del av värmestrålningen och håller kvar värmen. Utan dem skulle medeltemperaturen vara cirka −18 °C.",
           "När vi bränner fossila bränslen ökar koldioxidhalten. Då förstärks växthuseffekten och klimatet blir varmare, med smältande isar och stigande hav."],
          [("Varför kallas koldioxid en växthusgas?", ["Den släpper igenom solljus.", "Den tar upp värmestrålning från jorden."], "den håller kvar värmestrålning i atmosfären.")],
          [("Växthuseffekten är bara dålig.", "En naturlig växthuseffekt gör jorden beboelig; det är förstärkningen som är problemet."),
           ("Ozonhålet är orsaken till global uppvärmning.", "Det är två olika problem; uppvärmningen beror främst på växthusgaser.")],
          [("Vad är skillnaden på väder och klimat?", "Väder är nu, klimat är genomsnittet under minst 30 år."), ("Varför höjs havsnivån?", "Isar på land smälter och vattnet utvidgar sig när det värms.")],
          [("Växthusgaser", [("koldioxid", "från förbränning av fossila bränslen"), ("metan", "från kor, risodlingar och soptippar"), ("lustgas", "från gödsling i jordbruket"),
                             ("vattenånga", "den vanligaste växthusgasen"), ("freoner", "både växthusgas och skadar ozonlagret")],
            "Varifrån kommer {k} eller vad är typiskt?", D),
           ("Minska eller öka utsläppen?", {"det som minskar utsläppen": ["att åka tåg i stället för flyg", "vindkraft", "att äta mer vegetariskt", "att isolera huset", "att cykla", "solceller"],
                                           "det som ökar utsläppen": ["kolkraft", "att köra bensinbil", "att flyga", "att elda olja", "avskogning", "att slänga mat"]}),
           ("Följder", [("smältande inlandsis", "havsnivån stiger"), ("varmare hav", "korallrev bleks"), ("fler värmeböljor", "risk för torka och bränder"),
                        ("mer koldioxid i havet", "havet blir surare"), ("tinande permafrost", "metan frigörs"), ("kraftigare skyfall", "fler översvämningar")],
            "Vilken följd har {k}?", D)],
          ["Växthusgaser håller kvar värmen.", "Utan växthuseffekt vore jorden cirka −18 °C.", "Förbränning av fossila bränslen ökar koldioxiden.", "Metan är en växthusgas.",
           "Havet blir surare av mer koldioxid.", "Klimat är vädret under lång tid.", "Smältande isar på land höjer havsnivån."],
          [("Utan växthuseffekt vore jorden varmare.", "Den vore cirka −18 °C."), ("Ozonhålet orsakar global uppvärmning.", "Det är växthusgaserna."), ("Kolkraft minskar utsläppen.", "Kolkraft ökar dem."),
           ("Väder och klimat är samma sak.", "Klimat är genomsnittet under lång tid."), ("Syre är en viktig växthusgas.", "Syre är ingen växthusgas.")],
          "klimatet", "earths-systems"),

        H("K", "KN", "kolforeningar-och-organisk-kemi", "Kolföreningar och organisk kemi", "Organisk kemi",
          "Kolatomens egenskaper och kolföreningar: kolväten, alkoholer, karboxylsyror och estrar. Kolets kretslopp.",
          "kolväten, alkaner, alkener, alkoholer, karboxylsyror och estrar",
          "Kol kan bilda långa kedjor", "Kolväten innehåller bara kol och väte. Alkoholer har OH, syror har COOH.",
          ["Kol kan binda till fyra andra atomer och bilda kedjor och ringar. Därför finns miljontals kolföreningar.",
           "Kolväten består bara av kol och väte. Alkaner har bara enkelbindningar, till exempel metan och propan. Alkener har en dubbelbindning, till exempel eten.",
           "Alkoholer har en OH-grupp, till exempel etanol. Karboxylsyror har en COOH-grupp, som ättiksyra. En alkohol och en syra kan bilda en ester, som ofta doftar gott."],
          [("Vad heter alkanen med tre kolatomer?", ["Met-, et-, prop-, but-.", "Tre kolatomer ger prop-."], "propan.")],
          [("Alla kolföreningar kommer från levande organismer.", "Många tillverkas i fabriker, som plaster."), ("Etanol och metanol är lika ofarliga.", "Metanol är mycket giftig.")],
          [("Vad är en ester?", "En förening av en alkohol och en karboxylsyra, ofta med fruktig doft."), ("Varför heter det organisk kemi?", "Man trodde förr att ämnena bara kunde bildas av levande organismer.")],
          [("Namn", [("metan", "CH₄"), ("etan", "C₂H₆"), ("propan", "C₃H₈"), ("butan", "C₄H₁₀"), ("eten", "C₂H₄"), ("etanol", "C₂H₅OH"), ("metanol", "CH₃OH"), ("ättiksyra", "CH₃COOH")],
            "Vilken formel har {k}?", "Vad heter ämnet {v}?", (), True, "{k}: {v}"),
           ("Grupper", {"kolvätena": ["metan", "propan", "butan", "eten", "oktan", "etyn"],
                        "alkoholerna": ["etanol", "metanol", "glycerol", "propanol", "etandiol", "butanol"],
                        "karboxylsyrorna": ["ättiksyra", "myrsyra", "citronsyra", "mjölksyra", "smörsyra", "propansyra"]}),
           ("Användning", [("metan", "huvuddel i biogas och naturgas"), ("propan", "gasol till grillen"), ("etanol", "finns i sprit och handsprit"), ("eten", "råvara till plasten polyeten"),
                           ("ättiksyra", "gör ättika sur"), ("glycerol", "finns i hudkräm"), ("estrar", "ger dofter och smaker"), ("myrsyra", "finns i myrbett")],
            "Vad stämmer om {k}?", D)],
          ["Kol kan binda till fyra atomer.", "Metan är ett kolväte.", "Etanol är en alkohol.", "Ättiksyra är en karboxylsyra.", "En ester bildas av en alkohol och en syra.",
           "Eten har en dubbelbindning.", "Metanol är giftig."],
          [("Kol kan binda till två atomer.", "Kol binder till fyra."), ("Etanol är ett kolväte.", "Etanol är en alkohol."), ("Alkaner har dubbelbindningar.", "Alkaner har bara enkelbindningar."),
           ("Metanol är ofarligt att dricka.", "Metanol är mycket giftig."), ("En ester bildas av två kolväten.", "En ester bildas av en alkohol och en syra.")],
          "kolföreningar", "matter"),

        H("K", "KN", "branslen-och-energi", "Bränslen, förbränning och energi", "Bränslen",
          "Fossila och förnybara bränslen, förbränning och hur energiförsörjning påverkar klimat och miljö.",
          "fossila bränslen, biobränslen, förbränning, koldioxid och kolets kretslopp",
          "Fossilt kol ökar koldioxiden i luften", "Biobränslen ingår i det snabba kolkretsloppet. Fossila bränslen tillför kol som legat lagrat i miljoner år.",
          ["Fossila bränslen, som olja, kol och naturgas, bildades av växter och djur för miljontals år sedan.",
           "Vid fullständig förbränning bildas koldioxid och vatten. Vid ofullständig förbränning kan giftig kolmonoxid och sot bildas.",
           "Biobränslen, som ved, biogas och etanol, kommer från växter som nyligen tagit upp koldioxid. Därför ökar de inte koldioxiden i atmosfären på lång sikt på samma sätt som fossila bränslen."],
          [("Vad bildas när metan brinner fullständigt?", ["CH₄ + 2 O₂ → CO₂ + 2 H₂O.", "Kol blir koldioxid och väte blir vatten."], "koldioxid och vatten.")],
          [("Biobränslen ger ingen koldioxid när de brinner.", "De ger koldioxid, men den har nyligen tagits upp av växterna."),
           ("Kolmonoxid och koldioxid är samma gas.", "Kolmonoxid (CO) är mycket giftig och bildas vid syrebrist.")],
          [("Vad är biogas?", "Metan som bildas när bakterier bryter ner matavfall och gödsel utan syre."), ("Varför är vätgas intressant som bränsle?", "När vätgas brinner bildas bara vatten.")],
          [("Fossilt eller förnybart?", {"de fossila bränslena": ["råolja", "stenkol", "naturgas", "bensin", "diesel från olja", "gasol"],
                                         "de förnybara bränslena": ["ved", "biogas", "pellets", "etanol från sockerrör", "HVO av slaktavfall", "flis från skogsrester"]}),
           ("Förbränning", [("fullständig förbränning", "kol blir koldioxid och väte blir vatten"), ("ofullständig förbränning", "kan ge kolmonoxid och sot"), ("kolmonoxid", "giftig gas som bildas vid syrebrist"),
                            ("katalysator i bilen", "omvandlar avgaser till mindre farliga ämnen"), ("syre", "behövs för förbränning"), ("kväveoxider", "bildas vid hög temperatur i motorer")],
            "Vad stämmer om {k}?", D),
           ("Bränslen", [("bensin", "framställs ur råolja"), ("biogas", "bildas av matavfall och gödsel"), ("naturgas", "fossil gas som mest är metan"), ("vätgas", "ger bara vatten när den brinner"),
                         ("pellets", "pressat sågspån"), ("etanol", "kan jäsas fram ur socker"), ("stenkol", "fossilt kol från gamla skogar")],
            "Vad stämmer om {k}?", D)],
          ["Fossila bränslen bildades för miljontals år sedan.", "Fullständig förbränning ger koldioxid och vatten.", "Kolmonoxid är giftig.", "Biogas kan göras av matavfall.",
           "Vätgas ger vatten när den brinner.", "Pellets är ett förnybart bränsle.", "Fossila bränslen ökar koldioxiden i atmosfären."],
          [("Biogas är ett fossilt bränsle.", "Biogas är förnybart."), ("Fullständig förbränning ger kolmonoxid.", "Den ger koldioxid och vatten."), ("Vätgas ger koldioxid när den brinner.", "Den ger bara vatten."),
           ("Kolmonoxid är ofarlig.", "Kolmonoxid är mycket giftig."), ("Råolja bildades för några hundra år sedan.", "Den bildades för miljontals år sedan.")],
          "bränslen", "energy"),

        H("K", "KN", "plaster-och-material", "Plaster och material", "Plaster",
          "Material och deras egenskaper och användning: plaster, polymerer, metaller och keramer. Materialens kretslopp och miljöpåverkan.",
          "polymerer, olika plaster, nedbrytbarhet, mikroplaster och återvinning",
          "Plaster är långa molekylkedjor", "Plaster är polymerer av små monomerer. De flesta görs av olja och bryts ner mycket långsamt.",
          ["En polymer är en lång molekyl av många små enheter, monomerer. Plaster är polymerer, till exempel polyeten av eten.",
           "Termoplaster mjuknar när de värms och kan formas om. Härdplaster tål värme och går inte att smälta om.",
           "De flesta plaster görs av olja och bryts ner mycket långsamt i naturen. Små bitar kallas mikroplaster. Bioplaster görs av växtråvara."],
          [("Varför kan en PET-flaska bli en ny flaska?", ["PET är en termoplast.", "Den kan smältas och formas igen."], "den är en termoplast som kan smältas om.")],
          [("All plast bryts ner snabbt i naturen.", "Vanlig plast kan finnas kvar i hundratals år."), ("Bioplast bryts alltid ner i komposten hemma.", "Många bioplaster bryts bara ner i industriell kompost.")],
          [("Vad är mikroplaster?", "Plastbitar mindre än 5 mm, till exempel från slitage av däck och tvätt av syntetkläder."), ("Vad betyder siffran i triangeln på plast?", "Den visar vilken plastsort det är, för att underlätta återvinning.")],
          [("Plastsorter", [("polyeten (PE)", "plastpåsar och plastfolie"), ("polypropen (PP)", "matlådor och kapsyler"), ("PET", "läskflaskor"), ("PVC", "rör och golvmattor"),
                            ("polystyren (PS)", "frigolit och engångsmuggar"), ("nylon", "fiskelinor och strumpbyxor"), ("polyester", "fleecetröjor")],
            "Vad används {k} ofta till?", "Vilken plast används ofta till {v}?", (), True, "{k}: {v}"),
           ("Termoplast eller härdplast?", {"termoplasterna": ["polyeten", "PET", "polypropen", "PVC", "polystyren", "nylon"],
                                            "härdplasterna": ["bakelit", "epoxi", "melamin", "polyester i glasfiberbåtar", "härdad polyuretan", "fenolplast"]}),
           ("Material", [("polymer", "lång molekyl av många monomerer"), ("monomer", "liten byggsten i en polymer"), ("mikroplast", "plastbit mindre än 5 mm"), ("bioplast", "plast av växtråvara"),
                         ("keram", "hårt material av lera eller porslin"), ("komposit", "material av flera material, som glasfiber"), ("legering", "metall blandad med andra ämnen")],
            "Vad är {k}?", D)],
          ["Plaster är polymerer.", "Polyeten görs av eten.", "Termoplaster kan smältas om.", "Bakelit är en härdplast.", "Mikroplaster är mindre än 5 mm.", "De flesta plaster görs av olja.",
           "PET används i läskflaskor."],
          [("All plast bryts ner på några veckor.", "Vanlig plast bryts ner mycket långsamt."), ("Härdplaster kan smältas om.", "Termoplaster kan smältas om."), ("Plaster görs av sand.", "De flesta görs av olja."),
           ("Mikroplaster är större än 5 cm.", "De är mindre än 5 mm."), ("PET är en härdplast.", "PET är en termoplast.")],
          "plaster och material", "matter"),
    ]
