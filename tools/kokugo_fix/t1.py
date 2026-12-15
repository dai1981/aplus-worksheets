"""類義語・対義語のページ（5 セット：①語→語 ②逆 ③組み合わせ ④まちがいさがし ⑤まとめ）"""
import random, re
from engine import R, plain, place, split_q

SEP = " ― "


def entries_from(sets):
    out = []
    for it in sets[0]["items"]:
        w = re.search("「(.*?)」", it["q"]).group(1)
        a = it["c"][it["a"]]
        if all(plain(w) != plain(x[0]) for x in out):
            out.append([w, a])
    return out


def build(page, sets, new, ruby, groups, seed):
    R_ = random.Random(seed)
    E = entries_from(sets)
    known = {plain(a) for a, b in E} | {plain(b) for a, b in E}
    for line in new:
        a, b = line.split("=")
        a, b = R(a.strip(), ruby), R(b.strip(), ruby)
        assert plain(a) not in known and plain(b) not in known, (page, line)
        known |= {plain(a), plain(b)}
        E.append([a, b])
    assert len(E) >= 30, (page, len(E))
    E = E[:30]
    grp = {}
    for i, (a, b) in enumerate(E):
        g = groups.get(plain(a)) or groups.get(plain(b)) or "e%d" % i
        grp[i] = g

    # 型（元の問題から）
    o0 = sets[0]["items"][0]
    pre0, suf0 = split_q(o0["q"])
    wa = re.search("「(.*?)」", o0["q"]).group(1)
    wb = o0["c"][o0["a"]]
    e0 = o0["e"].replace(wa, "{A}").replace(wb, "{B}")
    if "{A}" not in e0:                       # 説明は「a ⇔ b」の順なので、逆のときもある
        e0 = o0["e"].replace(wb, "{A}").replace(wa, "{B}")
    o2 = sets[2]["items"][0]
    q2 = o2["q"]
    pa, pb = o2["c"][o2["a"]].split(SEP)
    e2 = o2["e"].replace(pa, "{A}").replace(pb, "{B}")
    o3 = sets[3]["items"][0]
    q3 = o3["q"]
    left = o3["c"][o3["a"]].split(SEP)[0]
    rb = next(b for a, b in E if plain(a) == plain(left))
    e3 = o3["e"].replace(left, "{A}").replace(rb, "{B}")
    for t in (e0, e2, e3):
        assert "{A}" in t and "{B}" in t, (page, t)

    words = [(i, 0, a) for i, (a, b) in enumerate(E)] + [(i, 1, b) for i, (a, b) in enumerate(E)]

    def one(i, rev):
        a, b = E[i]
        w, ans = (b, a) if rev else (a, b)
        pool = [x for j, s, x in words if grp[j] != grp[i]]
        c, k = place(R_, ans, R_.sample(pool, 3))
        return {"q": pre0 + "「" + w + "」" + suf0, "c": c, "a": k, "e": e0.replace("{A}", a).replace("{B}", b)}

    def wrong_pair():
        while True:
            x, y = R_.sample(range(30), 2)
            if grp[x] != grp[y]:
                return E[x][0] + SEP + E[y][1] if R_.random() < .5 else E[x][1] + SEP + E[y][0]

    def combo(i):
        a, b = E[i]
        good = a + SEP + b
        bad = []
        while len(bad) < 3:
            w = wrong_pair()
            if w not in bad:
                bad.append(w)
        c, k = place(R_, good, bad)
        return {"q": q2, "c": c, "a": k, "e": e2.replace("{A}", a).replace("{B}", b)}

    def mistake(i):
        a, b = E[i]
        z = R_.choice([E[j][1] for j in range(30) if grp[j] != grp[i]])
        bad = a + SEP + z
        others = R_.sample([j for j in range(30) if j != i], 3)
        c, k = place(R_, bad, [E[j][0] + SEP + E[j][1] for j in others])
        return {"q": q3, "c": c, "a": k, "e": e3.replace("{A}", a).replace("{B}", b)}

    idx = list(range(30))
    s0 = [one(i, False) for i in idx[0:20]]
    s1 = [one(i, True) for i in idx[10:30]]
    s2 = [combo(i) for i in idx[0:20]]
    s3 = [mistake(i) for i in idx[10:30]]
    s4 = [one(i, False) for i in idx[20:30]] + [one(i, True) for i in idx[0:10]]
    R_.shuffle(s4)
    for st, items in zip(sets, (s0, s1, s2, s3, s4)):
        st["items"] = items
    return sets
