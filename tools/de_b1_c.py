# -*- coding: utf-8 -*-
"""Shared parts for the DTZ and Goethe-Zertifikat B1 practice units (country de).
Questions and explanations are in German (A2-B1). All texts are written for this site."""
import re
from sci_common import item

FN = ["Anna", "Maria", "Fatma", "Elena", "Olga", "Sara", "Leyla", "Ana", "Julia", "Sofia", "Katarzyna", "Mariam", "Nadia", "Lena",
      "Svetlana", "Amira", "Ewa", "Ioana", "Laura", "Yasmin", "Petra", "Aylin", "Irina", "Clara", "Zeynep", "Monika"]
MN = ["Ali", "Paul", "Ahmed", "Tomasz", "Jonas", "Mehmet", "Igor", "Luca", "David", "Omar", "Sergej", "Marco", "Karim", "Daniel",
      "Andrej", "Hasan", "Felix", "Diego", "Viktor", "Murat", "Thomas", "Kemal", "Stefan", "Bogdan", "Yusuf", "Michael"]
SN = ["Yilmaz", "Kowalski", "Becker", "Petrova", "Schmidt", "Novak", "Haddad", "Weber", "Popescu", "Fischer", "Rossi", "Müller",
      "Ivanova", "Kaya", "Wagner", "Nguyen", "Schulz", "Hoffmann", "Demir", "Keller", "Wolf", "Lange", "Krüger", "Sommer", "Brandt", "Aydin"]
CITY = ["Berlin", "Hamburg", "München", "Köln", "Frankfurt", "Stuttgart", "Düsseldorf", "Leipzig", "Dortmund", "Essen", "Bremen",
        "Dresden", "Hannover", "Nürnberg", "Bochum", "Bielefeld", "Bonn", "Mannheim", "Augsburg", "Kassel", "Freiburg", "Mainz", "Erfurt", "Rostock"]
WD = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]


def person(R, g=None):
    g = g or R.choice("fm")
    first = R.choice(FN if g == "f" else MN)
    return dict(g=g, first=first, last=R.choice(SN), er="sie" if g == "f" else "er", Er="Sie" if g == "f" else "Er",
                sein="ihr" if g == "f" else "sein", Herr=("Frau " if g == "f" else "Herr "))


def full(p):
    return p["Herr"] + p["last"]


def date(R):
    return "%d. %s" % (R.randint(1, 28), R.choice(MON))


def hm(h, m=0):
    return "%d:%02d Uhr" % (h, m) if m else "%d Uhr" % h


def time(R, lo=7, hi=19):
    return hm(R.randint(lo, hi), R.choice([0, 0, 15, 30, 30, 45]))


def eur(x):
    if x == int(x):
        s = "{:,}".format(int(x)).replace(",", ".")
        return s + " Euro"
    return ("%.2f" % x).replace(".", ",") + " €"


def mc(q, ans, wrongs, e):
    """4 choices; wrongs: candidates (first 3 distinct from ans are used)."""
    out, seen = [], {str(ans).lower()}
    for w in wrongs:
        k = str(w).lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(w)
        if len(out) == 3:
            break
    if len(out) < 3:
        return None
    return item(q, ans, out, e)


def near(R, ans, pool, n=3):
    """n wrong choices from pool with a length close to ans"""
    cand = [p for p in pool if p != ans]
    R.shuffle(cand)
    cand.sort(key=lambda p: abs(len(p) - len(ans)))
    head = cand[:max(n + 3, 6)]
    R.shuffle(head)
    return head[:n]


def table(rows, head=None):
    h = "<table class='sn-table'>"
    if head:
        h += "<tr>" + "".join("<th>%s</th>" % c for c in head) + "</tr>"
    for r in rows:
        h += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return h + "</table>"


def text(t):
    return "<span class='pas'>%s</span>" % t


def gap(s):
    return s.replace("____", "<b>____</b>")


def cap(s):
    return s[:1].upper() + s[1:]


def plain(t):
    return re.sub(r"<[^>]+>", " ", t)


def span(a, b):
    return "%d:00–%d:00 Uhr" % (a, b)


def liebe(p):
    return ("Liebe Frau " if p["g"] == "f" else "Lieber Herr ") + p["last"]


def geehrt(p):
    return ("Sehr geehrte Frau " if p["g"] == "f" else "Sehr geehrter Herr ") + p["last"]


def herrn(p):
    return ("Frau " if p["g"] == "f" else "Herrn ") + p["last"]
