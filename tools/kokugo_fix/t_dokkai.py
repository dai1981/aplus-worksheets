"""読解のページ（5 セット：①指示語 ②つなぎことば ③つなぎことばの わけ ④いちばん 言いたい こと ⑤本文に 書いて あること）。
本文を 20 にふやし、各セットで 20 の本文を 1 問ずつ出す。"""
import random, re
from engine import R, plain, place, auto

KEY = [("おしはかる", "推量"), ("反対", "逆接"), ("結果", "順接"), ("理由をのべる", "理由"), ("理由を のべる", "理由"),
       ("例を", "例示"), ("言いかえる", "言換"), ("条件", "補足")]

REASON = {
    "推量": "はっきり わからない ことを おしはかるから",
    "逆接": "{前|まえ}と {反対|はんたい}の ことが {後|うし}ろに {来|く}るから",
    "順接": "{前|まえ}が {理由|りゆう}で、{後|うし}ろが その {結果|けっか}だから",
    "理由": "{後|うし}ろに {理由|りゆう}を {言|い}うから",
    "例示": "{後|うし}ろに {例|れい}を あげるから",
    "言換": "{前|まえ}を まとめて {言|い}いかえるから",
    "補足": "{後|うし}ろに {条件|じょうけん}や {例外|れいがい}を つけ{加|くわ}えるから",
}
EXPL = {
    "推量": "はっきり わからない ことを おしはかる ときに {使|つか}う ことば。",
    "逆接": "{前|まえ}と {反対|はんたい}の ことを つづける ときに {使|つか}う ことば。",
    "順接": "{前|まえ}の ことを {理由|りゆう}に して {結果|けっか}を つづける ときに {使|つか}う ことば。",
    "理由": "{後|うし}ろに {理由|りゆう}を のべる ときに {使|つか}う ことば。",
    "例示": "{後|うし}ろに {例|れい}を あげる ときに {使|つか}う ことば。",
    "言換": "{前|まえ}を まとめて {言|い}いかえる ときに {使|つか}う ことば。",
    "補足": "{後|うし}ろに {条件|じょうけん}や {例外|れいがい}を つけ{加|くわ}える ときに {使|つか}う ことば。",
}
CTYPE = {"たぶん": "推量", "しかし": "逆接", "だが": "逆接", "ところが": "逆接", "そのかわり": "逆接", "むしろ": "逆接",
         "だから": "順接", "そのため": "順接", "そこで": "順接", "そのおかげで": "順接", "したがって": "順接",
         "なぜなら": "理由", "たとえば": "例示", "つまり": "言換", "ただし": "補足"}


def ctype_of(e):
    p = plain(e)
    for k, t in KEY:
        if k in p:
            return t
    raise ValueError(p)


def parse_original(sets):
    n = len({it["q"] for it in sets[0]["items"]})
    out = []
    for i in range(n):
        a = [sets[k]["items"][i] for k in range(5)]
        l0, l1 = a[1]["q"].split("\n")
        body = l1 and l0[l0.index("】") + 1:]
        conj = a[1]["c"][a[1]["a"]]
        full = a[0]["q"].split("\n")[0]
        full = full[full.index("】") + 1:]
        m0 = re.match(r"(.*?)「(.*?)」(.*?)「(.*)」(.*)$", a[0]["e"], re.S)
        m4 = re.match(r"(.*?)「(.*)」(.*)$", a[4]["e"], re.S)
        out.append(dict(full=full, blank=body, shiji=re.search("「(.*?)」", a[0]["q"].split("\n")[1]).group(1),
                        ref=a[0]["c"][a[0]["a"]], ante=m0.group(4), conj=conj, ctype=ctype_of(a[1]["e"]),
                        main=a[3]["c"][a[3]["a"]], true=a[4]["c"][a[4]["a"]], src=m4.group(2)))
    return out


def build(page, sets, new, ruby, seed):
    rnd = random.Random(seed)
    sp = " " if ruby else ""
    cv = (lambda s: auto(s, True)) if ruby else (lambda s: R(s, False))
    E = parse_original(sets)
    for d in new:
        s1, s2, s3 = cv(d["s1"]), cv(d["s2"]), cv(d["s3"])
        c = d["c"]
        full = s1 + s2 + c + "、" + s3
        blank = s1 + s2 + "□、" + s3
        src = [s1, s2, c + "、" + s3][d["src"] - 1]
        E.append(dict(full=full, blank=blank, shiji=cv(d["sh"]), ref=cv(d["ref"]), ante=s1, conj=c, ctype=CTYPE[c],
                      main=cv(d["main"]), true=cv(d["true"]), src=src))
    assert len(E) == 20, (page, len(E))
    for k in ("ref", "main", "true", "full"):
        assert len({plain(e[k]) for e in E}) == 20, (page, k)

    # 型
    it = [st["items"][0] for st in sets]
    pre = it[0]["q"][:it[0]["q"].index("】") + 1]
    l0 = re.sub("「.*?」", "「{S}」", it[0]["q"].split("\n")[1], count=1)
    l1 = it[1]["q"].split("\n")[1]
    l2 = re.sub("「.*?」", "「{C}」", it[2]["q"].split("\n")[1], count=1)
    l3 = it[3]["q"].split("\n")[1]
    l4 = it[4]["q"].split("\n")[1]
    m0 = re.match(r"(.*?)「(.*?)」(.*?)「(.*)」(.*)$", it[0]["e"], re.S)
    e0 = m0.group(1) + "「{S}」" + m0.group(3) + "「{T}」" + m0.group(5)
    e3 = it[3]["e"]
    m4 = re.match(r"(.*?)「(.*)」(.*)$", it[4]["e"], re.S)
    e4 = m4.group(1) + "「{T}」" + m4.group(3)
    head1 = it[1]["e"][:it[1]["e"].index("」") + 1]
    j = "、" if ruby else "、"

    def fix(s):
        return s if ruby else s.replace(" ", "")
    reason = {t: fix(cv(v)) for t, v in REASON.items()}
    expl = {t: fix(cv(v)) for t, v in EXPL.items()}
    # 元の文言があれば そちらを使う
    for st in sets:
        pass
    types = sorted({e["ctype"] for e in E} | {"逆接", "順接", "例示", "言換"})
    pool = {}
    for c, t in CTYPE.items():
        pool.setdefault(t, []).append(c)

    def others(i, key):
        cand = [E[j2][key] for j2 in range(20) if j2 != i]
        rnd.shuffle(cand)
        out = []
        for x in cand:
            if plain(x) not in {plain(y) for y in out}:
                out.append(x)
        return out[:3]

    def item(q, ans, wr, e):
        c, k = place(rnd, ans, wr)
        return {"q": q, "c": c, "a": k, "e": e}

    S = [[], [], [], [], []]
    for i, e in enumerate(E):
        S[0].append(item(pre + e["full"] + "\n" + l0.replace("{S}", e["shiji"]), e["ref"], others(i, "ref"),
                         e0.replace("{S}", e["shiji"]).replace("{T}", e["ante"])))
        wc = [c for t in types if t != e["ctype"] for c in pool[t] if c != e["conj"]]
        rnd.shuffle(wc)
        ex = "「%s」は、%s" % (e["conj"], expl[e["ctype"]])
        S[1].append(item(pre + e["blank"] + "\n" + l1, e["conj"], wc[:3], ex))
        wr = [reason[t] for t in types if t != e["ctype"]]
        rnd.shuffle(wr)
        S[2].append(item(pre + e["blank"] + "\n" + l2.replace("{C}", e["conj"]), reason[e["ctype"]], wr[:3], ex))
        S[3].append(item(pre + e["full"] + "\n" + l3, e["main"], others(i, "main"), e3))
        S[4].append(item(pre + e["full"] + "\n" + l4, e["true"], others(i, "true"), e4.replace("{T}", e["src"])))
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets
