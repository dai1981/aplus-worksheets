# -*- coding: utf-8 -*-
"""
New Zealand の共通部品：オーストラリアの単元の文を NZ 向けに直す（nz_port.py が使う）。
AU Year N → NZ Year N + 1（Foundation → Year 1）。オーストラリア英語と NZ 英語はほぼ同じ（colour・metre・maths・-ise）。
  ・Australian Curriculum・NAPLAN・AC9 などの文を NZ の言い方に、Year N を Year N + 1 に、Foundation を Year 1 に
  ・column graph → bar graph、mixed numeral → mixed number、esky → chilly bin、footy・AFL → rugby、thongs → jandals
  ・人名の一部を NZ の名前（Māori の名前を含む）に
  ・オーストラリアの地名・動物・制度（州・時間帯・5c 硬貨など）を含む問題は落とし（item_bad）、別の変種で埋める
"""
import re

UPDATED = "2026-12-08"
OFFSET = 1        # NZ Year = AU Year + 1

NAMES = {"Lachlan": "Nikau", "Cooper": "Tama", "Matilda": "Aroha", "Harper": "Mere", "Hamish": "Wiremu", "Sienna": "Anahera",
         "Mei": "Ngaio", "Aarav": "Rāwiri"}
_NAME_RE = re.compile(r"\b(" + "|".join(NAMES) + r")\b")

PRE = [
    ("Standard Australian English", "standard English"), ("standard Australian English", "standard English"),
    ("the Australian Curriculum", "the New Zealand Curriculum"), ("The Australian Curriculum", "The New Zealand Curriculum"),
    ("Australian Curriculum", "New Zealand Curriculum"), ("Australian English", "New Zealand English"),
    ("Standard Australian English", "Standard New Zealand English"),
    ("Australian dollars", "New Zealand dollars"), ("Australian dollar", "New Zealand dollar"), ("Australian money", "New Zealand money"),
    ("Australian coins", "New Zealand coins"), ("Australian notes", "New Zealand notes"),
]
PRE_RE = [
    (r"\s*Useful NAPLAN[^.<]*\.", ""), (r"\s*Good practice for NAPLAN[^.<]*\.", ""), (r"\s*\(AC9[A-Z0-9, ]+\)", ""), (r"\bAC9[A-Z0-9]+\b,?\s*", ""),
    (r"\bin NAPLAN\b", "in tests"), (r"\bNAPLAN-style\b", "test-style"), (r"\bthe NAPLAN tests?\b", "tests"), (r"\bNAPLAN\b", "national tests"),
    (r"\b[Cc]olumn graphs\b", lambda m: m.group(0)[0].replace("c", "b").replace("C", "B") + "ar graphs"),
    (r"\b[Cc]olumn graph\b", lambda m: m.group(0)[0].replace("c", "b").replace("C", "B") + "ar graph"),
    (r"\bmixed numerals\b", "mixed numbers"), (r"\bmixed numeral\b", "mixed number"), (r"\bMixed numerals\b", "Mixed numbers"), (r"\bMixed numeral\b", "Mixed number"),
    (r"\besky\b", "chilly bin"), (r"\beskies\b", "chilly bins"), (r"\bthongs\b", "jandals"), (r"\bfooty\b", "rugby"), (r"\bAFL\b", "rugby"),
    (r"\bNRL\b", "rugby league"), (r"\bkindy\b", "kindergarten"), (r"\bsenior secondary\b", "senior secondary (NCEA)"),
    (r"\bSenior Secondary\b", "Senior Secondary"),
]
# Australian places, animals and institutions: questions that mention them are dropped
AU_WORDS = [r"Austral\w*", r"Aussie", r"Sydney", r"Melbourne", r"Brisbane", r"Perth", r"Adelaide", r"Hobart", r"(?:in|to|from|at|near) Darwin", r"Darwin (?:is|has|gets)", r"Canberra",
            r"Queensland", r"Victoria(?:n)?", r"Tasmania\w*", r"New South Wales", r"Northern Territory", r"Western Australia", r"South Australia",
            r"NSW", r"QLD", r"Qld", r"Vic\b", r"[Kk]angaroos?", r"KANGAROOS?", r"KOALAS?", r"AUSTRALIA", r"[Kk]oalas?", r"[Ww]ombats?", r"[Kk]ookaburras?", r"[Ee]chidnas?", r"[Pp]latypus(?:es)?",
            r"[Ee]mus?", r"[Pp]ossums?", r"[Dd]ingo(?:es|s)?", r"[Ww]allab(?:y|ies)", r"[Cc]ockatoos?", r"[Gg]alahs?", r"Uluru", r"Great Barrier Reef",
            r"Murray", r"Kosciuszko", r"Darling River", r"Vegemite", r"[Ll]amingtons?", r"Anzac Day", r"[Oo]utback", r"[Bb]illabongs?", r"First Nations",
            r"Aboriginal", r"Torres Strait", r"AEST", r"ACST", r"AWST", r"AEDT", r"Bureau of Meteorology", r"Geoscience Australia",
            r"Medicare", r"Centrelink", r"\bGST of 10", r"Ningaloo", r"Daintree", r"Kakadu", r"Nullarbor", r"Simpson Desert", r"Gold Coast",
            r"Great Dividing Range", r"bushfire season", r"Black Saturday", r"Snowy Mountains", r"Snowy Hydro", r"Pilbara", r"Kalgoorlie", r"Golden Mile", r"Coober Pedy",
            r"Mount Isa", r"Bass Strait", r"Gippsland", r"Barossa", r"Cairns", r"Townsville", r"Geelong", r"Ballarat", r"Bendigo", r"Wollongong",
            r"Newcastle", r"Alice Springs", r"Broome", r"Fremantle", r"[Bb]ilby", r"[Bb]ilbies", r"[Qq]uokkas?", r"[Ll]yrebirds?", r"[Kk]ookaburra",
            r"[Gg]oanna", r"[Tt]asmanian devil", r"[Ss]ugar glider", r"\bthylacine", r"[Cc]assowar\w+", r"[Bb]arramundi", r"[Ff]rill-necked",
            r"[Ss]altwater crocodile", r"\bACT\b", r"Prep\b", r"Year 12 certificate", r"\bATAR\b", r"\bHSC\b", r"\bVCE\b", r"\bQCE\b", r"\bWACE\b",
            r"\bSACE\b", r"Mathematical Methods", r"Specialist Mathematics", r"\bAEMO\b", r"\bCSIRO\b", r"\bBOM\b"]
AU_RE = re.compile(r"(?<![\w-])(?:" + "|".join(AU_WORDS) + r")(?![\w-])")
COIN5_RE = re.compile(r"(?<![\d.$])5c\b|\b5-cent|\bfive[- ]cent|\bnearest 5 ?c|\b1c\b|\b2c\b|\bone-cent|\btwo-cent|\bnearest five cents", re.I)


def _year(m):
    n = int(m.group(2))
    return m.group(1) + str(n + OFFSET)


def _node(s):
    for a, b in PRE:
        s = s.replace(a, b)
    for a, b in PRE_RE:
        s = re.sub(a, b, s)
    s = re.sub(r"\b(Years? )(\d{1,2})\b", _year, s)
    s = re.sub(r"\b(Years \d{1,2}[–-])(\d{1,2})\b", _year, s)
    s = re.sub(r"\b(Years \d{1,2} (?:to|and) )(\d{1,2})\b", _year, s)
    s = re.sub(r"\bFoundation\b(?! (?:to|–))", "Year 1", s)
    s = re.sub(r"\bFoundation (to|–) ", r"Year 1 \1 ", s)
    s = _NAME_RE.sub(lambda m: NAMES[m.group(1)], s)
    return s


def nz_text(s):
    """Texte (nicht in Tags) umschreiben; aria-label mit"""
    if not isinstance(s, str):
        return s
    parts = re.split(r"(<[^>]*>)", s)
    out = []
    for p in parts:
        if p.startswith("<"):
            p = re.sub(r"(aria-label=')([^']*)(')", lambda m: m.group(1) + _node(m.group(2)) + m.group(3), p)
            out.append(p)
        else:
            out.append(_node(p))
    return "".join(out)


def text_of(s):
    t = re.sub(r"<[^>]*>", " ", s)
    t += " " + " ".join(re.findall(r"aria-label='([^']*)'", s))
    return t


def leak(s):
    t = text_of(s)
    return sorted(set(m.group(0) for m in AU_RE.finditer(t))) + (["5c coin"] if COIN5_RE.search(t) else [])


def orig_bad(it):
    """the AU question is about Australia (places, animals, institutions, 5c coins)"""
    s = it["q"] + " " + " ".join(it["c"]) + " " + it["e"]
    for a, b in PRE:
        s = s.replace(a, b)
    return bool(leak(s)) or bool(re.search(r"time zones?|daylight saving", text_of(s), re.I))


def item_bad(x):
    return bool(leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])) or len({c.strip().lower() for c in x["c"]}) != 4


# ---- texts outside the questions (body, FAQ, meta): curated fixes, then remove what is still Australian ----
TXT_FIX = [
    (r"What is paid\?</p><p class='sn-ex-a'>Answer: \$12\.35", "What is paid?</p><p class='sn-ex-s'>The smallest coin is 10c. 7c is closer to 10c than to 0.</p><p class='sn-ex-a'>Answer: $12.40"),
    (r",?\s*(?:and )?(?:great|good|useful|ideal)? ?for national tests(?: practice)?", ""), (r",?\s*(?:and )?(?:great|good|useful|ideal) (?:for )?national tests practice", ""), (r"\s*(?:Great|Good|Useful|Ideal) (?:for )?national tests practice\.", ""),
    (r"\bplaces \(Sydney\)", "places (Auckland)"), (r"\bSydney, Tasmania\b", "Auckland, Otago"), (r"\bnames of places: Sydney\b", "names of places: Auckland"),
    (r" \(Prep, Kindergarten\)", ""), (r"\bMathematical Methods\b|\bSpecialist Mathematics\b", "maths"),
    (r"\bAustralian (classrooms|schools|teachers|books|seasons|summer|winter|sun|students)\b", r"New Zealand \1"),
    (r"\b(?:Many|Most) New Zealand classrooms\b", lambda m: m.group(0)),
    (r"\b(In|in) Australia,? (summer|winter) is\b", r"\1 New Zealand, \2 is"), (r"\bChristmas is in summer in Australia\b", "Christmas is in summer in New Zealand"),
    (r"\b(Seasons|Months and seasons|seasons) in Australia\b", r"\1 in New Zealand"), (r"\bit is summer in Australia\b", "it is summer in New Zealand"),
    (r"\b(season is (?:July|Christmas|December|January)) in Australia\b", r"\1 in New Zealand"), (r"\bChristmas in Australia\b", "Christmas in New Zealand"),
    (r"\bAustralia is in the (Southern Hemisphere|south of the world)\b", r"New Zealand is in the \1"), (r"\b(?:in )?southern Australia\b", "in New Zealand"),
    (r"\bMost of Australia has summer\b", "New Zealand has summer"), (r"\bthe four seasons in Australia\b", "the four seasons in New Zealand"),
    (r"\bMains electricity in Australia\b", "Mains electricity in New Zealand"),
    (r"\b(do|does|should|can) (Year \d+ students?|a Year \d+ student|students) ([^?]*?) in Australia\?", r"\1 \2 \3 in New Zealand?"),
    (r"\bWhat ([^?]*?) in Australia\?", r"What \1 in New Zealand?"), (r"\bIs BODMAS taught in New Zealand schools\?", "Is BODMAS taught in New Zealand schools?"),
    # money: New Zealand has no 1c, 2c or 5c coins; cash totals are rounded to the nearest 10c
    (r"\b5c, 10c, 20c, 50c, \$1 and \$2\b", "10c, 20c, 50c, $1 and $2"),
    (r"\bThere are no 1c or 2c coins, so (?:the total is|cash totals are) rounded to the nearest 5c\b", "There are no 1c, 2c or 5c coins, so cash totals are rounded to the nearest 10c"),
    (r"\bAustralia has no 1c or 2c coins, so a cash total is rounded to the nearest 5c\b", "New Zealand has no 1c, 2c or 5c coins, so a cash total is rounded to the nearest 10c"),
    (r"\$8\.47 becomes \$8\.45", "$8.47 becomes $8.50"), (r"\bCash totals are rounded because there are no 1c or 2c coins\b", "Cash totals are rounded because there are no 1c, 2c or 5c coins"),
    (r"\bAustralia has no 1c or 2c coins\b", "New Zealand has no 1c, 2c or 5c coins"), (r"\b(rounded|round the total|round) to the nearest 5c\b", r"\1 to the nearest 10c"),
    (r"\bCash totals round to the nearest 5c\b", "Cash totals round to the nearest 10c"), (r"\bcash to the nearest 5c \(New Zealand has no 1c, 2c or 5c coins\)", "cash to the nearest 10c (New Zealand has no 1c, 2c or 5c coins)"),
    (r"\bround cash to the nearest 5c\b", "round cash to the nearest 10c"), (r"\bto the nearest cent and 5c\b", "to the nearest cent and 10c"), (r"\bthe biggest Australian coin\b", "the biggest New Zealand coin"),
    (r"\bThe 12-sided 50c coin is the biggest New Zealand coin\b", "The 50c coin is the biggest New Zealand coin"),
    (r"\bGST (?:in Australia )?(?:is|of) 10%", "GST of 15%"), (r"\bmultiply by 1\.1\b", "multiply by 1.15"), (r"\b110% of the price\b", "115% of the price"),
]
_BLOCK_RE = re.compile(r"<(li|tr|p|h3|h4|caption)\b[^>]*>(?:(?!<(?:li|tr|p|ul|ol|table|div|h3|h4)\b).)*?</\1>", re.S)


def fix_text(s):
    for a, b in TXT_FIX:
        s = re.sub(a, b, s)
    s = s.replace("New Zealand has no 1c, 2c or 5c coins, so cash totals are rounded to the nearest 10c (New Zealand has no 1c, 2c or 5c coins)", "New Zealand has no 1c, 2c or 5c coins, so cash totals are rounded to the nearest 10c")
    return s


def _drop_sentences(html):
    """remove Australian sentences from text nodes; return new html"""
    parts = re.split(r"(<[^>]*>)", html)
    out = []
    for p in parts:
        if p.startswith("<") or not leak(p):
            out.append(p)
            continue
        ss = re.split(r"(?<=[.!?])(\s+)", p)
        out.append("".join(x for x in ss if not leak(x)))
    return "".join(out)


def clean_body(html):
    """curated fixes; then drop Australian sentences or the smallest block that holds them. Returns (html, removed count)"""
    html = fix_text(html)
    n = [0]

    def blk(m):
        t = m.group(0)
        if not leak(t):
            return t
        n[0] += 1
        if m.group(1) == "tr":
            return ""
        t2 = _drop_sentences(t)
        return t2 if not leak(t2) and re.sub(r"<[^>]*>|\s", "", t2) else ""
    def fig(m):
        if not leak(m.group(0)):
            return m.group(0)
        n[0] += 1
        return ""
    html = re.sub(r"<figure\b.*?</figure>", fig, html, flags=re.S)
    html = _BLOCK_RE.sub(blk, html)
    if leak(html):
        html2 = _drop_sentences(html)
        if html2 != html:
            n[0] += 1
            html = html2
    return html, n[0]


def fix_title(t):
    t = fix_text(nz_text(t))
    if leak(t):
        t = re.sub(r"\s*\b(?:in|across|around|from) Australia\b|\bAustralian ", "", t)
    return t


def fix_std(t):
    t = fix_text(nz_text(t))
    if leak(t):
        parts = re.split(r"(; |, )", t)
        keep = []
        for i in range(0, len(parts), 2):
            if not leak(parts[i]):
                keep.append(parts[i])
        t = "; ".join(keep) if "; " in t else ", ".join(keep)
    return t


# maths only: Australian cities and animals in made-up data and stories can become New Zealand ones
SWAP = {"Thredbo": "Twizel", "Perisher": "Tekapo", "2228 m": "3724 m", "a Darwin school": "a Whangārei school", "Sydney": "Auckland", "Melbourne": "Wellington", "Brisbane": "Christchurch", "Perth": "Hamilton", "Adelaide": "Tauranga",
        "Hobart": "Dunedin", "Darwin": "Napier", "Canberra": "Nelson", "Cairns": "Whangārei", "Gold Coast": "Rotorua",
        "Newcastle": "Palmerston North", "Geelong": "Invercargill", "Townsville": "New Plymouth", "Alice Springs": "Queenstown",
        "Wollongong": "Gisborne", "Ballarat": "Timaru", "Bendigo": "Whanganui", "Fremantle": "Lyttelton", "Broome": "Kaikōura",
        "kangaroos": "sheep", "kangaroo": "sheep", "Kangaroos": "Sheep", "Kangaroo": "Sheep", "koalas": "pūkeko", "koala": "pūkeko",
        "Koalas": "Pūkeko", "Koala": "Pūkeko", "kookaburras": "tūī", "kookaburra": "tūī", "Kookaburras": "Tūī", "Kookaburra": "Tūī",
        "wombats": "weka", "wombat": "weka", "Wombats": "Weka", "Wombat": "Weka", "emus": "kererū", "emu": "kererū", "Emus": "Kererū",
        "Emu": "Kererū", "possums": "possums", "galahs": "kākā", "Galahs": "Kākā", "cockatoos": "kea", "Cockatoos": "Kea", "echidnas": "hedgehogs",
        "echidna": "hedgehog", "Echidnas": "Hedgehogs", "Echidna": "Hedgehog", "platypus": "eel", "Platypus": "Eel"}
_SWAP_RE = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, SWAP), key=len, reverse=True)) + r")(?![\w-])")


def swap_item(it):
    f = lambda s: _SWAP_RE.sub(lambda m: SWAP[m.group(1)], s)
    x = dict(it)
    x["q"], x["e"], x["c"] = f(it["q"]), f(it["e"]), [f(c) for c in it["c"]]
    return x


# GST is 15% in New Zealand (10% in Australia): same price before GST, new totals and answers
def _usd(x):
    x = round(x + 1e-9, 2)
    return "$%d" % x if abs(x - round(x)) < .001 else "$%.2f" % x


def gst_item(it):
    q = it["q"]
    if "GST" not in q or not ("10%" in q or "1.1 " in it["e"]):
        return it
    m = re.search(r"\$(\d+(?:\.\d+)?)", q); old = float(m.group(1)); swap = lambda t: q.replace(m.group(0), t, 1).replace("10%", "15%")
    pick = lambda right, wrong: [right] + [w for i, w in enumerate(wrong) if w != right and w not in wrong[:i]][:3]
    if "before GST. What does it cost" in q:
        c = pick(_usd(old * 1.15), [_usd(old * .85), _usd(old * .15), _usd(old + 15)]); q = swap(m.group(0)); e = "1.15 × %g = <b>%s</b>." % (old, c[0])
    else:
        b = round(old / 1.1); t = b * 1.15; T = _usd(t); q = swap(T); tn = T[1:]
        assert abs(b * 1.1 - old) < .01, it["q"]
        if re.search(r"before GST\?", q):
            c = pick(_usd(b), [_usd(t * .85), _usd(t - 15) if t > 20 else _usd(t - 1.5), _usd(t / 1.1), _usd(t * 1.15)])
            e = "%s is 115%% of the price before GST. %s ÷ 1.15 = <b>%s</b>." % (T, tn, c[0])
        else:
            c = pick(_usd(t - b), [_usd(t * .15), _usd(b), _usd((t - b) * 2)])
            e = "Price before GST = %s ÷ 1.15 = %s. GST = %s − %s = <b>%s</b>." % (tn, _usd(b), T, _usd(b), c[0])
    assert len(c) == 4, (q, c)
    k = it["a"]; c = c[1:k + 1] + [c[0]] + c[k + 1:]
    return dict(it, q=q, c=c, a=k, e=e)


GST_TXT = [("A price that includes 10% GST is 115% of the price before GST, so divide by 1.1.", "GST is 15%, so a price that includes it is 115% of the price before GST: divide by 1.15."),
           ("A price including GST is $77. Find the price before GST.", "A price including GST is $80.50. Find the price before GST."), ("$77 is 110%.", "$80.50 is 115%."), ("77 ÷ 1.1 = 70.", "80.50 ÷ 1.15 = 70."),
           ("Taking 10% off a GST-inclusive price to remove GST: $77 − $7.70 = $69.30 is wrong; 77 ÷ 1.1 = $70.", "Taking 15% off a GST-inclusive price to remove GST: 15% of $80.50 is about $12.08, which leaves $68.42. That is wrong; 80.50 ÷ 1.15 = $70."),
           ("a price with GST ÷ 1.1 gives", "a price with GST ÷ 1.15 gives"), ("GST of 15%. Add 10% of the price, or multiply the price by 1.1.", "GST is 15%. Add 15% of the price, or multiply the price by 1.15."),
           ("GST of 15%, so a GST-inclusive price is 115% of the price before GST. Divide by 1.1. For example $66 ÷ 1.1 = $60.", "GST is 15%, so a GST-inclusive price is 115% of the price before GST. Divide by 1.15. For example $69 ÷ 1.15 = $60.")]


def gst_text(s):
    for a, b in GST_TXT:
        s = s.replace(a, b)
    return s
