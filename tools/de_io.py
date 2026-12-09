# -*- coding: utf-8 -*-
"""Deutschland / Informatik, gymnasiale Oberstufe (Klasse 11–13).
GI: Bildungsstandards Informatik für die Sekundarstufe II (2016) – Inhaltsbereiche wie in der Sek I.
Klasse 11: objektorientierte Modellierung, Vererbung, Sortieren und Komplexität, Rekursion, Zahlendarstellung, Boolesche Algebra
Klasse 12: abstrakte Datentypen, Bäume, Graphen, Datenbanken, Netzwerke, Kryptologie
Klasse 13: formale Sprachen, Automaten, Berechenbarkeit, Rechnerarchitektur, Softwareentwicklung, Informatik und Gesellschaft"""
import io
import math
import contextlib
from de_inf import I
import de_inf_gen as D
from de_inf_gen import sq, code, lst, AUSGABE
from de_sci import nq
from de_i9 import REK, REK_TF

VQ = "Was bedeutet der Begriff {k}?"
VB = "Was passt zu dieser Beschreibung: {v}?"


def run(lines):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec("\n".join(lines), {})
    return buf.getvalue().strip()


def pout(lines, wrongs, e, q=AUSGABE):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pnum(lines, wrongs, e, q=AUSGABE):
    try:
        a = int(run(lines))
    except Exception:
        return None
    return nq(code(lines) + q, a, wrongs, "", e)


def std(K, T, G, TF, a, b):
    return [("Begriffe", [(K.P(T, VQ, VB), 20)]), ("Zuordnen", [(K.G(G), 20)]),
            ("Richtig oder falsch?", [(K.TF(*TF, topic=a), 10), (K.TF(*TF, topic=b), 10)]),
            ("Anwenden", [(K.P(T, "Wofür steht {k}?"), 10), (K.G(G), 10)]),
            ("Gemischte Übung", [(K.P(T, VQ, VB), 7), (K.G(G), 7), (K.TF(*TF, topic=a), 6)])]


# ============================================================ Generatoren
def oop(R):
    k = R.randrange(4)
    if k == 0:
        s, a, b = R.randint(10, 90), R.randint(5, 50), R.randint(5, 40)
        lines = ["class Konto:", "  def __init__(self, stand):", "    self.stand = stand", "  def einzahlen(self, betrag):", "    self.stand = self.stand + betrag",
                 "  def abheben(self, betrag):", "    if betrag <= self.stand:", "      self.stand = self.stand - betrag", "k = Konto(%d)" % s, "k.einzahlen(%d)" % a, "k.abheben(%d)" % b, "print(k.stand)"]
        return pnum(lines, [s + a + b, s - b, s + a, b], "Der Kontostand ist %d + %d − %d = %d (abheben nur, wenn genug Geld da ist)." % (s, a, b, s + a - b) if b <= s + a else "Abheben klappt nicht.")
    if k == 1:
        n = R.randint(2, 5)
        lines = ["class Zaehler:", "  def __init__(self):", "    self.wert = 0", "  def erhoehe(self):", "    self.wert = self.wert + 1",
                 "a = Zaehler()", "b = Zaehler()", "for i in range(%d):" % n, "  a.erhoehe()", "b.erhoehe()", "print(a.wert, b.wert)"]
        return pout(lines, ["%d %d" % (n + 1, n + 1), "%d %d" % (n, n), "1 %d" % n, "%d 0" % n], "Jedes Objekt hat eigene Attribute: a wird %d-mal erhöht, b einmal." % n)
    if k == 2:
        x, y = R.randint(1, 9), R.randint(1, 9)
        lines = ["class Punkt:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def verschiebe(self, dx, dy):", "    self.x = self.x + dx", "    self.y = self.y + dy",
                 "p = Punkt(%d, %d)" % (x, y), "q = p", "q.verschiebe(1, 2)", "print(p.x, p.y)"]
        return pout(lines, ["%d %d" % (x, y), "%d %d" % (x + 2, y + 1), "%d %d" % (x + 1, y + 1)],
                    "q = p kopiert nicht das Objekt, sondern den Verweis; p und q zeigen auf dasselbe Objekt.")
    c = R.choice(["Auto", "Buch", "Schueler", "Lampe", "Konto", "Spieler"])
    attr = {"Auto": ("farbe", "fahre()"), "Buch": ("titel", "ausleihen()"), "Schueler": ("name", "melden()"), "Lampe": ("an", "schalte()"), "Konto": ("stand", "abheben()"), "Spieler": ("punkte", "springe()")}[c]
    if R.random() < 0.5:
        return sq("In der Klasse <b>%s</b> gibt es <b>%s</b> und <b>%s</b>. Was ist <b>%s</b>?" % (c, attr[0], attr[1], attr[1]), "eine Methode", ["ein Attribut", "eine Klasse", "ein Objekt"],
                  "Methoden beschreiben das Verhalten (mit Klammern), Attribute die Eigenschaften.")
    return sq("In der Klasse <b>%s</b> gibt es <b>%s</b> und <b>%s</b>. Was ist <b>%s</b>?" % (c, attr[0], attr[1], attr[0]), "ein Attribut", ["eine Methode", "eine Klasse", "ein Objekt"],
              "Attribute speichern den Zustand eines Objekts, Methoden beschreiben sein Verhalten.")


def vererbung(R):
    k = R.randrange(3)
    tiere = R.choice([("Tier", "Hund", "Wau"), ("Tier", "Katze", "Miau"), ("Fahrzeug", "Fahrrad", "Klingeling"), ("Instrument", "Trommel", "Bumm"), ("Tier", "Kuh", "Muh"), ("Tier", "Ente", "Quak"), ("Fahrzeug", "Auto", "Hup"), ("Instrument", "Glocke", "Ding"), ("Tier", "Schaf", "Mäh"), ("Fahrzeug", "Zug", "Tuut")])
    o, u, laut = tiere
    if k == 0:
        lines = ["class %s:" % o, "  def gib_laut(self):", "    return '...'", "class %s(%s):" % (u, o), "  def gib_laut(self):", "    return '%s'" % laut, "x = %s()" % u, "print(x.gib_laut())"]
        return pout(lines, ["...", "%s..." % laut, "None"], "%s überschreibt die Methode der Oberklasse %s, also wird die neue Methode verwendet." % (u, o))
    if k == 1:
        n = R.randint(2, 6)
        lines = ["class %s:" % o, "  def __init__(self):", "    self.beine = %d" % n, "class %s(%s):" % (u, o), "  pass", "x = %s()" % u, "print(x.beine)"]
        return pnum(lines, [n + 1, n * 2, n + 2, n - 1], "%s erbt den Konstruktor und damit das Attribut beine von %s." % (u, o))
    return sq("Die Klasse <b>%s</b> erbt von <b>%s</b>. Welche Aussage stimmt?" % (u, o), "%s ist die Unterklasse, %s die Oberklasse." % (u, o),
              ["%s ist die Oberklasse, %s die Unterklasse." % (u, o), "%s erbt alle Methoden von %s." % (o, u), "Beide Klassen sind unabhängig voneinander." ],
              "Die erbende Klasse ist die Unterklasse; sie übernimmt Attribute und Methoden der Oberklasse.")


def mergeq(R):
    k = R.randrange(3)
    if k == 0:
        a = sorted(R.sample(range(1, 60), 3))
        b = sorted(R.sample([x for x in range(1, 60) if x not in a], 3))
        m = sorted(a + b)
        i = R.randint(2, 5)
        return sq("Mergesort fügt die sortierten Listen %s und %s zusammen. Welches Element steht danach an Position %d (gezählt ab 1)?" % (lst(a), lst(b), i), str(m[i - 1]),
                  [str(x) for x in m if x != m[i - 1]], "Zusammengefügt: %s." % lst(m))
    if k == 1:
        xs = R.sample(range(1, 40), 6)
        p = xs[0]
        left = [x for x in xs[1:] if x < p]
        right = [x for x in xs[1:] if x > p]
        if not left or not right:
            return None
        return sq("Quicksort mit dem ersten Element als Pivot (%d) teilt %s. Welche Elemente kommen in den linken Teil?" % (p, lst(xs)), lst(left),
                  [lst(right), lst(sorted(xs[1:])[:len(left) + 1]), lst(left + right[:1])], "Links landen alle Werte kleiner als das Pivot %d, in der Reihenfolge der Liste." % p)
    n = R.choice([8, 16, 32, 64, 128, 1024])
    l = int(math.log2(n))
    return nq("Mergesort halbiert eine Liste mit %s Elementen immer wieder. Wie viele Teilungsebenen braucht man bis zu Listen mit einem Element?" % D.num(n), l, [n // 2, l + 1, n, l * 2], "",
              "2<sup>%d</sup> = %s, also %d Ebenen." % (l, D.num(n), l))


def boole(R):
    k = R.randrange(3)
    regeln = [("¬(A ∧ B)", "¬A ∨ ¬B", ["¬A ∧ ¬B", "A ∨ B", "¬A ∨ B"]), ("¬(A ∨ B)", "¬A ∧ ¬B", ["¬A ∨ ¬B", "A ∧ B", "A ∧ ¬B"]), ("A ∧ (A ∨ B)", "A", ["B", "A ∨ B", "A ∧ B"]),
              ("A ∨ (A ∧ B)", "A", ["B", "A ∧ B", "¬A"]), ("A ∧ ¬A", "0 (immer falsch)", ["1 (immer wahr)", "A", "¬A"]), ("A ∨ ¬A", "1 (immer wahr)", ["0 (immer falsch)", "A", "¬A"]),
              ("¬¬A", "A", ["¬A", "0 (immer falsch)", "1 (immer wahr)"]), ("A ∧ 1", "A", ["1 (immer wahr)", "0 (immer falsch)", "¬A"]), ("A ∨ 1", "1 (immer wahr)", ["A", "0 (immer falsch)", "¬A"]),
              ("A ∧ 0", "0 (immer falsch)", ["A", "1 (immer wahr)", "¬A"]), ("(A ∧ B) ∨ (A ∧ ¬B)", "A", ["B", "A ∧ B", "1 (immer wahr)"])]
    if k == 0:
        t, a, w = R.choice(regeln)
        return sq("Vereinfache den Ausdruck <b>%s</b>." % t, a, w, "%s ist gleichwertig zu %s (Regeln von De Morgan, Absorption, Komplement)." % (t, a))
    a_, b_, c_ = R.randint(0, 1), R.randint(0, 1), R.randint(0, 1)
    if k == 1:
        v = int((a_ and b_) or not c_)
        return sq("Welchen Wert hat <b>(A ∧ B) ∨ ¬C</b> für A = %d, B = %d, C = %d?" % (a_, b_, c_), str(v), [str(1 - v), "nicht bestimmbar", "2"],
               "A ∧ B = %d, ¬C = %d, verknüpft mit ∨ ergibt %d." % (a_ and b_, 1 - c_, v))
    n = R.randint(2, 5)
    return nq("Wie viele Zeilen hat die Wahrheitstabelle eines Ausdrucks mit %d Variablen?" % n, 2 ** n, [2 * n, n * n, 2 ** n + 1], "", "Jede Variable kann 0 oder 1 sein: 2<sup>%d</sup> = %d Zeilen." % (n, 2 ** n))


def rek2(R):
    k = R.randrange(4)
    n = R.randint(3, 9)
    if k == 0:
        f = [1, 1]
        while len(f) < n:
            f.append(f[-1] + f[-2])
        return pnum(["def fib(n):", "  if n <= 2:", "    return 1", "  return fib(n - 1) + fib(n - 2)", "print(fib(%d))" % n], [f[-2], f[-1] + 1, n * 2, f[-1] + f[-2]],
                    "fib(n) ist die Summe der beiden vorigen Werte: 1, 1, 2, 3, 5, … also fib(%d) = %d." % (n, f[-1]))
    if k == 1:
        x = R.randint(100, 9999)
        return pnum(["def qs(n):", "  if n < 10:", "    return n", "  return n % 10 + qs(n // 10)", "print(qs(%d))" % x], [sum(map(int, str(x))) + 1, x % 10, len(str(x)), x // 10],
                    "Die Funktion addiert rekursiv die letzte Ziffer: Quersumme von %d." % x)
    if k == 2:
        a, b = R.randint(12, 90), R.randint(12, 90)
        return pnum(["def ggt(a, b):", "  if b == 0:", "    return a", "  return ggt(b, a % b)", "print(ggt(%d, %d))" % (a, b)], [a * b, min(a, b), abs(a - b), math.gcd(a, b) * 2],
                    "Euklid rekursiv: ggt(a, b) = ggt(b, a mod b), bis b = 0.")
    w = R.choice(["HALLO", "OTTO", "INFORMATIK", "BAUM", "REGAL", "LAGER", "ROTOR", "PYTHON", "KAJAK", "STAPEL"])
    return pout(["def umdrehen(s):", "  if s == '':", "    return s", "  return umdrehen(s[1:]) + s[0]", "print(umdrehen('%s'))" % w], [w[1:] + w[0], w[:-1], w[0] + w[1:][::-1], w.lower()],
                "Der erste Buchstabe wird ans Ende des umgedrehten Rests gehängt.")


def ieee(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(3, 16)
        return nq("Wie viele verschiedene Werte lassen sich mit <b>%d Bit</b> darstellen?" % n, 2 ** n, [2 * n, 2 ** n - 1, n * n], "", "Mit n Bit gibt es 2<sup>n</sup> Kombinationen: 2<sup>%d</sup> = %s." % (n, D.num(2 ** n)))
    if k == 1:
        n = R.choice([4, 8, 16])
        return nq("Welche größte positive Zahl lässt sich im Zweierkomplement mit <b>%d Bit</b> darstellen?" % n, 2 ** (n - 1) - 1, [2 ** n - 1, 2 ** (n - 1), 2 ** n], "",
                  "Das höchste Bit ist das Vorzeichen; positiv geht es bis 2<sup>%d</sup> − 1 = %s." % (n - 1, D.num(2 ** (n - 1) - 1)))
    m = R.choice([("0,1 + 0,2 == 0,3", "False", "0,1 und 0,2 sind binär nicht exakt darstellbar; die Summe ist 0,30000000000000004."),
                  ("0,5 + 0,25 == 0,75", "True", "0,5 und 0,25 sind Zweierpotenzen und binär exakt darstellbar."),
                  ("0,1 + 0,1 + 0,1 == 0,3", "False", "0,1 ist binär ein periodischer Bruch; es entsteht ein Rundungsfehler."),
                  ("1,5 + 2,25 == 3,75", "True", "1,5 und 2,25 lassen sich binär exakt darstellen.")])
    return sq("Was liefert Python für <b>%s</b> (mit Punkt statt Komma)?" % m[0], m[1], ["True" if m[1] == "False" else "False", "Fehler", "None"], m[2])


def baum(R):
    xs = R.sample(range(1, 60), R.randint(6, 7))
    root = {"v": xs[0], "l": None, "r": None}
    for x in xs[1:]:
        n = root
        while True:
            s = "l" if x < n["v"] else "r"
            if n[s] is None:
                n[s] = {"v": x, "l": None, "r": None}
                break
            n = n[s]

    def pre(n):
        return [] if n is None else [n["v"]] + pre(n["l"]) + pre(n["r"])

    def ino(n):
        return [] if n is None else ino(n["l"]) + [n["v"]] + ino(n["r"])

    def post(n):
        return [] if n is None else post(n["l"]) + post(n["r"]) + [n["v"]]

    def h(n):
        return 0 if n is None else 1 + max(h(n["l"]), h(n["r"]))
    k = R.randrange(4)
    intro = "Die Zahlen %s werden der Reihe nach in einen leeren <b>binären Suchbaum</b> eingefügt. " % lst(xs)
    if k == 0:
        a = pre(root)
        return sq(intro + "Wie lautet die Preorder-Ausgabe (Wurzel, links, rechts)?", lst(a), [lst(ino(root)), lst(post(root)), lst(xs) if xs != a else lst(xs[::-1])],
                  "Preorder besucht zuerst die Wurzel, dann den linken, dann den rechten Teilbaum: %s." % lst(a))
    if k == 1:
        a = post(root)
        return sq(intro + "Wie lautet die Postorder-Ausgabe (links, rechts, Wurzel)?", lst(a), [lst(pre(root)), lst(ino(root)), lst(a[::-1])],
                  "Postorder gibt die Wurzel zuletzt aus: %s." % lst(a))
    if k == 2:
        hh = h(root)
        return nq(intro + "Wie viele Ebenen hat der Baum (die Wurzel ist Ebene 1)?", hh, [hh + 1, hh - 1, len(xs)], "", "Der längste Weg von der Wurzel zu einem Blatt enthält %d Knoten." % hh)
    a = ino(root)
    return sq(intro + "Welche Ausgabe liefert die Inorder-Traversierung (links, Wurzel, rechts)?", lst(a), [lst(pre(root)), lst(post(root)), lst(a[::-1])],
              "Inorder liefert bei einem Suchbaum die Werte sortiert: %s." % lst(a))


GRAPHEN = [
    {"A": "BC", "B": "AD", "C": "ADE", "D": "BCF", "E": "CF", "F": "DE"},
    {"A": "BD", "B": "ACE", "C": "BF", "D": "AE", "E": "BDF", "F": "CE"},
    {"A": "BCD", "B": "AE", "C": "AF", "D": "AF", "E": "BF", "F": "CDE"},
    {"A": "BE", "B": "ACD", "C": "BF", "D": "BF", "E": "AF", "F": "CDE"},
]


def graph(R):
    g = R.choice(GRAPHEN)
    adj = "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in g.items())
    s = R.choice(sorted(g))
    k = R.randrange(3)
    if k == 0:
        seen, q, out = {s}, [s], []
        while q:
            x = q.pop(0)
            out.append(x)
            for y in g[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        seen, st, dfs = set(), [s], []

        def d(x):
            seen.add(x)
            dfs.append(x)
            for y in g[x]:
                if y not in seen:
                    d(y)
        d(s)
        if dfs == out:
            return None
        a = ", ".join(out)
        return sq("Ein Graph hat die Adjazenzlisten %s. In welcher Reihenfolge besucht die <b>Breitensuche</b> ab %s die Knoten (Nachbarn alphabetisch)?" % (adj, s), a,
                  [", ".join(dfs), ", ".join(sorted(g)) if sorted(g) != out else ", ".join(reversed(out)), ", ".join(out[:1] + out[1:][::-1])],
                  "Die Breitensuche besucht zuerst alle Nachbarn von %s, dann deren Nachbarn (Warteschlange)." % s)
    if k == 1:
        seen, dfs = set(), []

        def d(x):
            seen.add(x)
            dfs.append(x)
            for y in g[x]:
                if y not in seen:
                    d(y)
        d(s)
        seen, q, bfs = {s}, [s], []
        while q:
            x = q.pop(0)
            bfs.append(x)
            for y in g[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        if dfs == bfs:
            return None
        return sq("Ein Graph hat die Adjazenzlisten %s. In welcher Reihenfolge besucht die <b>Tiefensuche</b> ab %s die Knoten (Nachbarn alphabetisch)?" % (adj, s), ", ".join(dfs),
                  [", ".join(bfs), ", ".join(sorted(g)) if sorted(g) != dfs else ", ".join(reversed(dfs)), ", ".join(dfs[:1] + dfs[1:][::-1])],
                  "Die Tiefensuche geht immer so weit wie möglich in die Tiefe (Stapel oder Rekursion).")
    t = R.choice([x for x in sorted(g) if x != s])
    dist, q = {s: 0}, [s]
    while q:
        x = q.pop(0)
        for y in g[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    deg = len(g[s])
    return nq("Ein Graph hat die Adjazenzlisten %s. Wie viele Kanten hat der kürzeste Weg von %s nach %s?" % (adj, s, t), dist[t], [dist[t] + 1, deg, dist[t] + 2, len(g) - 1], "",
              "Die Breitensuche findet in ungewichteten Graphen den kürzesten Weg: %d Kanten." % dist[t])


def dijkstra(R):
    nodes = "ABCDE"
    while True:
        es = {}
        for i, a in enumerate(nodes):
            for b in nodes[i + 1:]:
                if R.random() < 0.55:
                    es[(a, b)] = R.randint(1, 9)
        dist = {"A": 0}
        done = set()
        while True:
            c = [x for x in dist if x not in done]
            if not c:
                break
            x = min(c, key=lambda z: (dist[z], z))
            done.add(x)
            for (a, b), w in es.items():
                for u, v in ((a, b), (b, a)):
                    if u == x and (v not in dist or dist[x] + w < dist[v]):
                        dist[v] = dist[x] + w
        if len(dist) == 5:
            break
    t = R.choice("BCDE")
    direct = es.get(("A", t))
    kanten = ", ".join("%s–%s: %d" % (a, b, w) for (a, b), w in sorted(es.items()))
    return nq("Ein gewichteter Graph hat die Kanten %s. Wie lang ist der kürzeste Weg von A nach %s (Dijkstra)?" % (kanten, t), dist[t],
              [direct if direct and direct != dist[t] else dist[t] + 2, dist[t] + 1, sum(es.values()) // 2, dist[t] + 3], "",
              "Dijkstra nimmt immer den noch nicht fertigen Knoten mit dem kleinsten Abstand und verbessert die Abstände seiner Nachbarn. Ergebnis: %d." % dist[t])


def rsa(R):
    p, q = R.sample([3, 5, 7, 11, 13, 17], 2)
    n, phi = p * q, (p - 1) * (q - 1)
    es = [e for e in range(3, phi) if math.gcd(e, phi) == 1]
    e = R.choice(es[:4])
    d = pow(e, -1, phi)
    k = R.randrange(4)
    if k == 0:
        return nq("RSA mit p = %d und q = %d. Wie groß ist der Modul n?" % (p, q), n, [p + q, phi, n + 1], "", "n = p · q = %d · %d = %d." % (p, q, n))
    if k == 1:
        return nq("RSA mit p = %d und q = %d. Wie groß ist φ(n) = (p − 1) · (q − 1)?" % (p, q), phi, [n, p * q - 1, (p + 1) * (q + 1)], "", "φ(n) = %d · %d = %d." % (p - 1, q - 1, phi))
    if k == 2:
        return nq("RSA mit φ(n) = %d und dem öffentlichen Exponenten e = %d. Welcher private Exponent d erfüllt e · d mod φ(n) = 1?" % (phi, e), d, [d + 1, phi - e, e, d + phi // 2], "",
                  "%d · %d = %d, und %d mod %d = 1." % (e, d, e * d, e * d, phi))
    m = R.randint(2, min(n - 1, 12))
    c = pow(m, e, n)
    return nq("RSA mit dem öffentlichen Schlüssel (e = %d, n = %d). Verschlüssele m = %d: c = m<sup>e</sup> mod n." % (e, n, m), c, [m ** e, (m * e) % n, c + 1, n - c], "",
              "%d<sup>%d</sup> mod %d = %d." % (m, e, n, c)) if c not in (0, m) else None


def subnetz(R):
    k = R.randrange(3)
    if k == 0:
        p = R.choice([24, 25, 26, 27, 28, 29, 30])
        h = 2 ** (32 - p) - 2
        return nq("Wie viele Geräte (Hosts) kann ein Netz mit dem Präfix <b>/%d</b> adressieren?" % p, h, [h + 2, 2 ** (32 - p) * 2, 32 - p], "",
                  "Es bleiben %d Bit für Hosts: 2<sup>%d</sup> − 2 = %d (Netz- und Broadcastadresse fallen weg)." % (32 - p, 32 - p, h))
    if k == 1:
        a = [192, 168, R.randint(0, 255), R.randint(1, 254)]
        return sq("Welche Netzadresse hat der Rechner <b>%d.%d.%d.%d/24</b>?" % tuple(a), "%d.%d.%d.0" % tuple(a[:3]),
                  ["%d.%d.0.0" % tuple(a[:2]), "%d.%d.%d.255" % tuple(a[:3]), "%d.%d.%d.1" % tuple(a[:3])], "Bei /24 gehören die ersten drei Zahlen zum Netz; der Hostteil wird 0.")
    p = R.choice([24, 16, 8])
    m = {24: "255.255.255.0", 16: "255.255.0.0", 8: "255.0.0.0"}
    return sq("Welche Subnetzmaske gehört zum Präfix <b>/%d</b>?" % p, m[p], [v for kk, v in m.items() if kk != p] + ["255.255.255.255"], "/%d bedeutet %d Einsen in der Maske: %s." % (p, p, m[p]))


SCH2 = [("Lena", "Inf"), ("Jonas", "Mat"), ("Mia", "Inf"), ("Paul", "Phy"), ("Emma", "Mat"), ("Ben", "Inf"), ("Lea", "Phy")]
KURS = [("Inf", "Informatik", "Herr Weber"), ("Mat", "Mathematik", "Frau Schmidt"), ("Phy", "Physik", "Frau Yilmaz")]


def joinq(R):
    rows = R.sample(SCH2, 5)
    t1 = "<b>Schueler</b><table class='sn-table'><tr><th>Name</th><th>KursID</th></tr>" + "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows) + "</table>"
    t2 = "<b>Kurs</b><table class='sn-table'><tr><th>KursID</th><th>Fach</th><th>Lehrkraft</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in KURS) + "</table>"
    lk = {a: c for a, b, c in KURS}
    k = R.randrange(3)
    if k == 0:
        r = R.choice(rows)
        return sq(t1 + t2 + "Welche Lehrkraft steht neben %s?<span class='code'>SELECT s.Name, k.Lehrkraft FROM Schueler s JOIN Kurs k ON s.KursID = k.KursID;</span>" % r[0],
                  lk[r[1]], [c for a, b, c in KURS if a != r[1]] + ["Herr Schulz"], "Der JOIN verknüpft die Zeilen mit gleicher KursID: %s → %s → %s." % (r[0], r[1], lk[r[1]]))
    if k == 1:
        a, b, c = R.choice(KURS)
        n = sum(1 for r in rows if r[1] == a)
        if not n:
            return None
        return nq(t1 + t2 + "Wie viele Zeilen liefert die Abfrage?<span class='code'>SELECT s.Name FROM Schueler s JOIN Kurs k ON s.KursID = k.KursID WHERE k.Fach = &#39;%s&#39;;</span>" % b,
                  n, [n + 1, 5, 3 if n != 3 else 4, n + 2], "", "Im Kurs %s sind %d der Schülerinnen und Schüler." % (b, n))
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    c = R.choice(sorted(g))
    return nq(t1 + "Welche Zahl steht neben der KursID %s?<span class='code'>SELECT KursID, COUNT(*) FROM Schueler GROUP BY KursID;</span>" % c, g[c],
              [len(rows), g[c] + 1, len(g), max(g.values()) + 1], "", "GROUP BY bildet je KursID eine Gruppe; COUNT zählt ihre Zeilen: %d." % g[c])


def grammatik(R):
    gs = [("S → aSb | ab", lambda w: len(w) >= 2 and len(w) % 2 == 0 and w == "a" * (len(w) // 2) + "b" * (len(w) // 2), "die Wörter aⁿbⁿ mit n ≥ 1"),
          ("S → aS | b", lambda w: len(w) >= 1 and w[-1] == "b" and set(w[:-1]) <= {"a"}, "die Wörter aus beliebig vielen a und genau einem b am Ende"),
          ("S → aSa | bSb | a | b", lambda w: len(w) % 2 == 1 and w == w[::-1], "die Palindrome ungerader Länge"),
          ("S → abS | ab", lambda w: len(w) >= 2 and w == "ab" * (len(w) // 2), "die Wörter ab, abab, ababab, …")]
    r, f, d = R.choice(gs)
    ws = set()
    while len(ws) < 60:
        ws.add("".join(R.choice("ab") for _ in range(R.randint(1, 6))))
    for w in ["ab", "aabb", "aaabbb", "b", "ab", "aab", "aaab", "a", "aba", "bab", "abbba", "abab", "ababab", "abba"]:
        ws.add(w)
    yes = sorted(w for w in ws if f(w))
    no = sorted(w for w in ws if not f(w))
    if len(yes) < 1 or len(no) < 3:
        return None
    if R.random() < 0.6:
        a = R.choice(yes)
        return sq("Die Grammatik mit den Regeln <b>%s</b> (Startsymbol S) erzeugt welches Wort?" % r, a, R.sample(no, 3), "Die Grammatik erzeugt %s; „%s“ gehört dazu." % (d, a))
    if len(yes) < 3:
        return None
    a = R.choice(no)
    return sq("Welches Wort kann die Grammatik mit den Regeln <b>%s</b> (Startsymbol S) <b>nicht</b> erzeugen?" % r, a, R.sample(yes, 3), "Die Grammatik erzeugt nur %s." % d)


def asm(R):
    a, b, c = R.randint(2, 20), R.randint(2, 20), R.randint(2, 9)
    progs = [(["LOAD %d" % a, "ADD %d" % b, "SUB %d" % c, "PRINT"], a + b - c, [a + b + c, a - b - c, a + b]),
             (["LOAD %d" % a, "MUL %d" % c, "ADD %d" % b, "PRINT"], a * c + b, [a * (c + b), a + c + b, a * c]),
             (["LOAD %d" % a, "STORE x", "ADD x", "ADD %d" % c, "PRINT"], 2 * a + c, [a + c, 3 * a, 2 * a]),
             (["LOAD %d" % b, "SUB %d" % c, "MUL 2", "PRINT"], (b - c) * 2, [b - c * 2, b - c, (b - c) * 3])]
    lines, v, w = R.choice(progs)
    if v <= 0:
        return None
    return nq("Ein Rechner mit einem Akkumulator führt dieses Maschinenprogramm aus. Welcher Wert wird ausgegeben?" + code(lines), v, w, "",
              "Der Akkumulator ändert sich Befehl für Befehl; am Ende steht %d darin." % v)


def halte(R):
    rows = [("Halteproblem", "unentscheidbar"), ("Ist eine Zahl eine Primzahl?", "entscheidbar"), ("Ist eine Liste sortiert?", "entscheidbar"), ("Kommt ein Wort in einem Text vor?", "entscheidbar"),
            ("Hält jedes beliebige Programm bei jeder Eingabe an?", "unentscheidbar"), ("Berechnen zwei beliebige Programme dieselbe Funktion?", "unentscheidbar"),
            ("Akzeptiert ein endlicher Automat ein Wort?", "entscheidbar"), ("Ist eine Zahl durch 3 teilbar?", "entscheidbar"),
            ("Gibt es in einem Graphen einen Weg von A nach B?", "entscheidbar"), ("Ist ein Wort ein Palindrom?", "entscheidbar"), ("Enthält ein beliebiges Programm eine Endlosschleife?", "unentscheidbar"),
            ("Gibt ein beliebiges Programm jemals die Zahl 0 aus?", "unentscheidbar"), ("Ist ein Programm frei von jedem Laufzeitfehler (für alle Programme)?", "unentscheidbar"),
            ("Hat eine Liste doppelte Einträge?", "entscheidbar"), ("Ist eine Zahl gerade?", "entscheidbar"), ("Hält ein beliebiges Programm bei leerer Eingabe an?", "unentscheidbar"),
            ("Ist der größte gemeinsame Teiler zweier Zahlen 1?", "entscheidbar"), ("Erzeugt eine reguläre Grammatik ein bestimmtes Wort?", "entscheidbar")]
    q, a = R.choice(rows)
    return sq("Ist dieses Problem allgemein entscheidbar? <b>%s</b>" % q, a, ["unentscheidbar" if a == "entscheidbar" else "entscheidbar", "nur mit Quantencomputern", "nur für kleine Eingaben"],
              "Ein Problem ist entscheidbar, wenn ein Algorithmus es für jede Eingabe nach endlich vielen Schritten löst." if a == "entscheidbar" else "Turing hat gezeigt, dass es kein allgemeines Verfahren gibt, das solche Fragen für alle Programme beantwortet.")


def komplex(R):
    k = R.randrange(3)
    if k == 0:
        rows = [("lineare Suche", "O(n)"), ("binäre Suche", "O(log n)"), ("Bubblesort", "O(n²)"), ("Mergesort", "O(n log n)"), ("Zugriff auf ein Array-Element über den Index", "O(1)"),
                ("alle Teilmengen einer Menge aufzählen", "O(2ⁿ)"), ("Insertionsort im schlechtesten Fall", "O(n²)"), ("Maximum einer unsortierten Liste suchen", "O(n)")]
        q, a = R.choice(rows)
        w = [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)", "O(2ⁿ)"] if x != a]
        R.shuffle(w)
        return sq("Welche Laufzeitklasse hat <b>%s</b>?" % q, a, w, "%s: %s." % (q, a))
    if k == 1:
        n = R.randint(10, 30)
        return nq("Ein Brute-Force-Verfahren probiert alle Teilmengen von %d Gegenständen aus. Wie viele sind es?" % n, 2 ** n, [n * n, 2 * n, n ** 3], "",
                  "Jeder Gegenstand ist dabei oder nicht: 2<sup>%d</sup> = %s." % (n, D.num(2 ** n)))
    return D.laufzeit(R)


# ============================================================ Tabellen
OO = [("Klasse", "Bauplan, der Attribute und Methoden von Objekten festlegt"), ("Objekt", "konkretes Exemplar einer Klasse"), ("Attribut", "Eigenschaft, die den Zustand eines Objekts speichert"),
      ("Methode", "Operation, die das Verhalten eines Objekts beschreibt"), ("Konstruktor", "Methode, die beim Erzeugen eines Objekts aufgerufen wird"),
      ("Kapselung", "Attribute werden versteckt und nur über Methoden geändert"), ("Klassendiagramm", "UML-Diagramm mit Klassen, Attributen, Methoden und Beziehungen"),
      ("Assoziation", "Beziehung, bei der ein Objekt ein anderes kennt"), ("Getter", "Methode, die den Wert eines Attributs zurückgibt"), ("Setter", "Methode, die einen Attributwert setzt")]
OO_TF = (["Aus einer Klasse kann man viele Objekte erzeugen.", "Jedes Objekt hat eigene Werte für seine Attribute.", "Kapselung schützt Attribute vor direktem Zugriff.",
          "Der Konstruktor wird beim Erzeugen eines Objekts ausgeführt.", "Im Klassendiagramm stehen Attribute und Methoden in getrennten Bereichen."],
         [("Eine Klasse ist ein konkretes Exemplar eines Objekts.", "Umgekehrt: Ein Objekt ist ein Exemplar einer Klasse."), ("Alle Objekte einer Klasse teilen sich dieselben Attributwerte.", "Jedes Objekt hat eigene Werte."),
          ("Methoden speichern den Zustand eines Objekts.", "Das tun Attribute; Methoden beschreiben Verhalten."), ("Kapselung bedeutet, dass alle Attribute öffentlich sind.", "Kapselung versteckt Attribute.")])
VER = [("Vererbung", "eine Klasse übernimmt Attribute und Methoden einer anderen"), ("Oberklasse", "Klasse, von der geerbt wird"), ("Unterklasse", "Klasse, die von einer anderen erbt"),
       ("Überschreiben", "eine Unterklasse definiert eine geerbte Methode neu"), ("Polymorphie", "derselbe Methodenaufruf führt je nach Objekt zu verschiedenem Verhalten"),
       ("abstrakte Klasse", "Klasse, von der keine Objekte erzeugt werden, nur Unterklassen"), ("Generalisierung", "gemeinsame Eigenschaften werden in eine Oberklasse verschoben"),
       ("Spezialisierung", "eine Unterklasse ergänzt besondere Eigenschaften"), ("Interface", "legt fest, welche Methoden eine Klasse anbieten muss")]
VER_G = {"den Ist-ein-Beziehungen (Vererbung)": ["Hund – Tier", "Fahrrad – Fahrzeug", "Quadrat – Rechteck", "Girokonto – Konto", "Lehrerin – Person", "Kreis – Form"],
         "den Hat-ein-Beziehungen (Assoziation)": ["Auto – Motor", "Schule – Klassenraum", "Buch – Seite", "Computer – Festplatte", "Klasse – Schüler", "Haus – Tür"]}
VER_TF = (["Eine Unterklasse kann geerbte Methoden überschreiben.", "Vererbung beschreibt eine Ist-ein-Beziehung.", "Von einer abstrakten Klasse erzeugt man keine Objekte.",
           "Polymorphie erlaubt denselben Aufruf für verschiedene Objekte.", "Gemeinsamer Code in der Oberklasse vermeidet Wiederholungen."],
          [("Die Oberklasse erbt von der Unterklasse.", "Die Unterklasse erbt von der Oberklasse."), ("Ein Auto ist ein Motor, darum erbt Auto von Motor.", "Ein Auto hat einen Motor; das ist eine Assoziation."),
           ("Eine Unterklasse kann keine neuen Methoden haben.", "Sie kann Methoden ergänzen und überschreiben."), ("Polymorphie bedeutet, dass alle Objekte gleich reagieren.", "Sie reagieren je nach Klasse verschieden.")])
SRT = [("Mergesort", "teilt die Liste, sortiert die Hälften und fügt sie zusammen"), ("Quicksort", "teilt die Liste mit einem Pivotelement in kleinere und größere Werte"),
       ("Pivotelement", "Vergleichswert, an dem Quicksort die Liste teilt"), ("Teile und herrsche", "ein Problem in kleinere gleichartige Teilprobleme zerlegen"),
       ("O(n log n)", "Laufzeit von Mergesort"), ("O(n²)", "Laufzeit von Bubblesort"), ("bester Fall", "Eingabe, bei der ein Algorithmus am schnellsten ist"),
       ("schlechtester Fall", "Eingabe, bei der ein Algorithmus am längsten braucht"), ("In-place-Verfahren", "sortiert ohne zusätzliche große Liste")]
SRT_TF = (["Mergesort hat auch im schlechtesten Fall O(n log n).", "Quicksort ist im schlechtesten Fall quadratisch.", "Teile und herrsche löst Teilprobleme rekursiv.",
           "Für große Listen ist O(n log n) viel schneller als O(n²).", "Insertionsort ist bei fast sortierten Listen schnell."],
          [("Mergesort hat die Laufzeit O(n²).", "Mergesort hat O(n log n)."), ("Das Pivot muss das größte Element sein.", "Es kann jedes Element sein."),
           ("Bubblesort ist für eine Million Zahlen am schnellsten.", "Bubblesort ist quadratisch und sehr langsam."), ("Mergesort fügt unsortierte Listen zusammen.", "Er fügt sortierte Teillisten zusammen.")])
BOOL = [("Konjunktion (∧)", "wahr, wenn beide Aussagen wahr sind"), ("Disjunktion (∨)", "wahr, wenn mindestens eine Aussage wahr ist"), ("Negation (¬)", "kehrt den Wahrheitswert um"),
        ("Antivalenz (XOR)", "wahr, wenn genau eine Aussage wahr ist"), ("Regel von De Morgan", "¬(A ∧ B) = ¬A ∨ ¬B"), ("Tautologie", "Ausdruck, der immer wahr ist"),
        ("Kontradiktion", "Ausdruck, der immer falsch ist"), ("Halbaddierer", "Schaltung aus XOR und AND, die zwei Bit addiert"), ("NAND-Gatter", "liefert 0 nur, wenn beide Eingänge 1 sind")]
BOOL_TF = (["A ∨ ¬A ist eine Tautologie.", "Mit NAND-Gattern lässt sich jede logische Schaltung bauen.", "Ein Halbaddierer liefert eine Summe und einen Übertrag.", "¬(A ∨ B) = ¬A ∧ ¬B."],
           [("A ∧ ¬A ist immer wahr.", "Es ist immer falsch."), ("¬(A ∧ B) = ¬A ∧ ¬B.", "Richtig ist ¬A ∨ ¬B."), ("XOR ist wahr, wenn beide Eingänge 1 sind.", "Dann ist XOR falsch."),
            ("Eine Wahrheitstabelle mit 3 Variablen hat 6 Zeilen.", "Sie hat 2³ = 8 Zeilen.")])
ZD = [("Zweierkomplement", "Darstellung ganzer Zahlen mit Vorzeichen"), ("Gleitkommazahl", "Darstellung mit Vorzeichen, Mantisse und Exponent"), ("Mantisse", "die gültigen Ziffern einer Gleitkommazahl"),
      ("Exponent", "gibt an, um wie viele Stellen das Komma verschoben wird"), ("Rundungsfehler", "Abweichung, weil eine Zahl nicht exakt darstellbar ist"), ("Überlauf", "Ergebnis passt nicht in die verfügbaren Bit"),
      ("Unicode", "Zeichensatz für die Schriftzeichen aller Sprachen"), ("UTF-8", "Codierung, die Unicode-Zeichen mit 1 bis 4 Byte speichert"), ("Hexadezimalsystem", "Zahlensystem mit der Basis 16")]
ZD_TF = (["0,1 ist im Binärsystem nicht exakt darstellbar.", "UTF-8 speichert ASCII-Zeichen mit einem Byte.", "Mit 8 Bit gibt es 256 verschiedene Werte.", "Ein Überlauf kann das Vorzeichen umkippen lassen."],
         [("Gleitkommazahlen sind immer exakt.", "Viele Zahlen werden gerundet."), ("UTF-8 braucht für jedes Zeichen 4 Byte.", "Es braucht 1 bis 4 Byte."), ("Mit 16 Bit gibt es 32 Werte.", "Es sind 2¹⁶ = 65 536."),
          ("Im Zweierkomplement gibt es zwei Nullen.", "Es gibt nur eine Null.")])
ADT = [("abstrakter Datentyp", "beschreibt Daten und Operationen, ohne die Umsetzung festzulegen"), ("Stapel (Stack)", "LIFO: das zuletzt eingefügte Element kommt zuerst heraus"),
       ("Schlange (Queue)", "FIFO: das zuerst eingefügte Element kommt zuerst heraus"), ("verkettete Liste", "Elemente zeigen jeweils auf ihren Nachfolger"),
       ("Array", "Speicherplätze mit festem Index und direktem Zugriff"), ("Dictionary", "speichert Paare aus Schlüssel und Wert"), ("Zeiger (Referenz)", "verweist auf ein anderes Element im Speicher"),
       ("top", "liefert das oberste Element des Stapels, ohne es zu entfernen"), ("isEmpty", "prüft, ob die Datenstruktur leer ist")]
ADT_G = {"den Anwendungen eines Stapels": ["Rückgängig-Funktion", "Zurück-Knopf im Browser", "Klammerprüfung", "Aufrufstapel von Funktionen", "Auswerten von Ausdrücken in Postfix"],
         "den Anwendungen einer Schlange": ["Druckerwarteschlange", "Tastaturpuffer", "Breitensuche", "Warteschlange an einer Hotline", "Aufgabenverwaltung im Betriebssystem"]}
ADT_TF = (["Ein Stapel arbeitet nach LIFO.", "Eine Schlange arbeitet nach FIFO.", "In einer verketteten Liste kann man leicht in der Mitte einfügen.", "Bei einem Array greift man direkt über den Index zu."],
          [("Ein Stapel arbeitet nach FIFO.", "Ein Stapel arbeitet nach LIFO."), ("Bei einer verketteten Liste greift man direkt auf das 100. Element zu.", "Man muss die Liste durchlaufen."),
           ("Die Breitensuche verwendet einen Stapel.", "Sie verwendet eine Schlange."), ("pop fügt ein Element hinzu.", "pop entnimmt das oberste Element.")])
BM = [("Wurzel", "der oberste Knoten eines Baums"), ("Blatt", "Knoten ohne Nachfolger"), ("innerer Knoten", "Knoten mit mindestens einem Nachfolger"), ("Höhe eines Baums", "Anzahl der Ebenen des längsten Pfads"),
      ("Binärbaum", "jeder Knoten hat höchstens zwei Kinder"), ("binärer Suchbaum", "links stehen kleinere, rechts größere Werte"), ("Preorder", "Wurzel, linker Teilbaum, rechter Teilbaum"),
      ("Inorder", "linker Teilbaum, Wurzel, rechter Teilbaum"), ("Postorder", "linker Teilbaum, rechter Teilbaum, Wurzel"), ("ausgeglichener Baum", "alle Blätter liegen auf fast gleicher Tiefe")]
BM_TF = (["Inorder liefert bei einem Suchbaum die Werte sortiert.", "Ein Baum hat genau eine Wurzel.", "Suchen in einem ausgeglichenen Suchbaum dauert O(log n).", "Postorder gibt die Wurzel zuletzt aus."],
         [("Ein Blatt hat zwei Kinder.", "Ein Blatt hat keine Kinder."), ("Im Suchbaum stehen rechts die kleineren Werte.", "Rechts stehen die größeren."),
          ("Preorder gibt die Wurzel zuletzt aus.", "Preorder gibt sie zuerst aus."), ("Ein Binärbaum hat Knoten mit drei Kindern.", "Höchstens zwei Kinder.")])
GR = [("Graph", "Menge von Knoten, die durch Kanten verbunden sind"), ("gerichteter Graph", "Kanten haben eine Richtung"), ("gewichteter Graph", "Kanten tragen Zahlen wie Entfernungen"),
      ("Adjazenzmatrix", "Tabelle, die angibt, welche Knoten verbunden sind"), ("Adjazenzliste", "zu jedem Knoten die Liste seiner Nachbarn"), ("Breitensuche", "besucht Knoten ebenenweise mit einer Schlange"),
      ("Tiefensuche", "geht so weit wie möglich in die Tiefe, mit Stapel oder Rekursion"), ("Dijkstra-Algorithmus", "findet kürzeste Wege in Graphen mit nichtnegativen Gewichten"),
      ("Zyklus", "Weg, der zum Startknoten zurückführt"), ("Grad eines Knotens", "Anzahl der Kanten an einem Knoten")]
GR_TF = (["Dijkstra funktioniert nicht mit negativen Kantengewichten.", "Die Breitensuche findet kürzeste Wege in ungewichteten Graphen.", "Ein Navigationssystem nutzt Graphen.",
          "In einem ungerichteten Graphen ist die Adjazenzmatrix symmetrisch."],
         [("Die Tiefensuche verwendet eine Schlange.", "Sie verwendet einen Stapel oder Rekursion."), ("Dijkstra findet immer den längsten Weg.", "Er findet den kürzesten."),
          ("Eine Adjazenzliste speichert nur die Anzahl der Knoten.", "Sie speichert die Nachbarn jedes Knotens."), ("Ein Baum enthält immer einen Zyklus.", "Ein Baum ist zyklenfrei.")])
DB = [("Entität", "ein Objekt der realen Welt, das in der Datenbank gespeichert wird"), ("Entitätstyp", "Gruppe gleichartiger Entitäten, später eine Tabelle"), ("Primärschlüssel", "identifiziert jeden Datensatz eindeutig"),
      ("Fremdschlüssel", "verweist auf den Primärschlüssel einer anderen Tabelle"), ("ER-Modell", "Diagramm aus Entitätstypen, Attributen und Beziehungen"), ("1:n-Beziehung", "einem Datensatz sind viele Datensätze zugeordnet"),
      ("n:m-Beziehung", "wird mit einer eigenen Zwischentabelle umgesetzt"), ("Redundanz", "dieselben Daten sind mehrfach gespeichert"), ("Normalisierung", "Tabellen so zerlegen, dass Redundanz und Anomalien verschwinden"),
      ("JOIN", "verknüpft Zeilen zweier Tabellen über ein gemeinsames Attribut")]
DB_TF = (["Ein Primärschlüssel darf sich nicht wiederholen.", "Eine n:m-Beziehung braucht eine Zwischentabelle.", "Redundanz kann zu Anomalien beim Ändern führen.", "GROUP BY bildet Gruppen gleicher Werte."],
         [("Ein Fremdschlüssel muss eindeutig sein.", "Er darf sich wiederholen."), ("WHERE sortiert das Ergebnis.", "Sortieren macht ORDER BY."),
          ("Normalisierung erhöht die Redundanz.", "Sie verringert die Redundanz."), ("COUNT addiert die Werte einer Spalte.", "COUNT zählt Zeilen; SUM addiert.")])
NW = [("Schichtenmodell", "teilt die Kommunikation in Schichten mit eigenen Aufgaben"), ("Anwendungsschicht", "Protokolle wie HTTP, SMTP und DNS"), ("Transportschicht", "TCP und UDP, zerlegen Daten in Segmente"),
      ("Internetschicht", "IP, adressiert und leitet Pakete weiter"), ("TCP", "verbindungsorientiert, bestätigt den Empfang und sortiert Pakete"), ("UDP", "verbindungslos und schnell, ohne Bestätigung"),
      ("Router", "leitet Pakete zwischen Netzen weiter"), ("Port", "Nummer, die einen Dienst auf einem Rechner adressiert"), ("DNS", "übersetzt Domainnamen in IP-Adressen"), ("Subnetzmaske", "trennt Netz- und Hostteil einer IP-Adresse")]
NW_TF = (["TCP bestätigt den Empfang von Paketen.", "Ein Webserver verwendet meist Port 443 für HTTPS.", "IP gehört zur Internetschicht.", "Videotelefonie nutzt oft UDP."],
         [("UDP bestätigt jedes Paket.", "UDP schickt ohne Bestätigung."), ("DNS vergibt IP-Adressen automatisch.", "Das macht DHCP; DNS übersetzt Namen."),
          ("Ein Netz /24 hat 254 Netze.", "Es hat 254 Hostadressen."), ("HTTP gehört zur Transportschicht.", "HTTP gehört zur Anwendungsschicht.")])
KR = [("symmetrische Verschlüsselung", "beide Seiten verwenden denselben geheimen Schlüssel"), ("asymmetrische Verschlüsselung", "öffentlicher Schlüssel zum Verschlüsseln, privater zum Entschlüsseln"),
      ("RSA", "asymmetrisches Verfahren, das auf der Schwierigkeit der Primfaktorzerlegung beruht"), ("AES", "verbreitetes symmetrisches Verfahren"), ("Schlüsselaustausch", "zwei Seiten vereinbaren sicher einen gemeinsamen Schlüssel"),
      ("digitale Signatur", "zeigt mit dem privaten Schlüssel, wer eine Nachricht geschrieben hat"), ("Hashfunktion", "berechnet einen kurzen Fingerabdruck einer Nachricht"),
      ("Zertifikat", "bestätigt, dass ein öffentlicher Schlüssel zu einer Person oder Website gehört"), ("Brute-Force-Angriff", "alle möglichen Schlüssel ausprobieren")]
KR_TF = (["Bei RSA ist der öffentliche Schlüssel nicht geheim.", "Eine digitale Signatur wird mit dem privaten Schlüssel erstellt.", "HTTPS nutzt Zertifikate.", "Längere Schlüssel erschweren Brute-Force-Angriffe."],
         [("Bei asymmetrischer Verschlüsselung muss man den privaten Schlüssel veröffentlichen.", "Nur der öffentliche Schlüssel wird veröffentlicht."), ("Aus einem Hashwert kann man die Nachricht leicht zurückrechnen.", "Hashfunktionen sind Einwegfunktionen."),
          ("AES ist ein asymmetrisches Verfahren.", "AES ist symmetrisch."), ("RSA ist sicher, weil Multiplizieren schwer ist.", "Schwer ist das Zerlegen großer Zahlen in Primfaktoren.")])
FS = [("Alphabet", "endliche Menge von Zeichen"), ("Wort", "endliche Folge von Zeichen eines Alphabets"), ("formale Sprache", "Menge von Wörtern über einem Alphabet"),
      ("Grammatik", "Regeln, mit denen die Wörter einer Sprache erzeugt werden"), ("Terminal", "Zeichen, das im fertigen Wort vorkommt"), ("Nichtterminal", "Hilfssymbol, das noch ersetzt wird"),
      ("Startsymbol", "Nichtterminal, mit dem jede Ableitung beginnt"), ("Ableitung", "schrittweises Anwenden von Regeln bis zum Wort"), ("reguläre Sprache", "Sprache, die ein endlicher Automat erkennt"),
      ("Syntaxdiagramm", "grafische Darstellung der Regeln einer Sprache")]
FS_TF = (["Jede reguläre Sprache wird von einem endlichen Automaten erkannt.", "Die Sprache aⁿbⁿ ist nicht regulär.", "Ein Compiler prüft die Syntax eines Programms.", "Terminale kommen im fertigen Wort vor."],
         [("Nichtterminale kommen im fertigen Wort vor.", "Sie werden alle ersetzt."), ("Ein endlicher Automat kann beliebig tief geschachtelte Klammern prüfen.", "Dafür braucht man einen Kellerautomaten."),
          ("Ein Alphabet muss unendlich viele Zeichen haben.", "Es ist endlich."), ("Jede Grammatik erzeugt nur endlich viele Wörter.", "Mit rekursiven Regeln entstehen unendlich viele.")])
AT = [("deterministischer endlicher Automat (DEA)", "zu jedem Zustand und Zeichen gibt es genau einen Übergang"), ("nichtdeterministischer Automat", "zu einem Zeichen kann es mehrere Übergänge geben"),
      ("Kellerautomat", "endlicher Automat mit einem Stapelspeicher"), ("Turingmaschine", "Automat mit unendlichem Band, den man lesen und beschreiben kann"), ("Zustandsübergangsdiagramm", "Zustände als Kreise, Übergänge als Pfeile"),
      ("Endzustand", "akzeptierender Zustand"), ("Mealy-Automat", "Automat, der bei jedem Übergang eine Ausgabe erzeugt"), ("Übergangstabelle", "Tabelle mit dem Folgezustand je Zustand und Zeichen")]
AT_TF = (["Ein Kellerautomat kann aⁿbⁿ erkennen.", "Eine Turingmaschine kann alles berechnen, was ein Computer berechnen kann.", "Ein DEA ist immer in genau einem Zustand.", "Ein Fahrkartenautomat lässt sich als Mealy-Automat modellieren."],
         [("Ein DEA hat zu einem Zeichen mehrere Übergänge.", "Er hat genau einen."), ("Ein Kellerautomat hat ein unendliches Band.", "Das hat die Turingmaschine; der Kellerautomat hat einen Stapel."),
          ("Ein Wort wird angenommen, wenn der Automat irgendwann einen Endzustand berührt.", "Entscheidend ist der Zustand nach dem letzten Zeichen."), ("Endliche Automaten haben unendlich viele Zustände.", "Sie haben endlich viele.")])
BE = [("Turingmaschine", "theoretisches Modell eines Computers mit unendlichem Band"), ("berechenbar", "es gibt einen Algorithmus, der die Funktion für jede Eingabe berechnet"),
      ("entscheidbar", "ein Algorithmus beantwortet die Ja-Nein-Frage für jede Eingabe in endlicher Zeit"), ("Halteproblem", "Frage, ob ein beliebiges Programm bei einer Eingabe anhält"),
      ("Church-Turing-These", "alles intuitiv Berechenbare kann eine Turingmaschine berechnen"), ("P", "Probleme, die in Polynomialzeit lösbar sind"), ("NP", "Probleme, deren Lösungen in Polynomialzeit überprüfbar sind"),
      ("exponentielle Laufzeit", "Laufzeit wie 2ⁿ, für große n praktisch nicht nutzbar"), ("Heuristik", "Verfahren, das schnell eine gute, aber nicht sicher optimale Lösung findet")]
BE_TF = (["Das Halteproblem ist unentscheidbar.", "Ob P = NP gilt, ist bis heute ungeklärt.", "Für das Problem des Handlungsreisenden nutzt man oft Heuristiken.", "Ein exponentieller Algorithmus ist für große Eingaben praktisch unbrauchbar."],
         [("Ein schnellerer Computer löst das Halteproblem.", "Es ist grundsätzlich unentscheidbar."), ("Jedes Problem lässt sich mit genug Zeit algorithmisch lösen.", "Es gibt unentscheidbare Probleme."),
          ("O(2ⁿ) ist schneller als O(n²).", "2ⁿ wächst viel schneller."), ("Eine Heuristik findet immer die beste Lösung.", "Sie findet meist eine gute Lösung.")])
RA = [("Von-Neumann-Architektur", "Programm und Daten liegen im selben Speicher"), ("Steuerwerk", "holt Befehle und steuert ihre Ausführung"), ("Rechenwerk (ALU)", "führt Rechen- und Logikoperationen aus"),
      ("Register", "sehr schneller Speicher im Prozessor"), ("Akkumulator", "Register, in dem das Rechenergebnis steht"), ("Befehlszähler", "Register mit der Adresse des nächsten Befehls"),
      ("Bus", "Leitungen, über die Daten, Adressen und Steuersignale fließen"), ("Maschinensprache", "Befehle, die der Prozessor direkt ausführt"), ("Assembler", "maschinennahe Sprache mit Kürzeln wie LOAD und ADD"),
      ("Cache", "kleiner schneller Zwischenspeicher zwischen Prozessor und Arbeitsspeicher")]
RA_TF = (["Ein Prozessor arbeitet im Zyklus Holen, Dekodieren, Ausführen.", "Der Befehlszähler zeigt auf den nächsten Befehl.", "Ein Compiler übersetzt Quelltext in Maschinensprache.", "Der Cache beschleunigt den Speicherzugriff."],
         [("In der Von-Neumann-Architektur gibt es getrennte Speicher für Programm und Daten.", "Programm und Daten liegen im selben Speicher."), ("Das Rechenwerk holt die Befehle aus dem Speicher.", "Das macht das Steuerwerk."),
          ("Register sind langsamer als der Arbeitsspeicher.", "Sie sind viel schneller."), ("Assembler ist eine Hochsprache wie Python.", "Assembler ist maschinennah.")])
SW = [("Wasserfallmodell", "Phasen laufen nacheinander ab: Analyse, Entwurf, Umsetzung, Test"), ("agile Entwicklung", "in kurzen Zyklen entwickeln und das Produkt laufend anpassen"), ("Scrum", "agiles Verfahren mit Sprints und täglichen Treffen"),
      ("Pflichtenheft", "beschreibt, wie die Anforderungen umgesetzt werden"), ("Lastenheft", "beschreibt die Anforderungen der Auftraggeber"), ("Modultest", "prüft einzelne Teile des Programms"),
      ("Versionsverwaltung", "speichert Änderungen am Code nachvollziehbar, etwa mit Git"), ("Use-Case-Diagramm", "zeigt, welche Akteure welche Funktionen nutzen"), ("Refactoring", "den Code verbessern, ohne das Verhalten zu ändern"),
      ("Sprint", "kurzer, fester Zeitraum, in dem ein Teilprodukt entsteht")]
SW_G = {"den UML-Diagrammen": ["Klassendiagramm", "Use-Case-Diagramm", "Sequenzdiagramm", "Zustandsdiagramm", "Aktivitätsdiagramm"],
        "den Begriffen aus Scrum": ["Sprint", "Product Owner", "Daily Scrum", "Product Backlog", "Sprint Review"],
        "den Testverfahren": ["Modultest", "Integrationstest", "Abnahmetest", "Black-Box-Test", "White-Box-Test"]}
SW_TF = (["Im Wasserfallmodell folgen die Phasen nacheinander.", "Agile Verfahren liefern früh lauffähige Teilprodukte.", "Git speichert die Geschichte aller Änderungen.", "Refactoring ändert das Verhalten des Programms nicht."],
         [("Tests schreibt man erst nach der Auslieferung.", "Man testet während der Entwicklung."), ("Das Lastenheft schreibt der Auftragnehmer.", "Das Lastenheft kommt vom Auftraggeber."),
          ("Ein Sprint dauert immer ein Jahr.", "Ein Sprint dauert meist ein bis vier Wochen."), ("Ein Black-Box-Test kennt den Quelltext.", "Er prüft nur Eingaben und Ausgaben.")])
GE = [("Datenschutz-Grundverordnung (DSGVO)", "EU-Gesetz zum Schutz personenbezogener Daten"), ("personenbezogene Daten", "Daten, die sich einer Person zuordnen lassen"), ("informationelle Selbstbestimmung", "Recht, selbst über die eigenen Daten zu entscheiden"),
      ("Urheberrecht", "schützt Werke wie Texte, Bilder, Musik und Software"), ("Open Source", "Software mit offenem Quelltext"), ("Algorithmus-Bias", "verzerrte Daten führen zu unfairen Entscheidungen"),
      ("Filterblase", "man sieht vor allem Inhalte, die zur eigenen Meinung passen"), ("Deepfake", "mit KI gefälschtes Bild, Video oder Tondokument"), ("digitale Souveränität", "selbstbestimmter Umgang mit digitalen Technologien"),
      ("AI Act", "EU-Verordnung, die KI-Systeme nach ihrem Risiko einstuft")]
GE_G = {"den personenbezogenen Daten": ["Name", "Wohnadresse", "Geburtsdatum", "Handynummer", "IP-Adresse", "Fingerabdruck"],
        "den nicht personenbezogenen Daten": ["Durchschnittstemperatur in Berlin", "Einwohnerzahl einer Stadt", "Anzahl der Schulen in einem Land", "anonymisierte Statistik"]}
GE_TF = (["Die DSGVO gilt in der ganzen EU.", "Man hat ein Recht auf Auskunft über die eigenen gespeicherten Daten.", "KI-Systeme können durch einseitige Trainingsdaten unfair entscheiden.", "Auch Software ist urheberrechtlich geschützt."],
         [("Was im Internet steht, darf man frei verwenden.", "Auch dort gilt das Urheberrecht."), ("Eine IP-Adresse ist nie ein personenbezogenes Datum.", "Sie kann einer Person zugeordnet werden."),
          ("KI-Systeme sind immer neutral.", "Sie übernehmen Verzerrungen aus den Daten."), ("Deepfakes lassen sich immer sofort erkennen.", "Sie sind oft sehr echt.")])


def _u(*a):
    return I(*a)


def UNITS(grade):
    if grade == "klasse-11":
        return [
            _u("A", "objektorientierte-modellierung", "Objektorientierte Modellierung: Klassen und Objekte", "Klassen und Objekte",
               "Die Schülerinnen und Schüler modellieren Sachverhalte mit Klassen, Attributen und Methoden, erzeugen Objekte und lesen Klassendiagramme.",
               "Klassen, Objekte, Attribute, Methoden, Konstruktor, Kapselung, Klassendiagramme und Verweise auf Objekte",
               "Eine Klasse ist der Bauplan, ein Objekt das Exemplar", "Attribute speichern den Zustand, Methoden beschreiben das Verhalten; jedes Objekt hat eigene Attributwerte.",
               ["Eine <b>Klasse</b> legt fest, welche <b>Attribute</b> und <b>Methoden</b> ihre Objekte haben. Der <b>Konstruktor</b> setzt die Anfangswerte.",
                "Jedes <b>Objekt</b> hat eigene Attributwerte. Eine Zuweisung q = p kopiert nur den Verweis, nicht das Objekt.",
                "<b>Kapselung</b>: Attribute werden nur über Methoden wie Getter und Setter geändert."],
               [("Ein Konto hat den Stand 50. Es werden 20 eingezahlt und 30 abgehoben. Wie hoch ist der Stand?", ["50 + 20 = 70.", "70 − 30 = 40."], "40")],
               [("Klasse und Objekt verwechseln.", "Die Klasse ist der Bauplan, das Objekt das konkrete Exemplar."), ("Glauben, q = p erzeuge eine Kopie.", "Beide Namen zeigen auf dasselbe Objekt.")],
               [("Warum Kapselung?", "Ein Objekt kann so selbst prüfen, ob eine Änderung erlaubt ist, etwa kein negativer Kontostand."), ("Was zeigt ein Klassendiagramm?", "Name, Attribute und Methoden einer Klasse sowie Beziehungen zu anderen Klassen.")],
               lambda K: [("Programme mit Klassen", [(K.F(oop), 20)]), ("Begriffe", [(K.P(OO, VQ, VB), 20)]), ("Objekte und Verweise", [(K.F(oop), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*OO_TF, topic="Klassen und Objekte"), 10), (K.TF(*OO_TF, topic="Kapselung"), 10)]),
                          ("Gemischte Übung", [(K.F(oop), 10), (K.P(OO, "Wofür steht {k}?"), 10)])]),
            _u("A", "vererbung-und-polymorphie", "Vererbung und Polymorphie", "Vererbung",
               "Die Schülerinnen und Schüler nutzen Vererbung, überschreiben Methoden und unterscheiden Ist-ein- von Hat-ein-Beziehungen.",
               "Ober- und Unterklassen, Überschreiben, Polymorphie, abstrakte Klassen, Generalisierung und Assoziation",
               "Vererbung ist eine Ist-ein-Beziehung", "Die Unterklasse übernimmt Attribute und Methoden der Oberklasse und kann Methoden überschreiben.",
               ["Eine <b>Unterklasse</b> erbt Attribute und Methoden der <b>Oberklasse</b> und kann sie ergänzen oder <b>überschreiben</b>.",
                "<b>Polymorphie</b>: Derselbe Aufruf, etwa gib_laut(), führt bei Hund und Katze zu verschiedenem Verhalten.",
                "Ein Hund ist ein Tier (Vererbung), ein Auto hat einen Motor (Assoziation)."],
               [("Hund erbt von Tier und überschreibt gib_laut(). Was liefert Hund().gib_laut()?", ["Die Methode der Unterklasse wird verwendet."], "die Methode von Hund")],
               [("Hat-ein als Vererbung modellieren.", "Ein Auto hat einen Motor; das ist keine Vererbung."), ("Die Richtung umdrehen.", "Die Unterklasse erbt von der Oberklasse.")],
               [("Warum Vererbung?", "Gemeinsamer Code steht nur einmal in der Oberklasse."), ("Was ist eine abstrakte Klasse?", "Eine Klasse, von der man keine Objekte erzeugt; sie gibt nur den Rahmen für Unterklassen vor.")],
               lambda K: [("Programme mit Vererbung", [(K.F(vererbung), 20)]), ("Ist-ein oder Hat-ein?", [(K.G(VER_G), 20)]), ("Begriffe", [(K.P(VER, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*VER_TF, topic="Vererbung"), 10), (K.TF(*VER_TF, topic="Polymorphie"), 10)]),
                          ("Gemischte Übung", [(K.F(vererbung), 10), (K.G(VER_G), 10)])]),
            _u("A", "effiziente-sortierverfahren", "Effiziente Sortierverfahren: Mergesort und Quicksort", "Mergesort und Quicksort",
               "Die Schülerinnen und Schüler verfolgen Mergesort und Quicksort, beschreiben das Prinzip Teile und herrsche und vergleichen Laufzeiten.",
               "Teile und herrsche, Zusammenfügen sortierter Listen, Pivotelement, bester und schlechtester Fall, O(n log n) und O(n²)",
               "Teilen, lösen, zusammenfügen", "Mergesort braucht immer O(n log n) Schritte und ist für große Listen viel schneller als Bubblesort.",
               ["<b>Mergesort</b> halbiert die Liste, sortiert die Hälften rekursiv und <b>fügt</b> sie zusammen.",
                "<b>Quicksort</b> wählt ein <b>Pivot</b> und teilt in kleinere und größere Werte; im schlechtesten Fall ist er quadratisch.",
                "Bei n Elementen gibt es log₂ n Teilungsebenen."],
               [("Füge [2, 7, 9] und [3, 4, 10] zusammen.", ["Immer das kleinere der beiden vorderen Elemente nehmen."], "[2, 3, 4, 7, 9, 10]")],
               [("Unsortierte Listen zusammenfügen.", "Zusammengefügt werden nur sortierte Teillisten."), ("O(n log n) und O(n²) verwechseln.", "Bubblesort ist quadratisch.")],
               [("Welches Verfahren nutzt Python?", "sorted() verwendet Timsort, eine Mischung aus Mergesort und Insertionsort."), ("Wann ist Quicksort langsam?", "Wenn das Pivot immer das kleinste oder größte Element ist, etwa bei schon sortierten Listen.")],
               lambda K: [("Zusammenfügen und Teilen", [(K.F(mergeq), 20)]), ("Einfache Verfahren", [(K.F(D.bubble), 7), (K.F(D.selection), 7), (K.F(D.insertion), 6)]),
                          ("Begriffe", [(K.P(SRT, VQ, VB), 20)]), ("Richtig oder falsch?", [(K.TF(*SRT_TF, topic="Sortierverfahren"), 10), (K.TF(*SRT_TF, topic="Laufzeiten"), 10)]),
                          ("Gemischte Übung", [(K.F(mergeq), 10), (K.F(komplex), 10)])]),
            _u("A", "rekursive-algorithmen", "Rekursion und rekursive Algorithmen", "Rekursion",
               "Die Schülerinnen und Schüler schreiben und verfolgen rekursive Funktionen, bestimmen Abbruchbedingungen und vergleichen Rekursion und Iteration.",
               "Selbstaufruf, Abbruchbedingung, Aufrufstapel, Fakultät, Fibonacci, Potenz, Teile und herrsche und Iteration",
               "Jede Rekursion braucht eine Abbruchbedingung", "Bei jedem Aufruf wird das Problem kleiner, bis der einfachste Fall direkt gelöst wird.",
               ["Eine <b>rekursive</b> Funktion ruft sich selbst mit einem kleineren Problem auf.", "Die <b>Abbruchbedingung</b> beendet die Rekursion; ohne sie läuft der Aufrufstapel über.",
                "Jede Rekursion lässt sich auch mit einer Schleife schreiben (<b>Iteration</b>)."],
               [("Berechne fak(4) mit fak(n) = n · fak(n − 1) und fak(1) = 1.", ["fak(4) = 4 · fak(3).", "= 4 · 3 · 2 · 1."], "24")],
               [("Die Abbruchbedingung vergessen.", "Dann ruft sich die Funktion endlos auf."), ("Das Problem nicht verkleinern.", "Der Parameter muss sich dem Abbruchfall nähern.")],
               [("Ist Rekursion langsamer?", "Oft etwas, weil jeder Aufruf Speicher auf dem Stapel braucht; manche Probleme sind rekursiv aber viel leichter zu lösen."),
                ("Was ist Backtracking?", "Eine Suche, die Teillösungen rekursiv ausprobiert und bei Sackgassen zurückgeht, etwa beim Lösen eines Sudokus.")],
               lambda K: [("Rekursive Programme", [(K.F(D.rekursion), 12), (K.F(rek2), 8)]), ("Begriffe", [(K.P(REK + [("Backtracking", "Teillösungen ausprobieren und bei Sackgassen zurückgehen")], VQ, VB), 20)]),
                          ("Programme verfolgen", [(K.F(rek2), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*REK_TF, topic="Rekursion"), 10), (K.TF(*REK_TF, topic="rekursive Funktionen"), 10)]),
                          ("Gemischte Übung", [(K.F(D.rekursion), 8), (K.F(rek2), 12)])]),
            _u("I", "zahlendarstellung-im-computer", "Zahlen- und Zeichendarstellung im Computer", "Zahlendarstellung",
               "Die Schülerinnen und Schüler stellen ganze Zahlen im Zweierkomplement und Kommazahlen als Gleitkommazahlen dar und erklären Rundungsfehler und Zeichencodierungen.",
               "Bit und Wertebereich, Zweierkomplement, Überlauf, Gleitkommazahlen, Rundungsfehler, Hexadezimalsystem, Unicode und UTF-8",
               "Mit n Bit gibt es 2ⁿ Werte", "Ganze Zahlen werden im Zweierkomplement gespeichert, Kommazahlen als Gleitkommazahlen mit möglichen Rundungsfehlern.",
               ["Mit <b>n Bit</b> gibt es 2<sup>n</sup> Kombinationen; im <b>Zweierkomplement</b> reicht der Bereich von −2<sup>n−1</sup> bis 2<sup>n−1</sup> − 1.",
                "<b>Gleitkommazahlen</b> bestehen aus Vorzeichen, Mantisse und Exponent; Zahlen wie 0,1 sind nicht exakt darstellbar.", "<b>UTF-8</b> speichert Unicode-Zeichen mit 1 bis 4 Byte."],
               [("Wie lautet −5 im 8-Bit-Zweierkomplement?", ["5 = 00000101.", "Umkehren: 11111010.", "Plus 1: 11111011."], "11111011")],
               [("Beim Zweierkomplement die 1 vergessen.", "Erst umkehren, dann 1 addieren."), ("Gleitkommazahlen mit == vergleichen.", "Besser prüfen, ob die Differenz sehr klein ist.")],
               [("Warum ist 0,1 + 0,2 nicht genau 0,3?", "0,1 und 0,2 sind binär periodisch und werden gerundet."), ("Warum gibt es Unicode?", "ASCII kennt nur 128 Zeichen; Unicode umfasst die Schriftzeichen aller Sprachen.")],
               lambda K: [("Wertebereiche und Gleitkomma", [(K.F(ieee), 20)]), ("Zweierkomplement", [(K.F(D.zweierkomplement), 14), (K.F(D.hex_q), 6)]),
                          ("Begriffe", [(K.P(ZD, VQ, VB), 20)]), ("Richtig oder falsch?", [(K.TF(*ZD_TF, topic="Zahlendarstellung"), 10), (K.TF(*ZD_TF, topic="Zeichencodierung"), 10)]),
                          ("Gemischte Übung", [(K.F(ieee), 10), (K.F(D.bin_add), 10)])]),
            _u("IS", "boolesche-algebra-und-schaltnetze", "Boolesche Algebra und Schaltnetze", "Boolesche Algebra",
               "Die Schülerinnen und Schüler vereinfachen boolesche Ausdrücke mit Rechenregeln, stellen Wahrheitstabellen auf und beschreiben Schaltnetze wie den Halbaddierer.",
               "UND, ODER, NICHT, XOR, Regeln von De Morgan, Absorption, Wahrheitstabellen, Tautologie, NAND und Halbaddierer",
               "¬(A ∧ B) = ¬A ∨ ¬B", "Mit den Regeln der booleschen Algebra lassen sich Ausdrücke und damit Schaltungen vereinfachen.",
               ["<b>Konjunktion</b> (∧), <b>Disjunktion</b> (∨) und <b>Negation</b> (¬) sind die Grundoperationen; XOR ist wahr, wenn genau ein Eingang 1 ist.",
                "<b>De Morgan</b>: ¬(A ∧ B) = ¬A ∨ ¬B und ¬(A ∨ B) = ¬A ∧ ¬B. <b>Absorption</b>: A ∧ (A ∨ B) = A.", "Ein <b>Halbaddierer</b> bildet die Summe mit XOR und den Übertrag mit AND."],
               [("Vereinfache ¬(A ∨ B).", ["De Morgan anwenden."], "¬A ∧ ¬B")],
               [("Bei De Morgan den Operator nicht tauschen.", "Aus ∧ wird ∨ und umgekehrt."), ("Zeilen der Wahrheitstabelle falsch zählen.", "Bei n Variablen sind es 2ⁿ Zeilen.")],
               [("Wozu boolesche Algebra?", "Vereinfachte Ausdrücke ergeben Schaltungen mit weniger Gattern."), ("Warum ist NAND besonders?", "Aus NAND-Gattern allein lässt sich jede logische Schaltung bauen.")],
               lambda K: [("Ausdrücke vereinfachen", [(K.F(boole), 20)]), ("Logik in Python", [(K.F(D.logik), 14), (K.F(D.wahrheitstabelle), 6)]), ("Begriffe", [(K.P(BOOL, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*BOOL_TF, topic="boolesche Algebra"), 10), (K.TF(*BOOL_TF, topic="Schaltnetze"), 10)]),
                          ("Gemischte Übung", [(K.F(boole), 12), (K.P(BOOL, "Wofür steht {k}?"), 8)])]),
        ]
    if grade == "klasse-12":
        return [
            _u("I", "abstrakte-datentypen", "Abstrakte Datentypen: Stapel, Schlange und Liste", "Abstrakte Datentypen",
               "Die Schülerinnen und Schüler beschreiben Stapel, Schlange und verkettete Liste als abstrakte Datentypen, verfolgen ihre Operationen und wählen passende Strukturen.",
               "abstrakte Datentypen, Stapel und Schlange, push, pop, enqueue, dequeue, verkettete Listen, Arrays und Dictionaries",
               "Stapel: LIFO, Schlange: FIFO", "Ein abstrakter Datentyp legt Operationen fest; wie sie umgesetzt werden, bleibt verborgen.",
               ["Ein <b>abstrakter Datentyp</b> beschreibt Daten und Operationen, nicht die Umsetzung.", "<b>Stapel</b>: push und pop arbeiten oben (LIFO). <b>Schlange</b>: hinten einfügen, vorne entnehmen (FIFO).",
                "In einer <b>verketteten Liste</b> zeigt jedes Element auf seinen Nachfolger."],
               [("Leerer Stapel: push(3), push(5), pop(), push(8). Was liegt oben?", ["Nach pop liegt 3 oben.", "Dann kommt 8 darauf."], "8")],
               [("Stapel und Schlange verwechseln.", "Stapel LIFO, Schlange FIFO."), ("Direkten Zugriff in einer verketteten Liste erwarten.", "Man muss sie vom Anfang an durchlaufen.")],
               [("Wo nutzt der Computer Stapel?", "Beim Aufrufstapel von Funktionen, beim Rückgängig-Machen und beim Prüfen von Klammern."), ("Wann ist eine verkettete Liste besser als ein Array?", "Wenn man oft in der Mitte einfügt oder löscht.")],
               lambda K: [("Stapel und Schlange", [(K.F(D.stapel), 20)]), ("Anwendungen", [(K.G(ADT_G), 20)]), ("Begriffe", [(K.P(ADT, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*ADT_TF, topic="Stapel und Schlangen"), 10), (K.TF(*ADT_TF, topic="Datenstrukturen"), 10)]),
                          ("Gemischte Übung", [(K.F(D.stapel), 10), (K.G(ADT_G), 10)])]),
            _u("I", "baeume-und-suchbaeume", "Bäume und binäre Suchbäume", "Binäre Suchbäume",
               "Die Schülerinnen und Schüler bauen binäre Suchbäume auf, durchlaufen sie in Pre-, In- und Postorder und schätzen den Aufwand für die Suche ab.",
               "Wurzel, Knoten, Blätter, Höhe, binäre Suchbäume, Einfügen, Traversierungen und Suchaufwand",
               "Links kleiner, rechts größer", "Inorder liefert die Werte eines Suchbaums sortiert; in einem ausgeglichenen Baum dauert die Suche O(log n).",
               ["Im <b>binären Suchbaum</b> stehen links kleinere, rechts größere Werte. Neue Werte wandern von der Wurzel nach unten.",
                "<b>Preorder</b>: Wurzel, links, rechts. <b>Inorder</b>: links, Wurzel, rechts. <b>Postorder</b>: links, rechts, Wurzel.", "Die <b>Höhe</b> bestimmt, wie viele Vergleiche eine Suche höchstens braucht."],
               [("Füge 5, 3, 8, 1 in einen leeren Suchbaum ein. Inorder?", ["5 ist die Wurzel, 3 links, 8 rechts, 1 links von 3."], "[1, 3, 5, 8]")],
               [("Kleinere Werte rechts einfügen.", "Kleinere Werte gehören nach links."), ("Pre- und Postorder verwechseln.", "Pre: Wurzel zuerst, Post: Wurzel zuletzt.")],
               [("Warum sollte ein Suchbaum ausgeglichen sein?", "Sonst entartet er zu einer Liste und die Suche dauert O(n)."), ("Wo kommen Bäume vor?", "Bei Ordnerstrukturen, im HTML-Dokument (DOM) und in Datenbank-Indizes.")],
               lambda K: [("Suchbäume aufbauen", [(K.F(baum), 20)]), ("Begriffe", [(K.P(BM, VQ, VB), 20)]), ("Traversierungen", [(K.F(baum), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*BM_TF, topic="Bäume"), 10), (K.TF(*BM_TF, topic="Suchbäume"), 10)]),
                          ("Gemischte Übung", [(K.F(baum), 10), (K.P(BM, "Wofür steht {k}?"), 10)])]),
            _u("A", "graphen-und-graphenalgorithmen", "Graphen und Graphenalgorithmen", "Graphenalgorithmen",
               "Die Schülerinnen und Schüler stellen Graphen als Adjazenzliste und -matrix dar, verfolgen Breiten- und Tiefensuche und bestimmen kürzeste Wege mit Dijkstra.",
               "Knoten und Kanten, gerichtete und gewichtete Graphen, Adjazenzmatrix und -liste, Breitensuche, Tiefensuche und Dijkstra-Algorithmus",
               "Breitensuche mit Schlange, Tiefensuche mit Stapel", "Dijkstra wählt immer den Knoten mit dem kleinsten bekannten Abstand und verbessert die Abstände seiner Nachbarn.",
               ["Ein <b>Graph</b> besteht aus Knoten und Kanten; gespeichert wird er als <b>Adjazenzliste</b> oder <b>Adjazenzmatrix</b>.",
                "Die <b>Breitensuche</b> besucht ebenenweise (Schlange), die <b>Tiefensuche</b> geht erst in die Tiefe (Stapel oder Rekursion).",
                "<b>Dijkstra</b> findet kürzeste Wege in Graphen mit nichtnegativen Gewichten."],
               [("Kanten A–B: 4, A–C: 1, C–B: 2. Kürzester Weg A nach B?", ["Direkt 4.", "Über C: 1 + 2 = 3."], "3")],
               [("Die direkte Kante für den kürzesten Weg halten.", "Ein Umweg kann kürzer sein."), ("Breiten- und Tiefensuche verwechseln.", "Breitensuche ebenenweise, Tiefensuche in die Tiefe.")],
               [("Wo werden Graphen genutzt?", "In Navigationssystemen, sozialen Netzwerken und im Routing des Internets."), ("Warum keine negativen Gewichte bei Dijkstra?", "Ein fertiger Knoten könnte später noch einen kürzeren Weg bekommen.")],
               lambda K: [("Breiten- und Tiefensuche", [(K.F(graph), 20)]), ("Kürzeste Wege mit Dijkstra", [(K.F(dijkstra), 20)]), ("Begriffe", [(K.P(GR, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*GR_TF, topic="Graphen"), 10), (K.TF(*GR_TF, topic="Graphenalgorithmen"), 10)]),
                          ("Gemischte Übung", [(K.F(graph), 10), (K.F(dijkstra), 10)])]),
            _u("I", "relationale-datenbanken-und-sql", "Relationale Datenbanken: Modellierung und SQL", "Datenbanken und SQL",
               "Die Schülerinnen und Schüler modellieren Datenbanken mit dem ER-Modell, überführen es in Tabellen, normalisieren und formulieren SQL-Abfragen über mehrere Tabellen.",
               "ER-Modell, Kardinalitäten, Primär- und Fremdschlüssel, Normalisierung, Redundanz, JOIN, GROUP BY und Aggregatfunktionen",
               "JOIN verknüpft Tabellen über Schlüssel", "Ein Fremdschlüssel verweist auf den Primärschlüssel einer anderen Tabelle; so vermeidet man Redundanz.",
               ["Das <b>ER-Modell</b> zeigt Entitätstypen, Attribute und Beziehungen (1:1, 1:n, n:m). Eine n:m-Beziehung braucht eine Zwischentabelle.",
                "<b>Normalisierung</b> zerlegt Tabellen, sodass Daten nicht mehrfach gespeichert werden.", "<b>JOIN … ON</b> verknüpft Zeilen mit gleichem Schlüssel; <b>GROUP BY</b> mit COUNT, SUM, AVG fasst zusammen."],
               [("Wie zählt man die Schülerinnen und Schüler je Kurs?", ["Nach KursID gruppieren.", "Zeilen je Gruppe zählen."], "SELECT KursID, COUNT(*) FROM Schueler GROUP BY KursID;")],
               [("Die ON-Bedingung beim JOIN weglassen.", "Dann wird jede Zeile mit jeder kombiniert."), ("WHERE und GROUP BY verwechseln.", "WHERE filtert Zeilen, GROUP BY bildet Gruppen.")],
               [("Warum mehrere Tabellen?", "Damit Daten nur einmal gespeichert und Änderungsfehler vermieden werden."), ("Was ist eine Update-Anomalie?", "Wird ein mehrfach gespeicherter Wert nur an einer Stelle geändert, widersprechen sich die Daten.")],
               lambda K: [("JOIN und GROUP BY", [(K.F(joinq), 20)]), ("Abfragen mit SELECT", [(K.F(D.sql), 14), (K.F(D.sql_wahl), 6)]), ("Begriffe", [(K.P(DB, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*DB_TF, topic="Datenbanken"), 10), (K.TF(*DB_TF, topic="SQL"), 10)]),
                          ("Gemischte Übung", [(K.F(joinq), 10), (K.F(D.sql), 10)])]),
            _u("IS", "netzwerke-und-protokolle", "Netzwerke, Schichtenmodell und Protokolle", "Netzwerke",
               "Die Schülerinnen und Schüler erklären das TCP/IP-Schichtenmodell, vergleichen TCP und UDP und berechnen Netz- und Hostanteile von IP-Adressen.",
               "Schichtenmodell, Anwendungs-, Transport- und Internetschicht, TCP, UDP, Ports, DNS, Router, IP-Adressen und Subnetzmasken",
               "Jede Schicht hat ihre eigene Aufgabe", "TCP sichert die Übertragung ab, IP leitet Pakete weiter; die Subnetzmaske trennt Netz- und Hostteil.",
               ["Im <b>TCP/IP-Modell</b> regelt die Anwendungsschicht (HTTP, DNS), die Transportschicht (TCP, UDP) und die Internetschicht (IP) je eine Aufgabe.",
                "<b>TCP</b> bestätigt und ordnet Pakete, <b>UDP</b> sendet schneller ohne Bestätigung.", "Bei <b>/24</b> bilden 24 Bit das Netz; für Hosts bleiben 2<sup>8</sup> − 2 = 254 Adressen."],
               [("Wie viele Hosts passen in ein /26-Netz?", ["32 − 26 = 6 Bit.", "2⁶ − 2."], "62")],
               [("Netz- und Broadcastadresse mitzählen.", "Sie sind keine Hostadressen."), ("DNS und DHCP verwechseln.", "DNS übersetzt Namen, DHCP vergibt Adressen.")],
               [("Warum Schichten?", "Jede Schicht kann unabhängig verbessert werden, etwa WLAN statt Kabel."), ("Warum nutzt Streaming oft UDP?", "Ein verlorenes Bild ist weniger schlimm als eine Verzögerung.")],
               lambda K: [("Subnetze", [(K.F(subnetz), 20)]), ("Begriffe", [(K.P(NW, VQ, VB), 20)]), ("Adressen und Übertragung", [(K.F(subnetz), 10), (K.F(D.einheiten), 10)]),
                          ("Richtig oder falsch?", [(K.TF(*NW_TF, topic="Netzwerke"), 10), (K.TF(*NW_TF, topic="Protokolle"), 10)]),
                          ("Gemischte Übung", [(K.P(NW, "Wofür steht {k}?"), 10), (K.F(subnetz), 10)])]),
            _u("G", "kryptologie-und-rsa", "Kryptologie: symmetrische und asymmetrische Verfahren", "Kryptologie",
               "Die Schülerinnen und Schüler vergleichen symmetrische und asymmetrische Verfahren, rechnen RSA mit kleinen Zahlen und erklären Signaturen, Hashwerte und Zertifikate.",
               "Caesar und Vigenère, symmetrische Verfahren, öffentlicher und privater Schlüssel, RSA, Modulo-Rechnung, digitale Signaturen, Hashfunktionen und Zertifikate",
               "Öffentlich verschlüsseln, privat entschlüsseln", "RSA ist sicher, weil sich große Zahlen nur sehr schwer in ihre Primfaktoren zerlegen lassen.",
               ["<b>Symmetrisch</b>: ein gemeinsamer Schlüssel. <b>Asymmetrisch</b>: öffentlicher und privater Schlüssel.",
                "<b>RSA</b>: n = p · q, φ(n) = (p − 1)(q − 1), e und d mit e · d mod φ(n) = 1; c = m<sup>e</sup> mod n, m = c<sup>d</sup> mod n.",
                "Eine <b>Signatur</b> entsteht mit dem privaten Schlüssel; jeder prüft sie mit dem öffentlichen."],
               [("p = 3, q = 11. Wie groß sind n und φ(n)?", ["n = 3 · 11 = 33.", "φ(n) = 2 · 10 = 20."], "33 und 20")],
               [("Den privaten Schlüssel weitergeben.", "Nur der öffentliche Schlüssel wird verteilt."), ("φ(n) mit n verwechseln.", "φ(n) = (p − 1)(q − 1).")],
               [("Warum kombiniert man beide Verfahren?", "Asymmetrisch wird ein Schlüssel ausgetauscht, dann wird schnell symmetrisch verschlüsselt, etwa bei HTTPS."),
                ("Was ist ein Hashwert?", "Ein kurzer Fingerabdruck einer Nachricht; schon kleine Änderungen ergeben einen ganz anderen Wert.")],
               lambda K: [("RSA rechnen", [(K.F(rsa), 20)]), ("Klassische Verfahren", [(K.F(D.caesar), 20)]), ("Begriffe", [(K.P(KR, VQ, VB), 20)]),
                          ("Richtig oder falsch?", [(K.TF(*KR_TF, topic="Verschlüsselung"), 10), (K.TF(*KR_TF, topic="RSA"), 10)]),
                          ("Gemischte Übung", [(K.F(rsa), 10), (K.P(KR, "Wofür steht {k}?"), 10)])]),
        ]
    return [
        _u("S", "formale-sprachen-und-grammatiken", "Formale Sprachen und Grammatiken", "Formale Sprachen",
           "Die Schülerinnen und Schüler beschreiben formale Sprachen mit Grammatiken, leiten Wörter ab und prüfen, ob ein Wort zu einer Sprache gehört.",
           "Alphabet, Wort, formale Sprache, Grammatik, Terminale und Nichtterminale, Startsymbol, Ableitung, reguläre Sprachen und Syntaxdiagramme",
           "Regeln erzeugen die Wörter einer Sprache", "Eine Grammatik ersetzt Nichtterminale so lange, bis nur noch Terminale übrig sind.",
           ["Eine <b>Grammatik</b> besteht aus Terminalen, Nichtterminalen, Regeln und einem <b>Startsymbol</b>.", "Eine <b>Ableitung</b> wendet Regeln an, bis das Wort nur noch Terminale enthält.",
            "Die Sprache aⁿbⁿ braucht Rekursion in der Mitte und ist <b>nicht regulär</b>."],
           [("Leite aabb mit S → aSb | ab ab.", ["S ⇒ aSb.", "⇒ aabb."], "aabb")],
           [("Nichtterminale im fertigen Wort stehen lassen.", "Alle Nichtterminale werden ersetzt."), ("Jede Sprache für regulär halten.", "aⁿbⁿ ist nicht regulär.")],
           [("Wozu Grammatiken?", "Programmiersprachen werden mit Grammatiken festgelegt; der Compiler prüft danach die Syntax."), ("Was ist ein Syntaxdiagramm?", "Eine grafische Darstellung der Regeln, die man wie einen Weg abläuft.")],
           lambda K: [("Wörter einer Grammatik", [(K.F(grammatik), 20)]), ("Begriffe", [(K.P(FS, VQ, VB), 20)]), ("Ableitungen prüfen", [(K.F(grammatik), 20)]),
                      ("Richtig oder falsch?", [(K.TF(*FS_TF, topic="formale Sprachen"), 10), (K.TF(*FS_TF, topic="Grammatiken"), 10)]),
                      ("Gemischte Übung", [(K.F(grammatik), 10), (K.P(FS, "Wofür steht {k}?"), 10)])]),
        _u("S", "endliche-automaten-und-kellerautomaten", "Endliche Automaten, Kellerautomaten und Turingmaschinen", "Automaten",
           "Die Schülerinnen und Schüler entwerfen deterministische endliche Automaten, prüfen Wörter und vergleichen sie mit Kellerautomaten und Turingmaschinen.",
           "DEA und NEA, Zustände und Übergänge, Übergangstabellen, Mealy-Automaten, Kellerautomaten und Turingmaschinen",
           "Entscheidend ist der Zustand nach dem letzten Zeichen", "Ein DEA hat zu jedem Zustand und Zeichen genau einen Übergang; ein Kellerautomat hat zusätzlich einen Stapel.",
           ["Ein <b>DEA</b> liest ein Wort Zeichen für Zeichen und wechselt den Zustand; endet er in einem <b>Endzustand</b>, wird das Wort angenommen.",
            "Ein <b>Kellerautomat</b> hat einen Stapel und kann so aⁿbⁿ oder Klammerausdrücke prüfen.", "Eine <b>Turingmaschine</b> mit unendlichem Band kann alles berechnen, was ein Computer kann."],
           [("Ein DEA akzeptiert Wörter, die auf b enden. Wird abab angenommen?", ["Das letzte Zeichen ist b."], "ja")],
           [("Ein Wort annehmen, weil der Automat unterwegs einen Endzustand berührt.", "Es zählt nur der Zustand am Ende."), ("Fehlende Übergänge übersehen.", "Ein DEA braucht zu jedem Zeichen einen Übergang.")],
           [("Wo stecken Automaten im Alltag?", "In Ampeln, Fahrkartenautomaten, Aufzügen und in der Texterkennung mit regulären Ausdrücken."),
            ("Was kann ein endlicher Automat nicht?", "Er kann nicht beliebig weit zählen, etwa prüfen, ob gleich viele a und b vorkommen.")],
           lambda K: [("Wörter prüfen", [(K.F(D.automat), 20)]), ("Begriffe", [(K.P(AT, VQ, VB), 20)]), ("Grammatik und Automat", [(K.F(grammatik), 10), (K.F(D.automat), 10)]),
                      ("Richtig oder falsch?", [(K.TF(*AT_TF, topic="Automaten"), 10), (K.TF(*AT_TF, topic="Turingmaschinen"), 10)]),
                      ("Gemischte Übung", [(K.F(D.automat), 10), (K.P(AT, "Wofür steht {k}?"), 10)])]),
        _u("S", "berechenbarkeit-und-komplexitaet", "Berechenbarkeit und Komplexität", "Berechenbarkeit",
           "Die Schülerinnen und Schüler erklären Grenzen der Berechenbarkeit am Halteproblem, ordnen Algorithmen Laufzeitklassen zu und unterscheiden P und NP.",
           "Turingmaschine, Church-Turing-These, Entscheidbarkeit, Halteproblem, Laufzeitklassen, exponentielles Wachstum, P, NP und Heuristiken",
           "Es gibt Probleme, die kein Algorithmus löst", "Das Halteproblem ist unentscheidbar; viele andere Probleme sind lösbar, aber für große Eingaben zu aufwendig.",
           ["Ein Problem ist <b>entscheidbar</b>, wenn ein Algorithmus es für jede Eingabe in endlicher Zeit beantwortet. Das <b>Halteproblem</b> ist es nicht.",
            "Laufzeitklassen: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ). Exponentielle Verfahren sind für große n unbrauchbar.",
            "<b>P</b>: in Polynomialzeit lösbar. <b>NP</b>: Lösungen in Polynomialzeit überprüfbar. Ob P = NP gilt, ist offen."],
           [("Wie viele Teilmengen haben 20 Gegenstände?", ["Jeder ist dabei oder nicht.", "2²⁰."], "1 048 576")],
           [("Unentscheidbar mit schwer verwechseln.", "Unentscheidbare Probleme löst kein Algorithmus, auch nicht mit mehr Zeit."), ("O(2ⁿ) unterschätzen.", "Schon bei n = 60 ist es unvorstellbar groß.")],
           [("Warum ist das Halteproblem wichtig?", "Es zeigt, dass kein Programm alle Programme auf Endlosschleifen prüfen kann."), ("Was tut man bei NP-schweren Problemen?", "Man nutzt Heuristiken oder Näherungen, die schnell gute Lösungen liefern.")],
           lambda K: [("Laufzeitklassen", [(K.F(komplex), 20)]), ("Entscheidbar oder nicht?", [(K.F(halte), 14), (K.P(BE, VQ, VB), 6)]), ("Begriffe", [(K.P(BE, VQ, VB), 20)]),
                      ("Richtig oder falsch?", [(K.TF(*BE_TF, topic="Berechenbarkeit"), 10), (K.TF(*BE_TF, topic="Komplexität"), 10)]),
                      ("Gemischte Übung", [(K.F(komplex), 10), (K.P(BE, "Wofür steht {k}?"), 6), (K.F(halte), 4)])]),
        _u("IS", "rechnerarchitektur-und-maschinensprache", "Rechnerarchitektur und Maschinensprache", "Rechnerarchitektur",
           "Die Schülerinnen und Schüler beschreiben die Von-Neumann-Architektur, den Befehlszyklus und verfolgen einfache Maschinenprogramme.",
           "Von-Neumann-Architektur, Steuerwerk, Rechenwerk, Register, Akkumulator, Befehlszähler, Bus, Cache, Befehlszyklus und Assembler",
           "Holen, Dekodieren, Ausführen", "In der Von-Neumann-Architektur liegen Programm und Daten im selben Speicher; der Prozessor arbeitet Befehl für Befehl.",
           ["Die <b>CPU</b> besteht aus <b>Steuerwerk</b>, <b>Rechenwerk</b> und <b>Registern</b>; über den <b>Bus</b> ist sie mit dem Speicher verbunden.",
            "<b>Befehlszyklus</b>: Befehl holen, dekodieren, ausführen; der <b>Befehlszähler</b> zeigt auf den nächsten Befehl.", "In <b>Assembler</b> steht das Ergebnis im <b>Akkumulator</b>: LOAD 5, ADD 3 ergibt 8."],
           [("LOAD 7, ADD 5, SUB 2. Was steht im Akkumulator?", ["7.", "12.", "10."], "10")],
           [("Steuerwerk und Rechenwerk verwechseln.", "Das Steuerwerk steuert, das Rechenwerk rechnet."), ("Register für langsam halten.", "Register sind der schnellste Speicher.")],
           [("Warum gibt es Caches?", "Der Arbeitsspeicher ist viel langsamer als der Prozessor; der Cache hält häufig benutzte Daten bereit."), ("Was macht ein Compiler?", "Er übersetzt Quelltext in Maschinensprache.")],
           lambda K: [("Maschinenprogramme", [(K.F(asm), 20)]), ("Begriffe", [(K.P(RA, VQ, VB), 20)]), ("Akkumulator verfolgen", [(K.F(asm), 10), (K.F(D.bin_add), 10)]),
                      ("Richtig oder falsch?", [(K.TF(*RA_TF, topic="Rechnerarchitektur"), 10), (K.TF(*RA_TF, topic="den Prozessor"), 10)]),
                      ("Gemischte Übung", [(K.P(RA, "Wofür steht {k}?"), 10), (K.F(asm), 10)])]),
        _u("IS", "softwareentwicklung-und-projekte", "Softwareentwicklung und Projektarbeit", "Softwareentwicklung",
           "Die Schülerinnen und Schüler planen Softwareprojekte mit Vorgehensmodellen, nutzen UML, Tests und Versionsverwaltung und arbeiten im Team.",
           "Wasserfallmodell, agile Entwicklung und Scrum, Lasten- und Pflichtenheft, UML-Diagramme, Tests, Versionsverwaltung und Refactoring",
           "Planen, umsetzen, testen, verbessern", "Agile Verfahren liefern in kurzen Sprints lauffähige Teilprodukte und passen sie an Rückmeldungen an.",
           ["Im <b>Wasserfallmodell</b> folgen Analyse, Entwurf, Umsetzung und Test nacheinander; <b>agil</b> wird in kurzen Zyklen gearbeitet.",
            "<b>UML-Diagramme</b> wie Klassen- und Use-Case-Diagramme helfen bei Planung und Absprache.", "<b>Tests</b> und <b>Versionsverwaltung</b> mit Git sichern die Qualität im Team."],
           [("Wer schreibt das Lastenheft?", ["Es beschreibt die Wünsche der Auftraggeber."], "der Auftraggeber")],
           [("Erst am Ende testen.", "Fehler sind früh viel billiger zu beheben."), ("Lasten- und Pflichtenheft verwechseln.", "Lastenheft: was; Pflichtenheft: wie.")],
           [("Warum Git?", "Jede Änderung ist nachvollziehbar und mehrere Personen können gleichzeitig am Code arbeiten."), ("Was ist ein Product Owner?", "Die Person, die in Scrum die Anforderungen verwaltet und Prioritäten setzt.")],
           lambda K: std(K, SW, SW_G, SW_TF, "Softwareentwicklung", "Projektarbeit")),
        _u("G", "informatik-und-gesellschaft", "Informatik und Gesellschaft: Datenschutz, KI und Recht", "Informatik und Gesellschaft",
           "Die Schülerinnen und Schüler beurteilen Chancen und Risiken von Informatiksystemen, kennen Datenschutz und Urheberrecht und diskutieren den Einsatz von KI.",
           "DSGVO und personenbezogene Daten, informationelle Selbstbestimmung, Urheberrecht und Lizenzen, KI und Bias, Filterblasen, Deepfakes und der AI Act",
           "Daten gehören den Menschen, die sie betreffen", "Die DSGVO schützt personenbezogene Daten; KI-Systeme können durch einseitige Daten unfair entscheiden.",
           ["<b>Personenbezogene Daten</b> lassen sich einer Person zuordnen; die <b>DSGVO</b> regelt, wer sie wie verarbeiten darf.",
            "Das <b>Urheberrecht</b> schützt Texte, Bilder, Musik und Software; Lizenzen wie Creative Commons regeln die Nutzung.", "KI kann <b>Bias</b> aus Daten übernehmen; der <b>AI Act</b> stuft KI nach Risiko ein."],
           [("Ist eine IP-Adresse ein personenbezogenes Datum?", ["Sie lässt sich einem Anschluss und damit einer Person zuordnen."], "ja")],
           [("Annehmen, Daten im Internet seien frei nutzbar.", "Auch dort gelten Urheberrecht und Datenschutz."), ("KI für neutral halten.", "Sie spiegelt die Daten, aus denen sie gelernt hat.")],
           [("Welche Rechte gibt mir die DSGVO?", "Unter anderem Auskunft, Berichtigung und Löschung der eigenen Daten."), ("Was ist eine Filterblase?", "Algorithmen zeigen vor allem Inhalte, die zu den bisherigen Vorlieben passen.")],
           lambda K: std(K, GE, GE_G, GE_TF, "Datenschutz", "künstliche Intelligenz")),
    ]
