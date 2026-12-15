"""慣用句・ことわざ・四字熟語のページ（①意味をえらぶ ②語をえらぶ ③□うめ（前） ④□うめ（後ろ） ⑤まとめ）"""
import random, re
from engine import R, plain, place, split_q


def split_top(t):
    """{漢字|よみ} の中の | では切らない"""
    out, cur, depth = [], "", 0
    for ch in t:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if ch == "|" and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    return out + [cur]


def inner(q):
    return q[q.index("「") + 1:q.rindex("」")]


def build(page, sets, new, ruby, groups, seed, splits=None):
    R_ = random.Random(seed)
    E = []          # dict(p, m, b1=(p1, rest), b2=(lead, p2))
    for it in sets[0]["items"]:
        p = inner(it["q"])
        if all(plain(p) != plain(x["p"]) for x in E):
            E.append(dict(p=p, m=it["c"][it["a"]], b1=None, b2=None))
    byp = {plain(x["p"]): x for x in E}
    for it in sets[2]["items"]:
        t = inner(it["q"]); rest = t.split("□", 1)[1]; ans = it["c"][it["a"]]
        x = byp.get(plain(ans + rest))
        if x:
            x["b1"] = (ans, rest)
    for it in sets[3]["items"]:
        t = inner(it["q"]); lead = t.split("□", 1)[0]; ans = it["c"][it["a"]]
        x = byp.get(plain(lead + ans))
        if x:
            x["b2"] = (lead, ans)
    for x in E:                                  # 元のページに□うめがない語の区切り
        sp = (splits or {}).get(plain(x["p"]))
        if sp:
            p1, mid, p2 = [R(s, ruby) for s in split_top(sp)]
            assert plain(p1 + mid + p2) == plain(x["p"]), (page, sp)
            x["b1"], x["b2"] = (p1, mid + p2), (p1 + mid, p2)
    known = set(byp)
    for line in new:
        ph, m = line.split("=", 1)
        ph = ph.strip()
        parts = split_top(ph)
        p = R("".join(parts), ruby)
        assert plain(p) not in known, (page, line)
        known.add(plain(p))
        x = dict(p=p, m=R(m.strip(), ruby), b1=None, b2=None)
        if len(parts) == 3:
            p1, mid, p2 = [R(s, ruby) for s in parts]
            x["b1"], x["b2"] = (p1, mid + p2), (p1 + mid, p2)
        E.append(x)
    assert len(E) >= 30, (page, len(E))
    E = E[:30]
    for i, x in enumerate(E):
        x["g"] = groups.get(plain(x["p"]), "e%d" % i)
    S = [x for x in E if x["b1"]]
    assert len(S) >= 20, (page, "splittable", len(S), [plain(x["p"]) for x in E if not x["b1"]])
    phrases = {plain(x["p"]) for x in E}

    o = sets[0]["items"][0]; pre0, suf0 = split_q(o["q"])
    po, mo = inner(o["q"]), o["c"][o["a"]]
    et = o["e"].replace(po, "{P}").replace(mo, "{M}")
    assert "{P}" in et and "{M}" in et, (page, et)
    pre1, suf1 = split_q(sets[1]["items"][0]["q"])
    pre2, suf2 = split_q(sets[2]["items"][0]["q"])
    pre3, suf3 = split_q(sets[3]["items"][0]["q"])
    E_ = lambda x: et.replace("{P}", x["p"]).replace("{M}", x["m"])

    def meaning(x):
        c, k = place(R_, x["m"], R_.sample([y["m"] for y in E if y["g"] != x["g"]], 3))
        return {"q": pre0 + "「" + x["p"] + "」" + suf0, "c": c, "a": k, "e": E_(x)}

    def phrase(x):
        c, k = place(R_, x["p"], R_.sample([y["p"] for y in E if y["g"] != x["g"]], 3))
        return {"q": pre1 + "「" + x["m"] + "」" + suf1, "c": c, "a": k, "e": E_(x)}

    def blank(x, which):
        if which == 1:
            ans, rest = x["b1"]
            pool = [y["b1"][0] for y in S if y is not x and plain(y["b1"][0] + rest) not in phrases]
            q = pre2 + "「□" + rest + "」" + suf2
        else:
            lead, ans = x["b2"]
            pool = [y["b2"][1] for y in S if y is not x and plain(lead + y["b2"][1]) not in phrases]
            q = pre3 + "「" + lead + "□」" + suf3
        seen, uniq = {plain(ans)}, []
        for v in pool:
            if plain(v) not in seen:
                seen.add(plain(v)); uniq.append(v)
        c, k = place(R_, ans, R_.sample(uniq, 3))
        return {"q": q, "c": c, "a": k, "e": E_(x)}

    s0 = [meaning(x) for x in E[0:20]]
    s1 = [phrase(x) for x in E[10:30]]
    s2 = [blank(x, 1) for x in S[0:20]]
    s3 = [blank(x, 2) for x in S[-20:]]
    s4 = [meaning(x) for x in E[20:30]] + [phrase(x) for x in E[0:10]]
    R_.shuffle(s4)
    for st, items in zip(sets, (s0, s1, s2, s3, s4)):
        st["items"] = items
    return sets
