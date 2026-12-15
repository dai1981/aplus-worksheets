"""英語漬け.com /kokugo/ の学年別ページの 100問（5 セット × 20）を、語を増やして作り直す。
同じセットの中で同じ問題が出ないように、セットどうしでもできるだけ重ならないようにする。
問題文・説明の形・ふりがなは元のページのものを使う（元の問題から型を取り出す）。

  python3 engine.py <kokugo フォルダ> <出力フォルダ> [ページ …]

語の書き方: {漢字|よみ} はふりがな（小学校のページだけ <ruby>、中学・高校は漢字だけ）。
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SCRIPT_RE = re.compile(r'(<script type="application/json" data-quiz-for="(s\d)">)(.*?)(</script>)', re.S)


def plain(s):
    return re.sub(r"<rt>.*?</rt>|<[^>]+>", "", s or "")


def R(s, ruby):
    """{漢字|よみ} → <ruby>漢字<rt>よみ</rt></ruby>（ruby=False なら 漢字）。すでに HTML のものはそのまま"""
    if ruby:
        return re.sub(r"\{([^|{}]+)\|([^|{}]+)\}", r"<ruby>\1<rt>\2</rt></ruby>", s)
    return re.sub(r"\{([^|{}]+)\|([^|{}]+)\}", r"\1", s)


def load(path):
    s = open(path, encoding="utf-8").read()
    sets = [json.loads(m.group(3)) for m in SCRIPT_RE.finditer(s)]
    return s, sets


def save(src, sets, out):
    i = [0]

    def rep(m):
        d = sets[i[0]]
        i[0] += 1
        return m.group(1) + "\n" + json.dumps(d, ensure_ascii=False, indent=1) + "\n" + m.group(4)
    s = SCRIPT_RE.sub(rep, src)
    assert i[0] == len(sets)
    s = re.sub(r'(<meta property="article:modified_time" content=")[^"]+(")', r"\g<1>2026-12-15\2", s)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(s)


def place(R_, ans, wrongs):
    """正解の位置をランダムに"""
    c = list(wrongs[:3])
    k = R_.randrange(4)
    c.insert(k, ans)
    assert len({plain(x) for x in c}) == 4, c
    return c, k


def split_q(q):
    """「…」の前後を取り出す（問題の型）"""
    i, j = q.index("「"), q.rindex("」")
    return q[:i], q[j + 1:]


def balance_sets(sets, seed):
    """各セットで正解の位置を A〜D に 5 問ずつ"""
    rnd = random.Random(seed)
    for st in sets:
        pos = [0, 1, 2, 3] * 5
        rnd.shuffle(pos)
        for it, k in zip(st["items"], pos):
            ans = it["c"][it["a"]]
            rest = [x for i, x in enumerate(it["c"]) if i != it["a"]]
            rest.insert(k, ans)
            it["c"], it["a"] = rest, k


def check(sets, page):
    for si, st in enumerate(sets):
        assert len(st["items"]) == 20, (page, si, len(st["items"]))
        keys = [plain(it["q"]) + "|" + plain(it["c"][it["a"]]) for it in st["items"]]
        assert len(set(keys)) == 20, (page, si, [k for k in keys if keys.count(k) > 1][:3])
        for it in st["items"]:
            assert len({plain(x) for x in it["c"]}) == 4, (page, it)
    allk = [plain(it["q"]) + "|" + plain(it["c"][it["a"]]) for st in sets for it in st["items"]]
    return len(allk) - len(set(allk))


# ---- ふりがなの自動付与（元のページの <ruby> から集めた辞書。読みが1つだけの語だけ） ----
_KAN = r"[一-鿿々〆ヶ]"
_DICT = None


def _dict():
    global _DICT
    if _DICT is None:
        d = json.load(open(os.path.join(HERE, "rubydict.json"), encoding="utf-8"))
        _DICT = {k: max(v, key=v.get) for k, v in d.items() if len(v) == 1}
    return _DICT


AUTO_LOG = []


def auto(s, ruby=True):
    """{漢字|よみ} はそのまま、ほかの漢字の並びは辞書で（全体が辞書に1つの読みで載っているときだけ）。
    読めない漢字があると止める"""
    if not ruby:
        return R(s, False)
    d = _dict()
    out, pos = [], 0
    for m in re.finditer(r"\{[^{}]+\}|" + _KAN + "+", s):
        out.append(s[pos:m.start()])
        t = m.group(0)
        if t.startswith("{"):
            out.append(R(t, True))
        else:
            assert t in d, ("no reading", t, s)
            AUTO_LOG.append((t, d[t], s[max(0, m.start() - 4):m.end() + 4]))
            out.append("<ruby>%s<rt>%s</rt></ruby>" % (t, d[t]))
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)
