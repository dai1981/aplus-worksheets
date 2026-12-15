"""英語漬け.com の受験社会（juken/data/*.json）の ruby に合わせて、漢字に読みをつける。
{漢字|よみ} はそのまま。ほかの漢字の並びは、data に出てくる ruby の区切りの組み合わせで読む"""
import collections, glob, json, re, functools
KAN = r"[一-龥々〆ヶ]"
_D = None
AMB = set()
WARN = []
MISS = []
EXTRA = {"栄": "さか", "統合": "とうごう", "運賃": "うんちん", "貨幣": "かへい", "宮中": "きゅうちゅう", "宇治": "うじ",
         "堺": "さかい", "犬": "いぬ", "仕": "つか", "巡礼者": "じゅんれいしゃ", "警備隊": "けいびたい", "投票用紙": "とうひょうようし",
         "余": "あま", "紹介": "しょうかい", "映画館": "えいがかん", "南高梅": "なんこううめ", "雇用": "こよう"}
def load(root):
    global _D
    c = collections.defaultdict(collections.Counter)
    for f in glob.glob(root + "/juken/data/*.json"):
        s = open(f, encoding="utf-8").read()
        for k, r in re.findall(r"<ruby>([^<]+)<rt>([^<]+)</rt></ruby>", s):
            c[k][r] += 1
    _D = {k: v.most_common(1)[0][0] for k, v in c.items()}
    _D.update(EXTRA)
    global AMB
    AMB = {k for k, v in c.items() if len(v) > 1 and v.most_common(2)[1][1] * 4 >= sum(v.values())}
    return _D
def seg(t):
    @functools.lru_cache(None)
    def best(i):
        if i == len(t):
            return ()
        out = None
        for j in range(len(t), i, -1):
            if t[i:j] in _D:
                rest = best(j)
                if rest is not None and (out is None or len(rest) + 1 < len(out)):
                    out = ((t[i:j], _D[t[i:j]]),) + rest
        return out
    return best(0)
def ruby(s):
    mix = sorted((k for k in _D if re.search("[^一-龥々〆ヶ]", k) and re.search(KAN, k)), key=len, reverse=True)
    hold = {}
    for k in mix:
        if k in s:
            t = "\x00%d\x00" % len(hold)
            hold[t] = "<ruby>%s<rt>%s</rt></ruby>" % (k, _D[k])
            s = s.replace(k, t)
    r = _ruby(s)
    for t, h in hold.items():
        r = r.replace(t, h)
    return r
def _ruby(s):
    out, pos = [], 0
    for m in re.finditer(r"\{([^{}|]+)\|([^{}]+)\}|" + KAN + "+", s):
        out.append(s[pos:m.start()])
        if m.group(1):
            out.append("<ruby>%s<rt>%s</rt></ruby>" % (m.group(1), m.group(2)))
        else:
            sg = seg(m.group(0))
            if sg is None:
                MISS.append((m.group(0), s))
                out.append(m.group(0)); pos = m.end(); continue
            out += ["<ruby>%s<rt>%s</rt></ruby>" % p for p in sg]
            WARN.extend((k, r, s) for k, r in sg if k in AMB)
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)
