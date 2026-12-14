# -*- coding: utf-8 -*-
"""Svenska årskurs 7–9."""
from se_sve import I, S5
import se_sve_gen as G
from se_sci import it
from ela_common import item_cs

ORDKL = ["[Hon|pron] [springer|verb] [snabbt|adv] [till|prep] [skolan|subst].", "[Två|rakn] [katter|subst] [sover|verb] [i|prep] [soffan|subst].",
         "[Oj|interj], [vad|adv] [kallt|adj] [det|pron] [är|verb]!", "[Jag|pron] [stannar|verb] [hemma|adv] [eftersom|subj] [jag|pron] [är|verb] [sjuk|adj].",
         "[Lisa|subst] [och|konj] [Ali|subst] [läser|verb] [ofta|adv].", "[Den|pron] [röda|adj] [bilen|subst] [står|verb] [utanför|prep] [huset|subst].",
         "[Vi|pron] [åt|verb] [tre|rakn] [bullar|subst] [men|konj] [var|verb] [hungriga|adj].", "[Aj|interj], [jag|pron] [slog|verb] [mig|pron]!",
         "[Hunden|subst] [väntade|verb] [tålmodigt|adv] [vid|prep] [dörren|subst].", "[Om|subj] [det|pron] [regnar|verb] [stannar|verb] [vi|pron] [inne|adv].",
         "[Första|rakn] [dagen|subst] [var|verb] [mycket|adv] [spännande|adj].", "[Han|pron] [log|verb] [fast|subj] [han|pron] [var|verb] [ledsen|adj].",
         "[Hej|interj], [kommer|verb] [du|pron] [i|prep] [morgon|subst]?", "[Mormor|subst] [stickar|verb] [en|rakn] [varm|adj] [tröja|subst].",
         "[Vi|pron] [kan|verb] [cykla|verb] [eller|konj] [gå|verb].", "[Fåglarna|subst] [flög|verb] [högt|adv] [över|prep] [sjön|subst]."]
ORDKL_L = {"subst": "substantiv", "verb": "verb", "adj": "adjektiv", "adv": "adverb", "pron": "pronomen", "prep": "preposition", "konj": "konjunktion",
           "subj": "subjunktion", "rakn": "räkneord", "interj": "interjektion"}
ORDKL_T = [("substantiv", "namn på saker, personer, djur och företeelser"), ("verb", "vad någon gör eller vad som händer"), ("adjektiv", "beskriver hur något är"),
           ("adverb", "beskriver hur, var eller när något sker"), ("pronomen", "ersätter ett substantiv"), ("preposition", "visar läge eller förhållande, som i och på"),
           ("konjunktion", "binder ihop ord och huvudsatser, till exempel men och eller"), ("subjunktion", "inleder en bisats, som att och eftersom"),
           ("räkneord", "anger antal eller ordning"), ("interjektion", "utrop och ljudord, som oj och aj")]
ORDKL_G = {"prepositioner": ["i", "på", "under", "över", "bakom", "framför", "mellan", "genom"], "adverb": ["snabbt", "ofta", "hemma", "aldrig", "inte", "mycket", "kanske", "där"],
           "räkneord": ["tre", "sju", "hundra", "första", "andra", "tionde", "en miljon", "tjugo"], "interjektioner": ["oj", "aj", "hej", "usch", "fy", "hurra", "aha", "pang"]}

PERSP = [("Jag hörde ett ljud och sprang till fönstret.", "jagberättare"), ("Jag har aldrig varit så rädd som den natten.", "jagberättare"),
         ("Sara såg på klockan. Varför ringde han inte? Hon kände sig ensam.", "tredjepersonsberättare med inre synvinkel"),
         ("Omar gick hem. Han var orolig för provet i morgon.", "tredjepersonsberättare med inre synvinkel"),
         ("Medan Sara väntade, satt Omar på tåget och hans mamma låg sömnlös.", "allvetande berättare"),
         ("Ingen av dem visste att stormen skulle komma, men berättaren vet allt om alla.", "allvetande berättare"),
         ("Mannen gick in i rummet. Han satte sig. Han tittade ut genom fönstret.", "yttre synvinkel"),
         ("Kvinnan öppnade dörren och ställde ner väskan. Hon sa ingenting.", "yttre synvinkel")]
PERSP += [("Jag visste att jag borde ha sagt nej.", "jagberättare"), ("Vi var bara tolv år när vi hittade grottan, och jag minns allt.", "jagberättare"),
          ("Lina tittade på brevet. Hade hon läst rätt? Hjärtat bultade.", "tredjepersonsberättare med inre synvinkel"),
          ("Erik frös. Han undrade om någon skulle sakna honom.", "tredjepersonsberättare med inre synvinkel"),
          ("Ingen i byn anade vad grannen planerade, men prästen hade sina misstankar och barnen visste mer än alla.", "allvetande berättare"),
          ("Pojken trodde att han var ensam. Han visste inte att hans syster följde efter, och att hon också var rädd.", "allvetande berättare"),
          ("En man stod vid bussen. Han tittade på klockan och tände en cigarett.", "yttre synvinkel"),
          ("Flickan sprang över gatan. En bil tutade. Hon stannade inte.", "yttre synvinkel")]
PERSP = PERSP[:4] + [PERSP[4], ("Medan Lina sov, smög hennes bror ut och grannen ringde polisen.", "allvetande berättare")] + PERSP[6:]
PERSP = [p for i, p in enumerate(PERSP) if p[0] not in [q[0] for q in PERSP[:i]]]
TEKNIK = [("tillbakablick", "berättelsen hoppar bakåt i tiden"), ("framåtblick", "berättelsen antyder vad som ska hända senare"), ("cliffhanger", "ett kapitel slutar mitt i spänningen"),
          ("gestaltning", "visar känslor genom handlingar i stället för att säga dem rakt ut"), ("miljöbeskrivning", "beskriver var och när berättelsen utspelar sig"),
          ("dialog", "personerna pratar med varandra"), ("inre monolog", "visar personens tankar"), ("öppet slut", "läsaren får själv fundera på hur det slutar"),
          ("parallellhandling", "två händelser berättas omväxlande"), ("in medias res", "berättelsen börjar mitt i handlingen")]
GESTALT = {"gestaltning": ["Hon bet sig i läppen och vände bort blicken.", "Han slog näven i bordet.", "Hennes händer darrade när hon tog i handtaget.", "Han log så att hela ansiktet sprack upp.", "Hon drog täcket över huvudet och vägrade gå upp.",
                         "Han gäspade stort och gnuggade sig i ögonen.", "Hon hoppade upp och ner och klappade i händerna.", "Han tittade ner i golvet och sa ingenting."],
           "en känsla som berättas rakt ut": ["Hon var ledsen.", "Han var arg.", "Hon var rädd.", "Han var glad.", "Hon var trött.", "Han var nervös.", "Hon var förvånad.", "Han var besviken."]}
KALL = [("äkthet", "är källan det den utger sig för att vara?"), ("tid", "hur gammal är informationen?"), ("beroende", "är uppgiften hämtad från en annan källa?"),
        ("tendens", "vill avsändaren påverka läsaren åt ett visst håll?"), ("avsändare", "vem står bakom texten?"), ("syfte", "varför är texten skriven?")]
KALLTYP = {"källor som ofta är trovärdiga": ["en myndighets webbplats", "ett uppslagsverk", "en forskningsrapport", "en nyhetsartikel från en känd tidning", "statistik från SCB", "en lärobok"],
           "källor att vara extra försiktig med": ["ett anonymt inlägg i sociala medier", "en reklamannons", "en kedjebrev-länk", "en okänd blogg utan källor", "ett klipp utan avsändare", "en sida som säljer det den skriver om"]}
FALSK = [("Klickbete", "en rubrik som lockar till klick men lovar mer än texten ger"), ("Desinformation", "falsk information som sprids med avsikt"),
         ("Filterbubbla", "när du bara ser innehåll som bekräftar det du redan tycker"), ("Deepfake", "en fejkad video eller bild skapad med AI"),
         ("Faktagranskning", "att kontrollera om ett påstående stämmer"), ("Primärkälla", "en källa från den som själv var med eller gjorde undersökningen"),
         ("Sekundärkälla", "en källa som återger vad någon annan har sagt eller skrivit")]
ORDBILD = [("olycklig", "prefix"), ("omöjlig", "prefix"), ("missförstå", "prefix"), ("återvinna", "prefix"), ("förbjuda", "prefix"), ("ovän", "prefix"),
           ("vänskap", "suffix"), ("läsbar", "suffix"), ("lärare", "suffix"), ("glädje", "suffix"), ("frihet", "suffix"), ("målning", "suffix"),
           ("fotboll", "sammansättning"), ("skolväska", "sammansättning"), ("solros", "sammansättning"), ("tandläkare", "sammansättning"), ("bokhylla", "sammansättning"), ("regnkappa", "sammansättning")]
AFFIX = [("o-", "inte (olycklig)"), ("miss-", "fel (missförstå)"), ("åter-", "igen (återvända)"), ("-bar", "går att (läsbar)"), ("-het", "bildar substantiv (frihet)"),
         ("-skap", "bildar substantiv (vänskap)"), ("-are", "en person som gör något (lärare)"), ("-ig", "bildar adjektiv (solig)"), ("van-", "dåligt eller fel (vanskött)"),
         ("för-", "ändrar betydelsen (förbjuda, förklara)"), ("-lös", "utan (hjälplös)"), ("-ning", "bildar substantiv av verb (målning)")]
SARSKR = [("Vi köpte en kycklingsallad.", ["Vi köpte en kyckling sallad.", "Vi köpte en kyckling-sallad.", "Vi köpte en kycklings allad."]),
          ("Jag är en hundägare.", ["Jag är en hund ägare.", "Jag är en hund-ägare.", "Jag är en hundä gare."]),
          ("Hon är en duktig fotbollsspelare.", ["Hon är en duktig fotbolls spelare.", "Hon är en duktig fot bollsspelare.", "Hon är en duktig fotboll spelare."]),
          ("Vi har ett rökfritt kontor.", ["Vi har ett rök fritt kontor.", "Vi har ett rök-fritt kontor.", "Vi har ett rökf ritt kontor."]),
          ("Köp en sjuksköterskeuniform.", ["Köp en sjuk sköterskeuniform.", "Köp en sjuksköterske uniform.", "Köp en sjuk sköterske uniform."]),
          ("Det är en skolbuss.", ["Det är en skol buss.", "Det är en skol-buss.", "Det är en sko lbuss."]),
          ("Jag vill ha en äppelpaj.", ["Jag vill ha en äppel paj.", "Jag vill ha en äppel-paj.", "Jag vill ha en äpp elpaj."]),
          ("Han är en bra kock.", ["Han är en brakock.", "Han är en bra-kock.", "Hanär en bra kock."]),
          ("Vi åkte till en badstrand.", ["Vi åkte till en bad strand.", "Vi åkte till en bad-strand.", "Vi åkte till en ba dstrand."]),
          ("Hon har en vinterjacka.", ["Hon har en vinter jacka.", "Hon har en vinter-jacka.", "Hon har en vint erjacka."]),
          ("Vi har ett glutenfritt bröd.", ["Vi har ett gluten fritt bröd.", "Vi har ett gluten-fritt bröd.", "Vi har ett glut enfritt bröd."]),
          ("Han köpte en kassapåse.", ["Han köpte en kassa påse.", "Han köpte en kassa-påse.", "Han köpte en kas sapåse."]),
          ("Det är en lättläst bok.", ["Det är en lätt läst bok.", "Det är en lätt-läst bok.", "Det är en lättl äst bok."]),
          ("Hon är en kortklippt tjej.", ["Hon är en kort klippt tjej.", "Hon är en kort-klippt tjej.", "Hon är en kor tklippt tjej."]),
          ("Vi ska till tandläkaren.", ["Vi ska till tand läkaren.", "Vi ska till tand-läkaren.", "Vi ska till tan dläkaren."]),
          ("Han äter en köttbulle.", ["Han äter en kött bulle.", "Han äter en kött-bulle.", "Han äter en kö ttbulle."]),
          ("Vi spelar på en konstgräsplan.", ["Vi spelar på en konst gräsplan.", "Vi spelar på en konstgräs plan.", "Vi spelar på en konst gräs plan."]),
          ("Det är en brunhårig hund.", ["Det är en brun hårig hund.", "Det är en brun-hårig hund.", "Det är en bru nhårig hund."])]

LYRIK = [("rim", "ord som låter likadant i slutet"), ("rytm", "mönstret av betonade och obetonade stavelser"), ("strof", "en grupp versrader, som en vers i en sång"),
         ("versrad", "en rad i en dikt"), ("refräng", "en del som upprepas"), ("allitteration", "flera ord börjar med samma ljud"), ("fri vers", "en dikt utan fast rim och rytm"),
         ("haiku", "en dikt med tre rader och 5, 7 och 5 stavelser"), ("sonett", "en dikt med fjorton rader"), ("limerick", "en skämtsam dikt med fem rader")]
RIMSCH = [("aabb", "parrim"), ("abab", "korsrim"), ("abba", "omslutande rim"), ("aaba", "rimmönstret i en rubaiyat-strof")]
RIMSCH = RIMSCH[:3]
DIKTBILD = [("Natten är en svart katt.", "metafor"), ("Hon sjöng som en lärka.", "liknelse"), ("Månen tittade in genom fönstret.", "besjälning"),
            ("Svala, svarta, stilla sjön.", "allitteration"), ("Hjärtat är en ensam fågel.", "metafor"), ("Snön föll som fjäder.", "liknelse"),
            ("Träden sträckte sina armar mot himlen.", "besjälning"), ("Vinden var en vild häst.", "metafor"), ("Glittrande, glada, gyllene glas.", "allitteration"),
            ("Tankarna flög som fåglar.", "liknelse"), ("Staden sov.", "besjälning"), ("Sju sjösjuka sjömän.", "allitteration")]

SATS8 = ["[Mamma|s] [gav|p] [mig|io] [en present|do].", "[Läraren|s] [visade|p] [klassen|io] [en film|do].", "[Ali|s] [är|p] [glad|pv].",
         "[Lisa|s] [blev|p] [lärare|pv].", "[Vi|s] [skickade|p] [farmor|io] [ett vykort|do].", "[Huset|s] [är|p] [gammalt|pv].",
         "[Han|s] [lånade|p] [sin kompis|io] [en cykel|do].", "[Maten|s] [verkar|p] [god|pv].", "[Hon|s] [berättade|p] [barnen|io] [en saga|do].",
         "[Tim|s] [heter|p] [egentligen|a] [Timoteus|pv].", "[Jag|s] [köpte|p] [min syster|io] [en bok|do] [i går|a].", "[Vädret|s] [blev|p] [plötsligt|a] [kallt|pv].",
         "[Pappa|s] [lagade|p] [oss|io] [middag|do].", "[Hunden|s] [ser|p] [trött|pv] [ut|p].", "[Grannen|s] [erbjöd|p] [oss|io] [hjälp|do].",
         "[Ella|s] [förblev|p] [lugn|pv].", "[Tränaren|s] [gav|p] [laget|io] [nya tröjor|do].", "[Moa|s] [sålde|p] [grannen|io] [sin gamla cykel|do].",
         "[Kaffet|s] [har blivit|p] [kallt|pv].", "[Morfar|s] [läste|p] [barnbarnen|io] [en godnattsaga|do].", "[Rummet|s] [var|p] [mörkt|pv] [och tyst|pv].",
         "[Hon|s] [verkade|p] [trött|pv] [i går|a].", "[Vi|s] [önskade|p] [värden|io] [god jul|do].", "[Mina föräldrar|s] [köpte|p] [mig|io] [en dator|do]."]
SATS8_L = {"s": "subjekt", "p": "predikat", "do": "direkt objekt", "io": "indirekt objekt", "pv": "predikatsfyllnad", "a": "adverbial"}
RETORIK = [("ethos", "talarens trovärdighet"), ("pathos", "känslor hos publiken"), ("logos", "fakta och logiska argument")]
RETEX = [("Som läkare i tjugo år har jag sett vad rökning gör.", "ethos"), ("Jag har forskat om detta i tio år.", "ethos"), ("Som tidigare elitidrottare vet jag vad träning kräver.", "ethos"),
         ("Tänk dig ett barn som fryser utan ett hem i vinter.", "pathos"), ("Vi kan inte låta våra djur lida längre!", "pathos"), ("Hennes ögon var fulla av tårar när hon såg skogen brinna.", "pathos"),
         ("Enligt SCB har cyklandet ökat med 20 procent.", "logos"), ("Om alla släcker lampan sparar vi energi, alltså sjunker kostnaden.", "logos"), ("Tre av fyra elever säger att de sover för lite.", "logos"),
         ("Jag har själv arbetat som lärare i femton år.", "ethos"), ("Som brandman har jag sett vad en glömd ljuslykta kan göra.", "ethos"),
         ("Föreställ dig att ingen kom till din födelsedag.", "pathos"), ("Det krossar mitt hjärta att se djuren i burarna.", "pathos"),
         ("En undersökning visar att 60 procent av eleverna vill ha längre lunch.", "logos"), ("Utsläppen minskade med en tredjedel när bilarna försvann.", "logos")]
STILFIG = [("Vill du verkligen ha en värld utan skog?", "retorisk fråga"), ("Vi ska kämpa i skolan, vi ska kämpa på jobbet, vi ska kämpa överallt.", "anafor"),
           ("Snabbt, säkert och enkelt.", "tretal"), ("Jag har sagt det tusen gånger.", "hyperbol"), ("Det är inte direkt dåligt.", "litotes"),
           ("Är det någon som tror att detta är rättvist?", "retorisk fråga"), ("Vi vill ha frihet, vi vill ha trygghet, vi vill ha framtid.", "anafor"),
           ("Bättre, billigare och bekvämare.", "tretal"), ("Det tog en evighet.", "hyperbol"), ("Han är inte den smartaste.", "litotes"),
           ("Ska vi verkligen bara titta på?", "retorisk fråga"), ("Varje dag, varje timme, varje minut räknas.", "anafor"), ("Lugnt, tryggt och tryggt igen.", "tretal"),
           ("Jag har en miljon saker att göra.", "hyperbol"), ("Det var inte helt fel.", "litotes"), ("Vi vill leva, vi vill lära, vi vill längta.", "anafor")]
STILFIG = [x for x in STILFIG if x[0] != "Lugnt, tryggt och tryggt igen."] + [("Fri, fräsch och fantastisk.", "tretal")]
STILDEF = [("retorisk fråga", "en fråga som inte kräver svar"), ("anafor", "flera meningar börjar med samma ord"), ("tretal", "tre saker räknas upp för att ge kraft"),
           ("hyperbol", "en kraftig överdrift"), ("litotes", "en underdrift där man säger mindre än man menar"), ("kontrast", "två motsatser ställs mot varandra")]
LAN = [("fönster", "latin"), ("skola", "latin"), ("kyrka", "grekiska"), ("präst", "latin"), ("köpman", "lågtyska"), ("borgmästare", "lågtyska"), ("handel", "lågtyska"),
       ("fru", "lågtyska"), ("byrå", "franska"), ("trottoar", "franska"), ("fåtölj", "franska"), ("paraply", "franska"), ("chaufför", "franska"),
       ("dator", "svenska (nybildning)"), ("jobb", "engelska"), ("mejl", "engelska"), ("träna", "engelska"), ("cool", "engelska"), ("deadline", "engelska"),
       ("tomat", "spanska"), ("kiosk", "turkiska"), ("schack", "persiska"), ("kaffe", "arabiska"), ("socker", "arabiska")]
LAN = [x for x in LAN if x[0] not in ("dator", "kyrka", "tomat", "kiosk", "schack")]
LANGRP = {"lågtyska lånord (Hansan, medeltiden)": ["köpman", "borgmästare", "handel", "fru", "betala", "frukost"],
          "franska lånord (1700-talet)": ["byrå", "trottoar", "fåtölj", "paraply", "chaufför", "parfym"],
          "engelska lånord (1900-talet och nu)": ["jobb", "mejl", "träna", "cool", "deadline", "chatta"]}
DRAMA = [("exposition", "presentation av personer och miljö"), ("konflikt", "ett problem eller en motsättning"), ("stegring", "spänningen ökar"),
         ("klimax", "höjdpunkten, där spänningen är störst"), ("upplösning", "konflikten löses"), ("anslag", "berättelsens första rader som väcker intresse"),
         ("vändpunkt", "när något oväntat ändrar handlingen")]
NOVELL = {"typiskt för en novell": ["kort berättelse", "få personer", "en central händelse", "snabbt anslag", "ofta öppet slut", "kort tid"],
          "typiskt för en roman": ["lång berättelse", "många personer", "flera handlingar", "kapitel", "lång tid", "utförlig miljöbeskrivning"]}
DEBATT = [("rubrik", "lockar läsaren och visar ämnet"), ("ingress", "en kort sammanfattning under rubriken"), ("tes", "skribentens huvudåsikt"),
          ("argument", "skäl som stöder tesen"), ("motargument", "skäl som talar emot tesen"), ("bemötande", "visar varför motargumentet inte håller"),
          ("uppmaning", "säger vad läsaren eller beslutsfattarna borde göra"), ("avsändare", "namn och titel på den som skriver")]

LITT = [("Fredmans epistlar", "Carl Michael Bellman"), ("Frithiofs saga", "Esaias Tegnér"), ("Röda rummet", "August Strindberg"),
        ("Nils Holgerssons underbara resa genom Sverige", "Selma Lagerlöf"), ("Doktor Glas", "Hjalmar Söderberg"), ("Kallocain", "Karin Boye"),
        ("Utvandrarna", "Vilhelm Moberg"), ("Pippi Långstrump", "Astrid Lindgren"), ("Kvinnor och äppelträd", "Moa Martinson"),
        ("Septemberlyran", "Edith Södergran"), ("Gösta Berlings saga", "Selma Lagerlöf"), ("Ett öga rött", "Jonas Hassen Khemiri"),
        ("Bröderna Lejonhjärta", "Astrid Lindgren"), ("Hemsöborna", "August Strindberg"), ("Godnatt jord", "Ivar Lo-Johansson")]
LITT = [x for x in LITT if x[0] != "Godnatt jord"] + [("Godnatt, jord", "Ivar Lo-Johansson")]
EPOK = [("Carl Michael Bellman", "upplysningstiden (1700-talet)"), ("Esaias Tegnér", "romantiken (tidigt 1800-tal)"), ("August Strindberg", "det moderna genombrottet (1880-talet)"),
        ("Selma Lagerlöf", "1890-talet och sekelskiftet"), ("Edith Södergran", "modernismen (1900-talet)"), ("Karin Boye", "modernismen (1900-talet)"),
        ("Moa Martinson", "arbetarlitteraturen"), ("Ivar Lo-Johansson", "arbetarlitteraturen"), ("Astrid Lindgren", "efterkrigstiden"), ("Tomas Tranströmer", "efterkrigstiden")]
LITTF = (["Selma Lagerlöf var den första kvinnan som fick Nobelpriset i litteratur.", "August Strindberg skrev Röda rummet.", "Astrid Lindgren skrev Pippi Långstrump.",
          "Tomas Tranströmer fick Nobelpriset i litteratur 2011.", "Vilhelm Moberg skrev om utvandringen till Amerika."],
         [("Pippi Långstrump skrevs av Selma Lagerlöf.", "Den skrevs av Astrid Lindgren."), ("Strindberg levde på 1500-talet.", "Strindberg levde 1849–1912."),
          ("Kallocain är en kärleksroman av Bellman.", "Kallocain är en dystopisk roman av Karin Boye."), ("Nils Holgersson reser med ett tåg genom Sverige.", "Han reser på en gås.")])
SPRHIST = [("runsvenska", "cirka 800–1225, runinskrifter på stenar"), ("fornsvenska", "cirka 1225–1526, landskapslagar skrivna med latinska bokstäver"),
           ("äldre nysvenska", "1526–1732, Nya testamentet på svenska och Gustav Vasas bibel"), ("yngre nysvenska", "1732–1900, Svenska Akademien och nya ordböcker"),
           ("nusvenska", "från 1900, stavningsreformen 1906 och du-reformen")]
SPRHIST2 = [("Gustav Vasas bibel", "1541"), ("Nya testamentet på svenska", "1526"), ("Svenska Akademien grundades", "1786"), ("Stavningsreformen (hv blev v)", "1906"),
            ("Then Swänska Argus av Olof von Dalin", "1732"), ("Första upplagan av SAOL", "1874"), ("Språklagen", "2009")]
SPRHIST_TF = (["Runor ristades i sten.", "Gustav Vasas bibel kom 1541.", "Svenska Akademien grundades av Gustav III.", "Stavningsreformen 1906 ändrade hvad till vad.", "Språklagen från 2009 säger att svenska är huvudspråk i Sverige."],
              [("Fornsvenska talades på 1900-talet.", "Fornsvenska talades ungefär 1225–1526."), ("Runor skrevs med kulspetspenna.", "Runor ristades i sten och trä."),
               ("Svenska Akademien grundades år 2000.", "Den grundades 1786."), ("Engelska har aldrig påverkat svenskan.", "Engelska har påverkat svenskan mycket.")])
MINOR = {"nationella minoritetsspråk i Sverige": ["finska", "samiska", "meänkieli", "romani chib", "jiddisch"],
         "andra språk som talas i Sverige": ["arabiska", "engelska", "persiska", "polska", "somaliska", "tigrinja", "tyska", "turkiska", "kurdiska"]}
SPRFAM = {"indoeuropeiska språk": ["svenska", "engelska", "tyska", "persiska", "hindi", "ryska", "spanska"],
          "finsk-ugriska (uraliska) språk": ["finska", "samiska", "ungerska", "estniska", "meänkieli"],
          "semitiska språk": ["arabiska", "hebreiska", "tigrinja", "amhariska"]}
NORDEN = [("Tack så mycket!", "svenska"), ("Tusen takk!", "norska"), ("Mange tak!", "danska"), ("Takk fyrir!", "isländska"), ("Hyvää päivää!", "finska"),
          ("Vad heter du?", "svenska"), ("Hva heter du?", "norska"), ("Hvad hedder du?", "danska"), ("Hvað heitir þú?", "isländska"), ("Mikä sinun nimesi on?", "finska"),
          ("Hej, hur mår du?", "svenska"), ("Hei, hvordan har du det?", "norska"), ("Hej, hvordan har du det?", "danska"), ("Hæ, hvernig hefur þú það?", "isländska"),
          ("Moi, mitä kuuluu?", "finska")]
RIKTIG = [("Var ska du åka?", ["Vart ska du åka?"], "Vart används vid rörelse: vart ska du åka? Var används vid plats: var bor du?"),
          ("Vart ska du åka?", ["Var ska du åka?"], "")]
SPRAKRIKT = [("___ bor du?", "Var", ["Vart", "Vars", "Varit"], "Var frågar efter plats."), ("___ ska du gå?", "Vart", ["Var", "Vars", "Varit"], "Vart frågar efter riktning."),
             ("Hon är längre än ___.", "jag", ["mig", "mej", "min"], "Testa: längre än jag är."), ("Han hjälpte ___.", "mig", ["jag", "mej", "min"], "Objektsform: mig."),
             ("Vi träffade ___ i går.", "dem", ["de", "dom", "deras"], "Objektsform: dem."), ("___ kommer i morgon.", "De", ["Dem", "Dom", "Deras"], "Subjektsform: de."),
             ("Jag har ___ boken.", "läst", ["läste", "läsit", "läs"], "Har + supinum: har läst."), ("Om jag ___ rik skulle jag resa.", "vore", ["är", "blev", "varit"], "Konjunktiv: om jag vore."),
             ("Han är äldre än ___.", "hon", ["henne", "hennes", "hen"], "Testa: äldre än hon är."), ("___ ligger mina nycklar?", "Var", ["Vart", "Vars", "Varit"], "Var + plats."),
             ("Jag ger ___ boken.", "honom", ["han", "hans", "hen"], "Objektsform: honom."),
             ("___ kommer du ifrån?", "Var", ["Vart", "Vars", "Varit"], "Var kommer du ifrån: ursprung, plats."), ("Hon har ___ hela dagen.", "sovit", ["sov", "sovat", "sovt"], "Har + supinum: har sovit."),
             ("Vi är lika gamla som ___.", "de", ["dem", "dom", "deras"], "Lika gamla som de (är)."), ("Kan du ge ___ pennan?", "mig", ["jag", "min", "mej"], "Objektsform: mig."),
             ("Om hon ___ här skulle allt vara bra.", "vore", ["är", "blir", "varit"], "Konjunktiv: om hon vore."), ("De har ___ till Spanien.", "åkt", ["åkte", "åkit", "åka"], "Har + supinum: har åkt."),
             ("___ har du lagt min mobil?", "Var", ["Vart", "Vars", "Varit"], "Var + plats."), ("___ tar bussen vägen?", "Vart", ["Var", "Vars", "Varit"], "Riktning: vart."),
             ("Ingen är snabbare än ___.", "han", ["honom", "hans", "hen"], "Snabbare än han (är)."), ("Det här är en present till ___.", "dig", ["du", "din", "dej"], "Efter till: objektsform dig."),
             ("Har du ___ hela boken?", "skrivit", ["skrev", "skrivat", "skriva"], "Har + supinum: har skrivit."), ("Läraren pratade med ___ efter lektionen.", "dem", ["de", "dom", "deras"], "Efter med: objektsform dem."), ("Det var ___ som ringde.", "jag", ["mig", "min", "mej"], "Det var jag (som ringde)."),
             ("___ tog vägen?", "Vart", ["Var", "Vars", "Varit"], "Vart tog vägen: riktning."), ("Han kom hem ___ än jag.", "tidigare", ["tidigast", "mera tidig", "tidig"], "Komparativ: tidigare.")]
FORMELL = {"formellt språk": ["Med vänliga hälsningar", "Jag vill framföra att …", "Undertecknad", "Vänligen kontakta mig", "Härmed bekräftas", "Enligt uppgift", "Tack för ert svar", "Jag ser fram emot att höra från er", "Bästa hälsningar", "Angående er förfrågan", "Ärade ledamöter"],
           "informellt språk": ["Hej på dig!", "Ses!", "Typ", "Asså", "Kram", "Fett bra", "Tjena!", "Sjukt kul", "Va?", "Hörs!", "Lugnt"]}
UTRED = [("syfte", "vad texten vill undersöka"), ("frågeställning", "frågan som texten ska besvara"), ("referat", "återgivning av vad en källa säger, med egna ord"),
         ("citat", "exakt återgivning av en källas ord inom citattecken"), ("källhänvisning", "uppgift om var informationen kommer ifrån"),
         ("källförteckning", "lista över alla källor i slutet av texten"), ("slutsats", "vad undersökningen kom fram till"), ("disposition", "hur texten är upplagd")]


def ordkl(R):
    return G.mark_name(R, ORDKL, ORDKL_L)


def sarskr(R):
    a, w = R.choice(SARSKR)
    return item_cs("Vilken mening är rätt skriven?", a, w, "Sammansatta ord skrivs ihop. Särskrivning kan ändra betydelsen.")


def g7():
    return [
        I("G", "ordklasser", "De tio ordklasserna", "Ordklasser", "Alla tio ordklasser: substantiv, verb, adjektiv, adverb, pronomen, prepositioner, konjunktioner, subjunktioner, räkneord och interjektioner.",
          "känna igen alla tio ordklasser",
          "Tio ordklasser – varje ord har en uppgift.", "Prova: kan du sätta en eller ett framför? Substantiv. Kan du böja i tempus? Verb.",
          ["Substantiv, verb och adjektiv känner du redan. Adverb beskriver hur, var eller när: snabbt, hemma, ofta.",
           "Pronomen ersätter substantiv (hon, den). Prepositioner visar läge (i, på, under). Räkneord anger antal eller ordning.",
           "Konjunktioner binder ihop (och, men), subjunktioner inleder bisatser (att, eftersom). Interjektioner är utrop (oj, aj)."],
          [("Hon springer snabbt till skolan. Vilken ordklass är snabbt?", ["Hur springer hon?"], "adverb"), ("Vilken ordklass är eftersom?", ["Inleder en bisats."], "subjunktion")],
          [("Snabbt är ett adjektiv.", "Snabbt är ett adverb i hon springer snabbt."), ("Och är en subjunktion.", "Och är en konjunktion.")],
          [("Hur skiljer jag adverb från adjektiv?", "Adjektiv beskriver substantiv (en snabb bil), adverb beskriver verb (hon kör snabbt)."), ("Är första ett räkneord?", "Ja, ordningstal som första och andra är räkneord.")],
          lambda K: S5(K, [("Vilken ordklass?", [(K.F(ordkl), 20)]), ("Ordklassernas uppgifter", ORDKL_T, "Vad gör ordklassen {k}?", "Vilken ordklass {v}?"),
                           ("Sortera orden", ORDKL_G, "Vilket ord hör till {g}?", "Vilket ord hör inte till {g}?")],
                       ["Snabbt är ett adverb i hon springer snabbt.", "Eftersom är en subjunktion.", "Oj är en interjektion.", "Första är ett räkneord."],
                       [("Och är en subjunktion.", "Och är en konjunktion."), ("I är ett adverb.", "I är en preposition."),
                        ("Hon är ett substantiv.", "Hon är ett pronomen."), ("Tre är ett adjektiv.", "Tre är ett räkneord.")], "ordklasser")),
        I("T", "berattarperspektiv-och-berattarteknik", "Berättarperspektiv och berättarteknik", "Berättarteknik", "Berättarperspektiv, synvinkel och berättartekniker som tillbakablick, gestaltning och cliffhanger.",
          "känna igen berättarperspektiv och berättartekniker",
          "Vem berättar – och vad vet berättaren?", "Jagberättare, tredjepersonsberättare eller allvetande berättare.",
          ["En jagberättare är en person i berättelsen: Jag sprang hem.", "En tredjepersonsberättare berättar om han eller hon. Med inre synvinkel vet vi vad personen tänker.",
           "En allvetande berättare vet allt om alla personer.", "Gestaltning betyder att visa känslor genom handlingar: Hon bet sig i läppen."],
          [("Sara såg på klockan. Varför ringde han inte?", ["Hon-form, vi vet vad Sara tänker."], "tredjepersonsberättare med inre synvinkel")],
          [("Hon var ledsen är gestaltning.", "Det är berättat rakt ut. Gestaltning: Hon bet sig i läppen."), ("En jagberättare vet allt.", "En jagberättare vet bara det personen själv vet.")],
          [("Varför gestalta?", "Läsaren får själv förstå känslan, och texten blir mer levande."), ("Vad är en tillbakablick?", "Berättelsen hoppar bakåt i tiden för att förklara något.")],
          lambda K: S5(K, [("Vilket perspektiv?", PERSP, "Vilket berättarperspektiv har texten: {k}", "Vilken text har {v}?", dict(match=False)),
                           ("Berättartekniker", TEKNIK, "Vad betyder {k}?", "Vad kallas det när {v}?"),
                           ("Gestaltat eller berättat?", GESTALT, "Vilken mening är ett exempel på {g}?", "Vilken mening är inte ett exempel på {g}?")],
                       ["En jagberättare berättar i jag-form.", "En allvetande berättare vet allt om alla.", "Gestaltning visar känslor genom handlingar.", "En tillbakablick går bakåt i tiden."],
                       [("En jagberättare vet allt om alla.", "En jagberättare vet bara sitt eget."), ("Hon var arg är gestaltning.", "Det är berättat rakt ut."),
                        ("En cliffhanger kommer i början.", "Den kommer i slutet av ett kapitel."), ("En tillbakablick går framåt i tiden.", "Den går bakåt.")], "berättarteknik")),
        I("K", "kallkritik", "Källkritik", "Källkritik", "Källkritiska kriterier: äkthet, tid, beroende och tendens, samt falsk information på nätet.", "granska källor kritiskt",
          "Vem säger det, när och varför?", "Äkthet, tid, beroende och tendens.",
          ["Äkthet: är källan verkligen det som den utger sig för att vara?", "Tid: hur gammal är informationen?", "Beroende: kommer uppgiften från en annan källa?",
           "Tendens: vill avsändaren påverka dig?"],
          [("En annons säger att en dryck gör dig smartare. Vilket kriterium varnar?", ["Avsändaren vill sälja."], "tendens")],
          [("Allt på internet är sant.", "Granska alltid källan."), ("Ju fler som delar, desto sannare.", "Många delningar betyder inte att det är sant.")],
          [("Är Wikipedia en bra källa?", "Den kan ge en överblick, men kolla källorna längst ner och jämför med andra."), ("Hur avslöjar jag en falsk bild?", "Gör en omvänd bildsökning och kolla vem som publicerade den först.")],
          lambda K: S5(K, [("Kriterier", KALL, "Vad frågar man sig vid kriteriet {k}?", "Vilket kriterium handlar om: {v}"),
                           ("Trovärdiga källor", KALLTYP, "Vilken av dessa hör till {g}?", "Vilken av dessa hör inte till {g}?"),
                           ("Begrepp om information", FALSK, "Vad betyder {k}?", "Vad kallas {v}?")],
                       ["Tendens betyder att avsändaren vill påverka.", "En reklamannons har en tendens.", "Det är bra att jämföra flera källor.", "En primärkälla är en förstahandskälla."],
                       [("Allt på internet är sant.", "Allt på nätet måste granskas."), ("En gammal källa är alltid bäst.", "Ny information kan vara viktigare."),
                        ("En reklamannons har ingen tendens.", "Reklam vill sälja och har tendens."), ("En sekundärkälla var själv med.", "Det gäller en primärkälla.")], "källkritik")),
        I("G", "ordbildning", "Ordbildning", "Ordbildning", "Sammansättningar, avledningar med prefix och suffix, och särskrivning.", "bilda ord och undvika särskrivning",
          "Sammansättning: sol + ros. Avledning: o + lycklig.", "Sammansatta ord skrivs ihop.",
          ["En sammansättning är två ord som blir ett: solros.", "En avledning får ett prefix före (olycklig) eller ett suffix efter (vänskap).",
           "Särskrivning, att skriva isär ett sammansatt ord, kan ändra betydelsen: en kyckling sallad."],
          [("Vad har ordet läsbar bildats med?", ["-bar efter."], "suffix"), ("kyckling sallad eller kycklingsallad?", ["Ett sammansatt ord."], "kycklingsallad")],
          [("rök fritt", "rökfritt"), ("Olycklig har ett suffix.", "o- är ett prefix.")],
          [("Varför är särskrivning farligt?", "Betydelsen kan ändras: en brun hårig hund – en brunhårig hund."), ("Vad betyder prefixet o-?", "Inte: olycklig = inte lycklig.")],
          lambda K: S5(K, [("Prefix, suffix eller sammansättning?", {"ett prefix": [w for w, t in ORDBILD if t == "prefix"], "ett suffix": [w for w, t in ORDBILD if t == "suffix"],
                                                                     "två ord som satts ihop": [w for w, t in ORDBILD if t == "sammansättning"]},
                            "Vilket ord är bildat med {g}?", "Vilket ord är inte bildat med {g}?"),
                           ("Prefix och suffix", AFFIX, "Vad betyder {k}?", "Vilket prefix eller suffix betyder {v}?"),
                           ("Ihop eller isär?", [(K.F(sarskr), 14), (K.P(AFFIX, "Vilken betydelse har {k}?", None, match=False), 6)])],
                       ["Olycklig har ett prefix.", "Vänskap har ett suffix.", "Fotboll är en sammansättning.", "Sammansatta ord skrivs ihop."],
                       [("Sammansatta ord skrivs isär.", "De skrivs ihop."), ("Läsbar har ett prefix.", "Läsbar har ett suffix."),
                        ("Särskrivning ändrar aldrig betydelsen.", "Den kan ändra betydelsen."), ("O- betyder igen.", "O- betyder inte.")], "ordbildning")),
        I("T", "lyrik", "Lyrik", "Lyrik", "Rim, rytm, strofer och bildspråk i dikter, samt dikttyper som haiku och sonett.", "analysera dikter",
          "En dikt har versrader och ofta strofer.", "Titta på rim, rytm, upprepningar och bilder.",
          ["En dikt är uppdelad i versrader. Flera rader bildar en strof.", "Rimschema skrivs med bokstäver: aabb (parrim), abab (korsrim), abba (omslutande rim).",
           "Bildspråk som metaforer och besjälning gör dikten levande. Fri vers har inga fasta rim."],
          [("Rimschemat abab kallas …", ["Raderna rimmar varannan."], "korsrim"), ("Sju sjösjuka sjömän är exempel på …", ["Samma begynnelseljud."], "allitteration")],
          [("En haiku har fjorton rader.", "En haiku har tre rader."), ("Alla dikter rimmar.", "Fri vers har inga fasta rim.")],
          [("Måste en dikt rimma?", "Nej, modern lyrik är ofta fri vers."), ("Hur hittar jag diktens tema?", "Fråga dig vad dikten egentligen handlar om: kärlek, död, natur, längtan?")],
          lambda K: S5(K, [("Lyriska begrepp", LYRIK, "Vad är {k}?", "Vad kallas {v}?"), ("Bildspråk i dikter", DIKTBILD, "Vilket stilmedel används: {k}", "Vilken rad är en {v}?", dict(match=False)),
                           ("Rimschema", RIMSCH + [("aabba", "limerickens rimschema"), ("inget fast rim", "fri vers")], "Vad kallas rimschemat {k}?", "Vilket rimschema har {v}?")],
                       ["En strof är en grupp versrader.", "Abab är korsrim.", "En haiku har tre rader.", "Fri vers har inga fasta rim."],
                       [("En haiku har fjorton rader.", "En haiku har tre rader."), ("Aabb är korsrim.", "Aabb är parrim."),
                        ("En strof är ett ord.", "En strof är en grupp versrader."), ("Alla dikter har rim.", "Fri vers saknar fasta rim.")], "lyrik")),
    ]


def g8():
    return [
        I("G", "satsdelar-fordjupning", "Satsdelar: indirekt objekt och predikatsfyllnad", "Fler satsdelar", "Direkt och indirekt objekt, predikatsfyllnad och adverbial.",
          "hitta indirekt objekt och predikatsfyllnad",
          "Mamma gav mig (indirekt objekt) en present (direkt objekt).", "Ali är glad – glad är predikatsfyllnad.",
          ["Direkt objekt är det som påverkas: en present.", "Indirekt objekt är den som får något eller för vars skull något görs: mig.",
           "Predikatsfyllnad beskriver subjektet efter verb som är, blir, heter, verkar: Ali är glad."],
          [("Läraren visade klassen en film. Vad är indirekt objekt?", ["Vem visades filmen för?"], "klassen"), ("Lisa blev lärare. Vad är predikatsfyllnad?", ["Blev + vad?"], "lärare")],
          [("Glad är objekt i Ali är glad.", "Glad är predikatsfyllnad."), ("Mig är direkt objekt i Mamma gav mig en present.", "Mig är indirekt objekt.")],
          [("Hur hittar jag indirekt objekt?", "Fråga: till vem eller för vem? Mamma gav en present till mig."), ("Vilka verb tar predikatsfyllnad?", "Vara, bli, heta, verka, förbli, se ut.")],
          lambda K: S5(K, [("Vilken satsdel?", [(K.F(G.mark_name, SATS8, SATS8_L), 20)]),
                           ("Direkt och indirekt objekt", [(K.F(G.mark_find, SATS8, SATS8_L, {"do": "det direkta objektet", "io": "det indirekta objektet"}), 20)]),
                           ("Predikatsfyllnad och subjekt", [(K.F(G.mark_find, SATS8, SATS8_L, {"pv": "predikatsfyllnaden", "s": "subjektet"}), 20)])],
                       ["Glad är predikatsfyllnad i Ali är glad.", "Indirekt objekt svarar på till vem eller för vem.", "Bli kan ta predikatsfyllnad.", "Direkt objekt är det som påverkas."],
                       [("Glad är objekt i Ali är glad.", "Det är predikatsfyllnad."), ("Indirekt objekt svarar på när.", "Det svarar på till eller för vem."),
                        ("Alla meningar har indirekt objekt.", "De flesta har inget."), ("Predikatsfyllnad beskriver predikatet.", "Den beskriver subjektet.")], "satsdelar")),
        I("S", "retorik-och-stilfigurer", "Retorik och stilfigurer", "Retorik", "Ethos, pathos och logos samt stilfigurer som retorisk fråga, anafor och tretal.",
          "känna igen retoriska medel",
          "Ethos – pathos – logos.", "Trovärdighet, känslor och fakta övertygar på olika sätt.",
          ["Ethos: talarens trovärdighet. Pathos: att väcka känslor. Logos: fakta och logik.", "En retorisk fråga kräver inget svar: Vill du verkligen ha en värld utan skog?",
           "Anafor: flera meningar börjar likadant. Tretal: tre saker i rad ger kraft."],
          [("Enligt SCB har cyklandet ökat med 20 procent.", ["Siffror och fakta."], "logos")],
          [("Pathos betyder fakta.", "Pathos betyder känslor."), ("En retorisk fråga ska besvaras.", "Den kräver inget svar.")],
          [("Vilket är bäst – ethos, pathos eller logos?", "En bra talare använder alla tre."), ("Var kommer retoriken ifrån?", "Från antikens Grekland, bland annat Aristoteles.")],
          lambda K: S5(K, [("Ethos, pathos eller logos?", RETEX, "Vilket retoriskt medel används: {k}", "Vilken mening använder {v}?", dict(match=False, extra=("tretal",))),
                           ("Stilfigurer", STILFIG, "Vilken stilfigur är: {k}", "Vilken mening är ett exempel på {v}?", dict(match=False)),
                           ("Begrepp", STILDEF + RETORIK, "Vad betyder {k}?", "Vad kallas {v}?")],
                       ["Ethos handlar om trovärdighet.", "Pathos handlar om känslor.", "Logos handlar om fakta.", "En retorisk fråga kräver inget svar."],
                       [("Logos handlar om känslor.", "Logos handlar om fakta och logik."), ("Ethos betyder siffror.", "Ethos är trovärdighet."),
                        ("En anafor är en fråga.", "En anafor är upprepning i början."), ("Retoriken kommer från 2000-talet.", "Den kommer från antiken.")], "retorik")),
        I("H", "lanord", "Lånord i svenskan", "Lånord", "Lånord från latin, lågtyska, franska och engelska och när de kom in i svenskan.", "veta varifrån svenska lånord kommer",
          "Latin – lågtyska – franska – engelska.", "Kyrkan gav latinska ord, Hansan lågtyska, 1700-talet franska och 1900-talet engelska.",
          ["Med kristendomen kom latinska ord: skola, präst, fönster.", "Under medeltiden handlade Hansan med Sverige, och många lågtyska ord kom in: köpman, borgmästare, handel.",
           "På 1700-talet var franska fint: byrå, trottoar, paraply. Från 1900-talet kommer många ord från engelska: jobb, mejl."],
          [("Varifrån kommer ordet trottoar?", ["1700-talet, mode."], "franska")],
          [("Paraply kommer från engelska.", "Paraply kommer från franska."), ("Lånord är fel svenska.", "Lånord är en naturlig del av svenskan.")],
          [("Hur ser jag att ett ord är lånat?", "Stavning kan avslöja: -ör (chaufför), -oar (trottoar). Kolla i en etymologisk ordbok."), ("Försvenskas lånord?", "Ofta: mail blev mejl.")],
          lambda K: S5(K, [("Varifrån kommer ordet?", LAN, "Från vilket språk kommer ordet {k}?", "Vilket ord kommer från {v}?", dict(match=False)),
                           ("Lånord och tid", LANGRP, "Vilket ord hör till {g}?", "Vilket ord hör inte till {g}?"),
                           ("Försvenskade ord", [("mejl", "mail"), ("tejp", "tape"), ("juice", "juice"), ("fåtölj", "fauteuil"), ("byrå", "bureau"), ("schäslong", "chaise longue"), ("sajt", "site"), ("dejt", "date")],
                            "Vilket ursprungligt ord blev det svenska {k}?", "Vad heter {v} på svenska?")],
                       ["Paraply kommer från franska.", "Köpman kommer från lågtyska.", "Jobb kommer från engelska.", "Skola kommer från latin."],
                       [("Paraply kommer från engelska.", "Det kommer från franska."), ("Hansan gav oss franska ord.", "Hansan gav oss lågtyska ord."),
                        ("Lånord är fel svenska.", "Lånord hör till svenskan."), ("Engelska lånord kom på 1200-talet.", "De flesta kom under 1900-talet och senare.")], "lånord")),
        I("T", "novellen-och-dramaturgi", "Novellen och dramaturgi", "Dramaturgi", "Novellens drag och den dramaturgiska kurvan: exposition, konflikt, stegring, klimax och upplösning.",
          "analysera en novells uppbyggnad",
          "Exposition – konflikt – stegring – klimax – upplösning.", "En novell är kort, har få personer och en central händelse.",
          ["Den dramaturgiska kurvan visar hur spänningen byggs upp.", "Expositionen presenterar personer och miljö. Konflikten är problemet.",
           "Spänningen stiger mot klimax, höjdpunkten. Sedan kommer upplösningen.", "En novell är kort, börjar ofta mitt i handlingen och kan ha ett öppet slut."],
          [("Var är spänningen störst?", ["Toppen av kurvan."], "i klimax")],
          [("Klimax kommer först.", "Klimax kommer efter stegringen."), ("En novell har alltid många kapitel.", "En novell är kort.")],
          [("Vad är skillnaden mellan novell och roman?", "En novell är kort med få personer och en händelse; en roman är lång med flera handlingar."), ("Måste alla berättelser följa kurvan?", "Nej, men många gör det.")],
          lambda K: S5(K, [("Dramaturgins delar", DRAMA, "Vad är {k}?", "Vad kallas {v}?"), ("Novell eller roman?", NOVELL, "Vad är {g}?", "Vad är inte {g}?"),
                           ("Berättartekniker", TEKNIK, "Vad betyder {k}?", "Vad kallas det när {v}?")],
                       ["Klimax är höjdpunkten.", "Expositionen presenterar personer och miljö.", "En novell är kort.", "Konflikten är berättelsens problem."],
                       [("Klimax kommer först.", "Klimax kommer efter stegringen."), ("Upplösningen kommer före konflikten.", "Den kommer efter klimax."),
                        ("En novell har många huvudpersoner.", "En novell har få personer."), ("Expositionen är slutet.", "Expositionen är början.")], "dramaturgi")),
        I("T", "debattartikel-och-insandare", "Debattartikel och insändare", "Debattartikel", "Debattartikelns delar och språk: rubrik, tes, argument, motargument och uppmaning.",
          "skriva och granska en debattartikel",
          "Rubrik – tes – argument – motargument – uppmaning.", "Skriv sakligt, med tydlig tes och starka argument.",
          ["En debattartikel vill påverka läsare och beslutsfattare.", "Den har en tydlig tes, argument med fakta och ett bemötande av motargument.",
           "Den slutar ofta med en uppmaning: Därför måste kommunen …"],
          [("Därför måste kommunen bygga fler cykelbanor!", ["Säger vad någon borde göra."], "uppmaning")],
          [("Tesen gömmer man i slutet.", "Tesen ska vara tydlig tidigt."), ("En debattartikel har inga argument.", "Den bygger på argument.")],
          [("Vad är skillnaden mellan debattartikel och insändare?", "En insändare är oftast kortare och skrivs av vanliga läsare."), ("Får man använda känslor?", "Ja, men stöd dem med fakta.")],
          lambda K: S5(K, [("Delar", DEBATT, "Vad är {k}?", "Vad kallas det som {v}?"), ("Fakta eller åsikt?", {"fakta": ["Sverige har 290 kommuner.", "Vatten kokar vid 100 grader.", "EU har 27 medlemsländer.", "Riksdagen har 349 ledamöter.", "Månen kretsar runt jorden.", "Sverige har 21 län.", "Stockholm är Sveriges huvudstad."],
                                                                                                                    "en åsikt": ["Skolmaten borde vara gratis för alla.", "Läxor är meningslösa.", "Alla borde åka tåg.", "Musik är viktigare än matte.", "Mobiler borde förbjudas i skolan.", "Alla elever borde ha gratis busskort.", "Skoldagen är för lång."]},
                            "Vilken mening är {g}?", "Vilken mening är inte {g}?"),
                           ("Retoriska medel", RETEX, "Vilket medel används: {k}", "Vilken mening använder {v}?", dict(match=False, extra=("anafor",)))],
                       ["En debattartikel har en tydlig tes.", "Uppmaningen säger vad som borde göras.", "En insändare skrivs ofta av en läsare.", "Motargument bör bemötas."],
                       [("En debattartikel har ingen tes.", "Den har en tydlig tes."), ("Motargument ska alltid strykas.", "De ska bemötas."),
                        ("Rubriken kommer sist.", "Rubriken kommer först."), ("En debattartikel vill bara underhålla.", "Den vill påverka.")], "debattartiklar")),
    ]


def g9():
    return [
        I("H", "litteraturhistoria", "Svensk litteraturhistoria", "Litteraturhistoria", "Kända svenska författare, verk och epoker från Bellman till i dag.", "koppla författare, verk och epoker",
          "Från Bellman till Lindgren och Tranströmer.", "Varje epok har sina författare och teman.",
          ["Upplysningstiden (1700-talet): Bellman. Romantiken: Tegnér.", "Det moderna genombrottet på 1880-talet: Strindberg med Röda rummet. Sekelskiftet: Selma Lagerlöf.",
           "Modernismen: Edith Södergran och Karin Boye. Arbetarlitteraturen: Moa Martinson och Ivar Lo-Johansson. Efterkrigstiden: Astrid Lindgren och Tomas Tranströmer."],
          [("Vem skrev Röda rummet?", ["1879, moderna genombrottet."], "August Strindberg")],
          [("Pippi Långstrump skrevs av Selma Lagerlöf.", "Astrid Lindgren skrev den."), ("Bellman levde på 1900-talet.", "Bellman levde på 1700-talet.")],
          [("Vem var den första kvinnan med Nobelpriset i litteratur?", "Selma Lagerlöf, år 1909."), ("Vad är arbetarlitteratur?", "Litteratur om arbetares liv, ofta skriven av författare som själva var arbetare.")],
          lambda K: S5(K, [("Vem skrev boken?", LITT, "Vem skrev {k}?", "Vilken bok skrev {v}?"), ("Epoker", EPOK, "Under vilken epok verkade {k}?", "Vilken författare hör till {v}?"),
                           ("Epoker och verk", {"det moderna genombrottet och sekelskiftet": ["Röda rummet", "Hemsöborna", "Gösta Berlings saga", "Doktor Glas"],
                                                "modernismen och arbetarlitteraturen": ["Kallocain", "Septemberlyran", "Kvinnor och äppelträd", "Godnatt, jord"],
                                                "efterkrigstiden och i dag": ["Pippi Långstrump", "Bröderna Lejonhjärta", "Utvandrarna", "Ett öga rött"]},
                            "Vilket verk hör till {g}?", "Vilket verk hör inte till {g}?")],
                       LITTF[0], LITTF[1], "svensk litteratur")),
        I("H", "sprakhistoria", "Svenskans historia", "Språkhistoria", "Svenskans perioder från runsvenska till nusvenska och viktiga händelser.", "beskriva hur svenskan har förändrats",
          "Från runor till nusvenska.", "Runsvenska, fornsvenska, äldre och yngre nysvenska och nusvenska.",
          ["Runsvenska (cirka 800–1225) ristades med runor. Fornsvenska skrevs med latinska bokstäver, till exempel i landskapslagarna.",
           "Äldre nysvenska börjar 1526 med Nya testamentet på svenska. Gustav Vasas bibel kom 1541.", "Svenska Akademien grundades 1786. Stavningsreformen 1906 ändrade hv till v: hvad blev vad."],
          [("När kom Gustav Vasas bibel?", ["Reformationen."], "1541")],
          [("Runor skrevs på papper med penna.", "Runor ristades i sten och trä."), ("Svenskan har alltid sett likadan ut.", "Svenskan har förändrats mycket.")],
          [("Varför var bibeln viktig för svenskan?", "Den lästes av många och blev en förebild för hur svenska skulle skrivas."), ("Vad gör Svenska Akademien?", "Den ger ut ordlistan SAOL och delar ut Nobelpriset i litteratur.")],
          lambda K: S5(K, [("Perioder", SPRHIST, "Vad kännetecknar {k}?", "Vilken period: {v}?"), ("Årtal", SPRHIST2, "Vilket år: {k}?", "Vad hände år {v}?"),
                           ("Lånord genom tiderna", LANGRP, "Vilket ord hör till {g}?", "Vilket ord hör inte till {g}?")],
                       SPRHIST_TF[0], SPRHIST_TF[1], "svenskans historia")),
        I("H", "sprak-i-sverige-och-norden", "Språk i Sverige och Norden", "Språk i Sverige", "Nationella minoritetsspråk, språkfamiljer och grannspråken i Norden.", "känna till språken i Sverige och Norden",
          "Fem nationella minoritetsspråk.", "Finska, samiska, meänkieli, romani chib och jiddisch.",
          ["Svenska är huvudspråk i Sverige enligt språklagen från 2009.", "Sverige har fem nationella minoritetsspråk: finska, samiska, meänkieli, romani chib och jiddisch.",
           "Svenska, norska och danska är grannspråk som man ofta kan förstå. Finska och samiska tillhör en annan språkfamilj."],
          [("Vilket är ett nationellt minoritetsspråk?", ["Fem språk."], "meänkieli")],
          [("Finska är ett indoeuropeiskt språk.", "Finska är ett finsk-ugriskt språk."), ("Engelska är ett nationellt minoritetsspråk.", "Det är det inte.")],
          [("Vad är meänkieli?", "Ett språk som talas i Tornedalen, nära finskan."), ("Varför förstår svenskar norska?", "Språken är nära släkt och har många gemensamma ord.")],
          lambda K: S5(K, [("Minoritetsspråk", MINOR, "Vilket språk hör till {g}?", "Vilket språk hör inte till {g}?"), ("Språkfamiljer", SPRFAM, "Vilket språk hör till {g}?", "Vilket språk hör inte till {g}?"),
                           ("Nordiska språk", NORDEN + [("Hej då!", "svenska"), ("Takk for maten!", "norska"), ("God morgen, alle sammen!", "norska"), ("Undskyld, hvor er stationen?", "danska"), ("Góðan daginn!", "isländska"), ("Hyvää yötä!", "finska"), ("God morgon allihop!", "svenska"), ("Hav det godt!", "danska"), ("Næstum allt", "isländska"), ("Kiitos paljon!", "finska")],
                            "Vilket språk är detta: {k}", None, dict(match=False))],
                       ["Sverige har fem nationella minoritetsspråk.", "Samiska är ett minoritetsspråk.", "Finska tillhör en annan språkfamilj än svenska.", "Norska och danska är grannspråk."],
                       [("Finska är ett indoeuropeiskt språk.", "Det är finsk-ugriskt."), ("Sverige har inga minoritetsspråk.", "Sverige har fem."),
                        ("Engelska är ett nationellt minoritetsspråk.", "Det är det inte."), ("Danska och svenska är inte släkt.", "De är nära släkt.")], "språk i Sverige")),
        I("R", "sprakriktighet", "Språkriktighet", "Språkriktighet", "Vanliga språkfel: var och vart, de och dem, jag och mig, supinum och särskrivning.", "undvika vanliga språkfel",
          "Var – plats, vart – riktning.", "De – subjekt, dem – objekt. Testa med vi och oss.",
          ["Var bor du? (plats) Vart ska du? (riktning)", "De gör något, man gör något med dem. Byt mot vi och oss.", "Efter än: Hon är längre än jag (är).",
           "Har + supinum: har läst, inte har läste."],
          [("___ ska du åka i sommar?", ["Riktning."], "Vart"), ("Han är äldre än ___.", ["Äldre än hon är."], "hon")],
          [("Vart bor du?", "Var bor du?"), ("Jag har läste boken.", "Jag har läst boken.")],
          [("Är dom fel?", "Dom är talspråk. I formell text skriver du de eller dem."), ("Var kan jag kolla?", "I Svenska skrivregler eller hos Institutet för språk och folkminnen.")],
          lambda K: S5(K, [("Välj rätt", [(K.F(G.gap, SPRAKRIKT), 20)]), ("Särskrivning", [(K.F(sarskr), 12), (K.G(FORMELL, "Vilket uttryck hör till {g}?", "Vilket uttryck hör inte till {g}?"), 8)]),
                           ("Formellt och informellt", FORMELL, "Vilket uttryck är {g}?", "Vilket uttryck är inte {g}?")],
                       ["Var frågar efter plats.", "Vart frågar efter riktning.", "Det heter längre än jag.", "Har läst är rätt."],
                       [("Vart bor du är rätt.", "Det heter var bor du."), ("Jag har läste är rätt.", "Det heter jag har läst."),
                        ("Dem spelar fotboll.", "De spelar fotboll."), ("Särskrivning är alltid rätt.", "Sammansatta ord skrivs ihop.")], "språkriktighet",
                       mix=[(K.F(G.gap, SPRAKRIKT), 6), (K.F(sarskr), 6), (K.G(FORMELL, "Vilket uttryck är {g}?", "Vilket uttryck är inte {g}?"), 8)])),
        I("T", "utredande-text-och-kallhanvisning", "Utredande text och källhänvisning", "Utredande text", "Utredande text med syfte, frågeställning, referat, citat och källhänvisningar.",
          "skriva en utredande text med källor",
          "Syfte – frågeställning – undersökning – slutsats.", "Ange alltid källor. Citat inom citattecken, referat med egna ord.",
          ["En utredande text undersöker en fråga från flera håll.", "Ett referat återger en källa med egna ord. Ett citat återger exakta ord inom citattecken.",
           "Ange källan i texten och i en källförteckning i slutet."],
          [("Vad kallas det när man återger en källa med egna ord?", ["Inte exakt."], "referat")],
          [("Man behöver inte ange källor.", "Källor ska alltid anges."), ("Ett citat skrivs med egna ord.", "Ett citat återger exakta ord.")],
          [("Varför ange källor?", "Läsaren ska kunna kontrollera uppgifterna, och det är fel att låna andras text utan att säga det."), ("Hur skriver jag en källförteckning?", "Ange författare, titel, år och var källan finns.")],
          lambda K: S5(K, [("Begrepp", UTRED, "Vad är {k}?", "Vad kallas {v}?"), ("Formellt eller informellt?", FORMELL, "Vilket uttryck är {g}?", "Vilket uttryck är inte {g}?"),
                           ("Källkritik", KALL, "Vad frågar man sig vid kriteriet {k}?", "Vilket kriterium handlar om: {v}")],
                       ["Ett referat återger en källa med egna ord.", "Ett citat står inom citattecken.", "Källor anges i en källförteckning.", "En utredande text har en frågeställning."],
                       [("Ett referat är exakt ordagrant.", "Det är ett citat."), ("Man behöver inte ange källor.", "Man ska alltid ange källor."),
                        ("Slutsatsen kommer först.", "Slutsatsen kommer i slutet."), ("Utredande texter skrivs med slang.", "De skrivs med formellt språk.")], "utredande texter")),
    ]


def UNITS(grade):
    return {"arskurs-7": g7, "arskurs-8": g8, "arskurs-9": g9}[grade]()
