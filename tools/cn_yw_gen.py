# -*- coding: utf-8 -*-
"""语文の問題関数（fn(R, …) → item）。拼音は pypinyin、笔画は strokes、部首は cnradical（よく使う部首だけ）。"""
import re
from pypinyin import pinyin, lazy_pinyin, Style
import strokes as _st
from cnradical import Radical, RunOption
from cn_sci import it

_RAD = Radical(RunOption.Radical)
# よく使う部首（偏旁の形）と画数。これ以外の部首の字は部首の問題に使わない
RADS = {"扌": 3, "艹": 3, "辶": 3, "钅": 5, "礻": 4, "衤": 5, "灬": 4, "犭": 3, "冫": 2, "阝": 2, "饣": 3, "纟": 3, "讠": 2,
        "亻": 2, "氵": 3, "忄": 3, "宀": 3, "穴": 5, "疒": 5, "彳": 3, "刂": 2, "攵": 4, "广": 3, "厂": 2, "尸": 3, "王": 4,
        "车": 4, "贝": 4, "页": 6, "走": 7, "足": 7, "目": 5, "石": 5, "日": 4, "月": 4, "田": 5, "禾": 5, "米": 6, "⺮": 6,
        "虫": 6, "鸟": 5, "马": 3, "雨": 8, "口": 3, "木": 4, "火": 4, "土": 3, "心": 4, "女": 3, "子": 3, "山": 3, "巾": 3, "门": 3}
RAD_NAME = {"扌": "提手旁", "艹": "草字头", "辶": "走之", "钅": "金字旁", "礻": "示字旁", "衤": "衣字旁", "灬": "四点底", "犭": "反犬旁",
            "冫": "两点水", "阝": "双耳旁", "饣": "食字旁", "纟": "绞丝旁", "讠": "言字旁", "亻": "单人旁", "氵": "三点水", "忄": "竖心旁",
            "宀": "宝盖", "穴": "穴宝盖", "疒": "病字旁", "彳": "双人旁", "刂": "立刀旁", "攵": "反文旁", "广": "广字旁", "厂": "厂字旁",
            "尸": "尸字头", "王": "王字旁", "车": "车字旁", "贝": "贝字旁", "页": "页字旁", "走": "走字旁", "足": "足字旁", "目": "目字旁",
            "石": "石字旁", "日": "日字旁", "月": "月字旁", "田": "田字旁", "禾": "禾木旁", "米": "米字旁", "⺮": "竹字头", "虫": "虫字旁",
            "鸟": "鸟字旁", "马": "马字旁", "雨": "雨字头", "口": "口字旁", "木": "木字旁", "火": "火字旁", "土": "提土旁", "心": "心字底",
            "女": "女字旁", "子": "子字旁", "山": "山字旁", "巾": "巾字旁", "门": "门字框"}
_FIX = {"竹": "⺮"}


def radical(c):
    r = _RAD.trans_ch(c)
    r = _FIX.get(r, r)
    return r if r in RADS and r != c else None


def strokes(c):
    return _st.strokes(c)


def heteronym(c):
    return len(set(pinyin(c, style=Style.TONE, heteronym=True)[0])) > 1


def py(w):
    """拼音（声调つき、音節は空白区切り）"""
    return " ".join(lazy_pinyin(w, style=Style.TONE))


TONES = {"a": "āáǎà", "o": "ōóǒò", "e": "ēéěè", "i": "īíǐì", "u": "ūúǔù", "ü": "ǖǘǚǜ"}
_BASE = {ch: (v, i + 1) for v, s in TONES.items() for i, ch in enumerate(s)}


def tone_of(s):
    for ch in s:
        if ch in _BASE:
            return _BASE[ch][1]
    return 0


def retone(s, t):
    out = []
    for ch in s:
        if ch in _BASE:
            v = _BASE[ch][0]
            out.append(v if t == 0 else TONES[v][t - 1])
        else:
            out.append(ch)
    return "".join(out)


SWAP = [("zh", "z"), ("ch", "c"), ("sh", "s"), ("n", "l"), ("f", "h")]


def mark(plain, t):
    """声調符号を付ける（a・e が先、ou は o、それ以外は最後の母音）"""
    if not t:
        return plain
    if "a" in plain:
        k = plain.index("a")
    elif "e" in plain:
        k = plain.index("e")
    elif "ou" in plain:
        k = plain.index("o")
    else:
        k = max(i for i, ch in enumerate(plain) if ch in "iouü")
    return plain[:k] + TONES[plain[k]][t - 1] + plain[k + 1:]


def near(s, R):
    """まちがえやすい読み：声調ちがい・平舌と巻舌・n と l・f と h・前鼻と後鼻"""
    t = tone_of(s)
    plain = retone(s, 0)
    alts = set()
    for a, b in (("zh", "z"), ("ch", "c"), ("sh", "s")):
        if plain.startswith(a):
            alts.add(b + plain[2:])
        elif plain.startswith(b):
            alts.add(a + plain[1:])
    for a, b in (("n", "l"), ("l", "n"), ("f", "h"), ("h", "f")):
        if plain.startswith(a) and not plain.startswith("ng"):
            alts.add(b + plain[1:])
    for a in ("in", "en", "an"):
        if plain.endswith(a + "g"):
            alts.add(plain[:-1])
        elif plain.endswith(a) and not plain.endswith("u" + a) or plain in ("an", "en", "in"):
            if plain.endswith(a):
                alts.add(plain + "g")
    out = [mark(x, t) for x in sorted(alts)]
    R.shuffle(out)
    tn = [retone(s, x) for x in (1, 2, 3, 4) if x != t]
    R.shuffle(tn)
    res = []
    for x in out[:2] + tn + out[2:]:     # 声調ちがいと音ちがいをまぜる
        if x != s and x not in res:
            res.append(x)
    return res


def _3(a, pool, R):
    w = [x for x in pool if x != a]
    w = sorted(set(w))
    if len(w) < 3:
        return None
    return R.sample(w, 3)


# ------------------------------------------------------------ 拼音
def py_char(R, chars):
    c = R.choice([x for x in chars if not heteronym(x)])
    a = py(c)
    w = near(a, R)[:3]
    if len(w) < 3:
        return None
    return it("“%s”的读音是哪一个？" % c, a, w, "“%s”读 %s。" % (c, a))


def py_word(R, words):
    w0 = R.choice(words)
    a = py(w0)
    syl = a.split(" ")
    ws = set()
    for _ in range(30):
        i = R.randrange(len(syl))
        n = near(syl[i], R)
        if n:
            s2 = syl[:]
            s2[i] = n[0]
            ws.add(" ".join(s2))
        if len(ws) >= 3:
            break
    if len(ws) < 3:
        return None
    return it("“%s”的拼音是哪一个？" % w0, a, R.sample(sorted(ws), 3), "“%s”的拼音是 %s。" % (w0, a))


def char_of_py(R, chars):
    ok = [x for x in chars if not heteronym(x)]
    c = R.choice(ok)
    a = py(c)
    w = [x for x in ok if py(x) != a and retone(py(x), 0) != retone(a, 0)]
    w = _3(c, w, R)
    if not w:
        return None
    return it("拼音 %s 写成汉字是哪一个？" % a, c, w, "%s 是“%s”的读音。" % (a, c))


def tone_q(R, chars):
    c = R.choice([x for x in chars if not heteronym(x) and tone_of(py(x))])
    t = tone_of(py(c))
    names = {1: "第一声", 2: "第二声", 3: "第三声", 4: "第四声"}
    return it("“%s”（%s）读第几声？" % (c, py(c)), names[t], [names[x] for x in names if x != t], "%s 的声调符号是“%s”，读%s。" % (py(c), "ˉˊˇˋ"[t - 1], names[t]))


def initial_q(R, chars):
    ok = [x for x in chars if not heteronym(x) and pinyin(x, style=Style.INITIALS, strict=False)[0][0]]
    c = R.choice(ok)
    a = pinyin(c, style=Style.INITIALS, strict=False)[0][0]
    pool = ["b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x", "zh", "ch", "sh", "r", "z", "c", "s", "y", "w"]
    pre = [b for x, y in SWAP for b in ((y,) if x == a else (x,) if y == a else ()) if b in pool]
    w = pre + R.sample([x for x in pool if x != a and x not in pre], 3)
    return it("“%s”（%s）的声母是哪一个？" % (c, py(c)), a, w[:3], "%s 的声母是 %s。" % (py(c), a))


# ------------------------------------------------------------ 笔画・部首・查字典
def stroke_q(R, chars):
    c = R.choice(chars)
    n = strokes(c)
    w = [x for x in (n - 2, n - 1, n + 1, n + 2) if x > 0]
    R.shuffle(w)
    return it("“%s”一共有几画？" % c, "%d画" % n, ["%d画" % x for x in w[:3]], "“%s”一共有%d画。" % (c, n))


def radical_q(R, chars):
    ok = [x for x in chars if radical(x)]
    c = R.choice(ok)
    r = radical(c)
    w = _3(r, [radical(x) for x in ok], R)
    if not w:
        return None
    return it("“%s”的部首是哪一个？" % c, r, w, "“%s”的部首是“%s”（%s）。" % (c, r, RAD_NAME[r]))


NAMEABLE = set("扌艹辶钅礻衤灬犭冫饣纟讠亻氵忄宀穴疒彳刂攵广厂尸⺮雨门走")   # 位置が一つに決まる偏旁だけ名前を問う


def radical_name_q(R, chars):
    ok = [x for x in chars if radical(x) in NAMEABLE]
    c = R.choice(ok)
    r = radical(c)
    w = _3(RAD_NAME[r], [RAD_NAME[radical(x)] for x in ok], R)
    if not w:
        return None
    return it("“%s”的偏旁叫什么？" % c, RAD_NAME[r], w, "“%s”的偏旁是“%s”，叫%s。" % (c, r, RAD_NAME[r]))


def same_radical_q(R, chars):
    ok = [x for x in chars if radical(x)]
    by = {}
    for x in ok:
        by.setdefault(radical(x), []).append(x)
    rs = [r for r in by if len(by[r]) >= 2]
    r = R.choice(rs)
    a, b = R.sample(by[r], 2)
    w = [x for x in ok if radical(x) != r]
    if len(w) < 3:
        return None
    return it("下面哪个字和“%s”的部首相同？" % a, b, R.sample(w, 3), "“%s”和“%s”的部首都是“%s”。" % (a, b, r))


def yinxu_q(R, chars):
    c = R.choice([x for x in chars if not heteronym(x)])
    a = lazy_pinyin(c, style=Style.NORMAL)[0][0].upper()
    abc = "ABCDEFGHJKLMNOPQRSTWXYZ"
    i = abc.index(a)
    w = [abc[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(abc)]
    R.shuffle(w)
    return it("用音序查字法查“%s”（%s），应先查哪个大写字母？" % (c, py(c)), a, w[:3], "“%s”的音节是 %s，第一个字母是 %s，所以先查大写字母 %s。" % (c, py(c), a.lower(), a))


def bushou_q(R, chars):
    ok = [x for x in chars if radical(x) and strokes(x) - RADS[radical(x)] > 0]
    c = R.choice(ok)
    r = radical(c)
    n = strokes(c) - RADS[r]
    w = [x for x in (n - 2, n - 1, n + 1, n + 2, strokes(c)) if x >= 0 and x != n]
    w = sorted(set(w))
    R.shuffle(w)
    return it("用部首查字法查“%s”，先查部首“%s”，再查几画？" % (c, r), "%d画" % n, ["%d画" % x for x in w[:3]],
              "“%s”共%d画，部首“%s”%d画，%d－%d＝%d，再查%d画。" % (c, strokes(c), r, RADS[r], strokes(c), RADS[r], n, n))


# ------------------------------------------------------------ 词语
def fill_word(R, rows, stem, e):
    """rows: [(带___的句子, 答案, [错误])]"""
    s, a, w = R.choice(rows)
    return it(stem + s.replace("___", "（　）"), a, R.sample(w, 3) if len(w) > 3 else w, e.format(a=a, s=s.replace("___", a)))


def measure_q(R, rows):
    """rows: [(名词, 量词, {也可以的量词})]"""
    n, m, also = R.choice(rows)
    pool = sorted({x[1] for x in rows} - {m} - set(also))
    return it("一（　）%s，括号里填哪个量词最合适？" % n, m, R.sample(pool, 3), "我们说“一%s%s”。" % (m, n))
