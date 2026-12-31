"""Figures for the other subjects (science, social studies, computing): site/worksheets/assets/fig-set.js, fig-sci.js ...
tools/fig/sets/{country}-{subject}.txt -> site/worksheets/inc/fig/p/{country}-{subject}-{grade}.json, words tools/fig/n/{words}.txt -> inc/fig/n/{words}.json
Run by build_num.py. The text file, one block for each unit (written for the curriculum of that country, never copied from another country):
  [grade-3]
  slug | question types (cir:sw ma ...; the sets under it are added by themselves) | lab ("circuit:two", "parts", ...)
   pick Question with {g}? | Group = a; b; c | -Group that is never asked = d; e | !Group = explanation     (item@icon = with a picture)
   sort Question | Left = a; b; c | Right = d; e | !explanation
   order Question | a > b > c | !explanation            chain = 5 in a row out of a longer list
   ud Situation => name u; name s; name d ! reason | Situation => ...
   zone name:width; name:width | Question => name ! explanation | ends = left; right
   fm Question with {a} | a = 1..10/1 | b = 2,5 | x = name; from; to; step; unit | f = a*b | e = explanation {x} | k = card; card | h = hint | no = a==b
   spot picture (sets/pics_*.py) [- part,part = not asked]     web name (sets/pics_*.py)     cv name (sets/pics_*.py)
  social studies (fig-soc.js, sets/pics_soc*.py):
   map name [- not asked] [+ only these asked]        mapg name | Question with {g}? | Group = key,key | -Group ... | !Group = explanation
  computing (fig-cs.js, sets/pics_cs.py):
   tree Question 1 | Question after yes | Question after no | yes-yes; yes-no; no-yes; no-no        (items with @picture)
   line Question => code ¶ *the line to tap ¶   indented code ! explanation | Question => ...
   tl from,to,step | 1776=Event ! note | -3100=Event         sd Situation => d+ ! why      ll Paris=48.9,2.4      cg Place | t = 12 numbers | r = 12 numbers | !note"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..", ".."); OUT = os.path.join(ROOT, "site/worksheets/inc/fig")
sys.path[:0] = [H, os.path.join(H, "sets"), os.path.join(ROOT, "tools")]
PACK = {("us", "science"): ("en-sci", ["fig-set", "fig-sci"], {"grp": "us"}), ("uk", "science"): ("en-gb-sci", ["fig-set", "fig-sci"], {"grp": "uk"}),
        ("au", "science"): ("en-au-sci", ["fig-set", "fig-sci"], {"hemi": "s", "grp": "au", "sep": 10000, "th": "\u00a0"})}
PACK[("ca-on", "science")] = ("en-ca-sci", ["fig-set", "fig-sci"], {"grp": "us", "sep": 10000, "th": "\u00a0"})
PACK[("us", "social-studies")] = ("en-soc", ["fig-set", "fig-soc"], {"cur": "$", "grp": "us"})
for _s in ("history", "geography"): PACK[("uk", _s)] = ("en-gb-soc", ["fig-set", "fig-soc"], {"cur": "£", "grp": "uk"})
PACK[("us", "computer-science")] = ("en-cs", ["fig-set", "fig-cs"], {"grp": "us"})
PACK[("uk", "computing")] = ("en-gb-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "£"})
PACK[("au", "digital-technologies")] = ("en-au-cs", ["fig-set", "fig-cs"], {"grp": "au", "sep": 10000, "th": "\u00a0"})
PACK[("ca-on", "computer-science")] = ("en-ca-cs", ["fig-set", "fig-cs"], {"grp": "us", "cur": "$", "sep": 10000, "th": "\u00a0"})
PACK[("nz", "maths")] = ("en-nz-mth", ["fig-set", "fig-cs"], {"grp": "au", "cur": "$", "sep": 10000, "th": "\u00a0"})     # units without a number or geometry figure
PACK[("ie", "maths")] = ("en-ie-mth", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€"})
PACK[("sg", "maths")] = ("en-sg-mth", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "$", "sep": 10000, "th": "\u00a0"})
PACK[("in", "maths")] = ("en-in-mth", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "₹", "lakh": 1})
PACK[("nz", "digital-technologies")] = ("en-nz-cs", ["fig-set", "fig-cs"], {"grp": "au", "cur": "$", "sep": 10000, "th": "\u00a0"})
PACK[("ie", "computing")] = ("en-ie-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€"})
PACK[("sg", "computer-science")] = ("en-sg-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "$", "sep": 10000, "th": "\u00a0"})
PACK[("in", "computer-science")] = ("en-in-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "₹", "lakh": 1})
PACK[("nz", "science")] = ("en-nz-sci", ["fig-set", "fig-sci"], {"hemi": "s", "grp": "au", "sep": 10000, "th": "\u00a0"})
PACK[("ie", "science")] = ("en-ie-sci", ["fig-set", "fig-sci"], {"grp": "au"})
PACK[("sg", "science")] = ("en-sg-sci", ["fig-set", "fig-sci"], {"grp": "au", "sep": 10000, "th": "\u00a0"})
PACK[("in", "science")] = ("en-in-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "₹", "lakh": 1})
PACK[("ph", "math")] = ("en-ph-mth", ["fig-set", "fig-cs"], {"grp": "us", "cur": "₱"})
PACK[("ph", "science")] = ("en-ph-sci", ["fig-set", "fig-sci"], {"grp": "us", "cur": "₱"})
PACK[("za", "maths")] = ("en-za-mth", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "R", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("za", "science")] = ("en-za-sci", ["fig-set", "fig-sci"], {"hemi": "s", "grp": "au", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("za", "computer-science")] = PACK[("za", "coding-and-robotics")] = ("en-za-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "R", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("ph", "computer-science")] = ("en-ph-cs", ["fig-set", "fig-cs"], {"grp": "us", "cur": "₱"})
PACK[("de", "mathe")] = ("de-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "de", "cur": "eur", "csuf": "ct", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("de", "informatik")] = ("de-cs", ["fig-set", "fig-cs"], {"grp": "de", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ",", "fn": {"SUM": "SUMME", "AVERAGE": "MITTELWERT"}, "gw": {"NOT": "NICHT", "AND": "UND", "OR": "ODER"},
    "vn": {"score": "punkte", "coins": "taler", "total": "summe", "nums": "zahlen", "best": "groesste", "count": "anzahl", "names": "namen", "word": "wort", "grid": "tabelle", "twice": "doppelt", "add": "addiere"}})
PACK[("de", "science")] = ("de-sci", ["fig-set", "fig-sci"], {"grp": "de", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("fr", "science")] = ("fr-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "€", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("fr", "informatique")] = ("fr-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€", "sep": 1000, "th": "\u00a0", "dec": ",", "fn": {"SUM": "SOMME", "AVERAGE": "MOYENNE"}, "gw": {"NOT": "NON", "AND": "ET", "OR": "OU"},
    "vn": {"score": "points", "lives": "vies", "coins": "pieces", "total": "total", "nums": "nombres", "best": "maxi", "count": "compteur", "names": "fruits", "word": "mot", "grid": "grille", "twice": "double", "add": "ajoute"}})
PACK[("fr", "maths")] = ("fr-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "fr", "cur": "eur", "csuf": "c", "x10": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "br": 1})
PACK[("es", "matematicas")] = ("es-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "es", "cur": "eur", "csuf": "c", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "ov": 1})
PACK[("ar", "matematica")] = ("es-ar-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "es-ar", "sep": 10000, "th": ".\u2060", "dec": ",", "ov": 1})
PACK[("mx", "matematicas")] = ("es-mx-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "es-mx", "cur": "mxn", "sep": 1000, "th": "\u00a0", "ov": 1})
PACK[("it", "matematica")] = ("it-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "it", "cur": "eur", "csuf": "c", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "ov": 1})
PACK[("br", "matematica")] = ("pt-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "pt", "cur": "brl", "sep": 1000, "th": ".\u2060", "dec": ",",
    "vn": {"score": "pontos", "lives": "vidas", "coins": "moedas", "total": "total", "nums": "nums", "best": "maior", "count": "cont", "names": "frutas", "word": "palavra", "grid": "tabela", "twice": "dobro", "add": "somar"}})
PACK[("pl", "science")] = ("pl-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "zł", "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("se", "science")] = ("sv-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "kr", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("pl", "matematyka")] = ("pl-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "pl", "cur": "pln", "csuf": "gr", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "h24": 1})
PACK[("se", "matematik")] = ("sv-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "sv", "cur": "sek", "csuf": "öre", "x10": 1, "mil": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "tsep": ".\u2060", "h24": 1})
PACK[("no", "programmering")] = ("nb-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "kr", "sep": 1000, "th": "\u00a0", "dec": ",", "wb": ["H", "S"], "fn": {"SUM": "SUMMER", "AVERAGE": "GJENNOMSNITT", "MAX": "STØRST"},
    "vb": {"score": "poeng", "lives": "liv", "coins": "mynter", "total": "sum", "count": "teller", "best": "rekord"},
    "vn": {"score": "poeng", "lives": "liv", "coins": "mynter", "total": "summen", "nums": "tall", "best": "storst", "count": "antall", "names": "navn", "word": "ordet", "grid": "rutenett", "twice": "dobbel", "add": "legg_sammen"}})
PACK[("no", "science")] = ("nb-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "kr", "sep": 1000, "th": "\u00a0", "dec": ","})
PACK[("no", "matematikk")] = ("nb-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "nb", "cur": "nok", "csuf": "øre", "x10": 1, "mil": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "tsep": ".\u2060", "h24": 1})
PACK[("dk", "matematik")] = ("da-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "da", "cur": "dkk", "csuf": "øre", "x10": 1, "sep": 1000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060", "h24": 1})
PACK[("dk", "science")] = ("da-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "kr.", "sep": 1000, "th": ".\u2060", "dec": ","})
PACK[("dk", "programmering")] = ("da-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "kr.", "sep": 1000, "th": ".\u2060", "dec": ",", "wb": ["H", "S"], "fn": {"SUM": "SUM", "AVERAGE": "MIDDEL", "MAX": "MAKS"},
    "vb": {"score": "point", "lives": "liv", "coins": "mønter", "total": "sum", "count": "tæller", "best": "rekord"},
    "vn": {"score": "point", "lives": "liv", "coins": "moenter", "total": "summen", "nums": "tal", "best": "stoerst", "count": "antal", "names": "navne", "word": "ordet", "grid": "gitter", "twice": "dobbelt", "add": "laeg_sammen"}})
PACK[("nl", "rekenen")] = ("nl-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "nl", "cur": "eur", "csuf": "c", "epre": 1, "x10": 1, "sep": 10000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060", "h24": 1})
PACK[("pl", "informatyka")] = ("pl-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "zł", "sep": 10000, "th": "\u00a0", "dec": ",", "wb": ["B", "C"], "fn": {"SUM": "SUMA", "AVERAGE": "ŚREDNIA"},
    "vb": {"score": "punkty", "lives": "życia", "coins": "monety", "total": "suma", "count": "licznik", "best": "rekord"},
    "vn": {"score": "punkty", "lives": "zycia", "coins": "monety", "total": "suma", "nums": "liczby", "best": "rekord", "count": "licznik", "names": "imiona", "word": "slowo", "grid": "plansza", "twice": "podwoj", "add": "dodaj"}})
PACK[("se", "programmering")] = ("sv-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "kr", "sep": 1000, "th": "\u00a0", "dec": ",", "wb": ["V", "S"], "fn": {"SUM": "SUMMA", "AVERAGE": "MEDEL"},
    "vb": {"score": "poäng", "lives": "liv", "coins": "mynt", "total": "summa", "count": "räknare", "best": "rekord"},
    "vn": {"score": "poang", "lives": "liv", "coins": "mynt", "total": "summa", "nums": "tal", "best": "storst", "count": "antal", "names": "namn", "word": "ordet", "grid": "rutnat", "twice": "dubbelt", "add": "addera"}})
PACK[("nl", "informatica")] = ("nl-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€", "sep": 10000, "th": ".\u2060", "dec": ",", "wb": ["W", "Z"], "fn": {"SUM": "SOM", "AVERAGE": "GEMIDDELDE"},
    "vb": {"score": "punten", "lives": "levens", "coins": "munten", "total": "totaal", "count": "teller", "best": "hoogste"},
    "vn": {"score": "punten", "lives": "levens", "coins": "munten", "total": "totaal", "nums": "getallen", "best": "hoogste", "count": "teller", "names": "namen", "word": "woord", "grid": "rooster", "twice": "dubbel", "add": "tel_op"}})
PACK[("nl", "science")] = ("nl-sci", ["fig-set", "fig-sci"], {"sp": "Z", "grp": "au", "cur": "€", "sep": 10000, "th": ".\u2060", "dec": ","})
PACK[("id", "science")] = ("id-sci", ["fig-set", "fig-sci"], {"grp": "id", "cur": "Rp", "sep": 1000, "th": ".\u2060", "dec": ","})
PACK[("id", "matematika")] = ("id-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "id", "cur": "idr", "x10": 1, "sep": 1000, "th": ".\u2060", "dec": ",",
    "vn": {"score": "skor", "lives": "nyawa", "coins": "koin", "total": "total", "nums": "nilai", "best": "terbesar", "count": "banyak", "names": "nama", "word": "kata", "grid": "tabel", "twice": "dua_kali", "add": "tambah"}})
PACK[("id", "informatika")] = ("id-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "Rp", "sep": 1000, "th": ".\u2060", "dec": ",", "wb": ["P", "H"],
    "vn": {"score": "skor", "lives": "nyawa", "coins": "koin", "total": "total", "nums": "nilai", "best": "terbesar", "count": "banyak", "names": "nama", "word": "kata", "grid": "tabel", "twice": "dua_kali", "add": "tambah"}})
PACK[("kr", "science")] = ("ko-sci", ["fig-set", "fig-sci"], {"grp": "au", "num": "ko", "sep": 10000})
PACK[("kr", "informatics")] = ("ko-cs", ["fig-set", "fig-cs"], {"grp": "us", "num": "ko", "sep": 10000})
PACK[("kr", "math")] = ("ko-mth", ["fig-set", "fig-cs"], {"grp": "us", "num": "ko", "x10": 9, "sep": 10000, "cset": 1, "mr": 1})
PACK[("es", "science")] = ("es-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("es", "tecnologia-y-digitalizacion")] = ("es-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ",", "fn": {"SUM": "SUMA", "AVERAGE": "PROMEDIO"}, "gw": {"NOT": "NO", "AND": "Y", "OR": "O"},
    "vn": {"score": "puntos", "lives": "vidas", "coins": "monedas", "total": "total", "nums": "nums", "best": "mayor", "count": "cuenta", "names": "frutas", "word": "palabra", "grid": "tabla", "twice": "doble", "add": "sumar"}})
PACK[("it", "science")] = ("it-sci", ["fig-set", "fig-sci"], {"grp": "uk", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("it", "informatica")] = ("it-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "€", "sep": 10000, "th": "\u00a0", "dec": ",", "wb": ["B", "N"], "fn": {"SUM": "SOMMA", "AVERAGE": "MEDIA"},
    "vn": {"score": "punti", "lives": "vite", "coins": "monete", "total": "totale", "nums": "numeri", "best": "massimo", "count": "conta", "names": "frutti", "word": "parola", "grid": "griglia", "twice": "doppio", "add": "somma"}})
PACK[("mx", "cultura-digital")] = ("es-mx-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "$", "sep": 1000, "th": "\u00a0", "fn": {"SUM": "SUMA", "AVERAGE": "PROMEDIO"}, "gw": {"NOT": "NO", "AND": "Y", "OR": "O"},
    "vn": {"score": "puntos", "lives": "vidas", "coins": "monedas", "total": "total", "nums": "nums", "best": "mayor", "count": "cuenta", "names": "frutas", "word": "palabra", "grid": "tabla", "twice": "doble", "add": "sumar"}})
PACK[("ar", "educacion-digital")] = ("es-ar-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "$", "sep": 10000, "th": ".\u2060", "dec": ",", "fn": {"SUM": "SUMA", "AVERAGE": "PROMEDIO"}, "gw": {"NOT": "NO", "AND": "Y", "OR": "O"},
    "vn": {"score": "puntos", "lives": "vidas", "coins": "monedas", "total": "total", "nums": "nums", "best": "mayor", "count": "cuenta", "names": "frutas", "word": "palabra", "grid": "tabla", "twice": "doble", "add": "sumar"}})
PACK[("ar", "science")] = ("es-ar-sci", ["fig-set", "fig-sci"], {"hemi": "s", "grp": "au", "cur": "$", "sep": 10000, "th": ".\u2060", "dec": ","})
PACK[("mx", "science")] = ("es-mx-sci", ["fig-set", "fig-sci"], {"grp": "uk", "cur": "$", "sep": 1000, "th": "\u00a0"})
PACK[("br", "science")] = ("pt-sci", ["fig-set", "fig-sci"], {"hemi": "s", "grp": "au", "cur": "R$", "sep": 1000, "th": ".\u2060", "dec": ","})
PACK[("br", "computacao")] = ("pt-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "R$", "sep": 1000, "th": ".\u2060", "dec": ",", "wb": ["B", "P"], "fn": {"SUM": "SOMA", "AVERAGE": "MÉDIA", "MAX": "MÁXIMO", "MIN": "MÍNIMO"}, "gw": {"NOT": "NÃO", "AND": "E", "OR": "OU"},
    "vn": {"score": "pontos", "lives": "vidas", "coins": "moedas", "total": "total", "nums": "nums", "best": "maior", "count": "cont", "names": "frutas", "word": "palavra", "grid": "tabela", "twice": "dobro", "add": "somar"}})
PACK[("vn", "science")] = ("vi-sci", ["fig-set", "fig-sci"], {"grp": "id", "cur": "đồng", "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("th", "computing")] = ("th-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "บาท", "sep": 1000, "wb": ["ข", "ด"],
    "vb": {"score": "คะแนน", "lives": "ชีวิต", "coins": "เหรียญ", "total": "ผลรวม", "count": "ตัวนับ", "best": "สูงสุด"},
    "vn": {"names": "phonlamai"}})      # vb: names of variables in block programs only (Python keeps short English names)
PACK[("vn", "tin-hoc")] = ("vi-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "đồng", "sep": 10000, "th": "\u00a0", "dec": ",", "wb": ["T", "Đ"],
    "vn": {"score": "diem", "lives": "mang", "coins": "xu", "total": "tong", "nums": "so", "best": "lon_nhat", "count": "dem", "names": "ten", "word": "tu", "grid": "bang", "twice": "gap_doi", "add": "cong"}})
PACK[("vn", "toan")] = ("vi-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "vi", "cur": "vnd", "x10": 1, "mr": 1, "ov": 1, "sep": 10000, "th": "\u00a0", "dec": ","})
PACK[("th", "math")] = ("th-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "th", "cur": "thb", "sep": 1000, "tsep": ".", "h24": 1})
PACK[("th", "science")] = ("th-sci", ["fig-set", "fig-sci"], {"grp": "id", "cur": "บาท", "sep": 1000})
PACK[("tr", "matematik")] = ("tr-mth", ["fig-set", "fig-cs"], {"grp": "uk", "num": "tr", "cur": "try", "csuf": "kuruş", "x10": 1, "h24": 1, "ov": 1, "sep": 1000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060"})
PACK[("tr", "science")] = ("tr-sci", ["fig-set", "fig-sci"], {"grp": "au", "cur": "TL", "sep": 1000, "th": ".\u2060", "dec": ","})
PACK[("tr", "bilisim")] = ("tr-cs", ["fig-set", "fig-cs"], {"grp": "uk", "cur": "TL", "sep": 1000, "th": ".\u2060", "dec": ",", "wb": ["B", "S"], "fn": {"SUM": "TOPLA", "AVERAGE": "ORTALAMA", "MAX": "MAK", "MIN": "MİN"}, "gw": {"NOT": "DEĞİL", "AND": "VE", "OR": "VEYA"},
    "vb": {"score": "puan", "lives": "can", "coins": "altın", "total": "toplam", "count": "sayaç", "best": "en büyük"},
    "vn": {"score": "puan", "lives": "can", "coins": "altin", "total": "toplam", "nums": "sayilar", "best": "en_buyuk", "count": "sayac", "names": "meyveler", "word": "kelime", "grid": "tablo", "twice": "iki_kat", "add": "topla"}})
import pics_cs_se, pics_cs_pl, pics_sci_nl, pics_cs_nl, pics_cs_tr, pics_sci_tr, pics_mth_tr, pics_cs_th, pics_sci_th, pics_mth_th, pics_mth_vn, pics_sci_vn, pics_cs_vn, pics_cs_id, pics_sci_id, pics_mth_id, pics_cs_kr, pics_sci_kr, pics_mth_kr, pics_cs_ar, pics_sci_ar, pics_mth_ar, pics_cs_mx, pics_sci_mx, pics_mth_mx, pics_cs_it, pics_mth_it, pics_sci_it, pics_cs_br, pics_sci_br, pics_mth_br, pics_cs_es, pics_sci_es, pics_mth_es, pics_cs_fr, pics_sci_fr, pics_mth_fr, pics_cs_de, pics_sci_de2, pics_sci_de, pics_mth_de, pics_cs_ph, pics_sci_ph, pics_mth_ph, pics_cs_za, pics_sci_za, pics_sci_in, pics_cs_in, pics_cs_sg, pics_cs_ie, pics_sci_ie, pics_sci_sg, pics_sci, pics_sci_ca, pics_sci_nz, pics_soc, pics_cs, pics_cs_gb, pics_cs_au, pics_cs_ca, pics_cs_nz, pics_mth_nz, pics_mth_ie, pics_mth_sg, pics_mth_in, pics_mth_za
pics_sci.PIC.update(pics_cs_se.PIC); pics_sci.CV.update(pics_cs_se.CV); pics_sci.PIC.update(pics_cs_pl.PIC); pics_sci.CV.update(pics_cs_pl.CV); pics_sci.PIC.update(pics_cs_nl.PIC); pics_sci.CV.update(pics_cs_nl.CV); pics_sci.PIC.update(pics_sci_nl.PIC); pics_sci.WEB.update(pics_sci_nl.WEB); pics_sci.CV.update(pics_sci_nl.CV); pics_sci.PIC.update(pics_cs_tr.PIC); pics_sci.CV.update(pics_cs_tr.CV); pics_sci.PIC.update(pics_mth_tr.PIC); pics_sci.PIC.update(pics_sci_tr.PIC); pics_sci.WEB.update(pics_sci_tr.WEB); pics_sci.CV.update(pics_sci_tr.CV); pics_sci.PIC.update(pics_mth_th.PIC); pics_sci.PIC.update(pics_cs_th.PIC); pics_sci.CV.update(pics_cs_th.CV); pics_sci.PIC.update(pics_sci_th.PIC); pics_sci.WEB.update(pics_sci_th.WEB); pics_sci.CV.update(pics_sci_th.CV); pics_sci.PIC.update(pics_mth_vn.PIC); pics_sci.PIC.update(pics_cs_vn.PIC); pics_sci.CV.update(pics_cs_vn.CV); pics_sci.PIC.update(pics_sci_vn.PIC); pics_sci.WEB.update(pics_sci_vn.WEB); pics_sci.CV.update(pics_sci_vn.CV); pics_sci.PIC.update(pics_cs_id.PIC); pics_sci.CV.update(pics_cs_id.CV); pics_sci.PIC.update(pics_sci_id.PIC); pics_sci.WEB.update(pics_sci_id.WEB); pics_sci.CV.update(pics_sci_id.CV); pics_sci.PIC.update(pics_mth_id.PIC); pics_sci.PIC.update(pics_cs_kr.PIC); pics_sci.CV.update(pics_cs_kr.CV); pics_sci.PIC.update(pics_mth_kr.PIC); pics_sci.PIC.update(pics_sci_kr.PIC); pics_sci.WEB.update(pics_sci_kr.WEB); pics_sci.CV.update(pics_sci_kr.CV); pics_sci.PIC.update(pics_mth_ar.PIC); pics_sci.PIC.update(pics_cs_ar.PIC); pics_sci.CV.update(pics_cs_ar.CV); pics_sci.PIC.update(pics_sci_ar.PIC); pics_sci.WEB.update(pics_sci_ar.WEB); pics_sci.CV.update(pics_sci_ar.CV); pics_sci.PIC.update(pics_cs_mx.PIC); pics_sci.CV.update(pics_cs_mx.CV); pics_sci.PIC.update(pics_sci_mx.PIC); pics_sci.WEB.update(pics_sci_mx.WEB); pics_sci.CV.update(pics_sci_mx.CV); pics_sci.PIC.update(pics_mth_mx.PIC); pics_sci.PIC.update(pics_cs_it.PIC); pics_sci.CV.update(pics_cs_it.CV); pics_sci.PIC.update(pics_mth_it.PIC); pics_sci.PIC.update(pics_sci_it.PIC); pics_sci.WEB.update(pics_sci_it.WEB); pics_sci.CV.update(pics_sci_it.CV); pics_sci.PIC.update(pics_mth_br.PIC); pics_sci.PIC.update(pics_cs_br.PIC); pics_sci.CV.update(pics_cs_br.CV); pics_sci.PIC.update(pics_sci_br.PIC); pics_sci.WEB.update(pics_sci_br.WEB); pics_sci.CV.update(pics_sci_br.CV); pics_sci.PIC.update(pics_sci_es.PIC); pics_sci.WEB.update(pics_sci_es.WEB); pics_sci.CV.update(pics_sci_es.CV); pics_sci.PIC.update(pics_mth_es.PIC); pics_sci.PIC.update(pics_cs_es.PIC); pics_sci.CV.update(pics_cs_es.CV); pics_sci.PIC.update(pics_cs_fr.PIC); pics_sci.CV.update(pics_cs_fr.CV); pics_sci.PIC.update(pics_sci_fr.PIC); pics_sci.WEB.update(pics_sci_fr.WEB); pics_sci.CV.update(pics_sci_fr.CV); pics_sci.PIC.update(pics_mth_fr.PIC); pics_sci.PIC.update(pics_cs_de.PIC); pics_sci.CV.update(pics_cs_de.CV); pics_sci.PIC.update(pics_sci_de2.PIC); pics_sci.CV.update(pics_sci_de2.CV); pics_sci.PIC.update(pics_sci_de.PIC); pics_sci.WEB.update(pics_sci_de.WEB); pics_sci.CV.update(pics_sci_de.CV); pics_sci.PIC.update(pics_mth_de.PIC); pics_sci.PIC.update(pics_mth_za.PIC); pics_sci.PIC.update(pics_cs_ph.PIC)
import pics_mth_pl; pics_sci.PIC.update(pics_mth_pl.PIC)
import pics_sci_pl; pics_sci.PIC.update(pics_sci_pl.PIC); pics_sci.WEB.update(pics_sci_pl.WEB); pics_sci.CV.update(pics_sci_pl.CV)
import pics_sci_se; pics_sci.PIC.update(pics_sci_se.PIC); pics_sci.WEB.update(pics_sci_se.WEB); pics_sci.CV.update(pics_sci_se.CV)
import pics_mth_nl; pics_sci.PIC.update(pics_mth_nl.PIC)
import pics_mth_se; pics_sci.PIC.update(pics_mth_se.PIC)
import pics_cs_no; pics_sci.PIC.update(pics_cs_no.PIC); pics_sci.CV.update(pics_cs_no.CV)
import pics_cs_dk; pics_sci.PIC.update(pics_cs_dk.PIC); pics_sci.CV.update(pics_cs_dk.CV)
import pics_sci_no; pics_sci.PIC.update(pics_sci_no.PIC); pics_sci.WEB.update(pics_sci_no.WEB); pics_sci.CV.update(pics_sci_no.CV)
import pics_mth_no; pics_sci.PIC.update(pics_mth_no.PIC)
import pics_sci_dk; pics_sci.PIC.update(pics_sci_dk.PIC); pics_sci.WEB.update(pics_sci_dk.WEB); pics_sci.CV.update(pics_sci_dk.CV)
import pics_mth_dk; pics_sci.PIC.update(pics_mth_dk.PIC)
import pics_mth_ch; pics_sci.PIC.update(pics_mth_ch.PIC)
import pics_mth_at; pics_sci.PIC.update(pics_mth_at.PIC)
pics_sci.PIC.update(pics_sci_ph.PIC); pics_sci.WEB.update(pics_sci_ph.WEB); pics_sci.CV.update(pics_sci_ph.CV); pics_sci.PIC.update(pics_mth_ph.PIC); pics_sci.CV.update(pics_mth_ph.CV)
pics_sci.PIC.update(pics_sci_za.PIC); pics_sci.WEB.update(pics_sci_za.WEB); pics_sci.CV.update(pics_sci_za.CV); pics_sci.IC.update(pics_sci_za.IC)
pics_sci.PIC.update(pics_mth_in.PIC)
pics_sci.PIC.update(pics_sci_in.PIC); pics_sci.WEB.update(pics_sci_in.WEB); pics_sci.CV.update(pics_sci_in.CV); pics_sci.IC.update(pics_sci_in.IC)
pics_sci.PIC.update(pics_mth_sg.PIC)
pics_sci.PIC.update(pics_mth_ie.PIC); pics_sci.CV.update(pics_mth_ie.CV)
pics_sci.PIC.update(pics_mth_nz.PIC); pics_sci.CV.update(pics_mth_nz.CV)
pics_sci.PIC.update(pics_sci_nz.PIC); pics_sci.WEB.update(pics_sci_nz.WEB); pics_sci.CV.update(pics_sci_nz.CV); pics_sci.IC.update(pics_sci_nz.IC)
pics_sci.PIC.update(pics_sci_ie.PIC); pics_sci.WEB.update(pics_sci_ie.WEB); pics_sci.CV.update(pics_sci_ie.CV); pics_sci.IC.update(pics_sci_ie.IC)
pics_sci.PIC.update(pics_sci_sg.PIC); pics_sci.WEB.update(pics_sci_sg.WEB); pics_sci.CV.update(pics_sci_sg.CV); pics_sci.IC.update(pics_sci_sg.IC)
pics_sci.PIC.update(pics_cs_za.PIC); pics_sci.PIC.update(pics_cs_in.PIC); pics_sci.PIC.update(pics_cs_sg.PIC); pics_sci.PIC.update(pics_cs_ie.PIC); pics_sci.PIC.update(pics_cs_ca.PIC); pics_sci.PIC.update(pics_cs_nz.PIC)
pics_sci.PIC.update(pics_cs_gb.PIC); pics_sci.PIC.update(pics_cs_au.PIC)
pics_sci.PIC.update(pics_sci_ca.PIC); pics_sci.WEB.update(pics_sci_ca.WEB); pics_sci.PIC.update(pics_cs.PIC); pics_sci.CV.update(pics_cs.CV); pics_sci.IC.update(pics_cs.IC)
pics_sci.PIC.update(pics_soc.PIC); pics_sci.CV.update(pics_soc.CV)
for _k, (_n, _w) in pics_soc.REWORD.items(): pics_sci.PIC[_k] = pics_sci.PIC[_n][:2] + ([(a[0],) + _w[a[0]] + tuple(a[3:]) for a in pics_sci.PIC[_n][2]],)
ICON, BAD = {}, []
def icon(k):
    if k not in ICON:
        if k in pics_sci.IC: ICON[k] = pics_sci.IC[k]
        else:
            import guide_sci, sci_kids, k_pics, au_pics
            import nz_pics
            f = guide_sci if k in sci_kids.NAMES or k in k_pics.NAMES or k in nz_pics.PIC and k not in au_pics.PIC else au_pics
            ICON[k] = re.sub(r"(\d+\.\d)\d+", r"\1", f.icon(k, 0, 0, 1.0))
    return ICON[k]
def item(s):
    s = s.strip(); m = re.match(r"(.+?)@(\w+)$", s)
    return [m[1].strip(), icon(m[2])] if m else s
def items(s): return [item(x) for x in re.split(r"(?<!&lt)(?<!&gt)(?<!&amp)(?<!\u00a0)(?<!\u2060)(?<!&#123)(?<!&#125);", s) if x.strip()]
def num(x):
    x = x.strip()
    if re.match(r'0\d', x): return x      # bits such as 0010
    if x[:1] == "'": return x[1:]          # '0.10 = keep it as text
    try: return int(x)
    except ValueError:
        try: return float(x) if re.match(r'[-+.]?\d', x) else x
        except ValueError: return x
GB = [("colored", "coloured"), ("color", "colour"), ("vapor", "vapour"), ("fertiliz", "fertilis"), ("esophagus", "oesophagus"), ("behavior", "behaviour"), ("depolariz", "depolaris"), ("repolariz", "repolaris"), ("neutraliz", "neutralis"), ("toward ", "towards ")]
def loc(cc, s): 
    if cc[:2] not in ("us", "ph", "uk", "gb", "au", "ca", "nz", "ie", "sg", "in", "za", "ng", "my"): return s
    if cc[:2] in ("us", "ph"): return s.replace("dentine", "dentin")
    for a, b in (GB if cc[:2] != "ca" else [("colored", "coloured"), ("color", "colour"), ("vapor", "vapour"), ("behavior", "behaviour")]): s = re.sub(r"\b" + a, b, s)
    return s
def parse(ln, cc, w):
    k, _, r = ln.partition(" "); p = [x.strip() for x in r.split(" | ")]
    bad = lambda t: BAD.append("%s: %s: %s" % (w, t, ln[:90]))
    if k in ("pick", "sort"):
        d = {"k": k, "e": {}}; g = {}; ask = []
        if p[0]: d["q"] = p[0]
        for x in p[1:]:
            if x[0] == "!":
                a, _, b = x[1:].partition(" = ") if " = " in x else ("", "", x[1:])
                if k == "sort": d["e"] = x[1:]
                else: d["e"][a] = b
                continue
            a, _, b = x.partition(" = "); no = a[0] == "-" and k == "pick"; a = a.lstrip("-") if no else a
            g[a] = items(b)
            if not no: ask.append(a)
        if not d["e"]: del d["e"]
        n = [len(v) for v in g.values()]; nm = [i[0] if isinstance(i, list) else i for v in g.values() for i in v]
        if len(set(nm)) != len(nm): bad("twice")
        if k == "sort":
            if len(g) != 2 or min(n) < 3: bad("2 sides with 3")
            a = list(g.items()); d["l"], d["r"] = list(a[0]), list(a[1])
        else:
            if any(len(g[a]) < 2 or sum(n) - len(g[a]) < 3 for a in ask): bad("too few")
            if len(ask) > 1 and "q" in d and "{g}" not in d["q"]: bad("{g}")
            d["g"] = g
            if len(ask) < len(g): d["ask"] = ask
        return d
    if k in ("order", "chain"):
        d = {"k": "order", "q": p[0], "i": [item(x) for x in p[1].split(" > ")]}
        if k == "chain": d["c"] = 1
        for x in p[2:]:
            if x[0] == "!": d["e"] = x[1:]
            elif x.startswith("top = "): d["top"] = x[6:]
        if len(d["i"]) < 3: bad("3 steps")
        return d
    if k == "ud":
        c = []
        for x in p:
            a, _, b = x.partition(" => "); b, _, e = b.partition(" ! ")
            v = [re.match(r"(.+) ([usd])$", y.strip()) for y in b.split(";")]
            if not e or not all(v) or not 2 <= len(v) <= 4: bad("ud"); continue
            c.append([a, [[y[1], y[2]] for y in v], e.strip()])
        return {"k": "ud", "c": c}
    if k == "zone":
        d = {"k": "zone", "z": [], "c": []}
        for x in p[0].split(";"): a, b = x.rsplit(":", 1); d["z"].append([a.strip(), num(b)])
        for x in p[1:]:
            if x.startswith("ends = "): d["ends"] = [y.strip() for y in x[7:].split(";")]; continue
            a, _, b = x.partition(" => "); b, _, e = b.partition(" ! ")
            if b.strip() not in [z[0] for z in d["z"]] or not e: bad("zone " + b)
            d["c"].append([a, b.strip(), e.strip()])
        return d
    if k == "fm":
        d = {"k": "fm", "q": p[0], "v": {}}
        for x in p[1:]:
            a, _, b = x.partition(" = ")
            if a == "x": y = [num(z) for z in b.split(";")]; d["x"] = y
            elif a in ("f", "e", "h", "no"): d[a] = b
            elif a == "k": d["k2"] = [z.strip() for z in b.split(";")]
            elif ".." in b: m = re.match(r"(-?[\d.]+)\.\.(-?[\d.]+)/([\d.]+)$", b); d["v"][a] = [num(m[1]), num(m[2]), num(m[3])]
            else: d["v"][a] = [num(z) for z in b.split(",")]; d["v"][a] += [d["v"][a][-1]] if len(d["v"][a]) == 3 else []
        if not {"x", "f", "e"} <= set(d): bad("fm")
        for z in re.findall(r"\{([a-z])\}", " ".join([d["q"], d["e"]] + d.get("k2", []))):      # f e h k are keys of the line: not usable as variables
            if z != "x" and z not in d["v"]: bad("fm: {%s} has no values (f, e, h, k, x cannot be variables)" % z)
        return d
    if k in ("map", "mapg"):
        if k == "map": q = re.match(r"(\w+)(?: - ([\w,]+))?(?: \+ ([\w,]+))?$", r); d = {"k": k, "p_": q[1]}; d.update({a: b.split(",") for a, b in (("no", q[2]), ("only", q[3])) if b})
        else:
            d = {"k": k, "p_": p[0], "q": p[1], "g": {}, "e": {}}; ask = []
            for x in p[2:]:
                if x[0] == "!": a, _, b = x[1:].partition(" = "); d["e"][a] = b; continue
                a, _, b = x.partition(" = "); no = a[0] == "-"; a = a.lstrip("-"); d["g"][a] = b.split(",")
                if not no: ask.append(a)
            if len(ask) < len(d["g"]): d["ask"] = ask
            if not d["e"]: del d["e"]
        if d["p_"] not in pics_soc.MAP: bad("no map"); return
        K = [x[0] for x in pics_soc.MAP[d["p_"]][4]]
        for x in d.get("no", []) + d.get("only", []) + [y for v in d.get("g", {}).values() for y in v]:
            if x not in K: bad("no place " + x)
        return d
    if k == "tl":
        d = {"k": "tl", "r": [num(x) for x in p[0].split(",")], "v": []}
        for x in p[1:]:
            a, _, b = x.partition("="); b, _, e = b.partition(" ! "); d["v"].append([num(a), b.strip()] + ([e.strip()] if e else []))
            if not d["r"][0] <= num(a) <= d["r"][1]: bad("year " + a)
        if len(d["v"]) < 4 or (d["r"][1] - d["r"][0]) / d["r"][2] > 8: bad("tl")
        return d
    if k == "sd":
        d = {"k": k, "c": []}
        for x in p:
            a, _, b = x.partition(" => "); b, _, e = b.partition(" ! "); d["c"].append([a, b.strip(), e.strip()])
            if b.strip() not in ("s+", "s-", "d+", "d-") or not e: bad("sd")
        return d
    if k == "ll": return {"k": k, "v": [[x.split("=")[0]] + [num(y) for y in x.split("=")[1].split(",")] for x in p]}
    if k == "tree":
        d = {"k": k, "t": p[:3], "i": items(p[3])}
        if len(d["i"]) != 4: bad("4 ends")
        return d
    if k == "line":
        d = {"k": k, "c": []}
        for x in re.split(r" \| (?=[^|]*? => )", r.strip()):
            a, _, b = x.partition(" => "); b, _, e = b.rpartition(" ! "); L = b.split(" ¶ "); t = [i for i, y in enumerate(L) if y.lstrip().startswith("*")]
            if len(t) != 1 or not e or not 3 <= len(L) <= 9 or max(map(len, L)) > 46: bad("line %d %d" % (len(t), max(map(len, L)))); continue
            L[t[0]] = L[t[0]].replace("*", "", 1); d["c"].append([a.strip(), [y.rstrip() for y in L], t[0], e.strip()])
        return d
    if k == "cg":
        d = {"k": k, "n": p[0]}
        for x in p[1:]:
            if x[0] == "!": d["e"] = x[1:]
            else: a, b = x.split(" = "); d[a] = [num(y) for y in b.split()]
        if len(d["t"]) != 12 or len(d["r"]) != 12: bad("12 months")
        return d
    if k in ("spot", "web", "cv"):
        d = {"k": k, "p_": r.split(" - ")[0].strip()}
        if d["p_"] not in {"spot": pics_sci.PIC, "web": pics_sci.WEB, "cv": pics_sci.CV}[k]: bad("no " + r)
        if " - " in r: d["no"] = r.split(" - ")[1].split(",")
        return d
    bad("kind " + k)
def picture(cc, k, n):
    if k in ("map", "mapg"): return pics_soc.build(n)
    if k == "web": return pics_sci.web(n, icon)
    if k == "cv": return json.loads(loc(cc, json.dumps(pics_sci.CV[n], ensure_ascii=False)))
    t, b, p = pics_sci.PIC[n]
    return {"t": loc(cc, t), "b": b, "p": [[x[0], loc(cc, x[1]), loc(cc, x[2])] + list(x[3:]) for x in p]}
LABW = {"ptable": ["el_", "famC_"], "atom": ["el_"], "motion": ["axD", "axT", "axV"], "light": ["mat_"], "phs": ["phList"], "decay": ["axDay"], "plates": ["plEx_", "plA_"], "sky": ["east"], "states": ["sta_"], "space": ["sea_", "ph_", "phEx_", "home", "other"], "compass": ["c_"], "logic": ["gAND", "gOR", "gNOT", "gXOR", "gNAND", "gNOR"], "wheel": ["czK", "czC", "czP"], "list": ["ixW", "ixS"], "stack": ["stIn", "stPush", "stOut", "stPop", "stFr"], "machine": ["fsYes", "fsNo"], "lmc": ["lmIn"], "tree": ["yes", "no"]}       # labs that draw with the words of a question type
def words_of(js):
    """type -> the word keys it can use, from the source of the scripts"""
    K = {}; common = set("tipTap tipDrag check hint handle part".split())
    for f in js:
        s = open(os.path.join(ROOT, "site/worksheets/assets", f + ".js"), encoding="utf-8").read(); q = s.find("window.FIGLY=function"); s = s[:q] if q > 0 else s
        P = [(m.start(), m[1], m[2]) for m in re.finditer(r"^(T|B)\.(\w+)=", s, re.M)]; ends = [x[0] for x in P[1:]] + [len(s)]
        keys = lambda t: (set(re.findall(r'\bm\("(\w+)"[,)]', t)), set(re.findall(r'\bm\("(\w+)"\+', t)))
        for (a, t, n), b in zip(P, ends):
            seg = s[a:b]; cut = seg.find("\nfunction "); 
            if cut > 0: common |= keys(seg[cut:])[0] | set(re.findall(r'"(\w+)"', seg[cut:])); seg = seg[:cut]
            c, pre = keys(seg); c |= set(re.findall(r'"(\w+)"', seg))   # also m(x ? "a" : "b")
            K[("s:" if t == "B" else "") + n] = (c, pre | set(re.findall(r'"(\w+_)"\+', seg)) | {"hi_" + n})
        common |= keys(s[:P[0][0]])[0]
    return common, K
_CH = {"sep": 1000, "th": "’"}
_AT = {"sep": 10000, "th": "\u00a0", "dec": ","}
PACK[("at", "mathematik")] = ("de-at-mth", ["fig-set", "fig-cs"], dict(_AT, grp="uk", num="de-at", cur="eur", csuf="c", x10=1))
PACK[("at", "science")] = ("de-at-sci", ["fig-set", "fig-sci"], dict(_AT, grp="de", cur="€"))
PACK[("at", "informatik")] = ("de-at-cs", ["fig-set", "fig-cs"], dict(_AT, grp="de", cur="€", fn=PACK[("de", "informatik")][2]["fn"], gw=PACK[("de", "informatik")][2]["gw"], vn=PACK[("de", "informatik")][2]["vn"]))
PACK[("ch", "mathematik")] = ("de-ch-mth", ["fig-set", "fig-cs"], dict(_CH, grp="uk", num="de-ch", cur="chf", csuf="Rp.", x10=1))
PACK[("ch", "science")] = ("de-ch-sci", ["fig-set", "fig-sci"], dict(_CH, grp="de", cur="Fr."))
PACK[("ch", "informatik")] = ("de-ch-cs", ["fig-set", "fig-cs"], dict(_CH, grp="de", cur="Fr.", fn=PACK[("de", "informatik")][2]["fn"], gw=PACK[("de", "informatik")][2]["gw"], vn=PACK[("de", "informatik")][2]["vn"]))


def build(dump, parse_words):
    done = set(json.load(open(os.path.join(ROOT, "site/worksheets/inc/solved-trial.json")))["on"]) | set(json.load(open(os.path.join(ROOT, "site/worksheets/inc/solved-trial.json")))["off"])
    os.makedirs(OUT + "/p", exist_ok=True); langs = {}
    for (cc, subj), (lang, js, o) in PACK.items():
        f = os.path.join(H, "sets", cc + "-" + subj + ".txt")
        if not os.path.isfile(f): continue
        langs[lang] = js; G, g, u, n = {}, None, None, 0; W = parse_words(lang); W = dict(parse_words(o["num"]), **W) if o.get("num") else W
        for ln in open(f, encoding="utf-8"):
            ln = ln.rstrip()
            if not ln or ln[0] == "#": continue
            if cc == "fr" and ln[0] == " ": ln = " " + re.sub(r"(?<=\S) (?=[:;?»%€])", "\u00a0", ln.strip()).replace("« ", "«\u00a0")      # French spacing (" ;" inside coordinates is not a separator)
            if cc == "br": ln = re.sub(r"(?<=\d)_(?=\d{3})", ".\u2060", ln)      # 1_000 -> 1.000
            if ln[0] == "[": g = ln[1:-1]; G[g] = {"u": {}, "p": {}}; continue
            w = "%s/%s" % (g, u)
            if ln[0] == " ":
                d = parse(ln.strip(), cc, w); x = G[g]["u"][u]
                if not d: continue
                if "p_" in d and d["p_"] not in G[g]["p"]: G[g]["p"][d["p_"]] = picture(cc, d["k"], d["p_"])
                if d["k"] == "ll": x["w"] = 1
                x["d"].append(d); x["q"].insert(0 if len(x["d"]) == 1 else len(x["q"]), "s:%d" % (len(x["d"]) - 1)); continue
            p = [x.strip() for x in ln.split("|")] + ["", ""]; u = p[0]; k = "%s/%s/%s/%s" % (cc, subj, g, u)
            if not os.path.isfile(os.path.join(ROOT, "content", k + ".json")): BAD.append("no unit " + k)
            if k in done: BAD.append("test unit " + k)
            if u in G[g]["u"]: BAD.append("twice " + k)
            lab = p[2]
            if lab and lab.split(":")[0].split("=")[0] not in W: BAD.append(k + " lab " + lab)
            G[g]["u"][u] = {"q": p[1].split(), "lab": lab, "d": []}; n += 1

        for g, x in G.items():
            for k, y in x["u"].items():
                if y["lab"] == "globe" or y.get("w"): y["w"] = 1; x["p"]["#world"] = {"d": pics_soc.world_bg()}
                if not y["lab"] and any(d["k"] in ("map", "tl", "cv") for d in y["d"]): y["lab"] = "parts"      # something to explore: always show it under the quiz
                if y["lab"].split(":")[0] == "parts" and not any(d["k"] in ("spot", "map", "mapg", "tl", "cv") for d in y["d"]): BAD.append("%s/%s/%s: nothing to explore for parts" % (cc, g, k))
                if "fig-cs" not in js and any(d["k"] in ("tree", "line") for d in y["d"]): BAD.append("%s/%s/%s: tree and line need fig-cs.js" % (cc, g, k))
                if y["lab"].split(":")[0] == "tree" and not any(d["k"] == "tree" for d in y["d"]): BAD.append("%s/%s/%s: no tree for the lab" % (cc, g, k))
                if y["lab"].split(":")[0] == "trace" and not any(q[:3] == "cd:" for q in y["q"]): BAD.append("%s/%s/%s: no code for the lab" % (cc, g, k))
                if not y["q"]: BAD.append("%s/%s/%s: no question" % (cc, g, k))
            if cc == "at": import austrian; x["p"] = {k: y if k[0] == "#" else austrian.deep(y, ("d",)) for k, y in x["p"].items()}
            if cc == "ch": import swiss; x["p"] = {k: y if k[0] == "#" else swiss.deep(y, ("d",)) for k, y in x["p"].items()}
            dump("%s/p/%s-%s-%s.json" % (OUT, cc, subj, g), {"w": lang, "js": js, "o": o, "u": x["u"], "p": x["p"]})
        allu = {os.path.relpath(p, os.path.join(ROOT, "content", cc, subj))[:-5] for p in glob.glob(os.path.join(ROOT, "content", cc, subj, "*/*.json"))}
        rest = sorted(a for a in allu if a.split("/")[1] not in G.get(a.split("/")[0], {"u": {}})["u"] and "%s/%s/%s" % (cc, subj, a) not in done)
        print(cc, subj, n, "units,", len(rest), "without a figure", " ".join(rest[:12]))
    for lang, js in langs.items():
        d = parse_words(lang); t = d.pop("t"); c, K = words_of(js)
        for k, v in parse_words(re.sub(r"-(sci|soc|cs|mth)$", "", lang))["t"].items():      # buttons and tips: the same words as the number figures
            if k in ("tipTap", "tipDrag", "check", "hint", "handle"): t.setdefault(k, v)
        ex = lambda a, pre: sorted(k for k in t if k in a or any(k.startswith(p) for p in pre))
        dump("%s/n/%s.json" % (OUT, lang), {"t": t, "lab": d, "c": ex(c, ()), "k": dict({n: ex(*v) for n, v in K.items()}, **{"l:" + n: ex((), v) for n, v in LABW.items() if n in d})})
    if BAD: sys.exit("\n".join(BAD))
