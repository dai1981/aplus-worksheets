"""文の組み立て（主語・述語・文節・くわしくする ことば）のページを 例文を ふやして 作り直す。
新しい例文: 文節を | で 区切る ; 主語の番号 ; 修飾の組 i>j,…（番号は 0 から、述語は 最後の 文節）"""
import copy, random, re
from engine import plain, place, auto

PAGES = {
    "5nen/shushoku-01": """
{弟|おとうと}が|{庭|にわ}で|{花|はな}に|{水|みず}を|やる。;0;1>4,2>4,3>4
{冷|つめ}たい|{雨|あめ}が|{朝|あさ}から|{降|ふ}り{続|つづ}く。;1;0>1,2>3
{先生|せんせい}の|{声|こえ}は|とても|{明|あか}るい。;1;0>1,2>3
{大|おお}きな|{船|ふね}が|{港|みなと}に|{着|つ}いた。;1;0>1,2>3
{母|はは}は|{毎晩|まいばん}|{日記|にっき}を|{書|か}く。;0;1>3,2>3
{小|ちい}さな|{子|こ}どもが|{元気|げんき}に|{走|はし}る。;1;0>1,2>3
""",
}


def build(page, sets, data, seed):
    rnd = random.Random(seed)
    B = {}       # 文(plain) -> dict(parts, subj, mods)
    order = []

    def sent_of(q):
        return re.search("「(.*?)」", q).group(1)
    for it in sets[2]["items"]:
        s = sent_of(it["q"])
        parts = it["e"][:it["e"].rindex(" の ")].split("／")
        k = plain(s)
        if k not in B:
            B[k] = dict(s=s, parts=parts, subj=None, mods=[])
            order.append(k)
    for it in sets[0]["items"] + sets[1]["items"] + sets[3]["items"] + sets[4]["items"]:
        s = sent_of(it["q"])
        k = plain(s)
        if k not in B:
            parts = s.split(" ")
            B[k] = dict(s=s, parts=parts, subj=None, mods=[])
            order.append(k)
        b = B[k]
        pp = [plain(x) for x in b["parts"]]
        ans = plain(it["c"][it["a"]])
        if "主語" in plain(it["q"]):
            b["subj"] = pp.index(ans)
        m = re.search("「[^「」]*」[　 ]*の中で、「(.*?)」が", plain(it["q"]))
        if m:
            pair = (pp.index(m.group(1)), pp.index(ans))
            if pair not in b["mods"]:
                b["mods"].append(pair)
    for line in data.strip().splitlines():
        ps, sj, md = line.split(";")
        parts = [auto(x, True) for x in re.split(r"\|(?![^{]*\})", ps)]
        s = " ".join(parts)
        k = plain(s)
        assert k not in B
        B[k] = dict(s=s, parts=parts, subj=int(sj), mods=[tuple(map(int, x.split(">"))) for x in md.split(",")])
        order.append(k)
    # 型
    it = [st["items"][0] for st in sets]
    tq = [("「{S}」" + x["q"][x["q"].index("」") + 1:]) for x in it]
    q3 = re.sub("で、「.*?」が", "で、「{M}」が", tq[3])
    e0 = re.sub("「.*?」が「.*?」の", "「{A}」が「{P}」の", it[0]["e"])
    e1 = it[1]["e"]
    e2 = re.sub(r"\d+つ", "{N}つ", it[2]["e"][it[2]["e"].rindex(" の "):])
    e3 = re.sub("「.*?」は「.*?」を", "「{M}」は「{T}」を", it[3]["e"])
    allparts = [p for k in order for p in B[k]["parts"]]

    def mk(q, ans, wr, e):
        c, k = place(rnd, ans, wr)
        return {"q": q, "c": c, "a": k, "e": e}

    def fill(b, ans, skip=()):
        own = [p for i, p in enumerate(b["parts"]) if i not in skip and plain(p) != plain(ans)]
        rnd.shuffle(own)
        wr = own[:3]
        oth = allparts[:]
        rnd.shuffle(oth)
        for p in oth:
            if len(wr) >= 3:
                break
            if plain(p) not in {plain(x) for x in wr + [ans]}:
                wr.append(p)
        return wr

    def s0(k):
        b = B[k]
        a, p = b["parts"][b["subj"]], b["parts"][-1]
        return mk(tq[0].replace("{S}", b["s"]), a, fill(b, a), e0.replace("{A}", a).replace("{P}", p))

    def s1(k):
        b = B[k]
        p = b["parts"][-1]
        return mk(tq[1].replace("{S}", b["s"]), p, fill(b, p), e1)

    def s2(k):
        b = B[k]
        n = len(b["parts"])
        wr = [x for x in (n - 1, n + 1, n + 2, n - 2, n + 3) if x >= 2][:3]
        return mk(tq[2].replace("{S}", b["s"]), "%dつ" % n, ["%dつ" % x for x in wr],
                  "／".join(b["parts"]) + e2.replace("{N}", str(n)))

    def s3(k, pair):
        b = B[k]
        m, t = b["parts"][pair[0]], b["parts"][pair[1]]
        return mk(q3.replace("{S}", b["s"]).replace("{M}", m), t, fill(b, t, skip=(pair[0],)),
                  e3.replace("{M}", m).replace("{T}", t))

    subj = [k for k in order if B[k]["subj"] is not None]
    rnd.shuffle(subj)
    al = order[:]
    rnd.shuffle(al)
    pairs1 = [(k, B[k]["mods"][0]) for k in al if B[k]["mods"]]
    pairs2 = [(k, m) for k in al for m in B[k]["mods"][1:]]
    rnd.shuffle(pairs2)
    assert len(subj) >= 20 and len(al) >= 20 and len(pairs1) >= 20 and len(pairs1) + len(pairs2) >= 40, \
        (len(subj), len(al), len(pairs1), len(pairs2))
    S = [[s0(k) for k in subj[:20]], [s1(k) for k in al[:20]], [s2(k) for k in al[-20:]],
         [s3(k, m) for k, m in pairs1[:20]], [s3(k, m) for k, m in (pairs2 + pairs1[20:])[:20]]]
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets


def matome(sets, seed):
    """まとめ（最後のセット）を、同じ問題が 出ないように ①〜④から 足して 20 問に"""
    rnd = random.Random(seed)
    last = sets[-1]["items"]
    key = lambda x: plain(x["q"]) + "|" + plain(x["c"][x["a"]])
    out, seen = [], set()
    for x in last:
        if key(x) not in seen:
            seen.add(key(x))
            out.append(x)
    pools = [st["items"][:] for st in sets[:-1]]
    for p in pools:
        rnd.shuffle(p)
    i = 0
    while len(out) < 20:
        p = pools[i % len(pools)]
        i += 1
        while p:
            x = p.pop()
            if key(x) not in seen:
                seen.add(key(x))
                out.append(copy.deepcopy(x))
                break
        assert i < 1000
    rnd.shuffle(out)
    sets[-1]["items"] = out
    return sets
