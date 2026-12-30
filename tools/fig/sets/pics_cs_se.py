# -*- coding: utf-8 -*-
"""Bilder till programmering (Sverige, åk 7-9 och Programmering nivå 1-2). Egna bilder: pantautomaten, färjorna i skärgården, nummerlappar och brickor, runor som kod, fönstret i ett grafiskt program,
klassdiagram, länkad lista, hashtabell, från källkod till körning, try/except, räckvidd. Resten är gemensamma bilder med svenska ord."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import PIC as BASE, cv, CV as CB
from pics_cs_pl import dash
from pics_cs_fr import PIC as FR
from pics_cs_de import PIC as DE
from pics_cs_es import PIC as ES
from pics_cs_au import PIC as AU
from pics_cs_gb import PIC as GB
from pics_cs_id import PIC as ID
from pics_cs_it import PIC as IT
from pics_cs_tr import PIC as TR
from pics_cs_vn import PIC as VN
PIC, CV = {}, {}
G = "#6b7a84"; B = "#2f6fb0"; RD = "#c0392b"; GN = "#3a8a58"; YL = "#ffe07a"
def again(new, src, title, words, sub=(), at={}):
    t, b, p = BASE.get(src) or GB.get(src) or AU.get(src) or FR.get(src) or DE.get(src) or ES.get(src) or ID.get(src) or IT.get(src) or TR.get(src) or VN[src]; assert {x[0] for x in p} == set(words), (src, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub:
            s = s.replace(a, c)
        return s
    PIC["sed-" + new] = (title, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + (tuple(at[x[0]]) if x[0] in at else tuple(x[4:])) for x in p])
again("dator", "pc", "En stationär dator", {"mon": ("bildskärm", "visar resultatet: utdata"), "tow": ("datorlåda", "här inne sitter processorn"), "key": ("tangentbord", "du skriver in text: indata"), "mou": ("mus", "du pekar och klickar: indata"), "spk": ("högtalare", "gör om bitar till ljud: utdata")})
again("inuti", "inside", "Inuti datorlådan", {"mbo": ("moderkort", "kopplar ihop alla delar"), "cpu": ("processor", "utför instruktionerna"), "ram": ("arbetsminne (RAM)", "glömmer allt när strömmen går"), "gpu": ("grafikkort", "räknar fram bilden"), "ssd": ("SSD", "sparar filer även utan ström"), "psu": ("nätaggregat", "ger alla delar rätt spänning")})
again("mappar", "dossiers_fr", "Ett mappträd för åk 7", {"ra": ("rotmapp", "allt för läsåret ligger här inne"), "so": ("undermapp", "en för varje ämne"), "fi": ("fil", "det du själv har gjort"), "ex": ("filändelse", "berättar vilken sorts fil det är")}, [("5e B", "7B"), ("SVT", "NO"), ("Maths", "Matte"), ("Musique", "Musik"), ("volcan", "vulkan"), ("devoir", "prov"), ("graphe", "graf")])
again("hemnat", "homenet", "Nätverket hemma", {"cloud": ("internet", "alla andra nätverk i världen"), "rou": ("router", "länken mellan hemmet och leverantören"), "wifi": ("wifi", "skickar data med radiovågor"), "pho": ("mobil", "ansluten utan sladd"), "cab": ("nätverkskabel", "stabil och snabb förbindelse"), "pc": ("dator", "en enhet med egen IP-adress"), "pri": ("skrivare", "delas av alla i hemmet")})
again("paket", "packet", "Vad ligger i ett paket?", {"src": ("avsändaradress", "så att svaret hittar tillbaka"), "dst": ("måladress", "läses av varje router på vägen"), "num": ("paketnummer", "gör att delarna kan sorteras"), "dat": ("innehåll", "en bit av meddelandet"), "chk": ("kontrollsumma", "avslöjar om något blev fel på vägen")}, [(">from<", ">från<"), (">to<", ">till<"), ("see you", "vi ses")])
again("kalkylblad", "sheet", "Skolkafeets kalkylblad", {"bar": ("formelfält", "visar formeln bakom talet"), "col": ("kolumnbokstav", "första delen av adressen"), "row": ("radnummer", "andra delen av adressen"), "act": ("markerad cell", "här hamnar det du skriver"), "lab": ("rubrik", "text som förklarar talen")}, [("Item", "Vara"), ("Price", "kr"), ("pens", "bulle"), ("glue", "te"), ("total", "summa")])
again("flode", "flow", "Symbolerna i ett flödesschema", {"ter": ("start eller stopp", "rundade ändar"), "io": ("indata eller utdata", "fråga efter eller visa ett värde"), "pro": ("bearbetning", "här räknas något ut"), "dec": ("beslut", "en fråga med två utgångar"), "sub": ("flödespil", "visar vad som händer sedan")}, [("INPUT age", "läs ålder"), ("years = 18 − age", "år = 18 − ålder"), ("years &gt; 0?", "år &gt; 0?"), (">Yes<", ">ja<"), (">No<", ">nej<")])
again("editor", "ide", "Där programmet skrivs", {"run": ("körknapp", "startar programmet"), "num": ("radnummer", "samma nummer som i felmeddelandet"), "ed": ("kodfönster", "här skriver du koden"), "err": ("felmarkering", "något är felstavat"), "out": ("utdatafönster", "visar det som print skriver")}, [("name = ", "namn = "), ("if name ==", "if namn =="), ("Hello!", "Hej!"), ("Bye", "Hejdå")])
again("funktion", "func", "En funktion i Python", {"nam": ("funktionsnamn", "berättar vad som räknas ut"), "par": ("parametrar", "namn som väntar på värden"), "bod": ("funktionskropp", "körs först vid anropet"), "ret": ("return", "skickar tillbaka resultatet"), "cal": ("anrop", "sätter i gång funktionen"), "arg": ("argument", "de riktiga värdena")}, [("(width, height):", "(bredd, hojd):"), ("result = width * height", "svar = bredd * hojd"), ("return result", "return svar")])
again("pixel", "pixel_fr", "Från pixel till RGB-kod", {"im": ("bild", "rader och kolumner av pixlar"), "px": ("pixel", "bildens minsta punkt"), "r": ("rött (R)", "så starkt det går: 255"), "v": ("grönt (G)", "starkt men inte på max"), "b": ("blått (B)", "bara lite")}, [("V = 211", "G = 211")])
again("robot", "sensors", "En robot med sensorer", {"cam": ("kamera", "sensor som fångar ljus"), "lamp": ("lampa", "ställdon som lyser"), "proc": ("mikrokontroller", "läser av och bestämmer"), "whe": ("hjulmotor", "ställdon som flyttar roboten"), "bum": ("trycksensor", "märker när roboten kör emot"), "spk": ("högtalare", "ställdon som piper")})
again("microbit", "microbit", "Ett mikrokontrollerkort (micro:bit)", {"led": ("lysdiodsskärm", "25 lampor: utdata"), "a": ("knapp A", "indata till vänster"), "b": ("knapp B", "indata till höger"), "usb": ("usb-kontakt", "här kommer programmet in"), "pin": ("stift", "här kopplas egna sensorer in"), "bat": ("batterikontakt", "ström utan dator")})
again("webbadress", "url", "En webbadress i delar", {"pro": ("protokoll", "reglerna för samtalet, här krypterat"), "dom": ("domännamn", "översätts till en IP-adress av DNS"), "pat": ("sökväg", "pekar ut en viss sida på servern")}, [("https://www.nasa.gov/mission/apollo.html", "https://www.nasa.gov/mission/apollo.html")])
again("webbsvar", "http_fr", "Webbläsaren och servern", {"cl": ("klient", "ber om sidan"), "se": ("server", "letar upp sidan och skickar den"), "rq": ("begäran", "GET och sökvägen till sidan"), "rp": ("svar", "statuskod och innehåll")}, [("navi-", "webb-"), ("gateur", "läsare"), ("serveur", "server"), ("recettes", "recept")])
again("lager", "layers", "De fyra lagren i TCP/IP", {"app": ("applikationslagret", "tjänstens språk: HTTP, DNS, mejl"), "tra": ("transportlagret", "numrerar paketen: TCP"), "int": ("internetlagret", "hittar vägen med IP-adresser"), "lnk": ("länklagret", "kabel eller wifi")}, [(">send<", ">ut<"), (">get<", ">in<"), ("Application", "Applikation"), ("Transport", "Transport"), (">Link<", ">Länk<")])
again("resan", "viaje_es", "En förfrågan på resa", {"mo": ("mobil", "här börjar förfrågan"), "ro": ("routern hemma", "dörren ut från hemmet"), "pr": ("internetleverantör", "kopplar hemmet till internet"), "ca": ("sjökabel", "optisk fiber på havets botten"), "se": ("server", "skickar tillbaka sidan"), "dn": ("DNS-server", "slår upp namnet och ger adressen")})
again("https", "https_fr", "Så börjar en HTTPS-anslutning", {"ce": ("certifikat", "visar vem webbplatsen tillhör"), "cl": ("krypterad sessionsnyckel", "gäller bara det här samtalet"), "da": ("krypterade data", "oläsliga för den som lyssnar")}, [("client", "klient"), ("serveur", "server")])
again("trad", "arbre_fr", "Ett binärt sökträd", {"ra": ("rot", "noden utan förälder"), "no": ("inre nod", "har både förälder och barn"), "fe": ("löv", "nod utan barn"), "sa": ("höger delträd", "allt här är större än roten")})
again("samsort", "fusion_fr", "Samsortering (merge sort)", {"de": ("delning", "på mitten varje gång"), "un": ("listor med ett element", "är alltid sorterade"), "fu": ("sammanslagning", "ta det minsta av de två första"), "re": ("resultat", "hela listan i ordning")})
again("anropsstack", "id_panggil", "Anropsstacken för f(3)", {"da": ("basfall", "svarar direkt"), "tu": ("väntande anrop", "kan inte bli klart ännu"), "pe": ("första anropet", "börjar först, blir klart sist"), "ha": ("värden på väg tillbaka", "varje svar lämnas till anropet som väntar under")})
again("simulering", "id_simulasi", "Varvet i en simulering", {"pa": ("parameter", "ett tal du väljer från början"), "es": ("starttillstånd", "läget vid tiden noll"), "pt": ("stegregel", "det som ändras varje steg"), "re": ("upprepning", "med det nya värdet"), "va": ("validering", "stämmer det med mätningar?")}, [("laju", "takt"), ("50 pasien", "50 hägrar"), ("cocok?", "rimligt?")])
again("tabeller", "tablas_es", "Två tabeller som hör ihop", {"li": ("relation", "vilka rader som hör ihop"), "pk": ("primärnyckel", "samma värde finns aldrig två gånger"), "fk": ("främmande nyckel", "pekar på en rad i den andra tabellen"), "at": ("fältnamn", "beskriver kolumnen"), "va": ("post", "en rad med värden")}, [("Préstamo", "Lån"), ("Alumno", "Elev"), ("id_al", "elev_id"), ("libro", "bok"), ("nombre", "namn"), ("Platero", "Rymden"), ("Nada", "Isen"), ("Irene", "Ebba"), ("Samir", "Elias")])
again("mejl", "phish", "Ett mejl som vill lura dig", {"sen": ("konstig avsändare", "adressen är inte bankens"), "hey": ("opersonlig hälsning", "de vet inte vad du heter"), "urg": ("tidspress", "du ska inte hinna tänka"), "lin": ("falsk länk", "leder till en kopia av bankens sida"), "ask": ("vill ha lösenordet", "det ber ingen bank om"), "att": ("farlig bilaga", "egentligen ett program: .exe")}, [("From: MyBank", "Från: Banken"), ("help@", "hjalp@"), ("Dear customer,", "Bästa kund,"), ("Act NOW or lose your account!", "Svara NU annars spärras kontot!"), ("Click here to log in", "Klicka här för att logga in"), ("Send us your password", "Skicka ditt lösenord"), ("bill.pdf", "faktura.pdf")])
again("inlagg", "noticia_es", "Ett inlägg som sprids", {"cu": ("konto", "vem står bakom?"), "fe": ("datum", "är det gammalt?"), "ti": ("skrikig rubrik", "spelar på känslor"), "im": ("bild", "kan komma från något helt annat"), "ll": ("uppmaning att dela", "bråttom är en varningssignal"), "bo": ("knappar", "varje delning sprider det vidare")}, [("noticias_24h_xx", "nyheter_24h_xx"), ("¡LO QUE NO TE CUENTAN!", "DET HÄR DÖLJER DE!"), ("Comparte antes de que lo borren", "Dela innan det tas bort")])
again("licenser", "licencias_es", "Villkoren i Creative Commons", {"by": ("erkännande (BY)", "ange alltid upphovspersonen"), "nc": ("ickekommersiell (NC)", "får inte användas för att tjäna pengar"), "nd": ("inga bearbetningar (ND)", "får inte ändras"), "sa": ("dela lika (SA)", "ditt verk får samma licens"), "pd": ("CC0", "fritt att använda hur du vill")})
again("git", "id_git", "Ett projekt i Git", {"co": ("commit", "en sparad version med kort beskrivning"), "ma": ("huvudgren", "versionen som alltid ska fungera"), "ca": ("egen gren", "här provar du något nytt"), "me": ("sammanfogning (merge)", "grenarna blir en igen"), "ko": ("konflikt", "två har ändrat samma rad: ni måste välja")}, [("perbaiki tombol kirim", "rätta skicka-knappen"), ("“", "”")])
again("vektor", "trd-vektor", "Samma stjärna i två filer", {"pi": ("rasterbild", "byggd av pixlar"), "bp": ("förstorad rasterbild", "trappsteg i kanten"), "ve": ("vektorbild", "sparad som punkter och linjer"), "bv": ("förstorad vektorbild", "lika skarp som förut"), "ok": ("förstoring", "samma sak görs med båda")})
again("hus", "vnd-nhathongminh", "Sommarstugan på distans", {"nh": ("temperatursensor", "mäter så att rören inte fryser"), "dk": ("styrenhet", "jämför mätvärdet med tröskelvärdet"), "qu": ("fläkt", "ställdon som flyttar luften"), "cu": ("dörrsensor", "märker om dörren öppnas"), "dt": ("mobil", "visar läget var du än är"), "wf": ("radiovågor", "bär data utan sladd")})
again("halvadderare", "halb_de", "En halvadderare", {"a": ("insignal A", "första biten"), "b": ("insignal B", "andra biten"), "x": ("XOR-grind", "räknar ut summan"), "u": ("AND-grind", "känner av 1 och 1"), "s": ("summa S", "biten du skriver ner"), "c": ("minnessiffra C", "blir 1 bara vid 1 + 1")}, [(">Ü<", ">C<")])
def box(x, y, w, h, c="#fff", r=5, s=2.2): return R(x, y, w, h, c, s, r)
def arrow(x1, y1, x2, y2, c=K, s=2.4):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: (x2 - 9 * math.cos(a + d), y2 - 9 * math.sin(a + d)); u, v = q(.5), q(-.5)
    return P("M%d,%dL%d,%d" % (x1, y1, x2, y2), "none", s, c) + P("M%.1f,%.1fL%d,%dL%.1f,%.1f" % (u + (x2, y2) + v), "none", s, c)
PIC["sed-pant"] = ("Pantautomaten", R(0, 214, 360, 26, "#dcd9d0", 0) + R(70, 14, 220, 202, "#4f9a6b", 2.8, 6) + T(180, 32, "PANT", 18, "#fff"), [
 ("in", "öppning med band", "ställdon: rullar in burken", E(136, 92, 36, 36, "#23303a", 3, "#d9e2e6") + R(104, 98, 64, 10, "#8b98a1", 1.6) + R(124, 74, 26, 24, "#c9d3d8", 1.8, 4) + P("M126,84h22", "none", 3, RD), 34, 92),
 ("la", "streckkodsläsare", "sensor: ser vilken sorts förpackning det är", R(120, 48, 32, 10, "#ffb3a6", 2, 2) + P("M136,58v10", "none", 2.4, RD), 100, 50),
 ("sk", "skärm", "utdata: visar antal och summa", R(196, 48, 78, 46, "#dff0fb", 2.4, 4) + T(235, 63, "12 st", 13) + T(235, 82, "16 kr", 14), 316, 70),
 ("kn", "knapp", "indata: jag är klar", E(235, 118, 14, 14, YL, 2.4) + T(235, 119, "KLAR", 8), 316, 118),
 ("st", "styrdator", "jämför koden med ett register och räknar ihop", R(92, 148, 70, 44, "#2f3d45", 2.4, 4) + R(114, 160, 26, 20, "#8fd0a8", 1.6) + P("M100,164h14M100,176h14M140,164h14M140,176h14", "none", 1.8, "#c9ced2"), 40, 172),
 ("kv", "kvittoskrivare", "utdata: papper att lösa in i kassan", R(196, 148, 78, 14, "#23303a", 2, 3) + P("M210,158h50v38l-6,-5l-7,5l-6,-5l-7,5l-6,-5l-7,5l-11,-5Z", "#fff", 1.8) + P("M218,170h32M218,178h22", "none", 2, "#9aa7af"), 316, 170)])
def o(x, y, n): return P("M%d,%dq6,-18 24,-16q26,-6 28,12q4,16 -22,16q-30,4 -30,-12Z" % (x - 26, y), "#9bc48a", 2) + T(x, y, n, 13)
PIC["sed-farjor"] = ("Färjorna mellan öarna", R(0, 0, 360, 240, "#cfe6f3", 0) + P("M66,64L188,46M188,46L300,104M66,64L118,176M118,176L300,104M118,176L262,198", "none", 3.4, "#3f6f8f") + o(188, 46, "B") + o(118, 176, "C") + o(300, 104, "D"), [
 ("no", "nod", "en ö där färjan lägger till", o(66, 64, "A"), 30, 38),
 ("ka", "kant", "en färjelinje mellan två öar", dash(P("M212,54L276,92", "none", 5, GN), "9 5") + HIT(246, 72, 32, 10), 262, 58),
 ("vi", "vikt", "restiden i minuter", R(66, 110, 46, 20, "#fff", 1.6, 6) + T(89, 121, "35 min", 12), 46, 142),
 ("gr", "nod med grad 1", "bara en linje går hit", o(262, 198, "E") + dash(E(262, 198, 38, 24, "none", 2.4), "6 4"), 320, 214),
 ("va", "väg", "flera kanter efter varandra", dash(P("M144,166L274,114", "none", 5, RD), "9 5") + HIT(204, 142, 48, 10), 226, 160)])
PIC["sed-kolapp"] = ("Brickorna och kön i matsalen", P("M0,216H360", "none", 2.6, G) + R(300, 130, 56, 86, "#dfe9ee", 2.4) + P("M294,130h66", "none", 5, G) + T(328, 152, "LUNCH", 12) + E(328, 122, 18, 7, "#d98c4a", 2), [
 ("ov", "överst i stacken", "här verkar både push och pop", R(16, 140, 104, 12, "#a9cdf0", 2.4, 5), 160, 136),
 ("bo", "botten av stacken", "lades först och tas sist", R(16, 194, 104, 12, "#e6b98c", 2.4, 5) + R(16, 176, 104, 12, "#bfe6cb", 2.4, 5) + R(16, 158, 104, 12, "#ffe9a8", 2.4, 5) + HIT(68, 200, 52, 8), 160, 204),
 ("fr", "först i kön", "får mat härnäst: dequeue", E(274, 158, 9, 10, "#f3cfa8", 2) + P("M263,216v-28q11,-22 22,0v28", "#5a8fd0", 2), 268, 126),
 ("si", "sist i kön", "hit går den som kommer: enqueue", E(206, 164, 8, 9, "#e8b98c", 2) + P("M196,216v-24q10,-20 20,0v24", "#e0a03a", 2) + E(240, 162, 8, 9, "#c98d5a", 2) + P("M230,216v-26q10,-20 20,0v26", GN, 2) + HIT(206, 190, 12, 28), 196, 142)])
RU = {"R": "M0,24V0L10,6L1,12L11,24", "U": "M0,24V0Q10,4 10,24", "N": "M5,24V0M0,9L10,15", "A": "M5,24V0M5,3L12,8M5,10L12,15"}
def runa(c, x, y, s=2.8, col="#a3342a"):
    import re
    d = re.sub(r"([MLQVH ])(-?\d+)(?:,(-?\d+))?", lambda m: (m.group(1) + ("%d,%d" % (x + int(m.group(2)), y + int(m.group(3))) if m.group(3) is not None else "%d" % ((y if m.group(1) == "V" else x) + int(m.group(2))))), RU[c]); return P(d, "none", s, col)
PIC["sed-runor"] = ("Två koder för samma ord", P("M18,226Q8,60 62,22Q112,2 146,46Q174,120 158,226Z", "#c9ccc6", 2.8) + T(270, 24, "tecken = tal = bitar", 13), [
 ("ru", "runor", "ett tecken för varje ljud, ristade i sten", "".join(runa(c, 44 + i * 26, 92) for i, c in enumerate("RUNA")), 90, 70),
 ("bo", "latinska bokstäver", "samma ord, andra tecken", T(86, 158, "RUNA", 26, "#3b4148"), 90, 190),
 ("ta", "tabell med koder", "alla måste använda samma, annars blir det obegripligt", R(194, 44, 60, 128, "#fff", 2.2, 3) + "".join(T(210, 60 + i * 32, c, 16) + T(236, 60 + i * 32, n, 15) for i, (c, n) in enumerate((("R", "82"), ("U", "85"), ("N", "78"), ("A", "65")))), 222, 188),
 ("bi", "bitar", "talen skrivna med 0 och 1, åtta i varje byte", "".join(T(306, 60 + i * 32, format(n, "08b"), 14, B) for i, n in enumerate((82, 85, 78, 65))) + HIT(306, 108, 44, 62), 308, 188)])
PIC["sed-fonster"] = ("Ett grafiskt program", R(34, 12, 292, 214, "#f5f6f7", 2.8, 6), [
 ("ti", "titelrad", "visar programmets namn", P("M34,34V18q0,-6 6,-6H320q6,0 6,6V34Z", B, 2.4) + T(110, 24, "Fikalistan", 13, "#fff") + T(312, 24, "x", 14, "#fff"), 210, 24),
 ("la", "etikett (Label)", "text som användaren bara läser", T(84, 62, "Ditt namn:", 14) + HIT(84, 62, 42, 11), 84, 82),
 ("en", "textfält (Entry)", "här skriver användaren", R(136, 50, 136, 26, "#fff", 2.2, 3) + T(166, 64, "Alva", 14) + P("M184,54v18", "none", 1.8), 300, 64),
 ("ch", "kryssruta", "är på eller av", R(136, 96, 18, 18, "#fff", 2.2, 2) + P("M139,105l5,6l8,-13", "none", 2.8, GN) + T(196, 106, "vill ha bulle", 12), 270, 106),
 ("bu", "knapp (Button)", "ett klick här är en händelse", R(136, 134, 90, 30, "#ffd98a", 2.4, 5) + T(181, 150, "Lägg till", 14) + P("M212,152l16,16l-7,0l4,9l-4,2l-4,-9l-5,5Z", "#fff", 1.8), 262, 150),
 ("ou", "svar till användaren", "ändras av händelsehanteraren", R(50, 184, 260, 28, "#dff0e4", 1.8, 4) + T(150, 199, "3 bullar beställda", 13), 268, 199)])
def cl(x, y, w, n, a, c): return R(x, y, w, 22, c, 2.2) + T(x + w / 2, y + 12, n, 14) + "".join(T(x + w / 2, y + 34 + i * 16, t, 12) for i, t in enumerate(a))
PIC["sed-klasser"] = ("Klassdiagram för en uthyrning", R(110, 10, 140, 78, "#fff", 2.4) + R(20, 146, 134, 66, "#fff", 2.4) + R(206, 146, 134, 66, "#fff", 2.4), [
 ("su", "superklass", "har det som är gemensamt", R(110, 10, 140, 24, "#cfe3f7", 2.4) + T(180, 23, "Fordon", 15), 288, 22),
 ("at", "attribut", "data som varje objekt har", T(180, 48, "namn, pris", 13) + HIT(180, 48, 60, 9), 86, 48),
 ("me", "metod", "något objektet kan göra", P("M112,60H248", "none", 1.6) + T(180, 74, "hyra(dagar)", 13) + HIT(180, 75, 60, 9), 284, 76),
 ("pi", "arvspil", "pekar uppåt: är en sorts", P("M87,146V120H180V104M273,146V120H180", "none", 2.6) + P("M172,104l8,-15l8,15Z", "#fff", 2.4) + HIT(180, 112, 100, 14), 212, 106),
 ("sb", "subklass", "ärver allt från klassen ovanför", R(20, 146, 134, 24, "#d9efd9", 2.4) + T(87, 159, "Kajak", 15) + T(87, 190, "antal_platser", 12), 30, 134),
 ("ov", "överskriven metod", "samma namn men eget innehåll", R(206, 146, 134, 24, "#d9efd9", 2.4) + T(273, 159, "Elcykel", 15) + R(214, 180, 118, 22, YL, 1.6, 3) + T(273, 192, "hyra(dagar)", 13), 273, 224)])
def nod(x, v, c="#fff"): return R(x, 92, 44, 34, c, 2.4, 3) + R(x + 44, 92, 20, 34, "#e8edf0", 2.4, 3) + T(x + 22, 110, v, 16) + E(x + 54, 109, 3.4, 3.4, K, 0)
PIC["sed-lankad"] = ("En länkad lista", T(180, 26, "Nya noden sätts in genom att två pekare ändras", 12, "#59646c") + nod(206, "18"), [
 ("hu", "huvud (head)", "här börjar man alltid", T(40, 60, "start", 14, B) + arrow(40, 68, 40, 90, B) + nod(18, "4", "#d5e6f7"), 26, 146),
 ("da", "värde", "det noden sparar", nod(112, "9") + HIT(134, 109, 22, 17), 134, 76),
 ("pe", "pekare", "visar var nästa nod finns", arrow(72, 109, 110, 109, RD) + arrow(260, 109, 298, 109, RD) + HIT(280, 109, 20, 12), 280, 84),
 ("sl", "slut (None)", "det finns ingen nästa", R(300, 94, 46, 30, "#eee", 2, 4) + T(323, 110, "None", 13), 324, 144),
 ("ny", "ny nod", "skjuts in utan att något annat flyttas", R(150, 176, 44, 34, YL, 2.4, 3) + R(194, 176, 20, 34, "#e8edf0", 2.4, 3) + T(172, 194, "12", 16) + arrow(204, 190, 228, 130, GN) + dash(arrow(166, 112, 172, 172, GN)), 120, 194)])
PIC["sed-hash"] = ("Skolans skåp som hashtabell", "".join(R(210, 14 + i * 30, 126, 26, "#fff", 2, 3) + T(196, 28 + i * 30, str(i), 14, "#59646c") for i in range(7)) + T(74, 24, "index = nyckel mod 7", 12), [
 ("ny", "nyckel", "det du söker med", R(16, 88, 58, 30, "#d5e6f7", 2.4, 5) + T(45, 104, "31", 17), 45, 74),
 ("ha", "hashfunktion", "räknar om nyckeln till en plats", E(124, 103, 34, 22, "#ffd98a", 2.4) + T(124, 104, "mod 7", 14) + arrow(74, 103, 90, 103), 124, 140),
 ("in", "index", "raden där värdet ska ligga: 3", arrow(158, 103, 186, 116, RD) + E(196, 118, 11, 11, "none", 2.4, RD), 176, 82),
 ("va", "sparat värde", "hittas direkt, utan att leta", R(210, 104, 126, 26, "#d9efd9", 2.2, 3) + T(273, 118, "31: Hugo", 13), 350, 118),
 ("ko", "kollision", "också 38 mod 7 = 3, tar nästa lediga", R(210, 134, 126, 26, "#ffd2c2", 2.2, 3) + T(273, 148, "38: Tyra", 13), 350, 148)])
PIC["sed-kedja"] = ("Från källkod till körning", T(180, 18, "Python och Java går den här vägen", 13, "#59646c"), [
 ("ka", "källkod", "text som människor skriver och läser", R(14, 44, 92, 62, "#fff", 2.4, 4) + T(60, 64, "for i in", 13) + T(60, 84, "range(3):", 13), 60, 122),
 ("ko", "kompilator", "översätter i förväg och hittar syntaxfel", arrow(108, 75, 130, 75) + E(162, 75, 30, 24, "#ffd98a", 2.4) + T(162, 76, "översätt", 11), 162, 112),
 ("by", "bytekod", "kompakt kod som inte beror på datorn", arrow(194, 75, 224, 75) + R(228, 44, 92, 62, "#e8edf0", 2.4, 4) + T(274, 64, "LOAD 3", 12) + T(274, 84, "CALL f", 12), 274, 122),
 ("vm", "virtuell maskin", "kör bytekoden, en för varje system", arrow(274, 132, 274, 148) + R(214, 152, 120, 44, "#cfe3f7", 2.4, 8) + T(274, 175, "tolkar rad för rad", 11), 346, 146),
 ("os", "operativsystem", "ger tillgång till minne, filer och skärm", arrow(212, 174, 186, 174) + R(98, 152, 84, 44, "#d9efd9", 2.4, 4) + T(140, 170, "filer, minne", 11) + T(140, 184, "skärm", 11), 140, 214),
 ("cp", "processor", "förstår bara maskinkod", arrow(96, 174, 74, 174) + R(24, 152, 46, 44, "#6b757d", 2.4, 3) + T(47, 175, "0101", 12, "#fff"), 46, 214)])
PIC["sed-tryexcept"] = ("Vägen genom try och except", E(180, 16, 10, 10, K, 0) + arrow(180, 26, 180, 40), [
 ("tr", "try", "här står det som kan gå fel", R(104, 42, 152, 34, "#cfe3f7", 2.4, 5) + T(180, 60, "n = int(input())", 13), 300, 60),
 ("ja", "inget fel", "fortsätter direkt med resten", arrow(120, 78, 84, 118, GN) + R(20, 120, 126, 30, "#d9efd9", 2.2, 5) + T(83, 136, "print(n * 2)", 13), 60, 98),
 ("ex", "except", "körs bara när just det felet uppstår", arrow(240, 78, 274, 118, RD) + R(210, 120, 134, 30, "#ffd2c2", 2.2, 5) + T(277, 136, "Skriv ett heltal!", 12), 310, 98),
 ("fi", "finally", "körs alltid, fel eller inte", arrow(84, 152, 140, 180) + arrow(276, 152, 220, 180) + R(112, 182, 136, 32, YL, 2.2, 5) + T(180, 199, "stäng filen", 13), 290, 198)])
PIC["sed-rackvidd"] = ("Vem ser variabeln?", R(20, 12, 320, 216, "#eef3f6", 2.6, 8) + T(110, 30, "hela programmet", 13, "#59646c"), [
 ("gl", "global variabel", "går att läsa överallt", R(40, 44, 92, 30, "#cfe3f7", 2.4, 5) + T(86, 60, "moms = 25", 13), 180, 60),
 ("fu", "funktionens räckvidd", "en egen värld medan anropet pågår", dash(R(40, 92, 176, 92, "#fff", 2.6, 6)) + T(128, 106, "def pris(x):", 13) + HIT(128, 104, 60, 9), 262, 100),
 ("pa", "parameter", "får sitt värde vid anropet", R(54, 122, 52, 28, "#d9efd9", 2.2, 5) + T(80, 137, "x = 80", 12), 30, 150),
 ("lo", "lokal variabel", "försvinner när funktionen är klar", R(120, 122, 82, 28, YL, 2.2, 5) + T(161, 137, "svar = 100", 12), 250, 138),
 ("re", "returvärde", "det enda som kommer ut", arrow(210, 170, 262, 196, RD) + R(264, 184, 60, 28, "#fff", 2.2, 5) + T(294, 199, "100", 14), 226, 206)])
def recv(src, x, y, words, h):
    d = dict(CB[src]); d["x"], d["y"] = x, y; c = [list(q) for q in d["c"]][:len(words)]
    for q, w in zip(c, words): q[0], q[3] = w
    d["c"] = c; d["h"] = h; return d
CV["sed-sokkurva"] = recv("searchgrow", "antal element", "jämförelser i värsta fall", [("Blå linje: linjär sökning. Röd: binärsökning. Dra kulan dit där metoderna gör <b>nästan lika mycket</b> jobb.", "Med en kort lista spelar valet ingen roll."), ("Blå linje: linjär sökning. Röd: binärsökning. Dra kulan dit där binärsökning sparar <b>mest</b>.", "Dubbelt så lång lista ger dubbelt jobb för linjär sökning men bara ett steg till för binärsökning.")], "Titta på avståndet mellan linjerna.")
CV["sed-sortkurva"] = recv("sortgrow", "antal element", "antal steg", [("Blå linje: urvalssortering. Röd: samsortering. Dra kulan dit där samsortering är <b>mycket snabbare</b>.", "O(n²) drar ifrån O(n log n). Ju längre lista, desto större skillnad."), ("Blå linje: urvalssortering. Röd: samsortering. Dra kulan dit där skillnaden är <b>nästan noll</b>.", "Med några få element går allt fort.")], "Var ligger linjerna tätt ihop?")
CV["sed-karnor"] = recv("amdahl", "antal processorer", "uppsnabbning", [("Dra kulan dit där en processor till hjälper <b>mycket</b>.", "Här finns det fortfarande gott om arbete att dela på."), ("Dra kulan dit där en processor till <b>knappt märks</b>.", "Nu är det delen som måste göras i följd som bestämmer tiden.")], "Brant kurva betyder att varje ny processor gör nytta.")
CV["sed-losen"] = dict(cv("antal tecken", "tid att prova alla lösenord", [[0, 2], [28, 3], [48, 6], [63, 13], [77, 31], [89, 64], [100, 98]], [["Dra kulan dit där ett tecken till <b>knappt gör någon skillnad</b>.", 0, 44, "Korta lösenord provar ett program igenom på ett ögonblick."], ["Dra kulan dit där ett tecken till gör attacken <b>mycket längre</b>.", 72, 100, "Varje tecken multiplicerar antalet möjligheter. Därför slår längd krångliga tecken."]]), sm=1, h="Var är kurvan platt och var är den brant?")
CV["sed-rykte"] = dict(cv("timmar efter inlägget", "hur många som sett det", [[0, 2], [14, 10], [28, 42], [42, 75], [62, 91], [82, 96], [100, 97]], [["Dra kulan dit där inlägget sprids <b>snabbast</b>.", 16, 40, "Var och en skickar det till flera grupper. En rättelse nästa dag når inte lika många."], ["Dra kulan dit där spridningen <b>nästan har stannat</b>.", 68, 100, "Nästan alla har sett det. Att radera hjälper inte mycket när det redan finns kopior."]]), sm=1, h="Snabbt betyder brant, inte högt.")
CV["sed-population"] = dict(cv("år", "antal ejdrar i modellen", [[0, 4], [20, 8], [40, 16], [60, 32], [80, 63], [90, 88], [100, 98]], [["Dra kulan dit där beståndet växer <b>långsammast</b>.", 0, 24, "I början är det få fåglar, så ökningen per år är liten."], ["Dra kulan dit där modellen nog <b>inte längre stämmer</b> med verkligheten.", 76, 100, "Så fort kan det inte fortsätta: mat och plats tar slut. Modellen saknar den gränsen."]]), sm=1, h="Samma procent varje år ger större och större steg.")
