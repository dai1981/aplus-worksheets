# -*- coding: utf-8 -*-
import re
"""Svensk → norsk bokmål: ord som Apertium (swe-nob) ikke kjenner, og rettelser etter oversettelsen."""

WORDS = {
    "streck": "strek", "strecket": "streken", "strecken": "strekene", "visaren": "viseren", "parallella": "parallelle", "parallellt": "parallelt",
    "vindruvor": "druer", "asymptoten": "asymptoten", "nod": "node", "noden": "noden", "noder": "noder", "noderna": "nodene", "noders": "nodenes", "nods": "nodens",
    "slumpmässigt": "tilfeldig", "slumpmässig": "tilfeldig", "slumpmässiga": "tilfeldige", "elenergi": "elektrisk energi",
    "månghörningen": "mangekanten", "månghörning": "mangekant", "månghörningar": "mangekanter", "sökning": "søk", "oriktad": "urettet",
    "pixlar": "piksler", "fyrhörning": "firkant", "fyrhörningar": "firkanter", "tusentalplatsen": "tusenplassen", "byxor": "bukser", "byxa": "bukse",
    "hundratalplatsen": "hundreplassen", "yttervinkeln": "ytrevinkelen", "yttervinkel": "ytrevinkel", "yttervinklar": "ytrevinkler", "binärsökning": "binærsøk",
    "utsignalen": "utsignalet", "utsignal": "utsignal", "tiorutorna": "tierrammene", "tioruta": "tierramme", "tiorutor": "tierrammer", "hundrarutan": "hundreruten",
    "minimipunkt": "minimumspunkt", "maximipunkt": "maksimumspunkt", "minimipunkten": "minimumspunktet", "maximipunkten": "maksimumspunktet", "maximi": "maksimum",
    "övergödning": "overgjødsling", "polär": "polar", "opolär": "upolar", "opolära": "upolare", "hörning": "kant", "talpar": "tallpar", "talparen": "tallparene",
    "reaktant": "reaktant", "reaktanten": "reaktanten", "reaktanterna": "reaktantene", "decimala": "desimale", "decimalt": "desimalt", "rekursion": "rekursjon", "rekursionen": "rekursjonen",
    "rekursivt": "rekursivt", "rekursiva": "rekursive", "nätmasken": "nettet", "nätmask": "nett", "nätmasker": "nett", "högerled": "høyre side", "högerledet": "høyre side",
    "vänsterledet": "venstre side", "mittersta": "midterste", "kovalent": "kovalent", "sönderfaller": "henfaller", "sönderfallit": "henfalt", "sönderfall": "henfall",
    "alfasönderfall": "alfahenfall", "betasönderfall": "betahenfall", "medelfarten": "gjennomsnittsfarten", "sammanhängande": "sammenhengende", "fällning": "utfelling",
    "normalfördelat": "normalfordelt", "normalfördelade": "normalfordelte", "normalfördelad": "normalfordelt", "exoterm": "eksoterm", "exoterma": "eksoterme",
    "endoterm": "endoterm", "endoterma": "endoterme", "percentilen": "persentilen", "percentil": "persentil", "percentiler": "persentiler", "fossila": "fossile",
    "tvåpotenserna": "toerpotensene", "hexadecimalt": "heksadesimalt", "hexadecimala": "heksadesimale", "horisontell": "horisontal", "horisontellt": "horisontalt",
    "kolmonoxid": "karbonmonoksid", "multipeln": "multiplumet", "multipel": "multiplum", "multipler": "multipler", "självt": "selv", "konjugatet": "den konjugerte",
    "konjugat": "konjugert", "tiotusentalplatsen": "titusenplassen", "loppis": "loppemarked", "polyeten": "polyeten", "gälar": "gjeller", "medelhastigheten": "gjennomsnittsfarten",
    "medelhastighet": "gjennomsnittsfart", "ände": "ende", "änden": "enden", "liknämnigt": "med felles nevner", "mönsterigenkänning": "mønstergjenkjenning",
    "tiostavar": "tierstaver", "tiostavarna": "tierstavene", "datalogiskt": "algoritmisk", "exponentialfunktion": "eksponentialfunksjon", "exponentialfunktioner": "eksponentialfunksjoner",
    "imaginärdel": "imaginærdel", "imaginärdelen": "imaginærdelen", "parallellogrammets": "parallellogrammets", "delare": "divisor", "delaren": "divisoren",
    "varmrätter": "varmretter", "fortare": "fortere", "fortast": "fortest", "hägna": "gjerde inn", "procentuella": "prosentvise", "procentuell": "prosentvis",
    "hundratusentalplatsen": "hundretusenplassen", "trofinivå": "trofisk nivå", "ribosomen": "ribosomet", "ribosomer": "ribosomer", "ribosomerna": "ribosomene",
    "insattning": "innskudd", "fenolftalein": "fenolftalein", "konjugatregeln": "konjugatsetningen", "betingning": "betinging", "preordertraversering": "preorder-traversering",
    "vuxenbiljetter": "voksenbilletter", "vuxenbiljett": "voksenbillett", "utdata": "utdata", "titrering": "titrering", "kortisol": "kortisol", "heterozygot": "heterozygot",
    "spektroskopi": "spektroskopi", "desamma": "de samme", "densamma": "den samme", "detsamma": "det samme", "samsortering": "flettesortering", "natriumhydroxid": "natriumhydroksid",
    "bubbelsortering": "boblesortering", "skurlängdskodning": "run-length-koding", "havsförsurning": "havforsuring", "synapsen": "synapsen", "synaps": "synapse", "synapser": "synapser",
    "sexhörning": "sekskant", "sexhörningar": "sekskanter", "tiopotens": "tierpotens", "tiopotenser": "tierpotenser", "syran": "syren", "syror": "syrer", "likbent": "likebeint",
    "lillebrodern": "lillebroren", "kilowattimme": "kilowattime", "kilowattimmar": "kilowattimer", "wattimmar": "wattimer", "tiotalplatsen": "tierplassen", "femhörning": "femkant",
    "tresidigt": "tresidig", "tresidiga": "tresidige", "inflexionspunkten": "vendepunktet", "inflexionspunkt": "vendepunkt", "inflexionspunkter": "vendepunkter",
    "abiotiska": "abiotiske", "abiotisk": "abiotisk", "oädel": "uedel", "oädla": "uedle", "oädlare": "uedlere", "protolyseras": "protolyseres", "indunstning": "inndamping",
    "kromatografi": "kromatografi", "glykolysen": "glykolysen", "glykolys": "glykolyse", "fettsyror": "fettsyrer", "svårlösligt": "tungtløselig", "mitokondriens": "mitokondriets",
    "mitokondrier": "mitokondrier", "mitokondrien": "mitokondriet", "mitokondrierna": "mitokondriene", "lepton": "lepton", "förlustfri": "tapsfri", "motexempel": "moteksempel",
    "kodon": "kodon", "spädning": "fortynning", "internetleverantör": "internettleverandør", "dagsverken": "dagsverk", "karboxylsyra": "karboksylsyre",
    "karboxylsyror": "karboksylsyrer", "karboxylsyrorna": "karboksylsyrene", "polysackarid": "polysakkarid", "invasiv": "invaderende", "invasiva": "invaderende",
    "parallellkopplade": "parallellkoblede", "parallellkopplas": "parallellkobles", "seriekopplade": "seriekoblede", "seriekopplas": "seriekobles", "meios": "meiose",
    "mitos": "mitose", "komplexa": "komplekse", "tiotusental": "titusener", "allelfrekvenser": "allelfrekvenser", "routrar": "rutere", "slumpmässigt": "tilfeldig",
    "glukagon": "glukagon", "exoplanet": "eksoplanet", "exoplaneter": "eksoplaneter", "gemener": "små bokstaver", "tresiffriga": "tresifrede", "tresiffrigt": "tresifret",
    "insertion": "innsetting", "induktionshällen": "induksjonstoppen", "inordertraversering": "inorder-traversering", "prägling": "preging", "asymptoter": "asymptoter",
    "asymptot": "asymptote", "monomerer": "monomerer", "monomer": "monomer", "händelsehanterare": "hendelseshåndterer", "hundratusental": "hundretusener",
    "eukaryoter": "eukaryoter", "gelelektrofores": "gelelektroforese", "absorbansen": "absorbansen", "koftor": "jakker", "habituering": "habituering", "disackarid": "disakkarid",
    "separertratt": "skilletrakt", "solbränna": "solbrenthet", "diffraktion": "diffraksjon", "tyroxin": "tyroksin", "polymerisation": "polymerisasjon", "tiokamrater": "tiervenner",
    "tiokamrat": "tiervenn", "tiokamraterna": "tiervennene", "hundrakamrater": "hundrevenner", "hundrakamrat": "hundrevenn", "nätfiske": "nettfiske", "predation": "predasjon",
    "debugger": "debugger", "debuggern": "debuggeren", "elavfall": "EE-avfall", "spektrofotometri": "spektrofotometri", "rödförskjutning": "rødforskyvning",
    "sekvensering": "sekvensering", "tiokronor": "tikroner", "syrakonstanten": "syrekonstanten", "syrakonstant": "syrekonstant", "hexan": "heksan",
    "antibiotikaresistens": "antibiotikaresistens", "plasmid": "plasmid", "plasmider": "plasmider", "rekombinant": "rekombinant", "utdikning": "drenering",
    "msk": "ss", "utdataenheter": "utenheter", "utdataenhet": "utenhet", "enkelbindningar": "enkeltbindinger", "traversering": "traversering", "tvärtom": "omvendt",
    "ändlig": "endelig", "ändligt": "endelig", "masspektrometri": "massespektrometri", "immunceller": "immunceller", "engångskod": "engangskode", "kateterna": "katetene",
    "tetraeder": "tetraeder", "tetraedrar": "tetraedre", "vattenspridare": "vannspreder", "monosackarid": "monosakkarid", "monosackarider": "monosakkarider", "yttersta": "ytterste",
    "hepatit": "hepatitt", "smältning": "smelting", "gasol": "propan", "macka": "brødskive", "bosonerna": "bosonene", "medelaccelerationen": "gjennomsnittsakselerasjonen",
    "boolesk": "boolsk", "feromon": "feromon", "hypotalamus": "hypothalamus", "lillhjärnan": "lillehjernen", "storhjärnan": "storhjernen", "triglycerid": "triglyserid",
    "återvätning": "restaurering av våtmark", "genotypen": "genotypen", "genotyp": "genotype", "genotyperna": "genotypene", "fenotyp": "fenotype", "skalärerna": "skalarene",
    "skalär": "skalar", "primitiven": "den antideriverte", "primitiver": "antideriverte", "propen": "propen", "tvåstegsverifiering": "totrinnsbekreftelse", "räknare": "kalkulator",
    "miljöfarligt": "miljøfarlig", "avspaltas": "spaltes av", "medelhastighet": "gjennomsnittsfart", "transitmetoden": "transittmetoden", "prokaryoter": "prokaryoter",
    "syntas": "syntase", "österut": "østover", "kombinatorik": "kombinatorikk", "alken": "alken", "alkener": "alkener", "flerkärnig": "flerkjernet", "flerkärniga": "flerkjernede",
    "uppifrån": "ovenfra", "underifrån": "nedenfra", "nerifrån": "nedenfra", "vittring": "forvitring", "löslighet": "løselighet", "tylakoider": "tylakoider", "tylakoiderna": "tylakoidene",
    "propplösare": "blodproppløsende middel", "strumpbyxor": "strømpebukser", "frigolit": "isopor", "engångsmuggar": "engangskopper", "entalpi": "entalpi", "amylas": "amylase",
    "grundareffekt": "grunnleggereffekt", "makrofager": "makrofager", "nätmobbning": "nettmobbing", "polystyren": "polystyren", "rubisco": "rubisko", "försurning": "forsuring",
    "överfiske": "overfiske", "redoxpar": "redokspar", "filterbubbla": "filterboble", "undan": "unna", "dubblor": "dubletter", "kladogram": "kladogram", "silning": "sikting",
    "gulgrön": "gulgrønn", "analyt": "analytt", "tyngdaccelerationen": "tyngdeakselerasjonen", "lämningar": "levninger", "momentanhastigheten": "momentanfarten",
    "momentanhastighet": "momentanfart", "masslös": "masseløs", "växelverkar": "vekselvirker", "elektronegativiteten": "elektronegativiteten", "elektronegativitet": "elektronegativitet",
    "universalindikator": "universalindikator", "tidtagarur": "stoppeklokke", "allopatrisk": "allopatrisk", "sympatrisk": "sympatrisk", "centripetalaccelerationen": "sentripetalakselerasjonen",
    "centripetalacceleration": "sentripetalakselerasjon", "femidom": "femidom", "fosfater": "fosfater", "hygrometern": "hygrometeret", "keram": "keramikk", "lösenordshanterare": "passordbehandler",
    "nätikett": "nettikette", "interpretator": "tolk", "tunnskiktskromatografi": "tynnsjiktskromatografi", "felsöka": "feilsøke", "miljömedvetna": "miljøbevisste",
    "världsomspännande": "verdensomspennende", "startnod": "startnode", "evolverar": "utvikler seg", "biomagnifikation": "biomagnifikasjon", "resistanserna": "resistansene",
    "avrundning": "avrunding", "stroma": "stroma", "geléaktig": "geléaktig", "cysteiner": "cysteiner", "tupel": "tuppel", "tupler": "tupler", "blandbara": "blandbare",
    "däribland": "deriblant", "iskulor": "iskuler", "ökenvandringar": "ørkenvandringer", "detektionsgräns": "deteksjonsgrense", "hoppackat": "pakket sammen",
    "formiatjon": "formiation", "trippelbindningar": "trippelbindinger", "blankprov": "blindprøve", "blågröna": "blågrønne", "förädling": "foredling", "gluonen": "gluonet",
    "gässlingar": "gåsunger", "halvtitrerpunkt": "halvtitreringspunkt", "konstruktor": "konstruktør", "myelin": "myelin", "mykorrhiza": "mykorrhiza", "nitrifikation": "nitrifikasjon",
    "denitrifikation": "denitrifikasjon", "nukleotid": "nukleotid", "nukleotider": "nukleotider", "pseudokod": "pseudokode", "summern": "summeren", "veckning": "folding",
    "äppelskrutt": "epleskrott", "protolys": "protolyse", "amfolyt": "amfolytt", "händelsestyrd": "hendelsesstyrt", "validera": "validere", "stelning": "størkning",
    "entalpiändringen": "entalpiendringen", "entalpiändringar": "entalpiendringer", "pingis": "bordtennis", "spegling": "speiling", "liksidig": "likesidet", "testning": "testing",
    "milli": "milli", "peptidbindning": "peptidbinding", "peptidbindningar": "peptidbindinger", "radialhastighetsmetoden": "radialhastighetsmetoden", "radialhastighet": "radialhastighet",
    "pulka": "pulk", "enkelriktade": "enveis", "laddaren": "laderen", "komposanten": "komponenten", "oxoniumjonkoncentrationen": "oksoniumionkonsentrasjonen",
    "oxoniumjoner": "oksoniumioner", "oxoniumjon": "oksoniumion", "derivering": "derivasjon", "deriveringsregler": "derivasjonsregler", "medelreaktionshastigheten": "gjennomsnittlig reaksjonsfart",
    "pneumokocker": "pneumokokker", "medellängden": "gjennomsnittslengden", "megabit": "megabit", "redox": "redoks", "bindningsentalpi": "bindingsentalpi", "bindningsentalpier": "bindingsentalpier",
    "exon": "ekson", "kalciumhydroxid": "kalsiumhydroksid", "kaliumhydroxid": "kaliumhydroksid", "lipas": "lipase", "mykoplasma": "mykoplasma", "örnbräken": "einstape",
    "neutralisation": "nøytralisasjon", "omräkning": "omregning", "albedo": "albedo", "sekventiell": "sekvensiell", "sekventiella": "sekvensielle", "servomotor": "servomotor",
    "gaskromatografi": "gasskromatografi", "svalan": "svalen", "endocytos": "endocytose", "exocytos": "eksocytose", "parasympatiska": "parasympatiske", "pyruvat": "pyruvat",
    "hundratusen": "hundre tusen", "nätbygge": "nettbygging", "exponentialekvation": "eksponentiallikning", "syrerikt": "oksygenrikt", "syrefattigt": "oksygenfattig",
    "åttahörning": "åttekant", "sjuhörning": "sjukant", "undanträngda": "fortrengte", "likformighet": "formlikhet", "absolutbelopp": "absoluttverdi", "uppätna": "spist opp",
    "uppäten": "spist opp", "elvisp": "elektrisk visp", "elvärmare": "elektrisk ovn", "omrörning": "omrøring", "adenin": "adenin", "elektronavgivning": "elektronavgivelse",
    "hundradelplatsen": "hundredelsplassen", "intermediär": "mellomprodukt", "löslighetsprodukt": "løselighetsprodukt", "omättat": "umettet", "resiliens": "resiliens",
    "succession": "suksesjon", "kringutrustning": "periferiutstyr", "vakuolen": "vakuolen", "vakuol": "vakuole", "skadedjursbekämpning": "skadedyrbekjempelse", "kondylom": "kjønnsvorter",
    "neutrinon": "nøytrinoet", "termokemi": "termokjemi", "avverkning": "hogst", "igenväxning": "gjengroing", "ärtor": "erter", "titreras": "titreres", "broadcastadressen": "kringkastingsadressen",
    "klockformad": "klokkeformet", "nästlade": "nøstede", "nertill": "nederst", "oelastiska": "uelastiske", "pluspolen": "plusspolen", "eulerväg": "eulervei", "eulerkrets": "eulerkrets",
    "areaenheter": "arealenheter", "slantsingling": "myntkast", "areaskala": "arealskala", "areasatsen": "arealsetningen", "miniräknare": "kalkulator", "avsvalning": "avkjøling",
    "avsvalningslag": "avkjølingslov", "sinsemellan": "seg imellom", "nedsänkt": "nedsenket", "toarulle": "dorull", "inbördes": "innbyrdes", "levnadsvanor": "levevaner",
    "binomialsatsen": "binomialformelen", "grannparen": "nabopar", "allel": "allel", "isomerer": "isomerer", "replikation": "replikasjon", "bakåtknappen": "tilbakeknappen",
    "endoplasmatiska": "endoplasmatiske", "endoplasmatiskt": "endoplasmatisk", "golgiapparaten": "golgiapparatet", "vattkoppor": "vannkopper", "reproduktiv": "reproduktiv",
    "överutnyttjande": "overutnytting", "kalorimetri": "kalorimetri", "faktoriserar": "faktoriserer", "femkronorsmynt": "femkronemynt", "kronorsmynt": "kronemynt",
    "drunkning": "drukning", "innervinkeln": "innvendige vinkelen", "arkéer": "arker", "membranomslutna": "membranomsluttede", "fosfolipider": "fosfolipider",
    "dubbelrot": "dobbeltrot", "överförbara": "overførbare", "motriktad": "motsatt rettet", "kyvetten": "kyvetten", "prover": "prøver", "ensiffrigt": "ensifret",
    "gentekniska": "genteknologiske", "prokaryota": "prokaryote", "eukaryota": "eukaryote", "närmevärde": "tilnærmet verdi", "diofantiska": "diofantiske",
    "bankanställd": "bankansatt", "singlas": "kastes", "ovaccinerade": "uvaksinerte", "privatekonomi": "privatøkonomi", "yttervinkelsatsen": "setningen om ytrevinkler",
    "tyger": "stoffer", "delnät": "delnett", "jämvikter": "likevekter", "tiologaritmer": "briggske logaritmer", "återfångade": "gjenfangede", "homeostas": "homeostase",
    "elektrokemi": "elektrokjemi", "stökiometri": "støkiometri", "basjämvikter": "baselikevekter", "skattning": "estimering", "dubbelspaltsförsök": "dobbeltspalteforsøk",
    "beslutsnod": "beslutningsnode", "rödljus": "rødt lys", "sotiga": "sotete", "kaliumjodid": "kaliumjodid", "bronkerna": "bronkiene", "comptonspridning": "comptonspredning",
    "dronten": "dronten", "dubbelklick": "dobbeltklikk", "nerför": "nedover", "isbrodd": "isbrodd", "skrikig": "skrikende", "spjutkastares": "spydkasterens", "uppspänd": "oppspent",
    "enbuskar": "einerbusker", "etandiol": "etandiol", "fällningstest": "utfellingstest", "såpbubbla": "såpeboble", "förkromning": "forkromming", "geotermisk": "geotermisk",
    "långlivat": "langlivet", "gravimetri": "gravimetri", "överkorsning": "overkrysning", "hänsynsytor": "hensynsområder", "dubbelspalt": "dobbeltspalte", "tjugonde": "tjuende",
    "karljohansvampen": "steinsoppen", "lummerväxter": "kråkefotplanter", "sjutton": "sytten", "fives": "fives", "math": "math", "beter": "oppfører",
    "fyrtiofem": "førtifem", "fyrtiosju": "førtisju", "fyrtiosex": "førtiseks", "femtionio": "femtini", "sjuttiotre": "syttitre", "åttioett": "åttien",
}

PHRASE = [
    # (Swedish regex, Norwegian) – before Apertium
    (r"\bSå tänker du\b", "Slik tenker du"), (r"\bVanliga fel\b", "Vanlige feil"), (r"\bSvar:", "Svar:"), (r"\bSvar\b(?=\s*[:<])", "Svar"),
    (r"\bHur mycket\b", "Hvor mye"), (r"\bhur mycket\b", "hvor mye"), (r"\bHur långt\b", "Hvor langt"), (r"\bhur långt\b", "hvor langt"),
    (r"\bHur stor\b", "Hvor stor"), (r"\bhur stor\b", "hvor stor"), (r"\bHur lång\b", "Hvor lang"), (r"\bhur lång\b", "hvor lang"), (r"\bHur länge\b", "Hvor lenge"),
    (r"\bhur länge\b", "hvor lenge"), (r"\bHur gammal\b", "Hvor gammel"), (r"\bHur dags\b", "Når"), (r"\bhur dags\b", "når"),
    (r"\bRäkna ut\b", "Regn ut"), (r"\bräkna ut\b", "regne ut"), (r"\bRäkna\b", "Regn ut"), (r"\bräkna\b", "regne"), (r"\bräknar\b", "regner"), (r"\bRäknar\b", "Regner"),
    (r"\bJämför\b", "Sammenlign"), (r"\bjämför\b", "sammenlign"), (r"\bjämföra\b", "sammenligne"), (r"\bjämförpris\b", "enhetspris"), (r"\bJämförpris\b", "Enhetspris"),
    (r"\bsedan\b", "deretter"), (r"\bSedan\b", "Deretter"), (r"\bi stället för\b", "i stedet for"), (r"\bistället för\b", "i stedet for"), (r"\bistället\b", "i stedet"),
    (r"\bdra bort\b", "trekk fra"), (r"\bDra bort\b", "Trekk fra"), (r"\bdrar du bort\b", "trekker du fra"), (r"\bfrån priset\b", "fra prisen"), (r"\bpriset\b", "prisen"), (r"\bPriset\b", "Prisen"),
    (r"\bkulor\b", "kuler"), (r"\bkulorna\b", "kulene"), (r"\bkula\b", "kule"), (r"\bkulan\b", "kulen"), (r"\bDet finns\b", "Det er"), (r"\bdet finns\b", "det er"),
    (r"\bVilket påstående\b", "Hvilken påstand"), (r"\bvilket påstående\b", "hvilken påstand"), (r"\bpåståendet\b", "påstanden"), (r"\bPåståendet\b", "Påstanden"),
    (r"\bstämmer\b", "stemmer"), (r"\bRätt\b", "Riktig"), (r"\bSant\b", "Sant"), (r"\bFalskt\b", "Usant"), (r"\bsant\b", "sant"), (r"\bfalskt\b", "usant"),
    (r"\bkronor\b", "kroner"), (r"\bkr\b", "kr"), (r"\bårskurs\b", "trinn"),
    (r"\bVad för slags\b", "Hva slags"), (r"\bvad för slags\b", "hva slags"), (r"\bVad för sorts\b", "Hva slags"), (r"\bVilken sorts\b", "Hvilken type"),
    (r"\brak vinkel\b", "strak vinkel"), (r"\braka vinklar\b", "strake vinkler"), (r"\braka vinkeln\b", "den strake vinkelen"), (r"\brät vinkel\b", "rett vinkel"), (r"\bräta vinklar\b", "rette vinkler"),
    # Sweden → Norway
    (r"\bLgr22\b", "LK20"), (r"\bGy25\b", "LK20"), (r"\bnationella provet\b", "de nasjonale prøvene"), (r"\bnationellt prov\b", "nasjonal prøve"),
    (r"\bnationella prov\b", "nasjonale prøver"), (r"\bSkolverket\b", "Utdanningsdirektoratet"), (r"\bpersonnumret\b", "fødselsnummeret"), (r"\bpersonnummer\b", "fødselsnummer"),
    (r"\bIMY\b", "Datatilsynet"), (r"\bIntegritetsskyddsmyndigheten\b", "Datatilsynet"), (r"\bSVT\b", "NRK"), (r"\bSMHI\b", "Meteorologisk institutt"),
    (r"\bBRIS\b", "Kors på halsen"), (r"\bNetnod\b", "NIX"), (r"\bSveriges\b", "Norges"), (r"\bSverige\b", "Norge"), (r"\bsvensktalande\b", "norsktalende"),
    (r"\bsvenskans\b", "norskens"), (r"\bsvenskan\b", "norsk"), (r"\bsvenska\b", "norsk"), (r"\bsvenskar\b", "nordmenn"), (r"\bsvensk\b", "norsk"),
    (r"\bStockholm\b", "Oslo"), (r"\bGöteborg\b", "Bergen"), (r"\bMalmö\b", "Trondheim"), (r"\bUppsala\b", "Stavanger"), (r"\bVästerås\b", "Drammen"),
    (r"\bKiruna\b", "Tromsø"), (r"\bNorrland\b", "Nord-Norge"), (r"\bGotland\b", "Lofoten"), (r"\bLund\b", "Tønsberg"), (r"\bUmeå\b", "Bodø"),
]

POST = [
    (r"\bTilsvar\b", "Svar"), (r"\btilsvar\b", "svar"), (r"\bHvordan mange\b", "Hvor mange"), (r"\bhvordan mange\b", "hvor mange"), (r"\bHvordan veldig\b", "Hvor mye"),
    (r"\bhvordan veldig\b", "hvor mye"), (r"\bjevnføre\b", "sammenligne"), (r"\bJevnfør\b", "Sammenlign"), (r"\bjevnfør\b", "sammenlign"), (r"\bi stellet for\b", "i stedet for"),
    (r"\bSå tenker du\b", "Slik tenker du"), (r"\bballer\b", "kuler"), (r"\bballene\b", "kulene"),
]


# ---------------------------------------------------------------------------
# Ordliste (svensk → bokmål) for ord Apertium oversetter feil i skolematematikk og -naturfag.
# Hvert par blir to mønstre (liten og stor forbokstav) og legges til PHRASE.
GLOSS = [
    # tall og plassverdi
    ("tiotusentalsplatsen", "titusenerplassen"), ("tiotusentalplatsen", "titusenerplassen"), ("hundratusentalsplatsen", "hundretusenerplassen"),
    ("hundratusentalplatsen", "hundretusenerplassen"), ("tusentalsplatsen", "tusenerplassen"), ("tusentalplatsen", "tusenerplassen"),
    ("hundratalsplatsen", "hundrerplassen"), ("hundratalplatsen", "hundrerplassen"), ("tiotalsplatsen", "tierplassen"), ("tiotalplatsen", "tierplassen"),
    ("entalsplatsen", "enerplassen"), ("entalplatsen", "enerplassen"), ("entalssiffran", "enersifferet"), ("tiotalssiffran", "tiersifferet"),
    ("hundratalssiffran", "hundrersifferet"), ("tusentalssiffran", "tusenersifferet"), ("tiotalsövergång", "tierovergang"), ("entalskuberna", "enerkubene"),
    ("tiotusental", "titusenere"), ("hundratusental", "hundretusenere"), ("tusentalen", "tusenerne"), ("tusental", "tusenere"),
    ("hundratalen", "hundrerne"), ("hundratal", "hundrere"), ("tiotalens", "tiernes"), ("tiotalen", "tierne"), ("tiotalet", "tieren"), ("tiotal", "tiere"),
    ("entalen", "enerne"), ("ental", "enere"), ("tioruta", "tierrute"), ("tiorutan", "tierruten"), ("tiorutor", "tierruter"), ("tiorutorna", "tierrutene"),
    ("hundrarutan", "hundreruten"), ("hundraruta", "hunderrute"),
    ("talföljderna", "tallfølgene"), ("talföljder", "tallfølger"), ("talföljden", "tallfølgen"), ("talföljd", "tallfølge"),
    ("tallinjen", "tallinjen"), ("tallinje", "tallinje"), ("talsystemet", "tallsystemet"), ("talsystem", "tallsystem"), ("taluppfattning", "tallforståelse"),
    ("talparen", "tallparene"), ("talpar", "tallpar"), ("talkamraterna", "tallvennene"), ("talkamrater", "tallvenner"), ("talkamrat", "tallvenn"),
    ("talraden", "tallrekka"), ("talplanet", "tallplanet"), ("talbaserna", "tallsystemene"), ("talbaser", "tallsystemer"), ("talbas", "tallsystem"),
    ("talmönster", "tallmønster"), ("talord", "tallord"), ("talmängder", "tallmengder"), ("talteori", "tallteori"), ("slumptal", "tilfeldige tall"),
    ("udda och jämna tal", "oddetall og partall"), ("jämna och udda tal", "partall og oddetall"), ("udda tal", "oddetall"), ("jämna tal", "partall"),
    ("udda talen", "oddetallene"), ("jämna talen", "partallene"), ("ett udda tal", "et oddetall"), ("ett jämnt tal", "et partall"), ("jämnt tal", "partall"),
    ("jämnt eller udda", "partall eller oddetall"), ("jämn eller udda", "partall eller oddetall"), ("udda eller jämnt", "oddetall eller partall"),
    ("jämnt och udda", "partall og oddetall"), ("jämn och udda", "partall og oddetall"), ("är jämnt", "er et partall"), ("är udda", "er et oddetall"),
    ("udda gradtal", "odde grad"), ("jämnt gradtal", "jevn grad"), ("udda hörn", "hjørner med odde grad"), ("udda", "oddetall"), ("jämnt", "partall"),
    ("minnessiffrorna", "mentene"), ("minnessiffror", "menter"), ("minnessiffran", "menten"), ("minnessiffra", "mente"), ("uppställningen", "oppstillingen"),
    ("uppställning", "oppstilling"), ("resten", "resten"), ("resterna", "restene"), ("rester", "rester"), ("rest", "rest"), ("växling", "veksling"),
    ("växla", "veksle"), ("växlar", "veksler"), ("växlat", "vekslet"), ("medelvärdet", "gjennomsnittet"), ("medelvärden", "gjennomsnitt"), ("medelvärde", "gjennomsnitt"),
    ("typvärdet", "typetallet"), ("typvärden", "typetall"), ("typvärde", "typetall"), ("lägesmåtten", "sentralmålene"), ("lägesmått", "sentralmål"),
    ("spridningsmått", "spredningsmål"), ("lägesord", "posisjonsord"), ("lägesenergin", "den potensielle energien"), ("lägesenergi", "potensiell energi"),
    ("stapeldiagrammet", "søylediagrammet"), ("stapeldiagram", "søylediagram"), ("staplarna", "søylene"), ("staplar", "søyler"), ("stapeln", "søylen"), ("stapel", "søyle"),
    ("bilddiagrammet", "piktogrammet"), ("bilddiagram", "piktogram"), ("lådagrammet", "boksplottet"), ("lådagram", "boksplott"), ("streckräkning", "tellestreker"),
    ("strecklista", "tellestreker"), ("strecktabell", "tellestreker"),
    # geometri og måling
    ("fyrhörningarna", "firkantene"), ("fyrhörningar", "firkanter"), ("fyrhörningen", "firkanten"), ("fyrhörning", "firkant"), ("femhörningar", "femkanter"),
    ("femhörningen", "femkanten"), ("femhörning", "femkant"), ("sexhörningar", "sekskanter"), ("sexhörningen", "sekskanten"), ("sexhörning", "sekskant"),
    ("sjuhörningen", "sjukanten"), ("sjuhörning", "sjukant"), ("åttahörningen", "åttekanten"), ("åttahörning", "åttekant"), ("månghörningarna", "mangekantene"),
    ("månghörningar", "mangekanter"), ("månghörningen", "mangekanten"), ("månghörning", "mangekant"), ("hörning", "mangekant"), ("noshörningen", "neshornet"),
    ("pappershörn", "papirhjørner"), ("hörnkvadraten", "hjørnekvadraten"), ("hörnen", "hjørnene"), ("hörnet", "hjørnet"), ("hörns", "hjørners"),
    ("begränsningsarean", "overflatearealet"), ("begränsningsarea", "overflateareal"), ("areaskalan", "arealmålestokken"), ("areaskala", "arealmålestokk"),
    ("areasatsen", "arealsetningen"), ("areaenheter", "arealenheter"), ("arean", "arealet"), ("areor", "arealer"), ("area", "areal"),
    ("längdskalan", "lengdemålestokken"), ("längdskala", "lengdemålestokk"), ("volymskalan", "volummålestokken"), ("volymskala", "volummålestokk"),
    ("skalfaktorn", "skalafaktoren"), ("skalfaktor", "skalafaktor"), ("skalan", "målestokken"), ("skala", "målestokk"), ("elektronskalet", "elektronskallet"),
    ("elektronskal", "elektronskall"), ("skalet", "skallet"), ("skalen", "skallene"),
    ("konen", "kjeglen"), ("koner", "kjegler"), ("kon", "kjegle"), ("klotets", "kulas"), ("klotet", "kula"), ("klot", "kule"),
    ("rätblocket", "det rette prismet"), ("rätblock", "rett prisme"), ("kuberna", "kubene"), ("kuben", "kuben"), ("kuber", "kuber"), ("kub", "kube"),
    ("randvinklar", "periferivinkler"), ("randvinkeln", "periferivinkelen"), ("randvinkel", "periferivinkel"), ("medelpunktsvinkeln", "sentralvinkelen"),
    ("medelpunktsvinkel", "sentralvinkel"), ("sidovinklar", "nabovinkler"), ("vertikalvinklar", "toppvinkler"), ("grundpotensform", "standardform"),
    ("tangens", "tangens"), ("kurvorna", "kurvene"), ("kurvor", "kurver"), ("kurvan", "kurven"), ("kurva", "kurve"),
    ("rutorna", "rutene"), ("rutor", "ruter"), ("rutan", "ruten"), ("ruta", "rute"), ("kartan", "kartet"), ("kartor", "kart"), ("karta", "kart"),
    ("standardavvikelsen", "standardavviket"), ("standardavvikelse", "standardavvik"), ("andraderivatan", "den andrederiverte"), ("andraderivata", "andrederivert"),
    ("derivatan", "den deriverte"), ("derivatans", "den derivertes"), ("derivator", "deriverte"), ("derivata", "derivert"),
    ("förändringsfaktorn", "vekstfaktoren"), ("förändringsfaktor", "vekstfaktor"), ("förändringen", "endringen"), ("förändringar", "endringer"), ("förändring", "endring"),
    ("återläggning", "tilbakelegging"), ("räkneordningen", "regnerekkefølgen"), ("räkneordning", "regnerekkefølge"), ("ordningen", "rekkefølgen"), ("ordning", "rekkefølge"),
    ("24-timmarsklockan", "24-timersklokken"), ("12-timmarsklockan", "12-timersklokken"), ("tidtabellen", "rutetabellen"), ("tidtabeller", "rutetabeller"), ("tidtabell", "rutetabell"),
    ("textuppgifter", "tekstoppgaver"), ("textuppgift", "tekstoppgave"), ("uppgifterna", "oppgavene"), ("uppgifter", "oppgaver"), ("uppgiften", "oppgaven"), ("uppgift", "oppgave"),
    ("halvorna", "halvdelene"), ("halvor", "halvdeler"), ("stegvisa", "trinnvise"), ("stegvis", "trinnvis"), ("framåt", "framover"), ("bakåt", "bakover"),
    ("känna igen", "kjenne igjen"), ("känner igen", "kjenner igjen"), ("ställ upp", "sett opp"), ("ställer upp", "setter opp"), ("lös ut", "løs ut"), ("lösa ut", "løse ut"),
    ("beräkningarna", "beregningene"), ("beräkningar", "beregninger"), ("beräkningen", "beregningen"), ("beräkning", "beregning"), ("beräknar", "beregner"),
    ("beräkna", "beregne"), ("beräknas", "beregnes"), ("faktorisera", "faktorisere"), ("faktoriserar", "faktoriserer"), ("ökande", "økende"), ("växer", "vokser"),
    ("växterna", "plantene"), ("växter", "planter"), ("växten", "planten"), ("växt", "plante"), ("handlar", "handler"), ("handla", "handle"),
    # vanlige ord
    ("vilket", "hvilket"), ("vilken", "hvilken"), ("vilka", "hvilke"), ("vad", "hva"), ("från", "fra"), ("ungefär", "omtrent"), ("beror på", "avhenger av"),
    ("värdena", "verdiene"), ("värden", "verdier"), ("värdet", "verdien"), ("värde", "verdi"), ("värd", "verdt"),
    ("dela lika", "dele likt"), ("delar lika", "deler likt"), ("delas lika", "deles likt"), ("delade lika", "delte likt"), ("är lika med", "er lik"), ("lika med", "lik"),
    ("lika", "like"), ("grupperna", "gruppene"), ("gruppen", "gruppen"), ("grupper", "grupper"), ("grupp", "gruppe"), ("vikten", "vekten"), ("vikt", "vekt"),
    ("slumpmässigt", "tilfeldig"), ("slumpmässiga", "tilfeldige"), ("slumpmässig", "tilfeldig"), ("slumpförsök", "tilfeldig forsøk"), ("slumpen", "tilfeldighetene"), ("slump", "tilfeldighet"),
    ("massa", "masse"), ("lådan", "esken"), ("låda", "eske"), ("lådor", "esker"), ("vägar", "veier"), ("vägen", "veien"), ("väg", "vei"),
    # programmering
    ("kalkylbladet", "regnearket"), ("kalkylblad", "regneark"), ("sakernas internet", "tingenes internett"), ("internet", "internett"), ("logiska grindar", "logiske porter"),
    ("grindarna", "portene"), ("grindar", "porter"), ("grind", "port"), ("felsökning", "feilsøking"), ("felsöker", "feilsøker"), ("felsök", "feilsøk"),
    ("körbart", "kjørbart"), ("körbar", "kjørbar"), ("mapparna", "mappene"), ("mappar", "mapper"), ("mappen", "mappen"), ("mapp", "mappe"), ("livslängd", "levetid"),
    ("hårdvaran", "maskinvaren"), ("hårdvara", "maskinvare"), ("mjukvaran", "programvaren"), ("mjukvara", "programvare"),
]


def _cap(w):
    return w[:1].upper() + w[1:]


for _sv, _no in GLOSS:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))

def _horn(m):
    n = m.group(1)
    return n + (" hjørne" if n == "1" else " hjørner")


PHRASE += [(r"\b(\d+) hörn\b", _horn), (r"\bmånga hörn\b", "mange hjørner"), (r"\bfler hörn\b", "flere hjørner"), (r"\bflera hörn\b", "flere hjørner"),
           (r"\balla hörn\b", "alle hjørner"), (r"\bHörn\b", "Hjørne"), (r"\bhörn\b", "hjørne")]

GLOSS2 = [
    ("alkanerna", "alkanene"), ("alkanen", "alkanen"), ("alkaner", "alkaner"), ("alkan", "alkan"), ("alkener", "alkener"), ("alken", "alken"),
    ("estrar", "estere"), ("ester", "ester"), ("vika", "brette"), ("viker", "bretter"), ("vik", "brett"),
    ("gradtalen", "gradene"), ("gradtalet", "graden"), ("gradtal", "grad"), ("är jämna", "er partall"),
    ("rita", "tegne"), ("ritar", "tegner"), ("ritas", "tegnes"), ("ritad", "tegnet"), ("ritade", "tegnet"), ("träddiagram", "trediagram"), ("träddiagrammet", "trediagrammet"),
    ("sakerna", "tingene"), ("saker", "ting"), ("saken", "tingen"), ("sak", "ting"),
    ("raka", "rette"), ("rak", "rett"), ("diagonala", "diagonale"), ("där", "der"), ("innan", "før"),
    ("två hörn", "to hjørner"), ("tre hörn", "tre hjørner"), ("fyra hörn", "fire hjørner"), ("fem hörn", "fem hjørner"), ("sex hörn", "seks hjørner"),
    ("åtta hörn", "åtte hjørner"), ("inga hörn", "ingen hjørner"), ("några hörn", "noen hjørner"),
]
for _sv, _no in GLOSS2:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
POST += [(r"\boppad\b", "oppover"), (r"\bOppad\b", "Oppover"), (r"\bspiller roll\b", "spiller en rolle")]

WORDS.update({
    "överstrukna": "overstrøkne", "sökning": "søk", "rönnen": "rognen", "pollinatörer": "pollinatorer", "könsbunden": "kjønnsbundet", "vinäger": "eddik",
    "smörsyra": "smørsyre", "pekskärmen": "berøringsskjermen", "pekskärm": "berøringsskjerm", "kvävefixerande": "nitrogenfikserende", "bussnät": "bussnett",
    "eulervägar": "Eulerveier", "evolutionär": "evolusjonær", "undanträngd": "fortrengt", "omättade": "umettede", "internetförbindelserna": "internettforbindelsene",
    "likbelägna": "samsvarende", "inåtböjda": "innoverbøyde", "överkryssade": "overkryssede", "förkylda": "forkjølet", "äppelmust": "eplemost", "onödan": "unødvendig",
    "oförstörbarhet": "uforgjengelighet", "nedärvning": "nedarving", "syntetkläder": "syntetiske klær", "geigermätare": "geigerteller", "ärftlighet": "arvelighet",
    "rödlistad": "rødlistet", "överfiska": "overfiske", "frisätter": "frigjør", "induktionshäll": "induksjonstopp", "elnätet": "strømnettet", "bildrörs": "bilderørs",
    "rödförskjutningen": "rødforskyvningen", "utsläckning": "utryddelse", "intermolekylära": "intermolekylære", "fällningsreaktioner": "fellingsreaksjoner",
    "däremellan": "imellom", "nätiketten": "nettvettreglene", "internetleverantören": "internettleverandøren", "förgrenade": "forgrenede", "ändarna": "endene",
    "fördefinierade": "forhåndsdefinerte", "när": "når",
})
PHRASE.append((r"(?<=\w-)hörning\b", "kant"))
PHRASE.append((r"(?<=\w-)hörningar\b", "kanter"))

GLOSS3 = [
    ("vågorna", "bølgene"), ("vågor", "bølger"), ("stående våg", "stående bølge"), ("stående vågor", "stående bølger"), ("longitudinell våg", "longitudinell bølge"),
    ("transversell våg", "transversell bølge"), ("vågrörelse", "bølgebevegelse"), ("vågrörelser", "bølgebevegelser"), ("våghastighet", "bølgehastighet"),
    ("våglängden", "bølgelengden"), ("våglängd", "bølgelengde"), ("vägskillnad", "veiforskjell"), ("vägskillnaden", "veiforskjellen"),
    ("kön vid", "køen ved"), ("i kön", "i køen"), ("köerna", "køene"), ("köer", "køer"), ("kö", "kø"),
    ("stack overflow", "stack overflow"), ("stacken", "stabelen"), ("stackar", "stabler"), ("stack", "stabel"),
    ("log", "log"), ("lg", "lg"), ("ln", "ln"), ("värsta", "verste"), ("värst", "verst"), ("kallas", "kalles"), ("kallade", "kalt"),
    ("röra sig", "bevege seg"), ("rör sig", "beveger seg"), ("röra oss", "bevege oss"), ("rör oss", "beveger oss"),
    ("rörelserna", "bevegelsene"), ("rörelser", "bevegelser"), ("rörelsen", "bevegelsen"), ("rörelse", "bevegelse"),
    ("ljuset", "lyset"), ("ljus", "lys"), ("byten", "byte"), ("byte", "byte"), ("bitar", "bit"), ("ångra", "angre"),
    ("datorerna", "datamaskinene"), ("datorer", "datamaskiner"), ("datorns", "datamaskinens"), ("datorn", "datamaskinen"), ("dator", "datamaskin"),
    ("ihop", "sammen"), ("fritt fall", "fritt fall"), ("referenspunkt", "referansepunkt"), ("referenspunkten", "referansepunktet"), ("man", "man"),
    ("sträckan", "strekningen"), ("sträckor", "strekninger"), ("sträcka", "strekning"),
    ("cellandningen", "celleåndingen"), ("cellandning", "celleånding"), ("calvincykeln", "calvinsyklusen"), ("Calvincykeln", "Calvinsyklusen"),
    ("citronsyracykeln", "sitronsyresyklusen"), ("andningen", "åndedrettet"), ("andning", "åndedrett"), ("mappstruktur", "mappestruktur"),
    ("tjänsterna", "tjenestene"), ("tjänster", "tjenester"), ("tjänst", "tjeneste"),
]
for _sv, _no in GLOSS3:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    if _cap(_sv) != _sv:
        PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
WORDS["utsläckning"] = "utslukning"
POST += [(r"\bHvilket påstand\b", "Hvilken påstand"), (r"\bhvilket påstand\b", "hvilken påstand"), (r"slags'", "slags"), (r"\bkaldes\b", "kalles")]

# Svenske tallord → norske tallord (sjuhundratrettiotre → sju hundre og trettitre)
_SV = [("noll", 0), ("ett", 1), ("en", 1), ("två", 2), ("tre", 3), ("fyra", 4), ("fem", 5), ("sex", 6), ("sju", 7), ("åtta", 8), ("nio", 9), ("tio", 10),
       ("elva", 11), ("tolv", 12), ("tretton", 13), ("fjorton", 14), ("femton", 15), ("sexton", 16), ("sjutton", 17), ("arton", 18), ("nitton", 19), ("tjugo", 20),
       ("trettio", 30), ("fyrtio", 40), ("femtio", 50), ("sextio", 60), ("sjuttio", 70), ("åttio", 80), ("nittio", 90), ("hundra", 100), ("tusen", 1000)]
_SV.sort(key=lambda x: -len(x[0]))
_NO1 = ["null", "en", "to", "tre", "fire", "fem", "seks", "sju", "åtte", "ni", "ti", "elleve", "tolv", "tretten", "fjorten", "femten", "seksten", "sytten", "atten", "nitten"]
_NO10 = {20: "tjue", 30: "tretti", 40: "førti", 50: "femti", 60: "seksti", 70: "sytti", 80: "åtti", 90: "nitti"}


def sv_value(w):
    w = w.lower()
    toks, i = [], 0
    while i < len(w):
        for m, v in _SV:
            if w.startswith(m, i):
                toks.append(v)
                i += len(m)
                break
        else:
            return None
    if len(toks) < 2 and (not toks or toks[0] < 13):
        return None
    total, cur = 0, 0
    for v in toks:
        if v == 100:
            cur = (cur or 1) * 100
        elif v == 1000:
            total += (cur or 1) * 1000
            cur = 0
        else:
            cur += v
    return total + cur


def no_words(n):
    def u100(k):
        if k < 20:
            return _NO1[k]
        t, e = divmod(k, 10)
        return _NO10[t * 10] + (_NO1[e] if e else "")

    def u1000(k):
        h, r = divmod(k, 100)
        if not h:
            return u100(r)
        s = ("ett" if h == 1 else _NO1[h]) + " hundre"
        return s + (" og " + u100(r) if r else "")
    if n < 1000:
        return u1000(n)
    t, r = divmod(n, 1000)
    s = ("ett" if t == 1 else u1000(t)) + " tusen"
    if r:
        s += (" og " if r < 100 else " ") + u1000(r)
    return s


def _numword(m):
    v = sv_value(m.group(0))
    if v is None:
        return m.group(0)
    s = no_words(v)
    return _cap(s) if m.group(0)[:1].isupper() else s


PHRASE.append((r"(?<![\w-])(?:%s){2,}(?![\w-])|(?<![\w-])(?:tretton|fjorton|femton|sexton|sjutton|arton|nitton|tjugo|trettio|fyrtio|femtio|sextio|sjuttio|åttio|nittio)(?![\w-])"
               % "|".join(m for m, _v in _SV), _numword))
PHRASE.append((r"(?<![\w-])(?:%s)(?:%s)+(?![\w-])|(?<![\w-])(?:Tretton|Fjorton|Femton|Sexton|Sjutton|Arton|Nitton|Tjugo|Trettio|Fyrtio|Femtio|Sextio|Sjuttio|Åttio|Nittio)(?![\w-])"
               % ("|".join(_cap(m) for m, _v in _SV), "|".join(m for m, _v in _SV)), _numword))

POST += [
    (r"\bverd\b", "verdt"), (r"\bberekne", "beregne"), (r"\bBerekn", "Beregn"), (r"\baukende\b", "økende"), (r"\bauker\b", "øker"),
    (r"\bTilsvaret\b", "Svaret"), (r"\btilsvaret\b", "svaret"), (r"\bforandring", "endring"), (r"\bForandring", "Endring"),
]
PHRASE += [(r"\b[Bb]redden-först-sökning\b", lambda m: ("B" if m.group(0)[0] == "B" else "b") + "redde-først-søk"),
           (r"\b[Dd]jupet-först-sökning\b", lambda m: ("D" if m.group(0)[0] == "D" else "d") + "ybde-først-søk")]


# årskurs N → (N + 1). trinn, kursnivåer → norske kurs
def _ak(m):
    pre = {"för ": "for ", "i ": "på ", "": "", "För ": "For ", "I ": "På "}[m.group(1) or ""]
    a = int(m.group(2))
    if m.group(3):
        return "%s%d.–%d. trinn" % (pre, a + 1, int(m.group(3)) + 1)
    return "%s%d. trinn" % (pre, a + 1)


_COURSE = {("matematik", "1c"): "Matematikk 1T", ("matematik", "2c"): "Matematikk R1", ("matematik", "3c"): "Matematikk R1", ("matematik", "4"): "Matematikk R2",
           ("matematik", "5"): "Matematikk R2", ("biologi", "1"): "Biologi 1", ("biologi", "2"): "Biologi 2", ("fysik", "1b"): "Fysikk 1", ("fysik", "2"): "Fysikk 2",
           ("kemi", "1"): "Kjemi 1", ("kemi", "2"): "Kjemi 2", ("programmering", "1"): "Programmering og modellering X",
           ("engelska", "1"): "Engelsk Vg1", ("engelska", "2"): "Engelsk 1", ("engelska", "3"): "Engelsk 2"}
_LEVEL = {"1c": "1T", "2c": "R1", "3c": "R1", "4": "R2", "5": "R2"}


def _niva(m):
    k = (m.group(1).lower(), m.group(2))
    s = _COURSE.get(k, m.group(0))
    return s if m.group(1)[0].isupper() else s[0].lower() + s[1:]


PHRASE += [(r"\b(för |i |För |I )?[Åå]rskurs(?:erna)? (\d+)(?:[–-](\d+))?\b", _ak), (r"\b[Åå]k (\d+)(?:[–-](\d+))?\b", lambda m: "%d.%s trinn" % (int(m.group(1)) + 1, ("–%d." % (int(m.group(2)) + 1)) if m.group(2) else "")),
           (r"\b([Mm]atematik|[Bb]iologi|[Ff]ysik|[Kk]emi|[Pp]rogrammering|[Ee]ngelska) nivå (1c|2c|3c|1b|\d)\b", _niva),
           (r"\bnivå (1c|2c|3c)\b", lambda m: _LEVEL[m.group(1)])]

GLOSS4 = [
    ("meningarna", "setningene"), ("meningar", "setninger"), ("meningen", "setningen"), ("mening", "setning"), ("rätta", "riktige"), ("rätt", "riktig"),
    ("fyll i", "fyll inn"), ("på engelska", "på engelsk"), ("engelska", "engelsk"), ("datumet", "datoen"), ("kortsvar", "kortsvar"),
    ("använda", "bruke"), ("använder", "bruker"), ("används", "brukes"), ("använd", "bruk"), ("användes", "ble brukt"), ("tidsperiod", "tidsperiode"),
    ("erfarenheter", "erfaringer"), ("erfarenhet", "erfaring"),
]
for _sv, _no in GLOSS4:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
POST += [(r"(?<=\w) - (?=\w)", "-"), (r"(?<=\w)- (?=\w)", "-"), (r"(?<=\s)- (?=\w)", "-"), (r"-e's\b", "-es")]
PHRASE += [(r"\bquestion tags\b", "question tags"), (r"\bquestion tag\b", "question tag"), (r"\bQuestion tags\b", "Question tags")]
POST += [(r"\bHvilken spørsmål\b", "Hvilket spørsmål"), (r"\bhvilken spørsmål\b", "hvilket spørsmål"), (r"\bdet engelsk ordet\b", "det engelske ordet"),
         (r"\bmangles\b", "mangler"), (r"\bpå engelske\b", "på engelsk")]
WORDS.update({"jättebra": "kjempebra", "ersättningsformer": "erstatningsformer", "ersättningsform": "erstatningsform", "överblick": "oversikt", "förklaringar": "forklaringer",
              "läromedel": "læremidler", "skrivhäfte": "skrivebok", "kängor": "støvletter", "skogsskövling": "avskoging", "ojämlikhet": "ulikhet",
              "öppettider": "åpningstider", "räknebart": "tellbart", "räknebara": "tellbare", "oräknebart": "utellbart", "oräknebara": "utellbare",
              "förkyld": "forkjølet", "flykting": "flyktning", "medborgarskap": "statsborgerskap"})
POST += [(r"\bjakånd\b", "jakende"), (r"\bkommer unna\b", "kommer fra")]
PHRASE += [(r"\bkommer (ifrån|från)\b", "kommer fra")]
WORDS.update({"sägandet": "uttalelsen", "ö": "øy"})
PHRASE += [(r"(?<![\w-])-(ed|es|er|est|ing|ies|ied|ier|iest|ly|ily|s|d|r|st|ful|ous|able|ible|al|y|tion|sion|ment|ness|ity|dom|ship|hood|or|ist|ian|en|ise|ize|less)\b", lambda m: m.group(0)),
           (r"\b(\d+):(e|a)\b", lambda m: m.group(1) + "."), (r"\b[Dd]atum\b", lambda m: m.group(0)[0].replace("D", "D").replace("d", "d") + "ato"),
           (r"\b[Dd]atumet\b", lambda m: m.group(0)[0] + "atoen"), (r"\b[Dd]ubbelteckning\b", lambda m: ("D" if m.group(0)[0] == "D" else "d") + "obling")]
POST += [(r"(?<!\.)\.\.(?!\.)", ".")]

GLOSS5 = [
    ("is", "is"), ("isen", "isen"), ("kolföreningar", "karbonforbindelser"), ("kolförening", "karbonforbindelse"), ("plasterna", "plastene"), ("plaster", "plast"),
    ("strålningsbalans", "strålingsbalanse"), ("strålningen", "strålingen"), ("strålning", "stråling"), ("universums", "universets"), ("universum", "universet"),
    ("material och", "materialer og"), ("elden", "ilden"), ("eld", "ild"), ("djurgrupperna", "dyregruppene"), ("djurgrupper", "dyregrupper"), ("djurgrupp", "dyregruppe"),
    ("elkretsar", "elektriske kretser"), ("elkretsen", "den elektriske kretsen"), ("elkrets", "elektrisk krets"), ("vardagskemikalier", "kjemikalier i hverdagen"),
    ("vardagssamtal", "hverdagssamtaler"), ("vardagsprat", "hverdagsprat"), ("vardagen", "hverdagen"), ("vardag", "hverdag"), ("Ohms lag", "Ohms lov"),
    ("kinematik", "kinematikk"), ("redoxreaktionerna", "redoksreaksjonene"), ("redoxreaktioner", "redoksreaksjoner"), ("redoxreaktion", "redoksreaksjon"), ("redox", "redoks"),
    ("syra–basjämvikter", "syre–base-likevekter"), ("syra–bas", "syre–base"), ("laddade", "ladde"), ("laddad", "ladd"), ("kaströrelse", "kastebevegelse"),
    ("kaströrelser", "kastebevegelser"), ("biomolekyler", "biomolekyler"), ("metabolism", "metabolisme"), ("kvantfysik", "kvantefysikk"), ("huvudgrupper", "hovedgrupper"),
    ("djurs beteende", "dyrs atferd"), ("beteendet", "atferden"), ("beteende", "atferd"), ("kollokationer", "kollokasjoner"), ("kollokation", "kollokasjon"),
    ("participkonstruktioner", "partisippkonstruksjoner"), ("participkonstruktion", "partisippkonstruksjon"), ("indirekt tal", "indirekte tale"), ("indirekta frågor", "indirekte spørsmål"),
    ("uppmaningar", "oppfordringer"), ("uppmaning", "oppfordring"), ("kläder", "klær"), ("kläderna", "klærne"), ("skolsaker", "skolesaker"), ("skolämnen", "skolefag"),
    ("skolämne", "skolefag"), ("skolan", "skolen"), ("skola", "skole"), ("skolor", "skoler"), ("hälsa och presentera", "hilse og presentere"), ("ägande", "eieform"),
    ("inbjudningar", "invitasjoner"), ("inbjudan", "invitasjon"), ("känslorna", "følelsene"), ("känslor", "følelser"), ("känsla", "følelse"),
    ("meningsbyggnad", "setningsbygning"), ("recensioner", "anmeldelser"), ("recension", "anmeldelse"), ("färger", "farger"), ("färg", "farge"),
]
for _sv, _no in GLOSS5:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    if _cap(_sv) != _sv:
        PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
POST += [(r"\bph\b", "pH"), (r"(?<=\w)-(og|eller)\b", r"- \1"), (r"\bfarver\b", "farger"), (r"\bFarver\b", "Farger"), (r"\bfarve\b", "farge")]

GLOSS6 = [
    ("Logaritmera båda leden", "Ta logaritmen på begge sider"), ("logaritmera båda leden", "ta logaritmen på begge sider"), ("logaritmera", "ta logaritmen av"),
    ("vems", "hvem sin"), ("valet", "valget"), ("golvytan", "gulvflaten"), ("golvyta", "gulvflate"), ("mattans area", "teppets areal"), ("mattytan", "teppets areal"),
    ("bottenytan", "bunnflaten"), ("bottenyta", "bunnflate"), ("basytan", "grunnflaten"), ("basytor", "grunnflater"), ("basyta", "grunnflate"),
    ("sidoytor", "sideflater"), ("sidoytorna", "sideflatene"), ("sidoyta", "sideflate"), ("ytan", "flaten"),
    ("exponentialekvationer", "eksponentiallikninger"), ("exponentialekvation", "eksponentiallikning"), ("maximipunkt", "maksimumspunkt"), ("minimipunkt", "minimumspunkt"),
    ("kateten", "kateten"), ("katetern", "katetene"), ("totalkostnaden", "totalkostnaden"), ("totalkostnad", "totalkostnad"), ("lott", "lodd"), ("lotter", "lodd"), ("strutar", "kremmerhus"), ("strut", "kremmerhus"), ("multiplerna", "multiplene"),
    ("yttervinklarna", "ytrevinklene"), ("yttervinkel", "ytrevinkel"), ("yttervinklar", "ytrevinkler"), ("korv", "pølse"), ("korvar", "pølser"),
    ("minutvisaren", "minuttviseren"), ("timvisaren", "timeviseren"), ("klöver", "kløver"), ("vardagsproblem", "hverdagsproblem"), ("repet", "tauet"), ("rep", "tau"),
]
for _sv, _no in GLOSS6:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    if _cap(_sv) != _sv:
        PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
GLOSS7 = [("surt", "surt"), ("sura", "sure"), ("sur", "sur"), ("surare", "surere"), ("lägg ihop", "legg sammen"), ("lägg samman", "legg sammen"), ("lägg till", "legg til"), ("lägg", "legg")]
for _sv, _no in GLOSS7:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))

GLOSS8 = [
    ("likbenta", "likebeinte"), ("likbent", "likebeint"), ("liksidiga", "likesidede"), ("liksidig", "likesidet"), ("godtycklig", "vilkårlig"), ("godtyckligt", "vilkårlig"),
    ("framifrån", "forfra"), ("nedifrån", "nedenfra"), ("ovanifrån", "ovenfra"), ("bakifrån", "bakfra"), ("arcusfunktionerna", "arcusfunksjonene"), ("arcusfunktioner", "arcusfunksjoner"),
    ("alternatvinklar", "alternatvinkler"), ("alternatvinklarna", "alternatvinklene"), ("dubblorna", "duplikatene"), ("dubblor", "duplikater"), ("kodning", "koding"), ("datorgrafik", "datagrafikk"),
    ("delbarhetsregler", "delelighetsregler"), ("delbarhetsreglerna", "delelighetsreglene"), ("grannetal", "nabotall"), ("granntal", "nabotall"), ("specialfallet", "spesialtilfellet"),
    ("mittermen", "midtleddet"), ("kvarvarande", "gjenværende"), ("samvarierar", "samvarierer"), ("bortkryssade", "overstrøkne"), ("femgrupper", "femmergrupper"), ("femgruppen", "femmergruppen"),
    ("tiologaritmen", "tierlogaritmen"), ("briggska", "briggske"), ("diofantiska", "diofantiske"), ("diofantisk", "diofantisk"), ("kontrapositivt", "kontrapositivt"),
    ("konjugatroten", "den konjugerte roten"), ("enkronorsmynt", "enkronemynt"), ("stapelns", "søylens"), ("stapeln", "søylen"), ("staplar", "søyler"), ("stapel", "søyle"),
    ("tredjegradsekvation", "tredjegradslikning"), ("multiplicering", "multiplikasjon"), ("stambråk", "stambrøk"), ("deriveringsregeln", "derivasjonsregelen"),
    ("derivatafunktionen", "den deriverte funksjonen"), ("inklusion", "inklusjon"), ("exklusion", "eksklusjon"), ("komplext", "komplekst"), ("exponential", "eksponential"),
    ("annuitetslån", "annuitetslån"), ("primtalsfaktorisera", "primtallsfaktorisere"), ("kvadratrötter", "kvadratrøtter"), ("sjuhörning", "sjukant"),
]
for _sv, _no in GLOSS8:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
GLOSS9 = [("Kvadrerings- och konjugatregeln", "Kvadratsetningene og konjugatsetningen"), ("kvadreringsreglerna", "kvadratsetningene"), ("kvadreringsregeln", "kvadratsetningen"),
          ("kvadreringsregel", "kvadratsetning"), ("fjärdedelarna", "fjerdedelene"), ("fjärdedelar", "fjerdedeler"), ("fjärdedelen", "fjerdedelen"), ("fjärdedels", "fjerdedels"),
          ("fjärdedel", "fjerdedel"), ("kvartar", "fjerdedeler")]
for _sv, _no in GLOSS9:
    PHRASE.append((r"(?<![\w-])" + re.escape(_sv) + r"(?![\w-])", _no))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_sv)) + r"(?![\w-])", _cap(_no)))
