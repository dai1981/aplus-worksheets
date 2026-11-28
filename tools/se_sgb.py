# -*- coding: utf-8 -*-
"""Sverige / gymnasiet: Biologi nivå 1 och nivå 2（Gy25, ämnesplanen i biologi, BIOG）"""
from se_sci import H, it, nq, num

D = "Vad passar in på beskrivningen: {v}?"


def f_eco(R):
    k = R.choice(["led", "eff", "tillv", "hw", "fang"])
    if k == "led":
        e, n = R.choice([(10000, 2), (50000, 3), (20000, 2), (8000, 1), (100000, 3), (30000, 2)])
        ans = e * 0.1 ** n
        return nq("Producenterna binder %s kJ. Om 10 procent förs vidare i varje led, hur mycket energi når led %d ovanför producenterna?" % (num(e), n), ans,
                  [e * 0.1, e * 0.9 ** n, e / n, ans * 10 if n > 1 else e * 0.01], "kJ", "%s · 0,1%s = %s kJ." % (num(e), "" if n == 1 else ("²" if n == 2 else "³"), num(ans)))
    if k == "eff":
        a, b = R.choice([(2000, 150), (5000, 400), (800, 60), (12000, 1500), (3000, 210), (1600, 200)])
        return nq("En hare äter växter med %s kJ och bygger in %s kJ i sin kropp. Hur många procent av energin förs vidare?" % (num(a), num(b)), 100 * b / a, [b / a, a / b, 100 - 100 * b / a, b], "%",
                  "%s ÷ %s = %s, alltså %s %%." % (num(b), num(a), num(b / a), num(100 * b / a)))
    if k == "tillv":
        n0, g, t = R.choice([(100, 2, 3), (50, 2, 4), (1000, 2, 2), (20, 3, 2), (500, 2, 5), (10, 2, 6)])
        ans = n0 * g ** t
        return nq("En bakteriepopulation på %s celler %s varje timme. Hur många celler finns det efter %d timmar?" % (num(n0), "fördubblas" if g == 2 else "tredubblas", t), ans,
                  [n0 * g * t, n0 + g * t, n0 * g ** (t - 1), ans * g], "celler", "%s · %d%s = %s celler." % (num(n0), g, {2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶"}[t], num(ans)))
    if k == "fang":
        m1, m2, r = R.choice([(40, 50, 10), (60, 30, 6), (100, 80, 20), (25, 40, 5), (80, 60, 12), (50, 50, 5)])
        ans = m1 * m2 / r
        return nq("Man fångar och märker %d sorkar. Senare fångas %d sorkar, varav %d är märkta. Uppskatta populationens storlek." % (m1, m2, r), ans, [m1 + m2, m1 * m2, m1 + m2 - r, m2 * r / m1], "sorkar",
                  "N = (märkta första gången · fångade andra gången) ÷ återfångade märkta = %d · %d ÷ %d = %s." % (m1, m2, r, num(ans)))
    q = R.choice([0.1, 0.2, 0.3, 0.4, 0.5])
    return nq("I en population har det recessiva anlaget frekvensen q = %s. Hur stor andel av individerna är homozygot recessiva (q²)?" % num(q), q * q * 100, [q * 100, 2 * q * 100, (1 - q) ** 2 * 100, 2 * q * (1 - q) * 100], "%",
              "q² = %s² = %s, alltså %s %%." % (num(q), num(q * q), num(q * q * 100)))


def f_dna(R):
    k = R.choice(["komp", "mrna", "kodon", "procent", "kromo"])
    seqs = ["ATGCCA", "TTAGGC", "GCATAC", "CCGTAA", "ATTGCG", "TACGGT", "GGATCC", "CATTAG"]
    s = R.choice(seqs)
    if k == "komp":
        c = s.translate(str.maketrans("ATCG", "TAGC"))
        w = {s, s[::-1], s.translate(str.maketrans("ATCG", "UAGC"))}
        w.discard(c)
        w = sorted(w)
        while len(w) < 3:
            w.append(c[::-1])
        return it("Vilken DNA-sekvens är komplementär till %s?" % s, c, w[:3], "A paras med T och C med G: %s → %s." % (s, c))
    if k == "mrna":
        c = s.translate(str.maketrans("ATCG", "UAGC"))
        w = sorted({s.translate(str.maketrans("ATCG", "TAGC")), s.replace("T", "U"), c[::-1]} - {c})
        return it("DNA-mallsträngen är %s. Vilket mRNA bildas vid transkriptionen?" % s, c, w[:3], "I RNA paras A med U, T med A, C med G och G med C: %s." % c) if len(w) >= 3 else None
    if k == "kodon":
        n = R.choice([9, 12, 15, 30, 300, 900, 450])
        return nq("En mRNA-sekvens har %s baser som alla kodar för aminosyror. Hur många aminosyror kodar den för?" % num(n), n / 3, [n, n * 3, n / 2, n / 3 + 1], "aminosyror",
                  "Tre baser är ett kodon: %s ÷ 3 = %s." % (num(n), num(n / 3)))
    if k == "procent":
        a = R.choice([20, 30, 15, 25, 35, 10])
        return nq("I ett DNA-prov är %d %% av baserna adenin (A). Hur många procent är guanin (G)?" % a, 50 - a, [a, 100 - a, 100 - 2 * a if 100 - 2 * a != 50 - a else 45, 2 * a], "%",
                  "A = T = %d %%. G + C = %d %%, så G = %d %%." % (a, 100 - 2 * a, 50 - a))
    c = R.choice([("en kroppscell före mitos", 46), ("varje dottercell efter mitos", 46), ("varje cell efter meios", 23), ("en spermie", 23), ("en zygot", 46), ("en cell med trisomi 21", 47)])
    return nq("Hur många kromosomer finns i %s hos människan?" % c[0], c[1], [92, 23 if c[1] != 23 else 46, 48, 24], "kromosomer",
              "Kroppsceller har 46 kromosomer, könsceller 23. Trisomi 21 innebär en extra kromosom 21.")


def f_cell(R):
    k = R.choice(["atp", "foto", "osmos", "forst"])
    if k == "atp":
        n = R.choice([1, 2, 3, 4, 5, 6, 10])
        return nq("Cellandningen ger ungefär 30 ATP per glukosmolekyl. Hur många ATP fås ur %d glukosmolekyler?" % n, 30 * n, [30, 30 + n, 2 * n, 36 * n * 2], "ATP", "%d · 30 = %d ATP." % (n, 30 * n))
    if k == "foto":
        n = R.choice([6, 12, 18, 24, 30, 60])
        return nq("I fotosyntesen behövs 6 CO₂ för en glukosmolekyl. Hur många glukosmolekyler kan bildas av %d CO₂?" % n, n / 6, [n * 6, n, n / 3, n / 12], "glukos",
                  "6 CO₂ ger 1 C₆H₁₂O₆: %d ÷ 6 = %s." % (n, num(n / 6)))
    if k == "osmos":
        sit = R.choice([("en röd blodkropp i destillerat vatten", "vatten går in och cellen kan spricka"), ("en röd blodkropp i starkt saltvatten", "vatten går ut och cellen skrynklas"),
                        ("en växtcell i destillerat vatten", "vatten går in och cellen blir spänd"), ("en växtcell i starkt saltvatten", "vatten går ut och cellmembranet släpper från cellväggen"),
                        ("en cell i en lösning med samma koncentration", "lika mycket vatten går in som ut")])
        w = [x for x in ["vatten går in och cellen kan spricka", "vatten går ut och cellen skrynklas", "vatten går in och cellen blir spänd",
                         "vatten går ut och cellmembranet släpper från cellväggen", "lika mycket vatten går in som ut"] if x != sit[1]]
        return it("Vad händer med %s?" % sit[0], sit[1], R.sample(w, 3), "Osmos: vatten går mot den högre koncentrationen av lösta ämnen. %s: %s." % (sit[0][0].upper() + sit[0][1:], sit[1]))
    o, b = R.choice([(10, 40), (10, 100), (15, 40), (5, 10), (10, 10), (15, 100), (20, 40)])
    return nq("Okularet förstorar %d gånger och objektivet %d gånger. Hur många gånger förstoras bilden?" % (o, b), o * b, [o + b, b, b / o, o * b * 10], "gånger", "%d · %d = %s." % (o, b, num(o * b)))


def f_body(R):
    k = R.choice(["puls", "bmi", "blod", "andn"])
    if k == "puls":
        s, t = R.choice([(18, 15), (20, 15), (12, 10), (35, 30), (25, 20), (15, 10), (22, 15)])
        return nq("Du räknar %d slag på %d sekunder. Vilken är pulsen i slag per minut?" % (s, t), s * 60 / t, [s * t, s, s * t / 60, s * 2], "slag/min",
                  "%d · (60 ÷ %d) = %s slag per minut." % (s, t, num(s * 60 / t)))
    if k == "blod":
        sv, f = R.choice([(70, 70), (80, 60), (60, 80), (100, 120), (90, 150), (75, 72)])
        return nq("Hjärtat pumpar %d ml per slag och slår %d gånger per minut. Hur många liter pumpas per minut?" % (sv, f), sv * f / 1000, [sv * f, sv + f, sv * f / 100, sv / f], "liter",
                  "%d · %d = %s ml = %s liter." % (sv, f, num(sv * f), num(sv * f / 1000)))
    if k == "andn":
        v, f = R.choice([(0.5, 12), (0.5, 16), (1, 20), (2, 40), (0.6, 15), (3, 30)])
        return nq("Varje andetag är %s liter och du andas %d gånger per minut. Hur många liter luft andas du per minut?" % (num(v), f), v * f, [v + f, f / v, v * f * 60, v], "liter",
                  "%s · %d = %s liter per minut." % (num(v), f, num(v * f)))
    m, h = R.choice([(60, 1.6), (70, 1.75), (80, 1.8), (50, 1.6), (90, 1.9), (65, 1.7)])
    return nq("Beräkna BMI för en person som väger %d kg och är %s m lång (BMI = vikt ÷ längd²)." % (m, num(h)), m / h ** 2, [m / h, m * h * h, m / (2 * h), m / h ** 2 * 2], "kg/m²",
              "%d ÷ %s² = %d ÷ %s = %s." % (m, num(h), m, num(h * h), num(m / h ** 2)))


def UNITS(grade):
    if grade == "biologi-1":
        return [
            H("B", "EE", "ekosystemens-struktur-och-barkraft", "Ekosystemens struktur, dynamik och bärkraft", "Ekosystem",
              "Ekosystemens struktur och dynamik, energiflöden, kretslopp och populationers tillväxt. Ekosystemens bärkraft och hur den påverkas.",
              "energiflöde, kretslopp, populationstillväxt, bärkraft och fältmetoder",
              "Bärkraften begränsar populationen", "Populationer växer tills resurserna tar slut. Energi flödar, materia cirkulerar.",
              ["Energin flödar genom ekosystemet från solen via producenter och konsumenter och lämnar systemet som värme. Ungefär 10 procent förs vidare per trofinivå.",
               "Materia cirkulerar. Kol, kväve och fosfor går runt mellan organismer, mark, vatten och luft. Kvävefixerande bakterier gör luftens kväve tillgängligt för växter.",
               "En population kan växa exponentiellt tills den når bärkraften, den största population som miljön kan försörja. Begränsande faktorer är föda, plats, predation och sjukdomar."],
              [("80 sorkar märks. Senare fångas 50, varav 10 märkta. Hur stor är populationen?", ["N = 80 · 50 ÷ 10.", "4 000 ÷ 10 = 400."], "cirka 400 sorkar.")],
              [("Energin återanvänds i ekosystemet.", "Energin lämnar systemet som värme; det är materian som återanvänds."), ("Populationer växer obegränsat.", "Bärkraften sätter en gräns.")],
              [("Vad är en begränsande faktor?", "En faktor som hindrar tillväxt, till exempel brist på kväve eller ljus."), ("Vad är succession?", "Att ett ekosystem förändras stegvis över tid, från kal mark till skog.")],
              [("Kretslopp", [("kvävefixering", "bakterier binder luftens kväve"), ("nitrifikation", "ammonium omvandlas till nitrat"), ("denitrifikation", "nitrat blir kvävgas igen"),
                              ("fotosyntes", "koldioxid binds i organiskt material"), ("cellandning", "kol släpps ut som koldioxid"), ("vittring", "fosfor frigörs ur berggrunden"),
                              ("nedbrytning", "döda organismer blir näringsämnen")],
                "Vad innebär {k}?", D),
               ("Begrepp", [("bärkraft", "största population som miljön kan försörja"), ("trofinivå", "ett steg i näringskedjan"), ("succession", "ekosystemet förändras stegvis över tid"),
                            ("nisch", "artens roll och krav i ekosystemet"), ("biotiska faktorer", "levande faktorer som konkurrens och predation"), ("abiotiska faktorer", "icke levande faktorer som ljus och temperatur"),
                            ("exponentiell tillväxt", "populationen ökar med samma faktor per tidsenhet"), ("biomassa", "massan av levande organismer")],
                "Vad betyder {k}?", D),
               ("Biotiska eller abiotiska?", {"de biotiska faktorerna": ["konkurrens om föda", "predation", "parasiter", "sjukdomar", "pollinatörer", "betande djur"],
                                              "de abiotiska faktorerna": ["temperatur", "ljus", "pH i marken", "nederbörd", "vind", "salthalt"]})],
              ["Energin lämnar ekosystemet som värme.", "Kvävefixerande bakterier binder luftens kväve.", "Bärkraften begränsar populationens storlek.", "Ungefär 10 procent av energin förs vidare per trofinivå.",
               "Temperatur är en abiotisk faktor.", "Succession är en stegvis förändring av ekosystemet.", "Fosfor frigörs genom vittring."],
              [("Energin cirkulerar i ekosystemet.", "Energin flödar igenom; materian cirkulerar."), ("Predation är en abiotisk faktor.", "Den är biotisk."),
               ("Denitrifikation binder kväve i marken.", "Den gör om nitrat till kvävgas."), ("Populationer växer alltid exponentiellt.", "Tillväxten bromsas vid bärkraften."),
               ("90 procent av energin förs vidare per trofinivå.", "Cirka 10 procent förs vidare.")],
              "ekosystem", "living-things-and-ecosystems", calc=f_eco, s4="Räkna med populationer och energi"),

            H("B", "EE", "mangfald-och-hallbarhet", "Biologisk mångfald, ekosystemtjänster och hållbarhet", "Mångfald",
              "Biologisk mångfald på gen-, art- och ekosystemnivå, ekosystemtjänster och hur människan kan bevara mångfalden för en hållbar utveckling.",
              "genetisk mångfald, artmångfald, ekosystemtjänster, hotade arter och naturvård",
              "Mångfald ger motståndskraft", "Ekosystem med många arter klarar störningar bättre. Ekosystemtjänster bygger på mångfald.",
              ["Biologisk mångfald finns på tre nivåer: genetisk variation inom arter, variation mellan arter och variation av ekosystem.",
               "Ekosystemtjänster delas in i försörjande (mat, virke), reglerande (pollinering, vattenrening), kulturella (friluftsliv) och stödjande (jordbildning, fotosyntes).",
               "Hot mot mångfalden är förändrad markanvändning, överutnyttjande, klimatförändring, föroreningar och invasiva arter. Naturvård, skyddade områden och hållbart brukande motverkar hoten."],
              [("Vilken typ av ekosystemtjänst är pollinering?", ["Pollinering reglerar hur växter förökar sig.", "Den räknas som reglerande."], "en reglerande ekosystemtjänst.")],
              [("Genetisk mångfald spelar ingen roll om arten finns kvar.", "Låg genetisk variation gör arten sårbar för sjukdomar och förändringar."),
               ("Fler arter gör alltid ekosystemet sämre.", "Större mångfald ger oftast mer stabila ekosystem.")],
              [("Vad är en nyckelart?", "En art som har mycket stor betydelse för ekosystemet, som bävern."), ("Vad är en rödlistad art?", "En art som bedömts vara hotad eller nära hotad.")],
              [("Typer av ekosystemtjänster", [("matproduktion", "försörjande"), ("virke från skogen", "försörjande"), ("dricksvatten", "försörjande"), ("pollinering", "reglerande"),
                                               ("vattenrening i våtmarker", "reglerande"), ("klimatreglering genom kolinlagring", "reglerande"), ("friluftsliv", "kulturell"), ("naturupplevelser", "kulturell"),
                                               ("jordbildning", "stödjande"), ("fotosyntes", "stödjande")],
                "Vilken typ av ekosystemtjänst är {k}?", "Vilken ekosystemtjänst är {v}?", (), True, "{k}: {v}"),
               ("Hot och åtgärder", {"hoten mot mångfalden": ["kalhyggen i gammal skog", "utdikning av myrar", "överfiske", "invasiva arter", "övergödning", "igenväxning av ängar"],
                                     "åtgärderna för mångfalden": ["naturreservat", "hänsynsytor vid avverkning", "återvätning av myrar", "fiskekvoter", "slåtter av ängar", "viltpassager"]}),
               ("Begrepp", [("genetisk mångfald", "variation av gener inom en art"), ("artmångfald", "antalet arter i ett område"), ("ekosystemmångfald", "variation av olika naturtyper"),
                            ("nyckelart", "art med mycket stor betydelse för ekosystemet"), ("invasiv art", "främmande art som skadar inhemsk natur"), ("fragmentering", "livsmiljöer splittras i små delar"),
                            ("resiliens", "ekosystemets förmåga att återhämta sig")],
                "Vad betyder {k}?", D)],
              ["Biologisk mångfald finns på gen-, art- och ekosystemnivå.", "Pollinering är en reglerande ekosystemtjänst.", "Fragmentering hotar många arter.", "Bävern är en nyckelart.",
               "Låg genetisk variation gör arter sårbara.", "Igenväxning hotar ängarnas mångfald.", "Resiliens är förmågan att återhämta sig."],
              [("Mångfald gäller bara antalet arter.", "Den gäller gener, arter och ekosystem."), ("Friluftsliv är en försörjande ekosystemtjänst.", "Det är kulturell."),
               ("Invasiva arter ökar alltid mångfalden.", "De kan tränga undan inhemska arter."), ("Igenväxning gynnar alla ängsarter.", "Många ängsarter missgynnas."),
               ("Genetisk variation saknar betydelse.", "Den gör arter tåliga mot förändringar.")],
              "biologisk mångfald", "living-things-and-ecosystems"),

            H("B", "EE", "evolution-och-livets-uppkomst", "Evolution och livets uppkomst", "Evolution",
              "Naturvetenskapliga modeller för livets uppkomst och evolutionens mekanismer: mutationer, naturligt urval, genetisk drift och artbildning.",
              "livets uppkomst, naturligt urval, genetisk drift, artbildning och fylogeni",
              "Evolution är förändring i genfrekvenser", "Mutationer ger variation, urval och drift ändrar frekvenserna, isolering ger nya arter.",
              ["Livet uppstod troligen för ungefär 3,8 miljarder år sedan. Modeller beskriver hur enkla organiska molekyler, RNA och membran kan ha bildat de första cellerna.",
               "Evolution är förändring av allelfrekvenser i en population. Mutationer skapar variation. Naturligt urval, sexuellt urval och genetisk drift ändrar frekvenserna.",
               "Ny art kan bildas när populationer isoleras geografiskt eller reproduktivt. Släktskap visas i fylogenetiska träd baserade på DNA och morfologi."],
              [("En liten population får av slump fler individer med ett visst anlag. Vad kallas det?", ["Slumpen ändrar frekvensen.", "Effekten är störst i små populationer."], "genetisk drift.")],
              [("Evolutionen har ett mål.", "Evolutionen saknar mål; den följer av variation och urval."), ("Individer evolverar under sin livstid.", "Det är populationer som evolverar över generationer.")],
              [("Vad är Hardy–Weinbergs lag?", "En modell för allelfrekvenser i en population som inte evolverar: p² + 2pq + q² = 1."), ("Vad är endosymbiontteorin?", "Att mitokondrier och kloroplaster en gång var fria bakterier.")],
              [("Mekanismer", [("mutation", "ny variation i DNA"), ("naturligt urval", "anlag som ökar överlevnad blir vanligare"), ("sexuellt urval", "egenskaper som lockar partner blir vanligare"),
                               ("genetisk drift", "slumpmässig förändring av allelfrekvenser"), ("genflöde", "gener sprids mellan populationer"), ("flaskhalseffekt", "populationen minskar kraftigt och variation går förlorad"),
                               ("grundareffekt", "ett fåtal individer grundar en ny population")],
                "Vad innebär {k}?", D),
               ("Artbildning och släktskap", [("allopatrisk artbildning", "populationer skiljs åt geografiskt"), ("sympatrisk artbildning", "ny art bildas i samma område"), ("homologa organ", "samma ursprung men olika funktion"),
                                               ("analoga organ", "samma funktion men olika ursprung"), ("fylogenetiskt träd", "visar släktskap mellan arter"), ("gemensam förfader", "den art som två grupper härstammar från"),
                                               ("adaptiv radiation", "en art ger upphov till många arter i nya miljöer")],
                "Vad betyder {k}?", D),
               ("Homolog eller analog?", {"de homologa organen": ["människans arm och valens bröstfena", "fladdermusens vinge och hästens framben", "fågelns vinge och krokodilens framben", "kattens ben och sälens simfötter", "människans hand och pingvinens vinge", "hästens hov och människans långfinger", "ödlans framben och apans arm"],
                                          "de analoga organen": ["fågelns vinge och fjärilens vinge", "fiskens fena och delfinens fena", "bläckfiskens öga och människans öga", "fladdermusens vinge och trollsländans vinge", "hajens form och delfinens form", "insektens ben och kattens ben", "fågelns näbb och bläckfiskens näbb"]})],
              ["Livet uppstod för ungefär 3,8 miljarder år sedan.", "Genetisk drift är störst i små populationer.", "Mutationer ger ny variation.", "Mitokondrier var troligen en gång fria bakterier.",
               "Homologa organ har samma ursprung.", "Geografisk isolering kan leda till nya arter.", "Evolution är förändring av allelfrekvenser."],
              [("Evolutionen strävar mot ett mål.", "Den saknar mål."), ("Analoga organ har samma ursprung.", "Homologa organ har samma ursprung."), ("Genetisk drift är störst i stora populationer.", "Den är störst i små."),
               ("Individer evolverar under sitt liv.", "Populationer evolverar."), ("Livet uppstod för 10 000 år sedan.", "Det uppstod för cirka 3,8 miljarder år sedan.")],
              "evolution", "living-things-and-ecosystems"),

            H("B", "CG", "celler-och-virus", "Cellers och virus uppbyggnad och funktion", "Celler och virus",
              "Uppbyggnad och funktion hos prokaryota och eukaryota celler och hos virus. Membran, organeller och transport.",
              "prokaryota och eukaryota celler, organeller, membrantransport och virus",
              "Eukaryoter har cellkärna, prokaryoter inte", "Bakterier är prokaryoter. Virus är inga celler utan arvsmassa i ett proteinhölje.",
              ["Prokaryota celler, som bakterier, saknar cellkärna och membranomslutna organeller. Eukaryota celler, som djur-, växt- och svampceller, har cellkärna och organeller.",
               "Cellmembranet är ett dubbelt lager av fosfolipider med proteiner. Små molekyler kan diffundera igenom, vatten går genom osmos och andra ämnen transporteras aktivt med energi från ATP.",
               "Virus består av DNA eller RNA i ett proteinhölje. De saknar egen ämnesomsättning och förökar sig bara i värdceller."],
              [("Vad händer med en röd blodkropp i rent vatten?", ["Vatten går in genom osmos.", "Cellen saknar cellvägg."], "den sväller och kan spricka.")],
              [("Bakterier har cellkärna.", "Bakterier är prokaryoter utan cellkärna."), ("Osmos kräver energi.", "Osmos är passiv transport av vatten.")],
              [("Vad är aktiv transport?", "Transport mot koncentrationsskillnaden som kräver energi, till exempel natrium-kaliumpumpen."), ("Är virus levande?", "De räknas oftast inte som levande eftersom de saknar egen ämnesomsättning.")],
              [("Organeller", [("cellkärnan", "innehåller DNA och styr cellen"), ("mitokondrien", "cellandning som ger ATP"), ("kloroplasten", "fotosyntes"), ("ribosomen", "proteinsyntes"),
                               ("endoplasmatiska nätverket", "transport och tillverkning av proteiner och lipider"), ("golgiapparaten", "paketerar och skickar ämnen"), ("lysosomen", "bryter ner avfall i cellen"),
                               ("cellväggen", "stöd hos växter, svampar och bakterier")],
                "Vilken funktion har {k}?", "Vilken organell sköter {v}?", (), True, "{k}: {v}"),
               ("Transport", [("diffusion", "ämnen går från hög till låg koncentration"), ("osmos", "vatten diffunderar genom ett membran"), ("aktiv transport", "transport mot koncentrationsskillnaden med energi"),
                              ("endocytos", "cellen tar in partiklar genom att membranet sluter sig runt dem"), ("exocytos", "blåsor tömmer sitt innehåll utanför cellen"), ("kanalprotein", "por i membranet för vissa ämnen"),
                              ("natrium-kaliumpumpen", "pumpar ut natrium och in kalium med ATP")],
                "Vad är {k}?", D),
               ("Prokaryot, eukaryot eller virus?", {"det som gäller prokaryoter": ["saknar cellkärna", "har ofta plasmider", "har små ribosomer", "är till exempel bakterier", "har ringformat DNA"],
                                                     "det som gäller eukaryoter": ["har cellkärna", "har mitokondrier", "är till exempel svampar och djur", "har ett endoplasmatiskt nätverk", "har linjära kromosomer"],
                                                     "det som gäller virus": ["saknar egen ämnesomsättning", "förökar sig bara i värdceller", "har ett proteinhölje", "kan ha RNA som arvsmassa", "påverkas inte av antibiotika"]})],
              ["Bakterier saknar cellkärna.", "Mitokondrien bildar ATP.", "Osmos är passiv transport av vatten.", "Aktiv transport kräver energi.", "Virus förökar sig bara i värdceller.",
               "Cellmembranet består av fosfolipider.", "Ribosomer bygger proteiner."],
              [("Bakterier har mitokondrier.", "Bakterier saknar membranomslutna organeller."), ("Osmos kräver ATP.", "Osmos är passiv."), ("Virus har egen ämnesomsättning.", "Det saknar egen ämnesomsättning."),
               ("Djurceller har cellvägg.", "Djurceller saknar cellvägg."), ("Ribosomen gör fotosyntes.", "Kloroplasten gör fotosyntes.")],
              "celler och virus", "living-things-and-ecosystems", calc=f_cell, s4="Räkna och resonera om celler"),

            H("B", "CG", "genetik-och-proteinsyntes", "Genetik, proteinsyntes och genteknik", "Genetik",
              "Ärftlighet, celldelning, mutationer, genuttryck och proteinsyntes. Gentekniska tillämpningar och etiska frågor.",
              "DNA, mitos och meios, mutationer, transkription, translation och genteknik",
              "DNA → mRNA → protein", "Transkription i kärnan, translation vid ribosomen. Tre baser är ett kodon.",
              ["DNA består av nukleotider med baserna A, T, C och G. A paras med T och C med G. DNA kopieras före celldelning.",
               "Mitos ger två identiska dotterceller. Meios ger könsceller med halva antalet kromosomer och ny kombination av anlag.",
               "Vid transkriptionen bildas mRNA från DNA. Vid translationen läser ribosomen mRNA tre baser i taget (kodon) och bygger ett protein. Genteknik, som CRISPR-Cas9, kan ändra gener."],
              [("Hur många aminosyror kodar 90 baser för?", ["Ett kodon är tre baser.", "90 ÷ 3 = 30."], "30 aminosyror.")],
              [("Meios ger identiska celler.", "Mitos ger identiska celler; meios ger könsceller med halva antalet kromosomer."), ("I RNA finns basen T.", "RNA har U i stället för T.")],
              [("Vad är en punktmutation?", "En ändring av en enda bas i DNA."), ("Vad är epigenetik?", "Förändringar i hur gener uttrycks utan att DNA-sekvensen ändras.")],
              [("Begrepp", [("transkription", "mRNA bildas från DNA"), ("translation", "protein byggs efter mRNA"), ("kodon", "tre baser som kodar för en aminosyra"), ("replikation", "DNA kopieras"),
                            ("promotor", "plats där transkriptionen startar"), ("intron", "del av genen som klipps bort"), ("exon", "del av genen som blir kvar i mRNA"), ("tRNA", "för aminosyror till ribosomen")],
                "Vad betyder {k}?", D),
               ("Mitos eller meios?", {"det som gäller mitos": ["ger två identiska celler", "används vid tillväxt", "behåller kromosomantalet", "reparerar sår", "sker i kroppsceller", "ger en diploid cell två diploida celler", "används när en hudcell ersätts"],
                                       "det som gäller meios": ["ger fyra könsceller", "halverar kromosomantalet", "ger nya kombinationer av anlag", "har överkorsning", "sker i äggstockar och testiklar", "består av två delningar", "ger haploida celler"]}),
               ("Genteknik", [("CRISPR-Cas9", "klipper DNA på en exakt plats"), ("PCR", "kopierar en bit DNA i många exemplar"), ("gelelektrofores", "sorterar DNA-bitar efter storlek"),
                              ("rekombinant DNA", "DNA från olika organismer sätts ihop"), ("plasmid", "liten DNA-ring som används som vektor"), ("genterapi", "en frisk gen förs in för att behandla sjukdom"),
                              ("GMO", "organism vars arvsmassa ändrats med genteknik")],
                "Vad är {k}?", D)],
              ["A paras med T och C med G i DNA.", "Ett kodon består av tre baser.", "Mitos ger identiska celler.", "Meios halverar kromosomantalet.", "RNA har U i stället för T.",
               "PCR kopierar DNA.", "Translationen sker vid ribosomerna."],
              [("Ett kodon består av två baser.", "Det består av tre baser."), ("Meios ger identiska celler.", "Mitos ger identiska celler."), ("RNA innehåller basen T.", "RNA innehåller U."),
               ("Translationen sker i cellkärnan.", "Den sker vid ribosomerna."), ("CRISPR kopierar DNA i många exemplar.", "Det gör PCR.")],
              "genetik", "living-things-and-ecosystems", calc=f_dna, s4="Räkna med DNA och kromosomer"),

            H("B", "FA", "organsystem-och-halsa", "Organsystem, hälsa och sjukdom", "Organsystem",
              "Några av människans organsystem, som andning, blodomlopp och matsmältning, jämförda med andra djur. Hälsa och sjukdom i relation till organsystemen.",
              "andning, hjärta och blodomlopp, matsmältning och livsstilssjukdomar",
              "Organsystemen samverkar för homeostas", "Andning, cirkulation och matsmältning förser cellerna. Livsstil påverkar risken för sjukdom.",
              ["I lungornas alveoler sker gasutbytet genom diffusion. Fiskar andas med gälar och insekter med trakéer.",
               "Människans hjärta har fyra rum och ett dubbelt kretslopp: lungkretsloppet och stora kretsloppet. Fiskar har ett enkelt kretslopp.",
               "Matsmältningen bryter ner kolhydrater, proteiner och fetter med enzymer. Rökning, inaktivitet och ohälsosam kost ökar risken för hjärt-kärlsjukdom och typ 2-diabetes."],
              [("Hjärtat pumpar 70 ml per slag och slår 70 gånger per minut. Hur mycket per minut?", ["70 · 70 = 4 900 ml.", "4 900 ml = 4,9 liter."], "4,9 liter.")],
              [("Artärer leder alltid syrerikt blod.", "Lungartären leder syrefattigt blod till lungorna."), ("Fiskar har fyra hjärtrum.", "Fiskar har två hjärtrum och ett enkelt kretslopp.")],
              [("Vad är ateroskleros?", "Åderförkalkning: fett lagras i kärlväggarna och kärlen blir trängre."), ("Varför ökar konditionsträning syreupptaget?", "Hjärtat pumpar mer blod per slag och fler kapillärer bildas.")],
              [("Organ och funktion", [("alveolerna", "gasutbyte mellan luft och blod"), ("vänster kammare", "pumpar ut blod i stora kretsloppet"), ("höger kammare", "pumpar blod till lungorna"),
                                       ("bukspottkörteln", "bildar enzymer och insulin"), ("levern", "bildar galla och lagrar glykogen"), ("tunntarmen", "tar upp näring genom tarmludd"),
                                       ("njuren", "filtrerar blodet och bildar urin"), ("mellangärdet", "muskel som hjälper till vid inandning")],
                "Vilken funktion har {k}?", "Vilket organ sköter {v}?", (), True, "{k}: {v}"),
               ("Jämförelse med andra djur", [("fiskar", "andas med gälar"), ("insekter", "andas med trakéer"), ("groddjur", "andas också genom huden"), ("fåglar", "har luftsäckar som ger ett effektivt luftflöde"),
                                               ("idisslare", "har en mage med flera avdelningar"), ("daggmaskar", "tar upp syre genom fuktig hud")],
                "Hur skiljer sig {k} från människan?", D),
               ("Riskfaktor eller skydd?", {"riskfaktorerna för hjärt-kärlsjukdom": ["rökning", "högt blodtryck", "fysisk inaktivitet", "övervikt", "mycket salt i maten", "långvarig stress"],
                                            "de skyddande faktorerna": ["regelbunden motion", "rökfrihet", "mycket grönsaker", "fullkorn", "tillräckligt med sömn", "fet fisk"]})],
              ["Gasutbytet sker i alveolerna.", "Människan har ett dubbelt kretslopp.", "Fiskar andas med gälar.", "Insulin bildas i bukspottkörteln.", "Rökning ökar risken för hjärt-kärlsjukdom.",
               "Lungartären leder syrefattigt blod.", "Levern lagrar glykogen."],
              [("Fiskar har dubbelt kretslopp.", "Fiskar har ett enkelt kretslopp."), ("Alla artärer leder syrerikt blod.", "Lungartären leder syrefattigt blod."), ("Insulin bildas i levern.", "Insulin bildas i bukspottkörteln."),
               ("Motion ökar risken för hjärt-kärlsjukdom.", "Motion skyddar."), ("Höger kammare pumpar ut blod i stora kretsloppet.", "Det gör vänster kammare.")],
              "organsystem och hälsa", "living-things-and-ecosystems", calc=f_body, s4="Räkna med kroppen"),
        ]
    return [
        H("B", "EE", "manniskans-paverkan-pa-ekosystem", "Människans påverkan på ekosystem", "Människans påverkan",
          "Människans påverkan på lokala och globala ekosystem: klimat, markanvändning, föroreningar och överutnyttjande. Möjligheter till hållbar förvaltning.",
          "klimatförändring, övergödning, miljögifter, biomagnifikation och förvaltning",
          "Gifter anrikas uppåt i näringskedjan", "Svårnedbrytbara ämnen ökar i koncentration i varje led. Övergödning ger algblomning och syrebrist.",
          ["Människan påverkar ekosystem genom att ändra markanvändning, släppa ut näringsämnen och miljögifter, överfiska och förändra klimatet.",
           "Övergödning med kväve och fosfor ger algblomning. När algerna bryts ner förbrukas syre och döda bottnar kan bildas, som i Östersjön.",
           "Svårnedbrytbara och fettlösliga ämnen, som PCB och DDT, anrikas i näringskedjan. Det kallas biomagnifikation och drabbar toppkonsumenter som havsörn och säl."],
          [("Varför fick havsörnen tunna äggskal på 1960-talet?", ["DDT anrikades i näringskedjan.", "Örnen är toppkonsument."], "DDT anrikades och störde kalkomsättningen.")],
          [("Gifter späds alltid ut i naturen.", "Fettlösliga gifter anrikas i stället uppåt i näringskedjan."), ("Övergödning ger mer syre i havet.", "Nedbrytningen av alger förbrukar syre.")],
          [("Vad är havsförsurning?", "Havet tar upp koldioxid och pH sjunker, vilket skadar organismer med kalkskal."), ("Vad är en miljökvalitetsnorm?", "En gräns för hur mycket av ett ämne som får finnas i miljön.")],
          [("Påverkan och följd", [("utsläpp av kväve och fosfor", "övergödning och algblomning"), ("utsläpp av koldioxid", "klimatförändring och havsförsurning"), ("DDT och PCB", "anrikas i toppkonsumenter"),
                                   ("utdikning av våtmarker", "färre livsmiljöer och mindre vattenrening"), ("överfiske av torsk", "fler småfiskar och fler trådalger"), ("svavelutsläpp", "försurning av sjöar"),
                                   ("plast i havet", "djur äter och fastnar i plast")],
            "Vilken följd har {k}?", D),
           ("Begrepp", [("biomagnifikation", "ett ämne anrikas uppåt i näringskedjan"), ("övergödning", "för mycket näringsämnen i vatten eller mark"), ("havsförsurning", "havets pH sjunker av koldioxid"),
                        ("trofisk kaskad", "förändring i toppen av näringskedjan påverkar flera led"), ("döda bottnar", "områden med syrebrist vid havsbotten"), ("persistent", "bryts ner mycket långsamt"),
                        ("återvätning", "dikade marker görs blöta igen")],
            "Vad betyder {k}?", D),
           ("Lokalt eller globalt?", {"de globala miljöproblemen": ["klimatförändring", "havsförsurning", "uttunning av ozonlagret", "spridning av mikroplast i världshaven", "global förlust av arter", "höjd havsnivå", "spridning av långlivade miljögifter över jorden"],
                                      "de mer lokala och regionala problemen": ["övergödning av en vik", "försurning av en sjö", "buller vid en motorväg", "ett förorenat industriområde", "igenväxning av en äng", "algblomning i en badsjö", "markföroreningar vid en gammal bensinstation"]})],
          ["Fettlösliga gifter anrikas i näringskedjan.", "Övergödning kan ge syrebrist.", "DDT gav tunna äggskal hos havsörnar.", "Havet blir surare av koldioxid.", "Överfiske kan ge trofiska kaskader.",
           "Återvätning av myrar binder kol.", "Östersjön har döda bottnar."],
          [("Gifter späds alltid ut i näringskedjan.", "De kan anrikas."), ("Övergödning ger mer syre.", "Den ger syrebrist."), ("Havsförsurning höjer pH.", "Den sänker pH."),
           ("Klimatförändring är ett lokalt problem.", "Det är globalt."), ("DDT bryts ner på några dagar.", "DDT är mycket persistent.")],
          "människans påverkan", "earths-systems"),

        H("B", "EE", "systematik-och-organismgrupper", "Evolutionär systematik och organismernas huvudgrupper", "Systematik",
          "Evolutionär systematik och organismernas huvudgrupper. Växters och svampars fysiologi och livscykler.",
          "domäner, riken, kladistik, växtgrupper och svampar",
          "Systematiken speglar släktskap", "Tre domäner: bakterier, arkéer och eukaryoter. Vetenskapliga namn har två delar.",
          ["Organismer delas in i tre domäner: bakterier, arkéer och eukaryoter. Eukaryoterna omfattar bland annat djur, växter och svampar.",
           "Modern systematik bygger på släktskap och visas i kladogram. Arter får ett vetenskapligt namn i två delar enligt Linné, till exempel Homo sapiens.",
           "Mossor och ormbunkar förökar sig med sporer, barrväxter och blomväxter med frön. Svampar är närmare släkt med djur än med växter och har cellväggar av kitin."],
          [("Vad betyder Homo i Homo sapiens?", ["Första delen är släktet.", "Andra delen anger arten."], "släktet.")],
          [("Svampar är växter.", "Svampar är en egen grupp, närmare släkt med djur."), ("Arkéer är vanliga bakterier.", "Arkéer är en egen domän.")],
          [("Vad är en klad?", "En gemensam förfader och alla dess ättlingar."), ("Vad är generationsväxling?", "Livscykel där en fas med enkel och en fas med dubbel kromosomuppsättning växlar, som hos mossor.")],
          [("Grupper", [("björnmossa", "mossor"), ("örnbräken", "ormbunksväxter"), ("tall", "barrväxter"), ("gran", "barrväxter"), ("vitsippa", "blomväxter"), ("vete", "blomväxter"),
                        ("flugsvamp", "svampar"), ("jästsvamp", "svampar"), ("blågröna alger", "bakterier"), ("brännmanet", "djur")],
            "Vilken grupp hör {k} till?", "Vilken organism hör till {v}?", (), True, "{k}: {v}"),
           ("Begrepp", [("domän", "den högsta nivån i systematiken"), ("kladogram", "diagram som visar släktskap"), ("binär nomenklatur", "vetenskapligt namn i två delar"), ("spor", "spridningsenhet utan embryo"),
                        ("frö", "spridningsenhet med embryo och näring"), ("kitin", "ämne i svamparnas cellväggar"), ("mykorrhiza", "samarbete mellan svamp och trädrötter"), ("lav", "samarbete mellan svamp och alg")],
            "Vad betyder {k}?", D),
           ("Sporer eller frön?", {"de som sprids med sporer": ["mossor", "ormbunkar", "fräkenväxter", "lummerväxter", "svampar", "levermossor", "kärlkryptogamer"],
                                   "de som sprids med frön": ["barrväxter", "blomväxter", "gräs", "lövträd", "ginkgo", "orkidéer", "enbuskar"]})],
          ["Det finns tre domäner.", "Svampar har cellväggar av kitin.", "Mossor sprids med sporer.", "Barrväxter sprids med frön.", "Lavar är ett samarbete mellan svamp och alg.",
           "Homo sapiens är ett vetenskapligt namn i två delar.", "Svampar är närmare släkt med djur än med växter."],
          [("Svampar är växter.", "Svampar är en egen grupp."), ("Mossor sprids med frön.", "Mossor sprids med sporer."), ("Det finns fem domäner.", "Det finns tre domäner."),
           ("Svampars cellväggar består av cellulosa.", "De består av kitin."), ("Arkéer är eukaryoter.", "Arkéer är en egen domän.")],
          "systematik", "living-things-and-ecosystems"),

        H("B", "EE", "djurs-beteende", "Djurs beteende och dess betydelse", "Beteende",
          "Djurs beteende och dess betydelse för överlevnad och reproduktiv framgång. Medfött och inlärt beteende.",
          "medfött och inlärt beteende, kommunikation, revir, parning och socialt liv",
          "Beteenden formas av evolutionen", "Beteenden som ökar överlevnad och reproduktion gynnas av det naturliga urvalet.",
          ["Beteenden kan vara medfödda, som reflexer och instinkter, eller inlärda, som prägling, vanebildning och problemlösning.",
           "Djur kommunicerar med ljud, doft, färger och rörelser, till exempel binas dans som visar var föda finns.",
           "Revir, uppvaktning och socialt liv påverkar överlevnad och reproduktiv framgång. Altruism kan förklaras med att släktingar delar gener."],
          [("Gässlingar följer det första rörliga föremål de ser. Vilket beteende?", ["Det sker under en kort känslig period.", "Det är en form av inlärning."], "prägling.")],
          [("Allt beteende är inlärt.", "Många beteenden är medfödda, som spindelns nätbygge."), ("Djur hjälper andra för att vara snälla.", "Hjälp till släktingar kan gynna de egna generna.")],
          [("Vem studerade prägling?", "Konrad Lorenz, med grågäss."), ("Vad är habituering?", "Att ett djur slutar reagera på en upprepad, ofarlig retning.")],
          [("Typ av beteende", [("spindeln bygger nät", "medfött"), ("en nyfödd suger på bröstet", "medfött"), ("gässlingar följer sin mamma", "prägling"), ("en hund lär sig sitta för en godbit", "operant betingning"),
                                ("Pavlovs hund dreglar vid ett ljud", "klassisk betingning"), ("kråkor slutar flyga upp för trafiken", "habituering"), ("en schimpans använder en pinne för att fånga termiter", "problemlösning")],
            "Vilken typ av beteende är detta: {k}?", None, ("fotosyntes",), True, "{k}: {v}"),
           ("Begrepp", [("revir", "område som ett djur försvarar"), ("uppvaktning", "beteende för att locka en partner"), ("rangordning", "hierarki inom en grupp"), ("altruism", "beteende som gynnar andra på egen bekostnad"),
                        ("släktskapsurval", "hjälp till släktingar sprider egna gener"), ("feromon", "doftämne för kommunikation"), ("migration", "regelbunden förflyttning mellan områden")],
            "Vad betyder {k}?", D),
           ("Medfött eller inlärt?", {"de medfödda beteendena": ["reflexer", "spindelns nätbygge", "fåglars flyttinstinkt", "nyföddas sugreflex", "bävrars dammbygge", "en nyfödd kalvs försök att stå", "gökungens sätt att knuffa ut ägg"],
                                      "de inlärda beteendena": ["prägling", "habituering", "betingning", "verktygsanvändning hos schimpanser", "fåglars lokala sångdialekter", "en hund som lär sig sitta", "råttor som hittar i en labyrint"]})],
          ["Prägling studerades av Konrad Lorenz.", "Spindelns nätbygge är medfött.", "Binas dans visar var föda finns.", "Revir försvaras mot andra.", "Altruism kan förklaras med släktskapsurval.",
           "Habituering betyder att man slutar reagera på ofarliga retningar.", "Feromoner är doftämnen."],
          [("Allt beteende är inlärt.", "Många beteenden är medfödda."), ("Prägling kan ske när som helst i livet.", "Den sker under en kort känslig period."), ("Binas dans är slumpmässig.", "Den visar riktning och avstånd till föda."),
           ("Altruism kan inte förklaras av evolutionen.", "Släktskapsurval förklarar mycket."), ("Pavlovs hund visar operant betingning.", "Den visar klassisk betingning.")],
          "djurs beteende", "living-things-and-ecosystems"),

        H("B", "CG", "fotosyntes-cellandning-och-membrantransport", "Fotosyntes, cellandning och transport över membran", "Cellens energi",
          "Cellorganellernas funktioner, fotosyntes och cellandning på molekylär nivå, och transport över membran.",
          "ljusreaktioner, Calvincykeln, glykolys, citronsyracykeln, elektrontransportkedjan och ATP",
          "ATP är cellens energivaluta", "Fotosyntesen lagrar energi i glukos. Cellandningen frigör den som ATP.",
          ["Fotosyntesen sker i kloroplasterna. I ljusreaktionerna i tylakoiderna bildas ATP och NADPH och syre frigörs från vatten. I Calvincykeln binds koldioxid till socker.",
           "Cellandningen börjar med glykolysen i cytoplasman, fortsätter med citronsyracykeln och elektrontransportkedjan i mitokondrierna. Totalt bildas cirka 30 ATP per glukos.",
           "Utan syre sker jäsning: i musklerna bildas mjölksyra och i jäst etanol och koldioxid. Det ger bara 2 ATP per glukos."],
          [("Var frigörs syret i fotosyntesen?", ["Vatten spjälkas i ljusreaktionerna.", "Det sker i tylakoidmembranen."], "från vattnet i ljusreaktionerna.")],
          [("Syret i fotosyntesen kommer från koldioxiden.", "Syret kommer från vattnet."), ("Växter har bara fotosyntes, inte cellandning.", "Växtceller har också mitokondrier och cellandning.")],
          [("Vad är ATP?", "Adenosintrifosfat, en molekyl som lagrar och överför energi i cellen."), ("Varför bildas mjölksyra vid hård träning?", "Musklerna får för lite syre och använder jäsning.")],
          [("Var sker det?", [("glykolysen", "i cytoplasman"), ("citronsyracykeln", "i mitokondriens matrix"), ("elektrontransportkedjan", "i mitokondriens inre membran"),
                              ("ljusreaktionerna", "i kloroplastens tylakoider"), ("Calvincykeln", "i kloroplastens stroma"), ("mjölksyrajäsning", "i cytoplasman i muskelceller")],
            "Var sker {k}?", "Vad sker {v}?", (), True, "{k} sker {v}"),
           ("Molekyler", [("ATP", "cellens energivaluta"), ("NADPH", "bär elektroner från ljusreaktionerna"), ("klorofyll", "fångar ljusenergi"), ("rubisco", "enzymet som binder koldioxid"),
                          ("pyruvat", "slutprodukt av glykolysen"), ("NADH", "bär elektroner till elektrontransportkedjan"), ("ATP-syntas", "enzym som bildar ATP med vätejoner")],
            "Vad är {k}?", D),
           ("Fotosyntes eller cellandning?", {"det som hör till fotosyntesen": ["Calvincykeln", "ljusreaktioner", "tylakoider", "koldioxid binds", "vatten spjälkas", "rubisco", "NADPH bildas"],
                                              "det som hör till cellandningen": ["glykolys", "citronsyracykeln", "pyruvat", "koldioxid frigörs", "syre tas emot i slutet av elektrontransportkedjan", "NADH lämnar elektroner", "sker i mitokondrier"]})],
          ["Glykolysen sker i cytoplasman.", "Syret i fotosyntesen kommer från vattnet.", "Calvincykeln binder koldioxid.", "Cellandningen ger cirka 30 ATP per glukos.", "Jäsning ger 2 ATP per glukos.",
           "Rubisco binder koldioxid.", "Växtceller har cellandning."],
          [("Glykolysen sker i mitokondrierna.", "Den sker i cytoplasman."), ("Syret i fotosyntesen kommer från koldioxiden.", "Det kommer från vattnet."),
           ("Jäsning ger mer ATP än cellandning.", "Jäsning ger bara 2 ATP."), ("Växter saknar mitokondrier.", "Växtceller har mitokondrier."), ("Calvincykeln sker i tylakoiderna.", "Den sker i stroma.")],
          "cellens energiomvandling", "living-things-and-ecosystems", calc=f_cell, s4="Räkna med cellens energi"),

        H("B", "CG", "bioteknik-och-gentekniska-metoder", "Bioteknik och gentekniska metoder", "Bioteknik",
          "Bio- och gentekniska metoder och deras användning inom medicin, jordbruk och kriminalteknik. Etiska frågor.",
          "PCR, gelelektrofores, DNA-sekvensering, CRISPR, kloning och GMO",
          "PCR kopierar DNA, gelen sorterar det", "Små DNA-bitar vandrar längst i gelen. CRISPR klipper DNA på en vald plats.",
          ["PCR kopierar en bestämd DNA-bit i många exemplar genom upprepade cykler av upphettning och nedkylning. Efter n cykler finns ungefär 2ⁿ kopior.",
           "Vid gelelektrofores vandrar DNA mot pluspolen. Små bitar vandrar längre än stora. Metoden används för DNA-profiler.",
           "Med CRISPR-Cas9 kan forskare klippa och ändra gener. Genteknik används för att framställa läkemedel som insulin, ta fram grödor och utveckla genterapi, men väcker etiska frågor."],
          [("Hur många kopior finns efter 10 PCR-cykler från en molekyl?", ["Antalet fördubblas varje cykel.", "2¹⁰ = 1 024."], "1 024 kopior.")],
          [("Stora DNA-bitar vandrar längst i gelen.", "Små bitar vandrar längst."), ("GMO är alltid farligt.", "Riskerna beror på vad som ändrats och bedöms från fall till fall.")],
          [("Varför vandrar DNA mot pluspolen?", "DNA är negativt laddat på grund av fosfatgrupperna."), ("Hur görs insulin i dag?", "Med bakterier eller jäst som fått människans insulingen.")],
          [("Metoder", [("PCR", "kopierar en DNA-bit i många exemplar"), ("gelelektrofores", "sorterar DNA-bitar efter storlek"), ("DNA-sekvensering", "bestämmer ordningen av baserna"),
                        ("CRISPR-Cas9", "klipper DNA på en vald plats"), ("restriktionsenzym", "klipper DNA vid en bestämd sekvens"), ("ligas", "klistrar ihop DNA-bitar"),
                        ("kloning", "ger genetiskt identiska kopior"), ("plasmid", "DNA-ring som för in gener i bakterier")],
            "Vad gör {k}?", D),
           ("Användning", [("DNA-profil", "identifiera en person i en brottsutredning"), ("rekombinant insulin", "behandla diabetes"), ("Bt-majs", "gröda som tål insektsangrepp"),
                           ("genterapi", "ersätta en skadad gen hos en patient"), ("faderskapstest", "jämföra DNA mellan barn och förälder"), ("gyllene ris", "ris med mer A-vitamin"),
                           ("PCR-test", "påvisa virus i ett prov")],
            "Vad används {k} till?", D),
           ("PCR-kopior", [("1 cykel", "2 kopior"), ("2 cykler", "4 kopior"), ("3 cykler", "8 kopior"), ("5 cykler", "32 kopior"), ("10 cykler", "1 024 kopior"), ("20 cykler", "cirka en miljon kopior")],
            "Hur många kopior finns efter {k} från en DNA-molekyl?", "Efter hur många cykler finns {v}?", (), True, "{k}: {v}")],
          ["PCR kopierar DNA.", "Små DNA-bitar vandrar längst i gelen.", "DNA vandrar mot pluspolen.", "Restriktionsenzym klipper DNA.", "Insulin kan göras av bakterier.",
           "Efter tre PCR-cykler finns åtta kopior.", "CRISPR kan ändra gener."],
          [("Stora DNA-bitar vandrar längst.", "Små vandrar längst."), ("DNA är positivt laddat.", "DNA är negativt laddat."), ("Ligas klipper DNA.", "Ligas klistrar ihop DNA."),
           ("Efter tre PCR-cykler finns sex kopior.", "Det finns åtta."), ("Kloning ger genetiskt olika individer.", "Kloning ger identiska individer.")],
          "bioteknik", "living-things-and-ecosystems"),

        H("B", "FA", "nerv-och-hormonsystemet", "Nerv- och hormonsystemen", "Nerver och hormoner",
          "Nerv- och hormonsystemen och hur de styr andra organ. Nervimpulser, synapser, reglering och homeostas.",
          "nervcellen, aktionspotential, synapser, hormoner och negativ återkoppling",
          "Negativ återkoppling håller balansen", "Nerver ger snabba signaler, hormoner långsamma. Kroppen reglerar sig själv med återkoppling.",
          ["En nervimpuls är en aktionspotential: natriumjoner strömmar in och kaliumjoner ut över membranet. Myelin gör att impulsen går snabbare.",
           "I synapsen frisätts signalsubstanser, som acetylkolin, dopamin och serotonin, som påverkar nästa cell.",
           "Hormoner bildas i körtlar och styr långsammare processer. Negativ återkoppling håller blodsocker, temperatur och vätskebalans stabila. Hypotalamus och hypofysen styr många andra körtlar."],
          [("Blodsockret stiger efter en måltid. Vad händer?", ["Bukspottkörteln frisätter insulin.", "Cellerna tar upp glukos och blodsockret sjunker."], "insulin sänker blodsockret, negativ återkoppling.")],
          [("Hormoner och signalsubstanser är samma sak.", "Signalsubstanser verkar i synapser, hormoner sprids med blodet."), ("Negativ återkoppling är något dåligt.", "Den håller kroppen i balans.")],
          [("Vad gör myelin?", "Det isolerar nervtrådar så att impulserna går snabbare."), ("Vad är typ 1-diabetes?", "En sjukdom där kroppen inte bildar insulin.")],
          [("Hormoner", [("insulin", "sänker blodsockret"), ("glukagon", "höjer blodsockret"), ("tyroxin", "styr ämnesomsättningens hastighet"), ("adrenalin", "förbereder kroppen för kamp eller flykt"),
                         ("ADH", "minskar urinmängden"), ("kortisol", "frisätts vid långvarig stress"), ("FSH", "stimulerar mognad av ägg och spermier"), ("melatonin", "styr dygnsrytmen")],
            "Vad gör {k}?", "Vilket hormon {v}?", (), True, "{k} {v}"),
           ("Körtlar", [("bukspottkörteln", "insulin och glukagon"), ("sköldkörteln", "tyroxin"), ("binjurarna", "adrenalin och kortisol"), ("hypofysen", "tillväxthormon och FSH"),
                        ("tallkottkörteln", "melatonin"), ("äggstockarna", "östrogen och progesteron"), ("testiklarna", "testosteron")],
            "Vilka hormoner bildas i {k}?", "Var bildas {v}?", (), True, "{k}: {v}"),
           ("Nervsystemet", [("aktionspotential", "en elektrisk impuls längs nervtråden"), ("synaps", "kopplingen mellan två nervceller"), ("signalsubstans", "ämne som för signalen över synapsen"),
                             ("myelin", "isolering som gör impulsen snabbare"), ("sympatiska nervsystemet", "aktiverar kroppen vid stress"), ("parasympatiska nervsystemet", "styr vila och matsmältning"),
                             ("hypotalamus", "styr hypofysen och kroppstemperaturen")],
            "Vad är {k}?", D)],
          ["Insulin sänker blodsockret.", "Myelin gör nervimpulsen snabbare.", "Signalsubstanser verkar i synapser.", "Sköldkörteln bildar tyroxin.", "Negativ återkoppling ger stabilitet.",
           "ADH minskar urinmängden.", "Sympatiska nervsystemet aktiveras vid stress."],
          [("Insulin höjer blodsockret.", "Det sänker blodsockret."), ("Myelin gör impulsen långsammare.", "Den blir snabbare."), ("Tyroxin bildas i binjurarna.", "Det bildas i sköldkörteln."),
           ("Parasympatiska nervsystemet aktiveras vid fara.", "Det sympatiska gör det."), ("Hormoner verkar snabbare än nervimpulser.", "Nervimpulser är snabbare.")],
          "nerv- och hormonsystemen", "living-things-and-ecosystems"),

        H("B", "FA", "immunsystemet-och-infektioner", "Immunsystemet, infektioner och smittspridning", "Immunförsvaret",
          "Immunsystemet, infektioner och smittspridning. Vaccination, antibiotika och resistens. Förebyggande åtgärder och behandling.",
          "medfött och förvärvat immunförsvar, antikroppar, vaccin, smittvägar och resistens",
          "Minnesceller ger immunitet", "Det förvärvade immunförsvaret känner igen antigen. Vaccin ger minnesceller utan sjukdom.",
          ["Det medfödda immunförsvaret, med hud, slemhinnor, inflammation och ätceller, reagerar snabbt men ospecifikt.",
           "Det förvärvade immunförsvaret är specifikt. B-celler bildar antikroppar som binder till antigen. T-celler dödar infekterade celler. Minnesceller gör att man blir immun.",
           "Vaccin innehåller försvagade eller döda smittämnen, delar av dem eller mRNA, så att kroppen bildar minnesceller. Antibiotika verkar bara mot bakterier, och överanvändning ger resistens."],
          [("Varför blir man inte sjuk i mässling två gånger?", ["Minnesceller finns kvar.", "De reagerar snabbt nästa gång."], "minnescellerna känner igen viruset och immunsvaret blir snabbt.")],
          [("Vaccin innehåller antibiotika.", "Vaccin tränar immunförsvaret; antibiotika är något annat."), ("Antikroppar dödar virus inne i cellerna.", "T-mördarceller dödar infekterade celler.")],
          [("Vad är flockimmunitet?", "När så många är immuna att smittan inte kan spridas och även ovaccinerade skyddas."), ("Vad är en zoonos?", "En sjukdom som smittar mellan djur och människor, som rabies.")],
          [("Immunförsvarets delar", [("huden", "fysisk barriär mot smittämnen"), ("makrofager", "äter smittämnen och visar upp antigen"), ("B-celler", "bildar antikroppar"), ("T-hjälparceller", "aktiverar andra immunceller"),
                                      ("T-mördarceller", "dödar infekterade celler"), ("minnesceller", "ger snabbare svar vid ny smitta"), ("antikroppar", "binder till antigen"), ("feber", "försämrar smittämnens tillväxt")],
            "Vad gör {k}?", D),
           ("Smittvägar", [("influensa", "droppsmitta"), ("covid-19", "droppsmitta"), ("salmonella", "smitta via livsmedel"), ("stelkramp", "jord som kommer in i ett sår"),
                           ("hiv", "blodsmitta och sexuell smitta"), ("hepatit B", "blodsmitta och sexuell smitta"), ("borrelia", "fästingbett"), ("malaria", "myggbett")],
            "Hur sprids {k} främst?", "Vilken sjukdom sprids främst genom {v}?", (), True, "{k}: {v}"),
           ("Medfött eller förvärvat?", {"det medfödda immunförsvaret": ["huden", "slemhinnor", "inflammation", "makrofager", "feber", "magsyra"],
                                         "det förvärvade immunförsvaret": ["B-celler", "T-mördarceller", "antikroppar", "minnesceller", "T-hjälparceller", "immunitet efter vaccin"]})],
          ["B-celler bildar antikroppar.", "Minnesceller ger immunitet.", "Vaccin ger minnesceller.", "Antibiotika verkar inte mot virus.", "Huden är en del av det medfödda immunförsvaret.",
           "Malaria sprids med myggor.", "Flockimmunitet skyddar även ovaccinerade."],
          [("Vaccin innehåller antibiotika.", "Vaccin tränar immunförsvaret."), ("T-mördarceller bildar antikroppar.", "B-celler bildar antikroppar."), ("Antibiotika verkar mot influensa.", "Influensa är ett virus."),
           ("Feber hör till det förvärvade immunförsvaret.", "Feber är medfött."), ("Malaria sprids genom droppsmitta.", "Den sprids med myggor.")],
          "immunförsvaret", "living-things-and-ecosystems"),
    ]
