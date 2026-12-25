# -*- coding: utf-8 -*-
"""KS3 English helpers: build a 100-question unit from labelled examples (classification) or from a fill-the-gap bank."""
import re
from uk_eng import item, lesson, q, cap


def show(t, quote=True):
    t = t.replace("[", "<u>").replace("]", "</u>")
    return q(t) if quote else t


def _an(t):
    t = re.sub(r"\b(uses?|example of) (<b>(?:rhetorical question|aside|soliloquy|prologue|monologue|stage direction|simile|cliffhanger|flashback|dual narrative|cyclical structure)</b>)", r"\1 a \2", t)
    t = re.sub(r"\b([Aa]) (<b>[-aeiouAEIOU])", lambda m: m.group(1) + "n " + m.group(2), t)
    return re.sub(r"\b[Aa]n (<b>evidence)", r"\1", t)


def cls_sets(U, EX, DEFS, Q, quote=True):
    """EX: [(text, label)]; DEFS: {label: definition}; Q: dict of question texts:
    id ("Which technique is used?"), find ("Which sentence uses {L}?"), odd ("Which one does NOT use {L}?"),
    def ("Which term means: {D}?"), mean ("What is {L}?")."""
    R = U.R
    if Q.get("plain"):
        EX = [(t.replace("[", "").replace("]", ""), l) for t, l in EX]
    labels = sorted({l for t, l in EX})
    assert set(labels) <= set(DEFS), set(labels) - set(DEFS)
    by = {l: [t for t, ll in EX if ll == l] for l in labels}

    def expl(l):
        if "expl" in Q:
            return Q["expl"].replace("{L}", l).replace("{D}", DEFS[l])
        return "<b>%s</b>: %s" % (cap(l), DEFS[l])

    def m_id():
        t, l = R.choice(EX)
        return item("%s<br>%s" % (Q["id"], show(t, quote)), l, R.sample([x for x in labels if x != l], 3), expl(l))

    def m_find():
        t, l = R.choice(EX)
        o = [R.choice(by[x]) for x in R.sample([x for x in labels if x != l], 3)]
        return item(_an(Q["find"].replace("{L}", "<b>%s</b>" % l)), show(t, quote), [show(x, quote) for x in o], expl(l))

    def m_odd():
        l = R.choice(labels)
        good = R.sample(by[l], 3)
        ol = R.choice([x for x in labels if x != l])
        a = R.choice(by[ol])
        return item(_an(Q["odd"].replace("{L}", "<b>%s</b>" % l)), show(a, quote), [show(x, quote) for x in good],
                    "That one shows <b>%s</b>, not %s." % (ol, l))

    def m_def():
        l = R.choice(labels)
        dq = Q["def"].replace("{D}", "<i>%s</i>" % DEFS[l])
        if dq.endswith(".</i>"):
            dq = dq[:-5] + "?</i>"
        return item(dq, l, R.sample([x for x in labels if x != l], 3), expl(l))

    def m_mean():
        l = R.choice(labels)
        return item(_an(Q["mean"].replace("{L}", "<b>%s</b>" % l)), cap(DEFS[l]), [cap(DEFS[x]) for x in R.sample([x for x in labels if x != l], 3)], expl(l))

    k = max(2, min(5, len(labels) - 1))
    rest = 20 - 2 * k
    return U.sets([
        (Q.get("s1", "Identify it"), [(m_id, 20)]),
        (Q.get("s2", "Find an example"), [(m_find, 20)]),
        (Q.get("s3", "Which one is different?"), [(m_odd, 20)]),
        (Q.get("s4", "Terms and meanings"), [(m_def, k), (m_mean, k), (m_id, rest // 2), (m_find, rest - rest // 2)]),
        ("Mixed practice", [(m_id, 6), (m_find, 6), (m_odd, 8)]),
    ])


def bank_sets(U, BANK, names, e_fmt="{a}"):
    """BANK: [(sentence with ___, answer, [wrongs], explanation)]. Two makers: fill, and 'which sentence is correct'."""
    R = U.R

    def m_fill():
        s, a, wr, e = R.choice(BANK)
        if s.startswith("___"):
            a, wr = cap(a), [cap(x) for x in wr]
        return item("Which word or words complete the sentence?<br>%s" % q(s), a, wr, e)

    def m_right():
        s, a, wr, e = R.choice(BANK)
        f = (lambda x: cap(x) if s.startswith("___") else x)
        return item("Which sentence is correct?", s.replace("___", f(a)), [s.replace("___", f(w)) for w in wr], e)

    def m_wrong():
        s, a, wr, e = R.choice(BANK)
        f = (lambda x: cap(x) if s.startswith("___") else x)
        others = [x for x in BANK if x[0] != s]
        good = [o[0].replace("___", cap(o[1]) if o[0].startswith("___") else o[1]) for o in R.sample(others, 3)]
        return item("Which sentence has a <b>mistake</b>?", s.replace("___", f(R.choice(wr))), good, e)

    return U.sets([
        (names[0], [(m_fill, 20)]),
        (names[1], [(m_right, 20)]),
        (names[2], [(m_wrong, 20)]),
        ("More practice", [(m_fill, 8), (m_right, 6), (m_wrong, 6)]),
        ("Mixed practice", [(m_fill, 7), (m_right, 6), (m_wrong, 7)]),
    ])


def cu(area, std, title, short, meta, kb, ks, body, faq, EX, DEFS, Q, quote=True):
    def fn(U):
        return dict(area=area, std=std, title=title, short=short, meta=meta, kb=kb, ks=ks, body=body, faq=faq, sets=cls_sets(U, EX, DEFS, Q, quote))
    return fn


def bu(area, std, title, short, meta, kb, ks, body, faq, BANK, names):
    def fn(U):
        return dict(area=area, std=std, title=title, short=short, meta=meta, kb=kb, ks=ks, body=body, faq=faq, sets=bank_sets(U, BANK, names))
    return fn


def L(text, ex, mist):
    return lesson(text, ex, mist)
