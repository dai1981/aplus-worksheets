"""Norge / Danmark: Apertium の誤訳とスウェーデン語の残りを直す置き換え表（content/no・content/dk の文に直接かける）。
  python3 tools/nordic_fix.py no|dk [--dry]
コード（<span class='code'>）の中は変えない。英語の教科（english）は英文を壊さないよう SAFE の語だけ。
nordic_port.py・nordic_en.py が書く前にも fix_unit を通す。"""
import json, glob, os, re, sys

# (正規表現, 置き換え)。\b は語の境界（æøå も語の文字）
NO = [
    # bio → kino（スウェーデン語の bio = 映画館）
    (r"\bKinomolekyls\b", "Biomolekylers"), (r"\b([Kk])inomolekyl", lambda m: ("B" if m.group(1) == "K" else "b") + "iomolekyl"),
    (r"\b([Kk])inogass", lambda m: ("B" if m.group(1) == "K" else "b") + "iogass"), (r"\b([Kk])inoplast", lambda m: ("B" if m.group(1) == "K" else "b") + "ioplast"),
    (r"\bKino- og genteknologiske", "Bio- og genteknologiske"),
    # UV → HUBRO
    (r"\bHUBRO-strålning", "UV-stråling"), (r"\bHUBRO", "UV"),
    # koppling → clutch
    (r"\b([Ss])erieclutch", lambda m: m.group(1) + "eriekobling"), (r"\b([Pp])arallellclutch", lambda m: m.group(1) + "arallellkobling"),
    (r"\bgjenclutch", "tilbakekobling"), (r"\bgenclutch", "tilbakekobling"), (r"\bclutchen mellom to nerveceller", "koblingen mellom to nerveceller"),
    (r"\bHvilken clutch\b", "Hvilken kobling"), (r"\bclutchen\b", "koblingen"), (r"\bclutch\b", "kobling"),
    # avfall → rask
    (r"\b([Mm])atrask", lambda m: m.group(1) + "atavfall"), (r"\bKinnerask\b", "Atomavfall"), (r"\bkinnerask\b", "atomavfall"),
    (r"\bfarlig rask\b", "farlig avfall"), (r"\bFarlig rask\b", "Farlig avfall"), (r"\bdet farlige rasket\b", "det farlige avfallet"),
    (r"\brasket\b", "avfallet"), (r"\bhusholdningsrask(et|ene)?\b", "husholdningsavfallet"), (r"\blanglivet rask\b", "langlivet avfall"),
    # rekursiv → salgskursiv
    (r"\b([Ss])algskursiv", lambda m: ("R" if m.group(1) == "S" else "r") + "ekursiv"),
    # groddjur → frødyr
    (r"\bFrøet er et frødyr\b", "Frosken er et amfibium"), (r"\bfrødyr\b", "amfibier"), (r"\bFrødyr\b", "Amfibier"),
    (r"\bFrøet er et kryp?dyr\b", "Frosken er et krypdyr"),
    # svenske ord som er blitt stående
    (r"\b([Gg])ammastrålning", lambda m: m.group(1) + "ammastråling"), (r"\b([Rr])øntgenstrålning", lambda m: m.group(1) + "øntgenstråling"),
    (r"\bhavnestrålning\b", "betastråling"), (r"\bstrålningenergi\b", "strålingsenergi"), (r"\bstrålning\b", "stråling"), (r"\bStrålning\b", "Stråling"),
    (r"\bfaktagranskning\b", "faktasjekk"), (r"\bkokning\b", "koking"), (r"\bslutet\b", "slutten"), (r"\bkliver\b", "går"),
    (r"\btyngd\b", "tyngde"), (r"\b([Kk])olhydrat", lambda m: ("K" if m.group(1) == "K" else "k") + "arbohydrat"), (r"\bframben\b", "forbein"),
    (r"\bskolverket\.se\b", "udir.no"), (r"\bmedurs\b", "med klokka"), (r"\bglasfiber\b", "glassfiber"), (r"\bfåtal\b", "fåtall"),
    (r"\bsignalsubstans\b", "signalstoff"), (r"\bekologisk odling\b", "økologisk dyrking"), (r"\bdatorsystem\b", "datasystem"),
    (r"\bkortlek\b", "kortstokk"), (r"\bur en kortstokk\b", "fra en kortstokk"), (r"\blånglivade\b", "langlivede"), (r"\btoarullar\b", "dorullkjerner"),
    (r"\bluftstrupen\b", "luftrøret"), (r"\bmagsyran?\b", "magesyren"), (r"\brostning\b", "rusting"), (r"\bdatorkraft\b", "datakraft"),
    (r"\bklyvs\b", "spaltes"), (r"\bomvandlingen\b", "omdanningen"), (r"\benergiomvandling\b", "energiomdanning"), (r"\bidentifiering\b", "identifisering"),
    (r"\bjordlager\b", "jordlag"), (r"\bskokartong\b", "skoeske"), (r"\blängd\b", "lengde"), (r"\bmikroplaster\b", "mikroplast"),
    (r"\bstapel- og linjediagram\b", "søyle- og linjediagram"), (r"\butåtriktade\b", "utadrettede"), (r"\bupphettning\b", "oppvarming"),
    (r"\bmobila\b", "mobile"), (r"\buppkommer\b", "oppstår"), (r"\bkrocken\b", "kollisjonen"), (r"\bdominanta\b", "dominante"),
    (r"\bsulan\b", "sålen"), (r"\bpausar\b", "pauser"), (r"\bGPU:dere\b", "GPU-er"), (r"\bfilterbubblor\b", "filterbobler"),
    (r"\bskottår\b", "skuddår"), (r"\bintilliggande\b", "tilliggende"), (r"\bettusen\b", "ett tusen"), (r"\bstandardavvikelser\b", "standardavvik"),
    (r"\bamortering\b", "avdrag"), (r"\bartificiell\b", "kunstig"), (r"\bvaliderar\b", "validerer"), (r"\bskalning\b", "skalering"),
    (r"\bospecifikt\b", "uspesifikt"), (r"\bepigenetik\b", "epigenetikk"), (r"\bpolysackarider\b", "polysakkarider"), (r"\bpolarisation\b", "polarisering"),
    (r"\bdatormodeller\b", "datamodeller"), (r"\bdatasalen\b", "datarommet"), (r"\bkaffesump\b", "kaffegrut"), (r"\bglasstrut\b", "iskremkjeks"),
    (r"\bkolets\b", "karbonets"), (r"\bkroppstyper\b", "kroppsfasonger"),
    # Apertium-feil (ord som finnes, men gir feil mening)
    (r"\bleper sammen\b", "lever sammen"), (r"\bhjerte-beholdersykdom\b", "hjerte- og karsykdom"), (r"\bbeholdersykdom\b", "karsykdom"),
    (r"\bde innlærte vandlene\b", "lært atferd"), (r"\bde medfødte vandlene\b", "medfødt atferd"), (r"\bden formidlede delen\b", "den opplyste delen"),
    (r"\bkniven karver\b", "kniven skjærer"), (r"\bfallerer\b", "svikter"), (r"\bstilledon\b", "aktuatorer"), (r"\bfastner i plast\b", "setter seg fast i plast"),
    (r"\bFlytter halven\b", "Flytter halvdelen"), (r"\bg trukken ned\b", "g rettet nedover"), (r"\bI en trukken graf\b", "I en rettet graf"), (r"\btrukken graf\b", "rettet graf"),
    (r"\bkontaktyten\b", "kontaktflaten"), (r"\b([Tt])eppeyten\b", lambda m: ("M" if m.group(1) == "T" else "m") + "antelflaten"),
    (r"\b([Tt])eppeyta\b", lambda m: ("M" if m.group(1) == "T" else "m") + "antelflate"), (r"\boksygenbrist\b", "oksygenmangel"), (r"\bvætegass\b", "hydrogengass"),
    (r"\blysens\b", "lysets"), (r"\bregnede biler med strek\b", "talte biler med streker"),
    (r"\b(AND|OR|NOT|XOR|NAND|NOR) - grind\b", r"\1-port"), (r"\b(AND|OR|NOT|XOR|NAND|NOR)-grind\b", r"\1-port"), (r"\bgrinder\b", "porter"), (r"\bgrinden\b", "porten"),
    (r"\bEn forbindelse har (?=[\d ]+(?:,\d+)? kr)", "En forening har "), (r"\bviser å (?=\d)", "viser at "), (r"\bom nøyaktig to er\b", "hvis nøyaktig to er"),
    (r"\b1 tideler\b", "1 tidel"), (r"\bsjanse å\b", "sjanse for å"), (r"\bHvor mange filer får plass (?:på det meste|høyst)", "Hvor mange filer er det høyst plass til"), (r"\bpå det meste\b", "høyst"),
    (r" ?×(?= )", " ·"), ("×", "·"), (r" ÷ ", " : "), ("÷", ":"),      # norske skolebøker skriver 4 · 6 og 24 : 6
    (r"\bden positive flisen\b", "den positive platen"), (r"\bden negative flisen\b", "den negative platen"),
]

DK = [
    (r"\b([Bb])iografgas", lambda m: m.group(1) + "iogas"), (r"\b([Bb])iografplastic", lambda m: m.group(1) + "ioplast"), (r"\b([Bb])iografmolekyle", lambda m: m.group(1) + "iomolekyle"),
    (r"\bBiograf- og genteknologiske", "Bio- og genteknologiske"),
    (r"\bHUBRO-strålning", "UV-stråling"), (r"\bHUBRO", "UV"),
    (r"\b([Ss])erieclutch", lambda m: m.group(1) + "erieforbindelse"), (r"\b([Pp])arallelclutch", lambda m: m.group(1) + "arallelforbindelse"),
    (r"\bgenclutch", "tilbagekobling"), (r"\bgjenclutch", "tilbagekobling"), (r"\bHvilken clutch\b", "Hvilken forbindelse"), (r"\bclutchen\b", "forbindelsen"), (r"\bclutch\b", "forbindelse"),
    (r"\b([Mm])adrask", lambda m: m.group(1) + "adaffald"), (r"\bKærnerask\b", "Atomaffald"), (r"\bkærnerask\b", "atomaffald"),
    (r"\bfarligt rask\b", "farligt affald"), (r"\bFarligt rask\b", "Farligt affald"), (r"\bdet farlige rask\b", "det farlige affald"), (r"\bhusholdningsrask(et|ene)?\b", "husholdningsaffaldet"),
    (r"\blanglivet rask\b", "langlivet affald"),
    (r"\b([Ss])algskursiv", lambda m: ("R" if m.group(1) == "S" else "r") + "ekursiv"),
    (r"\bFrøet er et frødyr\b", "Frøen er et padde"), (r"\bFrøet er et krybdyr\b", "Frøen er et krybdyr"), (r"\bEr frøet et krybdyr\b", "Er frøen et krybdyr"),
    (r"\bfrødyr\b", "padder"), (r"\bFrødyr\b", "Padder"),
    (r"\b([Gg])ammastrålning", lambda m: m.group(1) + "ammastråling"), (r"\b([Rr])øntgenstrålning", lambda m: m.group(1) + "øntgenstråling"),
    (r"\bhavnestrålning\b", "betastråling"), (r"\bstrålning\b", "stråling"), (r"\bStrålning\b", "Stråling"),
    (r"\bskolverket\.se\b", "dr.dk"), (r"\bVand spjelkkase\b", "Vand spaltes"), (r"\braske frem og tilbake-rørelse\b", "hurtige frem- og tilbagegående bevægelser"),
    # nob-dan: «gir» → «gear», «flate» → «yde» osv.
    (r"\bgear\b", "giver"), (r"\bGear\b", "Giver"),
    (r"\blyset studser mod en yde\b", "lyset kastes tilbage fra en overflade"), (r"\bstudser\b", "hopper"), (r"\ben yde\b", "en overflade"), (r"\byden\b", "overfladen"),
    (r"\b([Tt])eppeyden\b", lambda m: ("K" if m.group(1) == "T" else "k") + "appen"), (r"\bkontaktyden\b", "kontaktfladen"),
    (r"\ben bal\b", "en bold"), (r"\bEn bal\b", "En bold"), (r"\bbalden\b", "bolden"), (r"\bbal\b", "bold"), (r"\bhvilket bold\b", "hvilken bold"),
    (r"\bsamme ophøje\b", "samme højde"), (r"\bat ophøje temperaturen\b", "at hæve temperaturen"), (r"\bat ophøje trykken\b", "at hæve trykket"), (r"\btrykken\b", "trykket"),
    (r"\bomvandel\b", "omdanner"), (r"\btrænges\b", "kræves"), (r"\bnavnemåde\b", "navneform"), (r"\bpengeene\b", "pengene"), (r"\broderne\b", "rødderne"),
    (r"\bgrundemne\b", "grundstof"), (r"\bgrundemner\b", "grundstoffer"), (r"\bopover\b", "opad"), (r"\bbredes med sporer\b", "spredes med sporer"),
    (r"\bøgning\b", "stigning"), (r"\bdet fattes\b", "der mangler"), (r"\bHvor meget fattes\b", "Hvor meget mangler der"),
    (r"\b(AND|OR|NOT|XOR|NAND|NOR) - grind\b", r"\1-gate"), (r"\b(AND|OR|NOT|XOR|NAND|NOR)-grind\b", r"\1-gate"), (r"\bgrinde\b", "gates"), (r"\bgrinden\b", "gaten"),
    (r"\bAntal strikker\b", "Antal tændstikker"), (r"\b(\d+) strikker\b", r"\1 tændstikker"), (r"\bstrikker\b", "tændstikker"),
    (r"\bden positive flise\b", "den positive plade"), (r"\bden negative flise\b", "den negative plade"),
    (r"\bdresserer immunforsvaret\b", "træner immunforsvaret"), (r"\bI en trukken graf\b", "I en orienteret graf"), (r"\btrukken graf\b", "orienteret graf"),
    (r"\bleper sammen\b", "lever sammen"), (r"\bde innlærte vandlene\b", "lært adfærd"), (r"\bde medfødte vandlene\b", "medfødt adfærd"),
    (r"\boksygenbrist\b", "iltmangel"), (r"\bilbrist\b", "iltmangel"), (r"\bmedurs\b", "med uret"), (r"\bfaktagranskning\b", "faktatjek"),
    (r"\bkolhydrat\b", "kulhydrat"), (r"\bKolhydrat\b", "Kulhydrat"),
]

# 英語・国語の教科（わざと間違えた形が誤答にある）でもかけてよい語（英語の文に出てこない長い語・誤訳だけ）
SAFE_RE = re.compile(r"kino|biograf|HUBRO|clutch|rask|salgskursiv|frødyr|strålning|skolverket|spjelkkase|vandlene|beholdersykdom")


def _split_code(s):
    return re.split(r"(<span class='code'>.*?</span>|<pre.*?</pre>)", s, flags=re.S)


def fix_text(s, table, english=False):
    if not isinstance(s, str) or not s:
        return s
    parts = _split_code(s)
    for i in range(0, len(parts), 2):
        t = parts[i]
        for a, b in table:
            if english and not SAFE_RE.search(a):
                continue
            t = re.sub(a, b, t)
        parts[i] = t
    return "".join(parts)


NO_ALL = [      # gjelder alle fag, også engelsk og norsk
    (r"”([^”<>]*(?:<(?!/?(?:p|li|td|tr|div)\b)[^<>]*>[^”<>]*)*)”", r"«\1»"),
    (r"«([^«»]*)«", r"«\1»"),
    (r"(\d+) var(?=</)", r"\1 hver"), (r"3 \+ 4 fast tiere", "3 + 4, bare med tiere"), (r"\bpartall tall\b", "partall"), (r"\bflyger\b", "flyr"), (r"om gangen og peke\b", "om gangen og pek"),
    (r"(Begynn [^.<]{3,60}) og telle videre", r"\1 og tell videre"), (r"Tell begge gruppene og sammenligner", "Tell begge gruppene og sammenlign"), (r"fortsett og finne regelen", "fortsett og finn regelen"), (r"sto foran den\.", "sto foran det."),
    (r"\(UV\)′", "(uv)′"), (r"(?<=′v [+−] )UV′", "uv′"), (r"k₁ · k₂", "a₁ · a₂"), (r"\bAndragrad", "Andregrad"), (r"\bandragrad", "andregrad"), (r"\bPolynomligning", "Polynomlikning"), (r"\bpolynomligning", "polynomlikning"), (r"\bselvmotsigelse", "motsigelse"),
    (r"\bLigning(?=(er|en|ene|ssystem)?\b)", "Likning"), (r"\bligning(?=(er|en|ene|ssystem)?\b)", "likning"), (r"\blikningssystem", "likningssett"), (r"\bLikningssystem", "Likningssett"), (r"(<sup>)-(?=[\dx])", r"\1−"),
    (r"Rett avdrag: like stor avdrag", "Serielån: like stort avdrag"), (r"Ved rett avdrag betaler du like stor del av lånet", "Med et serielån betaler du ned like mye av lånet"), (r"lån, rett avdrag", "lån, serielån"), (r"\brett avdrag\b", "serielån"),
    (r"(ikke novel(?:<[^>]+>)*Svar: (?:<[^>]+>)*)holiday", r"\1short story"), (r"\bTall og datum\b", "Tall og dato"), (r"(<p[^>]*>)12:e(?=<)", r"\g<1>12."), (r"\b14/2 på engelsk", "14. februar på engelsk"), (r"\bLet opp (stedet|setningen)", r"Finn \1"), (r"\bstrek under det viktige", "understrek det viktige"),
    (r"(?<=Svar: )får\b", "sau"), (r"<b>får</b>", "<b>sau</b>"), (r"\ben gul trøye\b", "en gul genser"), (r"\bsultent\b", "sulten"), (r"\bI pennfodralet\b", "I pennalet"), (r"\blikner norsk ord men\b", "likner norske ord, men"), (r"\(just nå\)", "(akkurat nå)"),
    (r"Gå glipp av nektende", "Overse nektende ord"), (r"Gå glipp av despite", "Overse despite"), (r"Gå glipp av motargumenter", "Overse motargumenter"), (r">Bland sammen ", ">Blande sammen "), (r">Slutt når et ord mangler", ">Gi opp når et ord mangler"), (r"\bMigration: ", "Migrasjon: "),
    (r"Graden til en grad", "Graden til en node"), (r"\bmaleadresse", "mottakeradresse"), (r"\bEt aktuator", "En aktuator"), (r"\bet aktuator", "en aktuator"), (r"\bén mindre problem", "et mindre problem"), (r"\bbubbel", "boble"), (r"\bBubbel", "Boble"), (r"\b(\d) byter\b", r"\1 byte"), (r"forlat EE-avfall", "lever EE-avfall"), (r"\bi batteriholderen", "i batteriboksen"), (r"er oppgaver som kan kobles", "er opplysninger som kan kobles"), (r"\bok_med\b", "legg_til"), (r"funksjonen oka\b", "funksjonen legg_til"), (r"Hvilken verdi har kalkulatoren", "Hvilken verdi har telleren"), (r"Oversett, deretter kjører", "Oversett først, kjør etterpå"), (r"det koblet hendelseshåndtereren", "den tilkoblede hendelseshåndtereren"), (r"\b(R|r)ad (\d): (n|if|print|for|def|while)", lambda m: ("Linje " if m[1] == "R" else "linje ") + m[2] + ": " + m[3]), (r"med 1 000 element\b", "med 1 000 elementer"), (r"sist inn, først ut; kø: først inn først ut", "sist inn, først ut; kø: først inn, først ut"), (r"som viser hvilken type fil det er", "som viser filtypen"), (r"\bmissinformasjon", "feilinformasjon"), (r"\bMissinformasjon", "Feilinformasjon"), (r"\boka\(\)", "legg_til()"), (r"^rad (\d+)$", r"linje \1"), (r"de første 1 byter", "den første byten"), (r"de første (\d) byter", r"de første \1 bytene"), (r"\boppgaver som kan kobles", "opplysninger som kan kobles"), (r"forskjellige objekt;", "forskjellige objekter;"),
    (r"Pappemballasje sorteres for seg", "Melkekartonger sorteres sammen med papir og papp"), (r"sammen med pappemballasjen", "sammen med papir og papp"), (r"blant pappemballasje", "blant papir og papp"), (r"er pappemballasje", "sorteres som papir og papp"), (r"\bpappemballasje\b", "papir og papp"), (r"\bmelkpakke\b", "melkekartong"), (r"\bMelkpakke\b", "Melkekartong"), (r"Det er laget av papir", "Den er laget av papp"),
    (r"\bMateriale har egenskaper", "Materialer har egenskaper"), (r"og Vitamin D", "og vitamin D"),
    (r"\bkm/h\b", "km/t"), (r"(?<=\d) h\b(?=[ .,;:?)<]|$)(?! ?[·+])", " t"), (r"\bbetales av med\b", "betales ned med"), (r"\bpå en kart\b", "på et kart"), (r"\bTell fra venstre\b", "Regn fra venstre"),
    (r"\bANTALL\.OM\b", "ANTALL.HVIS"), (r"=SUM\(", "=SUMMER("), (r"=MAX\(", "=STØRST("), (r"(?<![A-Z.])SUM(?=[, ]+MAX)", "SUMMER"), (r"(?<=SUMMER, )MAX\b", "STØRST"),
]


def fix_unit(d, cc):
    table = NO if cc == "no" else DK
    eng = d.get("subject") in ("english", "norsk", "dansk") or re.search(r"/(english|norsk|dansk)/", d.get("_path", ""))
    f = lambda s: fix_text(s, table, eng)
    if cc == "no" and d.get("subject") != "norsk":
        g = f
        f = lambda s: fix_text(g(s), NO_ALL)
    for k in ("title", "seo_title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text", "domain"):
        if k in d:
            d[k] = f(d[k])
    for x in d.get("faq", []):
        x["q"], x["a"] = f(x["q"]), f(x["a"])
    for s in d.get("sets", []):
        s["title"] = f(s["title"])
        for it in s["items"]:
            it["q"], it["e"] = f(it["q"]), f(it.get("e", ""))
            it["c"] = [f(c) for c in it["c"]]
    return d


if __name__ == "__main__":
    cc = sys.argv[1]
    dry = "--dry" in sys.argv
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", cc)
    n = 0
    for p in sorted(glob.glob(os.path.join(root, "*", "*", "*.json"))):
        raw = open(p, encoding="utf-8").read()
        d = json.loads(raw)
        d["_path"] = p
        fix_unit(d, cc)
        d.pop("_path")
        out = json.dumps(d, ensure_ascii=False, indent=1)
        if json.loads(out) != json.loads(raw):
            n += 1
            for s in d["sets"]:
                for it in s["items"]:
                    assert len(set(it["c"])) == len(it["c"]), (p, it["c"])
            if not dry:
                open(p, "w", encoding="utf-8").write(out)
    print(cc, "changed", n)
