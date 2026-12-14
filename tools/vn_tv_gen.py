# -*- coding: utf-8 -*-
"""Tiếng Việt: hàm tạo câu hỏi（maker(R, …) → item）。chữ cái, thanh điệu, c/k, g/gh, ng/ngh, vần, câu có đánh dấu [từ|nhãn], chính tả…"""
import re
import unicodedata as ud
from vn_sci import it
from ela_common import item_cs


def b(w):
    return "<b>%s</b>" % w


def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return R.sample(w, 3)


ABC = ["a", "ă", "â", "b", "c", "d", "đ", "e", "ê", "g", "h", "i", "k", "l", "m", "n", "o", "ô", "ơ", "p", "q", "r", "s", "t", "u", "ư", "v", "x", "y"]


def chu_sau(R, before=False):
    i = R.randrange(1, len(ABC) - 1)
    a = ABC[i - 1] if before else ABC[i + 1]
    ws = pick4(R, a, [ABC[j] for j in (i - 2, i + 2, i, (i + 3) % len(ABC), i - 3) if 0 <= j < len(ABC)])
    if not ws:
        return None
    s = "đứng trước" if before else "đứng sau"
    return it("Trong bảng chữ cái, chữ nào %s chữ %s?" % (s, b(ABC[i])), a, ws, "Thứ tự: %s, %s, %s." % (ABC[i - 1], ABC[i], ABC[i + 1]))


TONE_MARK = {"̀": "thanh huyền", "́": "thanh sắc", "̉": "thanh hỏi", "̃": "thanh ngã", "̣": "thanh nặng"}
TONES = ["thanh ngang", "thanh huyền", "thanh sắc", "thanh hỏi", "thanh ngã", "thanh nặng"]


def thanh(w):
    for c in ud.normalize("NFD", w):
        if c in TONE_MARK:
            return TONE_MARK[c]
    return "thanh ngang"


def thanh_q(R, words):
    w = R.choice(words)
    t = thanh(w)
    return it("Tiếng %s mang thanh gì?" % b(w), t, R.sample([x for x in TONES if x != t], 3), "Tiếng “%s” mang %s." % (w, t))


def thanh_pick(R, words):
    t = R.choice(TONES)
    good = [w for w in words if thanh(w) == t]
    bad = [w for w in words if thanh(w) != t]
    if not good or len(bad) < 3:
        return None
    a = R.choice(good)
    return it("Tiếng nào mang %s?" % t, a, R.sample(bad, 3), "Tiếng “%s” mang %s." % (a, t))


def strip_tone(w):
    return ud.normalize("NFC", "".join(c for c in ud.normalize("NFD", w) if c not in TONE_MARK))


FRONT = ("i", "e", "ê", "y")


def am_dau(w):
    base = strip_tone(w)
    for x in ("ngh", "ng", "gh", "g", "k", "c"):
        if base.startswith(x):
            rest = w[len(x):]
            return x, rest
    return None, None


def fill_ck(R, words):
    w = R.choice(words)
    x, rest = am_dau(w)
    fam = {"c": ["c", "k"], "k": ["c", "k"], "g": ["g", "gh"], "gh": ["g", "gh"], "ng": ["ng", "ngh"], "ngh": ["ng", "ngh"]}[x]
    first = strip_tone(rest)[:1]
    rule = "Trước i, e, ê viết %s" % {"c": "k", "k": "k", "g": "gh", "gh": "gh", "ng": "ngh", "ngh": "ngh"}[x]
    if first not in FRONT:
        rule = "Trước các âm khác (không phải i, e, ê) viết %s" % {"c": "c", "k": "c", "g": "g", "gh": "g", "ng": "ng", "ngh": "ng"}[x]
    ws = ["k", "gh", "ngh"] if first not in FRONT else ["c", "g", "ng"]
    return it("Điền chữ thích hợp vào chỗ trống: %s" % b("_" + rest), x, ws, "%s: %s. %s." % (w, x, rule))


# ------------------------------------------------------------ câu có đánh dấu
MARK = re.compile(r"\[([^\]|]+)\|([a-z]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, ask, stem="Tìm %s trong câu sau:<br>%s", fe="“%s” là %s."):
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    anss = [t for t, l in ch if l == lab]
    if len(anss) > 1:
        return None
    ans = anss[0]
    other = [t for t, l in ch if l != lab]
    pool = sorted({t for r in rows if r != s for t, l in chunks(r) if l and l != lab and t not in other and t != ans})
    o = R.sample(other, min(2, len(other)))
    if len(pool) < 3 - len(o):
        return None
    ws = o + R.sample(pool, 3 - len(o))
    if not ws:
        return None
    return it(stem % (ask[lab], strip(s)), ans, ws, fe % (ans, ask[lab]))


def mark_name(R, rows, labels, stem="Bộ phận được gạch chân trong câu sau là gì?<br>%s", extra=(), fe="“%s” là %s."):
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    done = [False]

    def sub(m):
        if not done[0] and m.group(1) == t and m.group(2) == l:
            done[0] = True
            return "<u>%s</u>" % m.group(1)
        return m.group(1)
    q = MARK.sub(sub, s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it(stem % q, labels[l], ws, fe % (t, labels[l]))


def gap(R, rows):
    """rows: [(câu có ___, đáp án, [sai], giải thích)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def sent_right(R, rows, stem="Câu nào viết đúng?"):
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    others = [x for j, (_, bb, _) in enumerate(rows) if j != i for x in bb]
    return item_cs(stem, good, R.sample(others, 3), e)


def sent_wrong(R, rows, stem="Câu nào viết sai?"):
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    a = R.choice(bad)
    others = [g for j, (g, _, _) in enumerate(rows) if j != i]
    return item_cs(stem, a, R.sample(others, 3), "Viết đúng: “%s” %s" % (good, e))


SW_INIT = [("tr", "ch"), ("ch", "tr"), ("s", "x"), ("x", "s"), ("gi", "d"), ("d", "gi"), ("r", "d"), ("d", "r"), ("gi", "r"), ("l", "n"), ("n", "l")]
SW_FIN = [("ng", "n"), ("n", "ng"), ("c", "t"), ("t", "c"), ("nh", "n"), ("ch", "t")]


def _swap_tone(syl):
    d = ud.normalize("NFD", syl)
    if "̉" in d:
        return ud.normalize("NFC", d.replace("̉", "̃"))
    if "̃" in d:
        return ud.normalize("NFC", d.replace("̃", "̉"))
    return None


def variants(word):
    syls = word.split(" ")
    out = set()
    per = []
    for i, s in enumerate(syls):
        cands = []
        for a, c in SW_INIT:
            if s.startswith(a) and not (a == "d" and s.startswith("đ")) and not (a == "n" and s.startswith(("ng", "nh"))) and not (a == "g" and s.startswith("gh")):
                if c == "gi" and strip_tone(s[len(a):]).startswith("i"):
                    continue
                cands.append(c + s[len(a):])
        for a, c in SW_FIN:
            if s.endswith(a) and len(s) > len(a) + 1 and not (a == "n" and s.endswith(("ng", "nh"))) and not (a == "c" and s.endswith("ch")):
                cands.append(s[:-len(a)] + c)
        t = _swap_tone(s)
        if t:
            cands.append(t)
        per.append([s] + cands)
    import itertools
    for combo in itertools.product(*per):
        out.add(" ".join(combo))
    out.discard(word)
    return sorted(out)


def spell(R, rows, stem="Từ nào viết đúng chính tả?"):
    """rows: [(từ đúng, ghi chú)]"""
    good, why = R.choice(rows)
    bad = variants(good)
    if len(bad) < 3:
        return None
    return it(stem, good, R.sample(bad, 3), "Viết đúng: %s%s." % (good, (" – " + why) if why else ""))


def spell_wrong(R, rows, stem="Từ nào viết sai chính tả?"):
    i = R.randrange(len(rows))
    good, why = rows[i]
    bad = variants(good)
    if not bad:
        return None
    a = R.choice(bad)
    others = [g for j, (g, _) in enumerate(rows) if j != i]
    return it(stem, a, R.sample(others, 3), "Viết đúng: %s%s." % (good, (" – " + why) if why else ""))


def luc_bat(R, rows):
    """rows: [(câu 6, câu 8)]：tiếng nào ở câu 8 vần với tiếng cuối câu 6 (tiếng thứ 6 của câu 8)"""
    a6, a8 = R.choice(rows)
    w6 = a6.rstrip(",.").split()
    w8 = a8.rstrip(",.!?").split()
    if len(w6) != 6 or len(w8) != 8:
        return None
    ans = w8[5].strip(",.")
    ws = pick4(R, ans, [w.strip(",.") for k, w in enumerate(w8) if k != 5])
    return it("Trong hai câu lục bát sau, tiếng nào ở câu tám vần với tiếng cuối câu sáu?<br>%s<br>%s" % (a6, a8), ans, ws,
              "Tiếng thứ sáu của câu tám (“%s”) vần với tiếng cuối câu sáu (“%s”)." % (ans, w6[-1].strip(",.")))
