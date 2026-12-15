"""MeCab（unidic-lite）で漢字にルビを付ける。空白（文節の区切り）はそのまま。
{漢字|よみ} と書けば、その読みを使う。"""
import re
import fugashi
T = fugashi.Tagger()
K = r"[一-龥々〆ヶ]"
OVR = {}

def hira(s):
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)

def tok(surf, kana):
    """1つの形態素：漢字の部分にだけルビ"""
    if not re.search(K, surf) or not kana or kana == "*":
        return surf
    r = hira(kana).replace("にっぽん", "にほん")
    parts = re.findall(K + "+|[^一-龥々〆ヶ]+", surf)
    pat = "".join("(.+?)" if re.match(K, p) else re.escape(hira(p)) for p in parts)
    m = re.fullmatch(pat, r)
    if not m:
        return "<ruby>%s<rt>%s</rt></ruby>" % (surf, r)
    out = []; g = 1
    for p in parts:
        if re.match(K, p):
            out.append("<ruby>%s<rt>%s</rt></ruby>" % (p, m.group(g))); g += 1
        else:
            out.append(p)
    return "".join(out)

NUMK = {"月": "がつ"}

def chunk(s):
    out = []; prev = ""
    for m in T(s):
        k = m.feature.kana if m.feature.kana != "*" else None
        if re.fullmatch(r"[0-9０-９]+", prev) and m.surface in NUMK:
            k = NUMK[m.surface]
        out.append(tok(m.surface, k)); prev = m.surface
    return "".join(out)

def ruby(text):
    res = []; i = 0
    for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}", text):
        res.append(_plain(text[i:m.start()]))
        res.append("<ruby>%s<rt>%s</rt></ruby>" % (m.group(1), m.group(2))); i = m.end()
    res.append(_plain(text[i:]))
    return "".join(res)

def _plain(s):
    return "".join(chunk(p) if p.strip() else p for p in re.split(r"(\s+)", s))
