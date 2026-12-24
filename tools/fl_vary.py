# -*- coding: utf-8 -*-
"""Question types for the foreign-language units (French, Spanish, German): the same exercise is asked in several ways, so that a unit is not
100 copies of "choose the correct form".
 gap    the maker's own question
 check  a word is underlined: is it right, and if not, which word belongs there?
 full   four complete sentences, one is right (the hint stays, so exactly one option fits)
 spot   three sentences are right, one has a mistake: only when the wrong word is wrong in every reading (SAFE, or a wrong person of the same tense)
 odd    three forms belong to a tense, one does not;  verb = which infinitive does an irregular form come from?
 pron   French pronoun answers: fill in the pronoun, or find the wrong answer among four question–answer pairs"""
import re
from fl_core import item, near

LANG = [""]
GAP = re.compile(r"^(.*?)<b>([^<]*____[^<]*)</b>(.*)$", re.S)
b = lambda s: "<b>%s</b>" % s
TAGS = re.compile(r"</?b>")
SAFE = re.compile(r"^(Choose the adjective|Choose <b>(savoir|saber)|Choose the relative|Indicative or subj|Complete with <b>(gustar|avoir|être)|Complete with the right pronoun|"
                  r"Choose the correct article|Choose the subject|Complete the (real|unreal)|Complete with the (imperfect|present) subjunctive)")
FORM = re.compile(r"^Choose the correct (.*?) ?form of <b>([^<]*)</b>")
ASK = re.compile(r"^What is the (.*?) of <b>([^<]*)</b> for ")


def hint(lead, tail):
    t = TAGS.sub("*", lead).strip().rstrip(":").strip()
    t = t.replace("*", "")
    m = re.match(r"Choose the correct (.*?)form of (.*)$", t)
    if m:
        h = (m.group(1) + "of " + m.group(2)) if m.group(1) else m.group(2)
    elif re.match(r"Choose the question word\. ", t):
        h = t.split(". ", 1)[1].strip()
    elif t.startswith("Indicative or subjunctive? Complete with "):
        h = t.split("with ", 1)[1]
    elif re.match(r"(Passé composé|Preterite) or imperfect\?$", t):
        h = t[0].lower() + t[1:-1]
    elif re.match(r"Choose the (adjective that agrees|correct article)", t):
        h = " ".join(re.findall(r"\(([^)]*)\)", t))
    elif re.match(r"Choose ", t):
        h = t[7:]
    elif re.match(r"Complete the (.*) condition$", t):
        h = "an" + t[12:] if "unreal" in t else "a" + t[12:]
    elif t.startswith("Complete with the near future") or t.startswith("Complete with the pluperfect"):
        h = t[len("Complete with "):]
    elif t.startswith("Complete with "):
        h = t[len("Complete with "):]
    elif t.startswith("Complete the passive"):
        h = "passive"
    elif t.startswith("Complete ("):
        h = t[len("Complete ("):].rstrip(")")
    elif t in ("Complete",):
        h = ""
    elif re.match(r"(Give a|Command|Negative command)", t):
        h = t[0].lower() + t[1:]
    elif t.startswith("Replace "):
        h = "pronouns instead of the nouns" if "both" in t else "a pronoun instead of the noun"
    else:
        return None
    x = tail.strip()
    x = x[1:-1].strip() if x.startswith("(") and x.endswith(")") else x
    if h == "the article" and x:
        h = ""
    return ", ".join(y for y in (h, x) if y)


def split(it):
    m = GAP.match(it["q"])
    if not m or "span" in it["q"] or "<sub" in it["q"]:
        return None
    h = hint(m.group(1), m.group(3))
    if h is None:
        return None
    s = m.group(2)
    x = re.search(r"____( \(([^)]*)\))", s)
    if x:
        s = s.replace(x.group(1), "", 1)
        h = ", ".join(y for y in (x.group(2), h) if y)
    return h, s


def put(s, w):
    n = s.count("____")
    if n == 1:
        t = s.replace("____", w)
    else:
        ws = re.split(r"\s*…\s*", w)
        if len(ws) != n:
            return None
        t = s
        for x in ws:
            t = t.replace("____", x, 1)
    t = re.sub(r"([’'])\s+", r"\1", t)
    if LANG[0] == "es":
        return re.sub(r"\ba el\b", "al", re.sub(r"\bde el\b", "del", t))
    if LANG[0] == "fr":
        t = re.sub(r"\b([Jj])e (?=[aeiouéèêhy])", r"\1’", t)
        t = re.sub(r"\b(qu|d)e (?=[AEÉI][a-zé])", r"\1’", t)
    return t


class Vary:
    def __init__(self, lang, S):
        self.lang, self.S = lang, S
        self.tn = {v: k for k, v in S.TNAME.items()}

    # -------------------------------------------------- forms of a verb in one tense
    def forms(self, v, t):
        out = []
        for p in getattr(self.S, "PERS", range(6)):
            try:
                f = self.S.form(v, t, p)
            except (KeyError, IndexError, TypeError):
                continue
            if isinstance(f, tuple):
                f = " ".join(x for x in f if x)
            if f and f not in out:
                out.append(f)
        return out

    def wrong_for_sure(self, it):
        """wrong options that cannot be right in any reading"""
        w = it["c"][1:]
        if SAFE.match(it["q"]):
            return w
        m = FORM.match(it["q"])
        if m and self.lang != "de" and m.group(1) in self.tn:
            fs = self.forms(m.group(2), self.tn[m.group(1)])
            return [x for x in w if re.sub(r"^(Je |J’|je |j’)", "", x) in fs]
        return []

    # -------------------------------------------------- the types
    def check(self, it, R):
        g = split(it)
        if not g or g[1].count("____") != 1:
            return None
        h, s = g
        a, w = it["c"][0], it["c"][1:]
        shown = a if R.random() < 0.25 else R.choice(w)
        q = "Check the underlined %s. What should it be?%s %s" % ("part" if " " in shown else "word", " (%s)" % h if h else "", b(put(s, "<u>%s</u>" % shown)))
        return item(q, a, w, ("It is already right. " if shown == a else "%s is wrong here. " % b(shown)) + it["e"])

    def full(self, it, R):
        g = split(it)
        if not g:
            return None
        h, s = g
        o = [put(s, x) for x in it["c"]]
        if None in o or max(map(len, o)) > 90:
            return None
        o = [x[0].upper() + x[1:] if re.search(r"[.!?]$", x) else x for x in o]
        w = "Which question is right?" if o[0].endswith("?") and "→" not in o[0] else "Which one is right?" if not re.search(r"[.!]$", o[0]) or "→" in o[0] else "Which sentence is right?"
        i = h.startswith("Answer:")
        if not h and self.lang != "de":
            return None
        return item("%s%s" % (w, " " + h if i else " (%s)" % h if h else ""), o[0], o[1:], it["e"], en=False)

    def spot(self, mk, R):
        bad, ok = None, []
        for _ in range(80):
            it = mk(R)
            g = it and split(it)
            if not g:
                continue
            if bad is None:
                w = self.wrong_for_sure(it)
                if w:
                    bad, src = put(g[1], R.choice(w)), it
                    right = put(g[1], it["c"][0])
                continue
            y = put(g[1], it["c"][0])
            if y and y not in ok and y not in (bad, right):
                ok.append(y)
            if len(ok) == 3:
                break
        if len(ok) < 3 or not bad:
            return None
        if any(len(x) > 95 for x in ok + [bad]):
            return None
        word = "sentences is" if re.search(r"[.!?]$", bad) else "is"
        q = "Three of these are correct. Which one has a mistake?"
        return item(q, bad, ok, "Correct: %s. %s" % (b(right.rstrip(".")), src["e"]) if right not in src["e"] else src["e"])

    def ask(self, it, R):
        m = ASK.match(it["q"])
        if not m or m.group(1) not in self.tn:
            return None
        t, v = self.tn[m.group(1)], m.group(2)
        fs = self.forms(v, t)
        f = it["c"][0]
        if f in fs and " " not in f and f[:3] != v[:3] and R.random() < 0.6:
            others = [x for x in self.S.V if x != v and f not in self.forms(x, t) and not (x.startswith(("s’", "se ")))]
            others.sort(key=lambda x: (x[0] != f[0], abs(len(x) - len(v))))
            c = others[:9]
            R.shuffle(c)
            return item("Which verb does %s (%s) come from?" % (b(f), m.group(1)), v, c[:3], "%s is the %s of %s." % (b(f), m.group(1), b(v)))
        if len(fs) < 3:
            return None
        t2 = R.choice([x for x in ("pres", "pret", "imp", "fut", "cond") if x != t and x in self.S.TNAME])
        c = [x for x in self.forms(v, t2) if x not in fs]
        if not c:
            return None
        a = R.choice(c)
        return item("Three of these are %s forms of %s. Which one is not?" % (m.group(1), b(v)), a, R.sample(fs, 3), "%s is the %s of %s." % (b(a), self.S.TNAME[t2], b(v)))

    # -------------------------------------------------- French: answers with a pronoun
    PR = re.compile(r"^(Oui|Non), (je |j’|tu |il |elle |on |nous |vous |ils |elles )(ne |n’)?(le |la |l’|les |lui |leur |y |en )(.+)$")

    def pron_gap(self, it, R):
        m = self.PR.match(it["c"][0])
        qs = it["q"].split(":", 1)
        if not m or len(qs) < 2:
            return None
        yes, su, ne, pr, rest = m.groups()
        v = bool(self.S.vow(rest.split()[0]))

        def cl(p):
            if v and p in ("le", "la"):
                p = "l’"
            pv = p in ("y", "en")
            x = p + ("" if p == "l’" else " ")
            if ne:
                return (su if su != "j’" else "je ") + ("n’" if pv else "ne ") + x
            return ("j’" if su in ("je ", "j’") and pv else "je " if su == "j’" else su) + x
        a = cl(pr.strip())
        if a != su + (ne or "") + pr:
            return None
        w = [cl(p) for p in ("le", "la", "les", "lui", "leur", "y", "en") if cl(p) != a]
        R.shuffle(w)
        q = TAGS.sub("", qs[1]).strip()
        return item("Complete the answer: %s" % b("%s – %s, ____ %s" % (q, yes, rest)), a.strip(), [x.strip() for x in w[:3]], it["e"])

    def pron_spot(self, mk, R):
        P = []
        for _ in range(40):
            it = mk(R)
            if it and it["q"].startswith("Answer with a pronoun:"):
                q = TAGS.sub("", it["q"].split(":", 1)[1]).strip()
                if q not in [x[0] for x in P]:
                    P.append((q, it))
            if len(P) == 4:
                break
        if len(P) < 4:
            return None
        q, it = P[0]
        a = "%s – %s" % (q, R.choice(it["c"][1:]))
        o = ["%s – %s" % (x, i["c"][0]) for x, i in P[1:]]
        if max(map(len, o + [a])) > 105:
            return None
        return item("Three of these answers are correct. Which one has a mistake?", a, o, "Correct: %s. %s" % (b(it["c"][0].rstrip(".")), it["e"]))

    def pair_spot(self, mk, R):
        """four “sentence → sentence with a pronoun” pairs: one has a mistake, or only one is right"""
        P = []
        for _ in range(40):
            it = mk(R)
            if it and it["q"].startswith("Replace ") and "both" not in it["q"][:20]:
                q = TAGS.sub("", it["q"].split(":", 1)[1]).strip()
                if q not in [x[0] for x in P]:
                    P.append((q, it))
            if len(P) == 4:
                break
        if len(P) < 4:
            return None
        one = R.random() < 0.5
        o = []
        for i, (q, it) in enumerate(P):
            o.append("%s → %s" % (q, it["c"][0] if (i == 0) == one else R.choice(it["c"][1:])))
        if max(map(len, o)) > 100 or any("____" in x for x in o):
            return None
        it = P[0][1]
        if one:
            return item("Only one of these is right. Which one? (the noun becomes a pronoun)", o[0], o[1:], it["e"])
        return item("Three of these are correct. Which one has a mistake?", o[0], o[1:], "Correct: %s. %s" % (b(it["c"][0].rstrip(".")), it["e"]))

    def wrap(self, mk):
        def f(R):
            it = mk(R)
            if not it or it.get("en"):
                return it
            x, q = R.random(), it["q"]
            new = None
            if q.startswith("Answer with a pronoun:") and self.lang == "fr":
                new = self.pron_gap(it, R) if x < 0.35 else self.pron_spot(mk, R) if x < 0.5 else it
                return new if new else None if x < 0.3 else it
            if q.startswith("Replace ") and self.lang == "fr" and "____" not in q:
                return (self.pair_spot(mk, R) or it) if x < 0.45 else it
            if ASK.match(q):
                return (self.ask(it, R) or it) if x < 0.45 else it
            if "____" not in q or re.match(r"^(Check|Which|Three|What|Join|Put|Why)", q):
                return it
            if self.lang == "de":
                return (self.full(it, R) or it) if x < 0.22 else it
            if x < 0.24:
                new = self.check(it, R)
            elif x < 0.46:
                new = self.full(it, R)
            elif x < 0.60 and self.wrong_for_sure(it):
                new = self.spot(mk, R)
            return new or it
        return f


def vary(sets, lang, S):
    V = Vary(lang, S)
    LANG[0] = lang
    memo = {}
    return [(t, [(memo.setdefault(id(m), V.wrap(m)), w) for m, w in ms]) for t, ms in sets]
