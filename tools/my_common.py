# -*- coding: utf-8 -*-
"""
Malaysia の共通部品：シンガポールの単元の文をマレーシア向けに直す（my_port.py が使う）。
Primary N → Year N、Secondary N → Form N（理科・情報の Sec 3–4 は Form 4–5）、JC 1 → Form 5、JC 2 → Form 6。
  ・$ → RM、¢ → sen、dollars → ringgit、cents → sen（シンガポールと同じく 5 桁以上はノーブレークスペース区切り）
  ・PSLE・O-Level・A-Level・MOE・GST などの文を外し、学年名を Year・Form に
  ・シンガポールの地名・制度・硬貨の問題は落とし（item_bad）、別の変種で埋める（数学の作り話の地名は SWAP で直す）
"""
import re

UPDATED = "2026-12-09"

GMAP = {}          # source grade → Malaysian grade, set by my_port for the subject


def gname(g):
    m = re.match(r"(year|form)-(\d+)$", g)
    return ("Year %s" if m.group(1) == "year" else "Form %s") % m.group(2)


PRE = [
    ("Singapore-Cambridge GCE O-Level", "SPM"), ("Singapore-Cambridge GCE A-Level", "STPM"), ("GCE O-Level", "SPM"), ("GCE A-Level", "STPM"),
    ("O-Level", "SPM"), ("O-level", "SPM"), ("A-Level", "STPM"), ("A-level", "STPM"), ("H2 Mathematics", "STPM Mathematics"),
    ("H1 General Paper", "MUET"), ("General Paper", "MUET"), ("Singapore dollars", "ringgit"), ("S$", "RM"),
    ("picture graphs", "pictographs"), ("Picture graphs", "Pictographs"), ("picture graph", "pictograph"), ("Picture graph", "Pictograph"),
]
PRE_RE = [
    (r"\s*\((?:MOE|PSLE)[^()]*\)", ""), (r"\bthe PSLE\b", "national exams"), (r"\bPSLE\b", "national exam"),
    (r"\bJunior College\b", "Form 6"), (r"\bjunior college\b", "Form 6"),
    # money
    (r"(?<![\w$])\$(?=\d)", "RM"), (r"(?<![\w$])\$(?=\s*$|[a-z(])", "RM"), (r"(\d)\s?¢", r"\1 sen"), (r"\b(\d+(?:\.\d+)?) dollars?\b", r"\1 ringgit"),
    (r"\bdollars\b", "ringgit"), (r"\bdollar\b", "ringgit"), (r"\b(\d+) cents?\b", r"\1 sen"), (r"(?<!per )\bcents\b", "sen"), (r"\bnearest cent\b", "nearest sen"), (r"(?<!per )\bcent\b", "sen"), (r"\(\$\)", "(RM)"), (r"\bin \$\b", "in RM"),
    (r"\bRM(\d+) and (\d+) sen\b", r"RM\1 and \2 sen"),
]
_GRADE_RE = re.compile(r"\b(Primary|Secondary|Sec|P|JC)\s?(\d)\b")


def _grade(m):
    k, n = m.group(1), int(m.group(2))
    src = {"Primary": "primary-%d", "P": "primary-%d", "Secondary": "secondary-%d", "Sec": "secondary-%d", "JC": "jc-%d"}[k] % n
    if k == "P" and n > 6:
        return m.group(0)
    t = GMAP.get(src)
    if not t:
        t = {"primary": "year-%d" % n, "secondary": "form-%d" % n, "jc": "form-%d" % (n + 4)}[src.split("-")[0]]
    return gname(t)


SWAP = {"Jurong": "Petaling Jaya", "Tampines": "Shah Alam", "Woodlands": "Klang", "Bishan": "Subang Jaya", "Clementi": "Cheras",
        "Pasir Ris": "Kajang", "Sengkang": "Seremban", "Punggol": "Putrajaya", "Bedok": "Ampang", "Toa Payoh": "Bangsar", "Ang Mo Kio": "Puchong",
        "Yishun": "Rawang", "Hougang": "Kepong", "Serangoon": "Setapak", "Queenstown": "Ipoh", "Changi": "Sepang", "Orchard Road": "Bukit Bintang",
        "Orchard": "Bukit Bintang", "Chinatown": "Petaling Street", "Little India": "Brickfields", "Geylang": "Kampung Baru",
        "Sentosa": "Langkawi", "Marina Bay": "KLCC", "Pulau Ubin": "Pulau Pangkor", "EZ-Link card": "Touch 'n Go card", "EZ-Link": "Touch 'n Go",
        "HDB flat": "flat", "HDB flats": "flats", "HDB": "housing"}
# maths only (made-up data and stories)
SWAP_M = dict(SWAP, **{"Singapore Zoo": "Zoo Negara", "Gardens by the Bay": "Perdana Botanical Garden", "Singapore Botanic Gardens": "Perdana Botanical Garden", "Botanic Gardens": "Perdana Botanical Garden",
                       "Singapore": "Kuala Lumpur", "Singaporean": "Malaysian", "Bukit Timah": "Bukit Damansara", "Kallang": "Bukit Jalil", "National Day": "Merdeka Day"})
_swre = lambda d: re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, d), key=len, reverse=True)) + r")(?![\w-])")
_SWAP_RE, _SWAP_M_RE = _swre(SWAP), _swre(SWAP_M)

SG_WORDS = [r"Singapore\w*", r"PSLE", r"\bMOE\b", r"SEAB", r"\bGST\b", r"\bNEA\b", r"\bPUB\b", r"NEWater", r"NParks", r"\bHDB\b", r"\bCPF\b", r"Merlion",
            r"Sentosa", r"Jurong", r"Tampines", r"Woodlands", r"Bishan", r"Changi", r"Punggol", r"Sengkang", r"Bedok", r"Marina\w*", r"Toa Payoh",
            r"Ang Mo Kio", r"Yishun", r"Clementi", r"Pasir Ris", r"Bukit Timah", r"Bukit Batok", r"Bukit Panjang", r"Kallang", r"Raffles", r"Gardens by the Bay",
            r"Botanic Gardens", r"Pulau Ubin", r"EZ-Link", r"Johor", r"Causeway", r"Orchard Road", r"Chinatown",
            r"Little India", r"Geylang", r"Serangoon", r"Hougang", r"\bNTUC\b", r"\bJC\b", r"Junior College", r"H2 Math", r"\bH1\b", r"\bH2\b",
            r"O-Level", r"A-Level", r"\bGCE\b", r"Secondary \d", r"Primary \d", r"Sec \d", r"Mandai", r"Sungei Buloh", r"Semakau", r"Tuas",
            r"Lim Chu Kang", r"\b\d+ ?¢", r"\bdollars?\b", r"\bcents?\b", r"\bPOFMA\b", r"\bPDPA\b", r"Computer Misuse Act", r"Do Not Call",
            r"Spam Control Act", r"Cybersecurity Act", r"Copyright Act 2021", r"Lee Kuan Yew", r"Stamford", r"National Day Parade",
            r"Night Safari"]
SG_RE = re.compile(r"(?<![\w-])(?:" + "|".join(SG_WORDS) + r")(?![\w-])")
# Malaysian coins: 5, 10, 20, 50 sen (no 1 sen since 2008, no RM1 coin since 2005); notes RM1, 5, 10, 20, 50, 100
COIN_RE = re.compile(r"\bRM ?1 coins?\b|\bRM1-coin|\bone[- ]ringgit coin|\bRM ?2 notes?\b|\bRM ?2-note|\b1 sen coin|\b\$1 coin|\b\$2 note", re.I)


def _node(s):
    for a, b in PRE:
        s = s.replace(a, b)
    for a, b in PRE_RE:
        s = re.sub(a, b, s)
    s = _GRADE_RE.sub(_grade, s)
    return s


def my_text(s):
    if not isinstance(s, str):
        return s
    out = []
    for p in re.split(r"(<[^>]*>)", s):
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
    return sorted(set(m.group(0) for m in SG_RE.finditer(t))) + (["coin"] if COIN_RE.search(t) else []) + (["$"] if re.search(r"(?<![A-Z])\$(?=\s?\d)|¢", t) else [])


def orig_bad(it):
    s = it["q"] + " " + " ".join(it["c"]) + " " + it["e"]
    t = text_of(s)
    return bool(re.search(r"Singapore|Johor|Malaysia|ringgit|Causeway|exchange rate|\bGST\b|NEWater|\bPUB\b|Bukit Timah|Gardens by the Bay|Raffles|Merlion|"
                          r"Kallang|Mandai|Sungei Buloh|Semakau|\$1 coin|\$2 note|PDPA|POFMA|Computer Misuse|Spam Control|Do Not Call|Cybersecurity Act|"
                          r"Copyright Act|Lee Kuan Yew|National Day|\bCPF\b", t))


def swap_item(it, maths=False):
    R, D = (_SWAP_M_RE, SWAP_M) if maths else (_SWAP_RE, SWAP)
    f = lambda s: R.sub(lambda m: D[m.group(1)], s)
    x = dict(it)
    x["q"], x["e"], x["c"] = f(it["q"]), f(it["e"]), [f(c) for c in it["c"]]
    return x


def item_bad(x):
    return bool(leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])) or len({c.strip().lower() for c in x["c"]}) != 4


# ---- texts outside the questions ----
TXT_FIX = [
    (r"\s*(?:This|It) is (?:a )?(?:common|typical|key|popular|favourite) (?:PSLE|O-Level|SPM|national exam)[^.<]*\.", ""),
    (r",?\s*(?:as|like) in the (?:PSLE|national exam|SPM)", ""), (r"\bin the national exam\b", "in exams"),
    (r"\bSPM-style\b", "exam-style"), (r"\bthe (?:MOE|Ministry of Education) syllabus\b", "the syllabus"),
    (r"\bsimilar to (?:the )?(?:MOE|SEAB)\b", "similar to the syllabus"),
    (r"\bSingapore (classrooms|schools|students|pupils|teachers)\b", r"Malaysian \1"),
    (r"\b5¢, 10¢, 20¢, 50¢ and \$1\b", "5 sen, 10 sen, 20 sen and 50 sen"),
    (r"\b5 sen, 10 sen, 20 sen, 50 sen and RM1\b", "5 sen, 10 sen, 20 sen and 50 sen"),
]
_BLOCK_RE = re.compile(r"<(li|tr|p|h3|h4|caption)\b[^>]*>(?:(?!<(?:li|tr|p|ul|ol|table|div|h3|h4)\b).)*?</\1>", re.S)


def fix_text(s):
    for a, b in TXT_FIX:
        s = re.sub(a, b, s)
    return s


def _drop_sentences(html):
    out = []
    for p in re.split(r"(<[^>]*>)", html):
        if p.startswith("<") or not leak(p):
            out.append(p)
            continue
        ss = re.split(r"(?<=[.!?])(\s+)", p)
        out.append("".join(x for x in ss if not leak(x)))
    return "".join(out)


def clean_body(html):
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
    t = fix_text(my_text(t))
    if leak(t):
        t = re.sub(r"\s*\((?:PSLE|O-Level|SPM)[^()]*\)|\s*\b(?:in|across|around) Singapore\b", "", t)
    return t


def fix_std(t):
    t = fix_text(my_text(t))
    if leak(t):
        parts = re.split(r"(; |, )", t)
        keep = [parts[i] for i in range(0, len(parts), 2) if not leak(parts[i])]
        t = "; ".join(keep) if "; " in t else ", ".join(keep)
    return t
