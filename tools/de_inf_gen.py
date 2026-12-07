# -*- coding: utf-8 -*-
"""Deutschland / Informatik: Aufgaben-Generatoren (deutsch). fn(R) -> item oder None.
Python-Code über cs_code (Dialekt "py"), Blöcke und Roboter für Klasse 5–6."""
import math
from de_sci import it, nq, num
import cs_code as C
from cs_code import V, O
import cs_gen as G

NB = " "
IND = NB * 4
L4 = "ABCD"


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def code(lines):
    return "<span class='code'>" + "<br>".join(x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("  ", NB + NB) for x in lines) + "</span>"


def py(prog):
    return C.html(prog, "py")


def out1(prog):
    o = C.run(prog, "py")
    return o[-1] if o else None


AUSGABE = "Was gibt das Programm aus?"


def pnum(prog, wrongs, e):
    a = out1(prog)
    try:
        av = int(a)
    except (TypeError, ValueError):
        return None
    return nq(py(prog) + AUSGABE, av, wrongs, "", e)


def lst(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


# ------------------------------------------------------------ Roboter (Klasse 5–6)
def rel_text(prog):
    return ", ".join("drehe rechts" if c == "TR" else "drehe links" if c == "TL" else "gehe %d vor" % c for c in prog)


def roboter(R, W=5, H=4):
    for _ in range(80):
        p = (R.randrange(W), R.randrange(H))
        f = R.choice("UDLR")
        prog = [R.randint(1, 3)]
        for _ in range(R.randint(1, 2)):
            prog += [R.choice(["TR", "TL"]), R.randint(1, 3)]
        e = G.walk_rel(p, f, prog, W, H)
        if e and e != p:
            break
    else:
        return None
    cand = set()
    sw = {"TR": "TL", "TL": "TR"}
    for i, c in enumerate(prog):
        alts = [prog[:i] + [sw[c]] + prog[i + 1:]] if c in sw else [prog[:i] + [c + 1] + prog[i + 1:], prog[:i] + [max(1, c - 1)] + prog[i + 1:]]
        for a in alts:
            q = G.walk_rel(p, f, a, W, H)
            if q and q != e and q != p:
                cand.add(q)
    if len(cand) < 3:
        return None
    wrong = R.sample(sorted(cand), 3)
    cells = [e] + wrong
    R.shuffle(cells)
    mk = {c: L4[i] for i, c in enumerate(cells)}
    q = ("<div class='qfig'>%s</div>Der Roboter schaut in Richtung des roten Pfeils. Er führt dieses Programm aus:<br><b>%s</b><br>Auf welchem Feld bleibt er stehen?"
         % (G.grid_svg(W, H, p, f, None, mk), rel_text(prog)))
    return it(q, "Feld " + mk[e], ["Feld " + mk[c] for c in wrong],
              "Beim Drehen bleibt der Roboter auf seinem Feld; nur „gehe … vor“ bewegt ihn. Er bleibt auf Feld %s stehen." % mk[e])


def roboter_schleife(R):
    n = R.randint(2, 6)
    k = R.randint(1, 4)
    extra = R.randint(0, 3)
    lines = ["wiederhole %d-mal:" % n, "  gehe %d vor" % k, "  drehe rechts"] + (["gehe %d vor" % extra] if extra else [])
    t = n * k + extra
    if R.random() < 0.35:
        return nq(code(lines) + "Wie oft dreht sich der Roboter?", n, [n + 1, n * 2, n - 1, k], "",
                  "„drehe rechts“ steht in der Schleife und wird %d-mal ausgeführt." % n)
    return nq(code(lines) + "Wie viele Felder geht der Roboter insgesamt?", t, [n + k + extra, n * k, t + k, (n - 1) * k + extra], "",
              "In der Schleife geht er %d-mal je %d Felder: %d · %d = %d%s." % (n, k, n, k, n * k, (", dazu %d Felder danach, also %d" % (extra, t)) if extra else ""))


ALLTAG = [("Zähneputzen", ["Zahnpasta auf die Bürste geben", "Zähne putzen", "Mund ausspülen", "Zahnbürste abspülen"]),
          ("Tee kochen", ["Wasser in den Wasserkocher füllen", "Wasser kochen", "Teebeutel in die Tasse legen", "heißes Wasser in die Tasse gießen", "Tee ziehen lassen"]),
          ("Ein Brot schmieren", ["Brotscheibe auf den Teller legen", "Butter auf das Brot streichen", "Käse auf das Brot legen", "Brot essen"]),
          ("Eine Datei speichern", ["Datei öffnen", "Text ändern", "„Speichern unter“ wählen", "Dateinamen eingeben", "auf „Speichern“ klicken"]),
          ("Einen Brief schicken", ["Brief schreiben", "Brief in den Umschlag stecken", "Adresse auf den Umschlag schreiben", "Briefmarke aufkleben", "Brief in den Briefkasten werfen"]),
          ("Eine Nachricht senden", ["Messenger öffnen", "Kontakt auswählen", "Nachricht eintippen", "auf „Senden“ tippen"]),
          ("Die Hände waschen", ["Wasserhahn aufdrehen", "Hände nass machen", "Seife nehmen", "Hände einseifen", "Hände abspülen", "Hände abtrocknen"]),
          ("Einen Kuchen backen", ["Backofen vorheizen", "Zutaten abwiegen", "Teig rühren", "Teig in die Form füllen", "Kuchen backen", "Kuchen abkühlen lassen"]),
          ("Ein Foto verschicken", ["Kamera-App öffnen", "Foto aufnehmen", "Foto auswählen", "auf „Teilen“ tippen", "Empfänger wählen", "auf „Senden“ tippen"]),
          ("Am Computer anmelden", ["Computer einschalten", "Benutzernamen eingeben", "Passwort eingeben", "auf „Anmelden“ klicken", "Programm starten"]),
          ("Eine Pflanze einpflanzen", ["Blumentopf mit Erde füllen", "Loch in die Erde drücken", "Samen hineinlegen", "Samen mit Erde bedecken", "Erde gießen"]),
          ("Ein Buch ausleihen", ["Bücherei betreten", "Buch im Regal suchen", "Buch zur Theke bringen", "Ausweis vorzeigen", "Buch mit nach Hause nehmen"]),
          ("Mit dem Bus fahren", ["zur Haltestelle gehen", "auf den Bus warten", "in den Bus einsteigen", "Fahrkarte zeigen", "Platz suchen", "an der Zielhaltestelle aussteigen"]),
          ("Ein Bild drucken", ["Bild öffnen", "„Drucken“ wählen", "Drucker auswählen", "Anzahl der Kopien einstellen", "auf „OK“ klicken"])]


def reihenfolge(R):
    name, st = R.choice(ALLTAG)
    i = R.randrange(len(st) - 1)
    w = [x for j, x in enumerate(st) if j not in (i, i + 1)]
    return sq("Algorithmus „%s“: Was kommt direkt nach dem Schritt „%s“?" % (name, st[i]), st[i + 1], R.sample(w, min(3, len(w))),
              "Die richtige Reihenfolge ist: %s." % " → ".join(st))


def reihenfolge_vor(R):
    name, st = R.choice(ALLTAG)
    i = R.randrange(1, len(st))
    k = R.choice(["vor", "erst", "letzt"])
    if k == "erst":
        return sq("Algorithmus „%s“: Was ist der erste Schritt?" % name, st[0], R.sample(st[1:], 3),
                  "Die richtige Reihenfolge ist: %s." % " → ".join(st))
    if k == "letzt":
        return sq("Algorithmus „%s“: Was ist der letzte Schritt?" % name, st[-1], R.sample(st[:-1], 3),
                  "Die richtige Reihenfolge ist: %s." % " → ".join(st))
    w = [x for j, x in enumerate(st) if j not in (i - 1, i)]
    return sq("Algorithmus „%s“: Was kommt direkt vor dem Schritt „%s“?" % (name, st[i]), st[i - 1], R.sample(w, min(3, len(w))),
              "Die richtige Reihenfolge ist: %s." % " → ".join(st))


# ------------------------------------------------------------ Daten und Codierung
def b(n, w):
    return format(n, "0%db" % w)


def bin2dez(R):
    w = R.choice([4, 5, 8, 8])
    n = R.randint(3, 2 ** w - 1)
    s = b(n, w)
    rev = int(s[::-1], 2)
    teile = [2 ** (w - 1 - i) for i, c in enumerate(s) if c == "1"]
    return nq("Welche Dezimalzahl ist die Binärzahl <b>%s</b>?" % s, n, [rev, n + 1, s.count("1"), n - 1], "",
              "Addiere die Stellenwerte mit einer 1: %s = %d." % (" + ".join(map(str, teile)), n))


def dez2bin(R):
    n = R.randint(5, 255)
    w = 8 if n > 31 else 5
    s = b(n, w)
    wr = [b(n + 1, w), b(n - 1, w), s[::-1] if s[::-1] != s else b(n ^ 2, w), b(n ^ (1 << (w - 1)), w)]
    return sq("Wie lautet die Dezimalzahl <b>%d</b> als %d-Bit-Binärzahl?" % (n, w), s, wr,
              "%d = %s, also %s." % (n, " + ".join(str(2 ** (w - 1 - i)) for i, c in enumerate(s) if c == "1"), s))


def bits_werte(R):
    k = R.randrange(3)
    n = R.randint(2, 10)
    if k == 0:
        return nq("Wie viele verschiedene Werte kann man mit <b>%d Bit</b> darstellen?" % n, 2 ** n, [2 * n, 2 ** n - 1, n * n, 2 ** (n - 1)], "",
                  "Jedes weitere Bit verdoppelt die Anzahl: 2<sup>%d</sup> = %d." % (n, 2 ** n))
    if k == 1:
        return nq("Welche größte Zahl kann man mit <b>%d Bit</b> darstellen (nur positive ganze Zahlen)?" % n, 2 ** n - 1, [2 ** n, 2 ** (n - 1), 2 * n], "",
                  "Mit %d Bit gibt es 2<sup>%d</sup> = %d Werte, von 0 bis %d." % (n, n, 2 ** n, 2 ** n - 1))
    m = R.randint(10, 1000)
    kk = m.bit_length()
    return nq("Eine Schule möchte %d Schülerinnen und Schülern je eine eigene Binärnummer geben. Wie viele Bit braucht jede Nummer mindestens?" % m, kk, [kk + 1, kk - 1, m // 8 if m // 8 > 1 else kk + 2], "",
              "2<sup>%d</sup> = %d reicht nicht, 2<sup>%d</sup> = %d reicht. Also %d Bit." % (kk - 1, 2 ** (kk - 1), kk, 2 ** kk, kk))


def hex_q(R):
    k = R.randrange(3)
    n = R.randint(16, 255)
    h = format(n, "X")
    if k == 0:
        return nq("Welche Dezimalzahl ist die Hexadezimalzahl <b>%s</b>?" % h, n, [int(h[::-1], 16) if h[::-1] != h else n + 16, n + 1, int(h[0]) * 10 + int(h[1], 16) if h[0].isdigit() else n - 16], "",
                  "%s = %d · 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 1:
        return sq("Wie lautet <b>%d</b> als Hexadezimalzahl?" % n, h, [format(n + 1, "X"), h[::-1] if h[::-1] != h else format(n - 1, "X"), format(n + 16, "X")],
                  "%d : 16 = %d Rest %d, also %s." % (n, n // 16, n % 16, h))
    s = b(n, 8)
    return sq("Wie lautet die Binärzahl <b>%s</b> als Hexadezimalzahl?" % s, h, [format(n ^ 1, "X"), (h[1] + h[0]) if h[0] != h[1] else format(n + 1, "X"), format(n + 16, "X") if n + 16 < 256 else format(n - 16, "X")],
              "Teile in Vierergruppen: %s | %s → %s und %s, also %s." % (s[:4], s[4:], h[0], h[1], h))


def bin_add(R):
    a, c = R.randint(1, 200), R.randint(1, 200)
    s = a + c
    if s > 255:
        return sq("Addiere die 8-Bit-Zahlen <b>%s + %s</b>. Was passiert?" % (b(a, 8), b(c, 8)), "Es gibt einen Überlauf: Das Ergebnis passt nicht in 8 Bit",
                  [b(s & 255, 8), b(a | c, 8), "Das Ergebnis ist %s" % b((a + c) // 2, 8)],
                  "%d + %d = %d ist größer als 255, die größte 8-Bit-Zahl. Das ist ein Überlauf." % (a, c, s))
    return sq("Addiere schriftlich im Binärsystem: <b>%s + %s</b>" % (b(a, 8), b(c, 8)), b(s, 8), [b(a | c, 8), b(a ^ c, 8), b(s + 1, 8)],
              "%d + %d = %d = %s. Bei 1 + 1 schreibst du 0 und überträgst 1." % (a, c, s, b(s, 8)))


EINH = [("Bit", 1), ("Byte", 8), ("Kilobyte (KB)", 8000), ("Megabyte (MB)", 8000000), ("Gigabyte (GB)", 8000000000), ("Terabyte (TB)", 8000000000000)]


def einheiten(R):
    k = R.randrange(3)
    if k == 0:
        i = R.randint(2, 4)
        n = R.choice([2, 3, 4, 5, 8, 12, 20, 250])
        a, b_ = EINH[i], EINH[i - 1]
        return nq("Wie viele %s sind %d %s? (1 000er-Schritte)" % (b_[0], n, a[0]), n * 1000, [n * 1024, n * 100, n * 8], "",
                  "Eine Einheit größer heißt hier · 1 000: %d · 1 000 = %s." % (n, num(n * 1000)))
    if k == 1:
        n = R.choice([2, 3, 4, 5, 10, 16, 25, 64])
        return nq("Wie viele Bit sind %d Byte?" % n, n * 8, [n * 10, n * 4, n * 1000], "", "1 Byte = 8 Bit, also %d · 8 = %d Bit." % (n, n * 8))
    order = [x[0] for x in EINH]
    a, c = sorted(R.sample(range(len(EINH)), 2))
    return sq("Welche Einheit ist größer: %s oder %s?" % (order[a], order[c]), order[c], [order[a], "Beide sind gleich groß", "Das kann man nicht sagen"],
              "Die Reihenfolge ist Bit, Byte, KB, MB, GB, TB. %s ist größer." % order[c])


def bildgroesse(R):
    w, h = R.choice([(10, 10), (20, 10), (16, 16), (40, 30), (100, 50), (64, 64), (200, 100)])
    t = R.choice([1, 2, 8, 24])
    bits = w * h * t
    if R.random() < 0.5 and t > 1:
        fb = 2 ** t if t < 24 else None
        if fb:
            return nq("Ein Bild hat eine Farbtiefe von %d Bit pro Pixel. Wie viele verschiedene Farben sind möglich?" % t, fb, [t * 2, fb - 1, t * t], "",
                      "Mit %d Bit gibt es 2<sup>%d</sup> = %d Farben." % (t, t, fb))
    return nq("Ein Bild ist %d × %d Pixel groß und hat %d Bit pro Pixel. Wie viele Bit braucht es (ohne Kompression)?" % (w, h, t), bits, [w * h, w * h * t // 8, (w + h) * t], "",
              "Pixelzahl · Farbtiefe = %d · %d · %d = %s Bit." % (w, h, t, num(bits)))


WOERTER = ["HALLO", "SCHULE", "COMPUTER", "DATEN", "PIXEL", "BINAER", "ROBOTER", "TASTE", "MAUS", "NETZ", "INFORMATIK", "CODE", "BYTE"]


def caesar(R):
    w = R.choice(WOERTER)
    k = R.randint(1, 5)
    enc = "".join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)
    bad = "".join(chr((ord(c) - 65 - k) % 26 + 65) for c in w)
    bad2 = "".join(chr((ord(c) - 65 + k + 1) % 26 + 65) for c in w)
    if R.random() < 0.5:
        return sq("Verschlüssle <b>%s</b> mit der Caesar-Verschiebung um %d nach rechts (A → %s)." % (w, k, chr(65 + k)), enc, [bad, bad2, w[::-1]],
                  "Jeder Buchstabe rückt %d Stellen im Alphabet weiter: %s." % (k, enc))
    return sq("Der Geheimtext <b>%s</b> wurde mit einer Caesar-Verschiebung um %d nach rechts erzeugt. Wie lautet der Klartext?" % (enc, k), w,
              ["".join(chr((ord(c) - 65 + k) % 26 + 65) for c in enc), bad2, enc[::-1]],
              "Zum Entschlüsseln gehst du %d Stellen zurück: %s." % (k, w))


def rle(R):
    sym = R.sample("SWRGB", 2)
    runs = []
    for i in range(R.randint(3, 5)):
        runs.append((sym[i % 2], R.randint(1, 6)))
    s = "".join(c * n for c, n in runs)
    a = "".join("%d%s" % (n, c) for c, n in runs)
    w1 = "".join("%s%d" % (c, n) for c, n in runs)
    w2 = "".join("%d%s" % (n + (1 if i == 0 else 0), c) for i, (c, n) in enumerate(runs))
    w3 = "".join("%d%s" % (n, sym[1] if c == sym[0] else sym[0]) for c, n in runs)
    return sq("Wie sieht die Lauflängenkodierung von <b>%s</b> aus? (Anzahl, dann Zeichen)" % s, a, [w1, w2, w3],
              "Zähle jede Folge gleicher Zeichen: %s." % a)


def ascii_q(R):
    c = R.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    n = ord(c)
    if R.random() < 0.5:
        return nq("Im ASCII-Code hat „A“ den Wert 65. Welchen Wert hat „%s“?" % c, n, [n - 64, n + 1, n - 1], "",
                  "Die Großbuchstaben folgen aufeinander: %s ist der %d. Buchstabe, also 65 + %d = %d." % (c, n - 64, n - 65, n))
    return sq("Im ASCII-Code hat „A“ den Wert 65. Welches Zeichen hat den Wert %d?" % n, c, [chr(n + 1), chr(n - 1) if n > 65 else chr(n + 2), chr(n + 2) if n < 89 else chr(n - 2)],
              "%d − 65 = %d, also der %d. Buchstabe nach A: %s." % (n, n - 65, n - 65, c))


# ------------------------------------------------------------ Python
NAMEN = ["summe", "zahl", "punkte", "x", "y", "anzahl", "ergebnis", "wert", "a", "b"]


def py_zuweisung(R):
    a, c = R.sample(["a", "b", "x", "y", "p", "q"], 2)
    x, y = R.randint(2, 12), R.randint(2, 12)
    k = R.randrange(4)
    if k == 0:
        prog = [("set", a, x), ("set", c, y), ("set", a, O("+", V(a), V(c))), ("set", c, O("*", V(a), 2)), ("print", V(c))]
        return pnum(prog, [y * 2, x * 2, x + y, (x + y) * 2 + 1], "%s wird %d + %d = %d, dann %s = %d · 2 = %d." % (a, x, y, x + y, c, x + y, (x + y) * 2))
    if k == 1:
        prog = [("set", a, x), ("set", c, y), ("set", a, V(c)), ("set", c, V(a)), ("print", O("+", V(a), O("*", V(c), 10)))]
        return pnum(prog, [y + x * 10, x + y * 10, x + x * 10, y + x], "Nach %s = %s haben beide den Wert %d. %s = %s ändert nichts mehr (das ist kein Tausch)." % (a, c, y, c, a))
    if k == 2:
        prog = [("set", a, x), ("set", a, O("+", V(a), y)), ("set", a, O("-", V(a), 3)), ("print", V(a))]
        return pnum(prog, [x - 3, y - 3, x + y, x + y + 3], "%d + %d = %d, dann − 3 = %d." % (x, y, x + y, x + y - 3))
    m = R.randint(2, 4)
    prog = [("set", a, x), ("set", c, O("+", O("*", V(a), m), y)), ("print", V(c))]
    return pnum(prog, [x * (m + y), x + m + y, x * m, (x + y) * m], "Punkt vor Strich: %d · %d = %d, dann + %d = %d." % (x, m, x * m, y, x * m + y))


def py_divmod(R):
    a = R.randint(10, 70)
    c = R.randint(3, 9)
    if a % c == 0:
        a += 1
    mod = R.random() < 0.5
    v = R.choice(["n", "x", "zahl", "kekse"])
    prog = [("set", v, a), ("print", O("MOD" if mod else "DIV", V(v), c))]
    ans = a % c if mod else a // c
    wr = [a // c if mod else a % c, c - a % c if mod else a // c + 1, a - c, a // c + a % c]
    e = ("%% liefert den Rest: %d : %d = %d Rest %d." % (a, c, a // c, a % c)) if mod else ("// teilt ganzzahlig: %d : %d = %d Rest %d, also %d." % (a, c, a // c, a % c, a // c))
    return pnum(prog, wr, e)


def py_if(R):
    v = R.choice(["note", "temperatur", "alter", "tempo", "punkte"])
    lo, hi = sorted(R.sample(range(10, 90, 5), 2))
    x = R.choice([lo - R.randint(1, 4), lo, R.randint(lo + 1, hi - 1), hi, hi + R.randint(1, 4)])
    labs = R.choice([("hoch", "mittel", "niedrig"), ("Gold", "Silber", "Bronze"), ("heiß", "warm", "kalt"), ("schnell", "okay", "langsam")])
    op = R.choice([">", ">="])
    prog = [("set", v, x), ("if", O(op, V(v), hi), [("print", ("s", labs[0]))], [(O(op, V(v), lo), [("print", ("s", labs[1]))])], [("print", ("s", labs[2]))])]
    a = out1(prog)
    sym = "&gt;" if op == ">" else "&gt;="
    ok = x > hi if op == ">" else x >= hi
    return sq(py(prog) + AUSGABE, a, [l for l in labs if l != a] + [str(x)],
              "%s hat den Wert %d. Prüfe die Bedingungen von oben: %d %s %d ist %s. Der erste wahre Zweig gibt „%s“ aus." % (v, x, x, sym, hi, "wahr" if ok else "falsch", a))


def py_bool(R):
    x, y = R.randint(0, 20), R.randint(0, 20)
    a, c = R.randint(1, 20), R.randint(1, 20)
    k = R.randrange(3)
    if k == 0:
        v, e = (x > a) and (y < c), "x > %d and y < %d" % (a, c)
    elif k == 1:
        v, e = (x > a) or (y < c), "x > %d or y < %d" % (a, c)
    else:
        v, e = not (x >= a), "not x >= %d" % a
    return sq(code(["x = %d" % x, "y = %d" % y, "print(%s)" % e]) + AUSGABE, "True" if v else "False", ["False" if v else "True", str(x), "Fehlermeldung"],
              "Setze x = %d und y = %d ein. and ist nur wahr, wenn beide Teile wahr sind; or, wenn mindestens einer wahr ist; not kehrt um. Ergebnis: %s." % (x, y, "True" if v else "False"))


def py_summe(R):
    a, c = R.randint(0, 3), R.randint(4, 8)
    t = R.choice(["summe", "s", "gesamt"])
    k = R.randrange(3)
    if k == 0:
        prog = [("set", t, 0), ("for", "i", a, c, [("set", t, O("+", V(t), V("i")))]), ("print", V(t))]
        s = sum(range(a, c + 1))
        return pnum(prog, [sum(range(a, c)), sum(range(a, c + 2)), c - a + 1, s + 1],
                    "i nimmt die Werte %s an (range(%d, %d) endet vor %d). Summe: %d." % (", ".join(map(str, range(a, c + 1))), a, c + 1, c + 1, s))
    if k == 1:
        m = R.randint(2, 5)
        prog = [("set", t, 0), ("for", "i", 1, c, [("set", t, O("+", V(t), m))]), ("print", V(t))]
        return pnum(prog, [m * (c - 1), m * (c + 1), m + c, c], "Die Schleife läuft %d-mal und addiert jedes Mal %d: %d · %d = %d." % (c, m, c, m, m * c))
    n = R.randint(3, 6)
    prog = [("set", t, 1), ("for", "i", 1, n, [("set", t, O("*", V(t), 2))]), ("print", V(t))]
    return pnum(prog, [2 ** (n - 1), 2 ** (n + 1), 2 * n, n * n if n * n != 2 ** n else n + 2], "%d-mal verdoppeln ab 1: %d." % (n, 2 ** n))


def py_zaehlen(R):
    k = R.randrange(3)
    if k == 0:
        a, c, s = R.randint(0, 5), R.randint(10, 30), R.randint(2, 5)
        n = len(range(a, c, s))
        return nq(code(["for i in range(%d, %d, %d):" % (a, c, s), "    print(i)"]) + "Wie viele Zahlen werden ausgegeben?", n, [n + 1, n - 1, (c - a) // s + 2], "",
                  "i nimmt die Werte %s an. Das sind %d Zahlen." % (", ".join(map(str, range(a, c, s))), n))
    if k == 1:
        n, m = R.randint(2, 6), R.randint(2, 6)
        return nq(code(["for i in range(%d):" % n, "    for j in range(%d):" % m, "        print(\"*\")"]).replace("\"", "&quot;") + "Wie viele Sternchen werden ausgegeben?", n * m, [n + m, n * m + n, (n - 1) * (m - 1)], "",
                  "Die innere Schleife läuft %d-mal für jeden der %d Durchläufe der äußeren: %d · %d = %d." % (m, n, n, m, n * m))
    a, c = R.randint(1, 5), R.randint(6, 15)
    n = c - a
    return nq(code(["for i in range(%d, %d):" % (a, c), "    print(i)"]) + "Wie viele Zahlen werden ausgegeben?", n, [n + 1, n - 1, c], "",
              "range(%d, %d) beginnt bei %d und endet vor %d: %d Zahlen." % (a, c, a, c, n))


def py_while(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(20, 300)
        m, st = n, 0
        while m > 1:
            m //= 2
            st += 1
        return nq(code(["n = %d" % n, "schritte = 0", "while n > 1:", "    n = n // 2", "    schritte = schritte + 1", "print(schritte)"]) + AUSGABE, st, [st + 1, st - 1, n // 2], "",
                  "n wird ganzzahlig halbiert, bis es 1 ist. Das dauert %d Schritte." % st)
    if k == 1:
        n = R.randint(100, 999)
        s = sum(int(c) for c in str(n))
        return nq(code(["n = %d" % n, "s = 0", "while n > 0:", "    s = s + n % 10", "    n = n // 10", "print(s)"]) + AUSGABE, s, [s + 1, 3, int(str(n)[::-1])], "",
                  "n %% 10 ist die letzte Ziffer, n // 10 streicht sie. Es wird die Quersumme berechnet: %s = %d." % (" + ".join(str(n)), s))
    a, lim = R.randint(1, 5), R.randint(30, 150)
    x, vals = a, [a]
    while x < lim:
        x *= 3
        vals.append(x)
    return nq(code(["x = %d" % a, "while x < %d:" % lim, "    x = x * 3", "print(x)"]) + AUSGABE, x, [x // 3, x * 3, lim], "",
              "x nimmt die Werte %s an und hört beim ersten Wert auf, der nicht kleiner als %d ist." % (", ".join(map(str, vals)), lim))


def py_liste(R):
    xs = [R.randint(1, 30) for _ in range(R.randint(4, 6))]
    k = R.randrange(5)
    pre = "werte = %s" % lst(xs)
    if k == 0:
        i = R.randint(0, len(xs) - 1)
        return nq(code([pre, "print(werte[%d])" % i]) + AUSGABE, xs[i], [xs[i - 1] if i else xs[1], xs[i + 1] if i + 1 < len(xs) else xs[0], i], "",
                  "Die Zählung beginnt bei 0. werte[%d] ist das %d. Element: %d." % (i, i + 1, xs[i]))
    if k == 1:
        return nq(code([pre, "print(len(werte))"]) + AUSGABE, len(xs), [len(xs) - 1, len(xs) + 1, xs[-1]], "", "len gibt die Anzahl der Elemente an: %d." % len(xs))
    if k == 2:
        v = R.randint(1, 30)
        return nq(code([pre, "werte.append(%d)" % v, "print(len(werte))"]) + AUSGABE, len(xs) + 1, [len(xs), len(xs) + 2, v], "",
                  "append hängt ein Element an. Jetzt sind es %d Elemente." % (len(xs) + 1))
    if k == 3:
        t = R.randint(5, 20)
        n = sum(1 for x in xs if x > t)
        return nq(code([pre, "anzahl = 0", "for w in werte:", "    if w > %d:" % t, "        anzahl = anzahl + 1", "print(anzahl)"]) + AUSGABE,
                  n, [sum(1 for x in xs if x >= t) if sum(1 for x in xs if x >= t) != n else n + 1, len(xs) - n, len(xs)], "",
                  "Gezählt werden die Werte größer als %d: %s." % (t, ", ".join(str(x) for x in xs if x > t) or "keine"))
    return nq(code([pre, "m = werte[0]", "for w in werte:", "    if w > m:", "        m = w", "print(m)"]) + AUSGABE, max(xs), [min(xs), xs[0], xs[-1]], "",
              "m merkt sich den größten Wert bisher. Am Ende ist m das Maximum: %d." % max(xs))


def py_funktion(R):
    m, c = R.randint(2, 5), R.randint(1, 9)
    n1, n2 = R.randint(1, 6), R.randint(1, 6)
    f = R.choice(["f", "rechne", "verdopple_plus", "berechne"])
    k = R.randrange(3)
    pre = ["def %s(n):" % f, "    return n * %d + %d" % (m, c)]
    g = lambda n: n * m + c
    if k == 0:
        return nq(code(pre + ["print(%s(%d))" % (f, n1)]) + AUSGABE, g(n1), [n1 * m, n1 + m + c, g(n1) + 1], "", "%s(%d) = %d · %d + %d = %d." % (f, n1, n1, m, c, g(n1)))
    if k == 1:
        return nq(code(pre + ["print(%s(%d) + %s(%d))" % (f, n1, f, n2)]) + AUSGABE, g(n1) + g(n2), [g(n1 + n2), g(n1) * g(n2), g(n1) + n2], "",
                  "%s(%d) = %d und %s(%d) = %d, zusammen %d." % (f, n1, g(n1), f, n2, g(n2), g(n1) + g(n2)))
    return nq(code(pre + ["print(%s(%s(%d)))" % (f, f, n1)]) + AUSGABE, g(g(n1)), [g(n1), g(n1) * 2, g(n1 * 2)], "",
              "Erst innen: %s(%d) = %d, dann %s(%d) = %d." % (f, n1, g(n1), f, g(n1), g(g(n1))))


def py_string(R):
    w = R.choice(["INFORMATIK", "COMPUTER", "PYTHON", "SCHLEIFE", "VARIABLE", "TASTATUR", "ROBOTER", "NETZWERK"])
    k = R.randrange(4)
    if k == 0:
        return nq(code(["wort = \"%s\"" % w, "print(len(wort))"]).replace("\"", "&quot;") + AUSGABE, len(w), [len(w) - 1, len(w) + 1, 0 if False else len(set(w))], "",
                  "len zählt die Zeichen: %d." % len(w))
    if k == 1:
        i = R.randint(1, len(w) - 2)
        return sq(code(["wort = \"%s\"" % w, "print(wort[%d])" % i]).replace("\"", "&quot;") + AUSGABE, w[i], [w[i - 1], w[i + 1], str(i)],
                  "Die Zählung beginnt bei 0, also ist wort[%d] das %d. Zeichen: %s." % (i, i + 1, w[i]))
    if k == 2:
        a = R.randint(0, len(w) - 4)
        c = R.randint(a + 2, len(w) - 1)
        return sq(code(["wort = \"%s\"" % w, "print(wort[%d:%d])" % (a, c)]).replace("\"", "&quot;") + AUSGABE, w[a:c], [w[a:c + 1], w[a + 1:c + 1], w[a - 1:c] if a else w[a:c - 1]],
                  "wort[%d:%d] beginnt bei Index %d und endet vor Index %d: %s." % (a, c, a, c, w[a:c]))
    return sq(code(["wort = \"%s\"" % w, "print(wort.lower())"]).replace("\"", "&quot;") + AUSGABE, w.lower(), [w, w.capitalize(), w.lower()[::-1]],
              "lower() wandelt alle Buchstaben in Kleinbuchstaben um.")


TYPEN = [("42", "int"), ("3.5", "float"), ("\"Hallo\"", "str"), ("True", "bool"), ("\"42\"", "str"), ("0.0", "float"), ("-7", "int"), ("False", "bool"), ("\"3.5\"", "str"), ("100", "int")]


def py_typ(R):
    k = R.randrange(2)
    if k == 0:
        v, t = R.choice(TYPEN)
        return sq("Welchen Datentyp hat der Wert <b>%s</b> in Python?" % v.replace("\"", "&quot;"), t, [x for x in ["int", "float", "str", "bool"] if x != t],
                  "%s ist vom Typ %s. Text in Anführungszeichen ist immer ein str, auch wenn Ziffern darin stehen." % (v.replace("\"", "&quot;"), t) if t == "str" else "%s ist vom Typ %s." % (v, t))
    a, c = R.randint(1, 9), R.randint(1, 9)
    rows = [("print(\"%d\" + \"%d\")" % (a, c), "%d%d" % (a, c), [str(a + c), "Fehlermeldung", "%d %d" % (a, c)], "Beide Werte sind Zeichenketten, also werden sie aneinandergehängt."),
            ("print(int(\"%d\") + %d)" % (a, c), str(a + c), ["%d%d" % (a, c), "Fehlermeldung", str(a * c)], "int() wandelt den Text in eine Zahl um, also wird addiert."),
            ("print(str(%d) + \"%d\")" % (a, c), "%d%d" % (a, c), [str(a + c), "Fehlermeldung", str(a * c)], "str() wandelt die Zahl in Text um, also wird angehängt."),
            ("print(\"%d\" + %d)" % (a, c), "Fehlermeldung", ["%d%d" % (a, c), str(a + c), "%d" % a], "Text und Zahl kann man mit + nicht verbinden: TypeError.")]
    q, ans, wr, e = R.choice(rows)
    return sq(code([q]).replace("\"", "&quot;") + AUSGABE, ans, wr, e)


# ------------------------------------------------------------ Logik
def logik(R):
    a, c, d = R.randint(0, 1), R.randint(0, 1), R.randint(0, 1)
    forms = [("A UND B", a and c), ("A ODER B", a or c), ("NICHT A", 1 - a), ("NICHT (A UND B)", 1 - (a and c)), ("(A ODER B) UND C", (a or c) and d),
             ("A UND NICHT B", a and (1 - c)), ("NICHT A ODER C", (1 - a) or d), ("A XOR B", a ^ c)]
    f, v = R.choice(forms)
    pre = "A = %d, B = %d%s." % (a, c, ", C = %d" % d if "C" in f else "")
    return sq(pre + " Welchen Wert hat <b>%s</b>?" % f, str(int(v)), [str(1 - int(v)), "2", "Das kann man nicht berechnen"],
              "UND ist nur 1, wenn beide Eingänge 1 sind; ODER ist 1, wenn mindestens einer 1 ist; NICHT kehrt um; XOR ist 1, wenn genau einer 1 ist. Ergebnis: %d." % int(v))


def wahrheitstabelle(R):
    n = R.randint(1, 5)
    if R.random() < 0.5:
        return nq("Wie viele Zeilen hat eine Wahrheitstabelle mit %d Eingängen?" % n, 2 ** n, [2 * n, n * n if n * n != 2 ** n else n + 1, 2 ** n - 1], "",
                  "Jeder Eingang kann 0 oder 1 sein: 2<sup>%d</sup> = %d Zeilen." % (n, 2 ** n))
    g, cnt = R.choice([("A UND B", 1), ("A ODER B", 3), ("A XOR B", 2), ("NICHT (A UND B)", 3), ("NICHT (A ODER B)", 1)])
    return nq("In wie vielen Zeilen der Wahrheitstabelle von <b>%s</b> steht als Ergebnis eine 1?" % g, cnt, [x for x in [1, 2, 3, 4, 0] if x != cnt], "",
              "Gehe die vier Zeilen 00, 01, 10, 11 durch. %s ist in %d Zeile%s 1." % (g, cnt, "" if cnt == 1 else "n"))


# ------------------------------------------------------------ Suchen und Sortieren
def bubble(R):
    xs = R.sample(range(1, 50), R.randint(5, 6))
    if xs == sorted(xs):
        return None
    ys, sw = xs[:], 0
    for i in range(len(ys) - 1):
        if ys[i] > ys[i + 1]:
            ys[i], ys[i + 1] = ys[i + 1], ys[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Wie sieht die Liste %s nach dem ersten Durchlauf von Bubblesort (aufsteigend) aus?" % lst(xs), lst(ys),
                  [lst(sorted(xs)), lst(xs[1:] + xs[:1]), lst([xs[1], xs[0]] + xs[2:]), lst(sorted(xs, reverse=True))],
                  "Vergleiche von links je zwei Nachbarn und tausche, wenn sie falsch herum stehen. Nach dem ersten Durchlauf steht das größte Element (%d) am Ende." % max(xs))
    return nq("Wie viele Vertauschungen macht Bubblesort im ersten Durchlauf bei %s (aufsteigend)?" % lst(xs), sw, [sw + 1, sw - 1, len(xs) - 1, len(xs)], "",
              "Jedes Nachbarpaar wird einmal verglichen und getauscht, wenn das linke größer ist: %d Vertauschungen. Ergebnis: %s." % (sw, lst(ys)))


def selection(R):
    xs = R.sample(range(1, 60), 6)
    k = R.randint(1, 3)
    ys = xs[:]
    for i in range(k):
        m = min(range(i, len(ys)), key=lambda j: ys[j])
        ys[i], ys[m] = ys[m], ys[i]
    return sq("Selectionsort (Sortieren durch Auswahl) sortiert %s aufsteigend. Wie sieht die Liste nach %d Durchl%s aus?" % (lst(xs), k, "auf" if k == 1 else "äufen"), lst(ys),
              [lst(sorted(xs)), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(xs), lst(list(reversed(ys)))],
              "In jedem Durchlauf wird das kleinste Element des unsortierten Teils gesucht und nach vorne getauscht: %s." % lst(ys))


def insertion(R):
    xs = R.sample(range(1, 50), 6)
    k = R.randint(2, 4)
    ys = xs[:]
    for i in range(1, k + 1):
        j = i
        while j > 0 and ys[j - 1] > ys[j]:
            ys[j - 1], ys[j] = ys[j], ys[j - 1]
            j -= 1
    return sq("Insertionsort (Sortieren durch Einfügen) sortiert %s aufsteigend. Wie sieht die Liste aus, wenn die ersten %d Elemente eingefügt sind?" % (lst(xs), k + 1), lst(ys),
              [lst(sorted(xs)), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(xs), lst(sorted(xs[:k]) + xs[k:])],
              "Die ersten %d Elemente sind untereinander sortiert, der Rest ist noch unverändert: %s." % (k + 1, lst(ys)))


def binaer_suche(R):
    xs = sorted(R.sample(range(1, 99), R.randint(7, 12)))
    t = R.choice(xs)
    lo, hi, seen = 0, len(xs) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2
        seen.append(xs[m])
        if xs[m] == t:
            break
        if xs[m] < t:
            lo = m + 1
        else:
            hi = m - 1
    if R.random() < 0.5:
        return nq("Die binäre Suche sucht <b>%d</b> in %s. Wie viele Elemente werden verglichen? (Mitte: (links + rechts) // 2)" % (t, lst(xs)), len(seen),
                  [len(seen) + 1, len(seen) - 1 if len(seen) > 1 else 4, xs.index(t) + 1, len(xs)], "",
                  "Verglichen werden %s." % ", ".join(map(str, seen)))
    n = xs.index(t) + 1
    return nq("Die lineare Suche sucht <b>%d</b> in %s. Wie viele Elemente werden verglichen?" % (t, lst(xs)), n, [n + 1, n - 1 if n > 1 else 3, len(xs), len(seen) if len(seen) != n else n + 2], "",
              "Die lineare Suche prüft von vorne jedes Element, bis %d an Stelle %d gefunden ist." % (t, n))


# ------------------------------------------------------------ Datenbanken
SCH = [("Lena", "7a", 12, "Köln"), ("Jonas", "7b", 13, "Bonn"), ("Mia", "8a", 13, "Köln"), ("Paul", "8a", 14, "Bonn"), ("Emma", "7a", 12, "Aachen"),
       ("Ben", "9b", 15, "Köln"), ("Sofia", "8b", 14, "Aachen"), ("Noah", "9b", 15, "Bonn"), ("Hanna", "7b", 13, "Köln"), ("Leon", "9a", 14, "Aachen")]


def tabelle(rows):
    h = "<table class='sn-table'><tr><th>Name</th><th>Klasse</th><th>Alter</th><th>Ort</th></tr>"
    for r in rows:
        h += "<tr><td>%s</td><td>%s</td><td>%d</td><td>%s</td></tr>" % r
    return h + "</table>"


def sql(R):
    rows = R.sample(SCH, R.randint(6, 8))
    k = R.randrange(4)
    if k == 0:
        o = R.choice(sorted({r[3] for r in rows}))
        hit, cond = [r for r in rows if r[3] == o], "Ort = '%s'" % o
    elif k == 1:
        n = R.randint(12, 14)
        hit, cond = [r for r in rows if r[2] > n], "Alter &gt; %d" % n
    elif k == 2:
        kl = R.choice(sorted({r[1] for r in rows}))
        hit, cond = [r for r in rows if r[1] == kl], "Klasse = '%s'" % kl
    else:
        o = R.choice(sorted({r[3] for r in rows}))
        n = R.randint(12, 14)
        hit, cond = [r for r in rows if r[3] == o and r[2] >= n], "Ort = '%s' AND Alter &gt;= %d" % (o, n)
    n = len(hit)
    q = tabelle(rows) + "Tabelle <b>Schueler</b>. Wie viele Datensätze liefert diese Abfrage?<span class='code'>SELECT Name FROM Schueler WHERE %s</span>" % cond
    return nq(q, n, [n + 1, n - 1 if n else 2, len(rows) - n if len(rows) - n != n else len(rows), len(rows)], "",
              "Passende Datensätze: %s." % (", ".join(r[0] for r in hit) if hit else "keine"))


def sql_wahl(R):
    o = R.choice(["Köln", "Bonn", "Aachen"])
    n = R.randint(12, 15)
    rows = [("die Namen aller Schülerinnen und Schüler aus %s" % o, "SELECT Name FROM Schueler WHERE Ort = '%s'" % o,
             ["SELECT Ort FROM Schueler WHERE Name = '%s'" % o, "SELECT * FROM %s WHERE Name" % o, "SELECT Name WHERE Ort = '%s' FROM Schueler" % o]),
            ("alle Spalten der Datensätze mit einem Alter über %d" % n, "SELECT * FROM Schueler WHERE Alter &gt; %d" % n,
             ["SELECT Alter FROM Schueler WHERE * &gt; %d" % n, "SELECT * FROM Schueler WHERE Alter &lt; %d" % n, "SELECT * WHERE Alter &gt; %d" % n]),
            ("die Namen, alphabetisch sortiert", "SELECT Name FROM Schueler ORDER BY Name",
             ["SELECT Name FROM Schueler SORT Name", "SELECT ORDER BY Name FROM Schueler", "SELECT Name FROM Schueler WHERE Name = 'A'"]),
            ("die Anzahl der Datensätze aus %s" % o, "SELECT COUNT(*) FROM Schueler WHERE Ort = '%s'" % o,
             ["SELECT SUM(*) FROM Schueler WHERE Ort = '%s'" % o, "SELECT COUNT(Ort) FROM %s" % o, "SELECT * FROM Schueler WHERE COUNT = '%s'" % o])]
    was, good, bad = R.choice(rows)
    return sq("Welche SQL-Abfrage liefert %s aus der Tabelle Schueler?" % was, good, bad,
              "Aufbau: SELECT Spalten FROM Tabelle WHERE Bedingung (ORDER BY zum Sortieren, COUNT(*) zum Zählen).")


# ------------------------------------------------------------ Datenstrukturen, Rekursion, Zahlen
def stapel(R):
    xs = []
    ops = []
    for _ in range(R.randint(5, 7)):
        if xs and R.random() < 0.4:
            ops.append("pop()")
            xs.pop()
        else:
            v = R.randint(1, 20)
            ops.append("push(%d)" % v)
            xs.append(v)
    if not xs:
        return None
    if R.random() < 0.5:
        q = []
        for o in ops:
            if o.startswith("push"):
                q.append(int(o[5:-1]))
            elif q:
                q.pop(0)
        if not q or q[0] == xs[-1]:
            return None
        return nq("Ein <b>Stapel</b> (Stack) ist leer. Dann: %s. Welches Element liegt jetzt oben?" % ", ".join(ops), xs[-1], [xs[0], q[0], len(xs)], "",
                  "Beim Stapel kommt zuerst heraus, was zuletzt hineinkam (LIFO). Der Stapel ist jetzt %s, oben liegt %d." % (lst(xs), xs[-1]))
    q = []
    ops2 = [o.replace("push", "enqueue").replace("pop", "dequeue") for o in ops]
    for o in ops:
        if o.startswith("push"):
            q.append(int(o[5:-1]))
        elif q:
            q.pop(0)
    if not q or q[0] == xs[-1]:
        return None
    return nq("Eine <b>Schlange</b> (Queue) ist leer. Dann: %s. Welches Element steht jetzt vorne?" % ", ".join(ops2), q[0], [q[-1], xs[-1], len(q)], "",
              "Bei der Schlange kommt zuerst heraus, was zuerst hineinkam (FIFO). Die Schlange ist jetzt %s, vorne steht %d." % (lst(q), q[0]))


def rekursion(R):
    k = R.randrange(4)
    n = R.randint(3, 6)
    if k == 0:
        f = math.factorial(n)
        return nq(code(["def fak(n):", "    if n <= 1:", "        return 1", "    return n * fak(n - 1)", "print(fak(%d))" % n]) + AUSGABE, f,
                  [math.factorial(n - 1), n * n, f + n], "", "fak(%d) = %s = %d." % (n, " · ".join(str(i) for i in range(n, 0, -1)), f))
    if k == 1:
        s = n * (n + 1) // 2
        return nq(code(["def summe(n):", "    if n == 0:", "        return 0", "    return n + summe(n - 1)", "print(summe(%d))" % n]) + AUSGABE, s,
                  [s - n, n * n, s + 1], "", "summe(%d) = %s = %d." % (n, " + ".join(str(i) for i in range(n, 0, -1)), s))
    if k == 2:
        first = R.random() < 0.5
        body = ["def zeige(n):", "    if n > 0:"] + (["        print(n)", "        zeige(n - 1)"] if first else ["        zeige(n - 1)", "        print(n)"]) + ["zeige(%d)" % n]
        down, up = " ".join(str(i) for i in range(n, 0, -1)), " ".join(str(i) for i in range(1, n + 1))
        a = down if first else up
        return sq(code(body) + "Welche Zahlen werden nacheinander ausgegeben?", a, [up if first else down, " ".join(a.split()[:-1]), a + " 0"],
                  "Die Ausgabe steht %s dem rekursiven Aufruf, darum kommen die Zahlen %s." % ("vor" if first else "nach", "von %d abwärts" % n if first else "beim Zurückkehren von 1 aufwärts"))
    b_, e = R.randint(2, 3), R.randint(2, 5)
    return nq(code(["def potenz(b, e):", "    if e == 0:", "        return 1", "    return b * potenz(b, e - 1)"]) + "Wie oft wird potenz insgesamt aufgerufen, wenn man potenz(%d, %d) berechnet (der erste Aufruf zählt mit)?" % (b_, e),
              e + 1, [e, b_ ** e, e + 2], "", "Aufrufe mit e = %s: das sind %d Aufrufe." % (", ".join(str(i) for i in range(e, -1, -1)), e + 1))


def zweierkomplement(R):
    n = R.randint(-120, -1)
    s = format(n & 255, "08b")
    if R.random() < 0.5:
        return sq("Wie lautet <b>−%d</b> im 8-Bit-Zweierkomplement?" % -n, s, [format(-n, "08b"), format((n & 255) ^ 1, "08b") if ((n & 255) ^ 1) != (n & 255) else format((n + 1) & 255, "08b"), "1" + format(-n, "07b")],
                  "Schreibe %d binär (%s), kehre alle Bits um und addiere 1: %s." % (-n, format(-n, "08b"), s))
    return nq("Welche Dezimalzahl stellt <b>%s</b> im 8-Bit-Zweierkomplement dar? (Gib den Betrag an.)" % s, -n, [n & 255, (-n) - 1, 256 - (n & 255) + 1], "",
              "Die führende 1 zeigt eine negative Zahl. Bits umkehren und 1 addieren ergibt %d, also −%d." % (-n, -n))


def laufzeit(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([10, 100, 1000])
        return nq("Ein Algorithmus mit zwei geschachtelten Schleifen, die jeweils n-mal laufen, braucht etwa n² Schritte. Wie viele Schritte sind es etwa für n = %s?" % num(n), n * n, [2 * n, n, n * 10], "",
                  "n² = %s · %s = %s." % (num(n), num(n), num(n * n)))
    if k == 1:
        n = R.choice([16, 32, 64, 128, 256, 1024, 4096])
        lg = int(math.log2(n))
        return nq("Die binäre Suche halbiert in jedem Schritt den Suchbereich. Wie viele Halbierungen braucht man höchstens ungefähr bei %s Elementen?" % num(n), lg, [n // 2, n, lg * 2], "",
                  "2<sup>%d</sup> = %s, also etwa %d Schritte (log₂ n)." % (lg, num(n), lg))
    f = R.choice([2, 3, 4, 10])
    return nq("Ein Algorithmus hat die Laufzeit O(n²). Die Eingabe wird %d-mal so groß. Wie viel länger dauert er ungefähr?" % f, f * f, [f, 2 * f, f ** 3], "-mal so lange",
              "Bei O(n²) wächst die Laufzeit mit dem Quadrat: %d² = %d." % (f, f * f))


def automat(R):
    """DEA über {a, b}: akzeptiert Wörter mit gerader Anzahl a / die auf b enden / die ab enthalten"""
    kinds = [("in denen die Anzahl der a gerade ist", lambda w: w.count("a") % 2 == 0, "z0 –a→ z1, z1 –a→ z0, b bleibt im Zustand; z0 ist Start- und Endzustand"),
             ("die auf b enden", lambda w: w.endswith("b"), "z0 –b→ z1, z1 –b→ z1, z0 –a→ z0, z1 –a→ z0; z1 ist Endzustand"),
             ("die „ab“ enthalten", lambda w: "ab" in w, "z0 –a→ z1, z1 –b→ z2, z2 bleibt bei a und b in z2; z2 ist Endzustand"),
             ("die mit a beginnen", lambda w: w.startswith("a"), "z0 –a→ z1, z0 –b→ z2, z1 und z2 bleiben bei a und b; z1 ist Endzustand")]
    beschr, f, regeln = R.choice(kinds)
    ws = set()
    while len(ws) < 30:
        ws.add("".join(R.choice("ab") for _ in range(R.randint(2, 6))))
    yes = sorted(w for w in ws if f(w))
    no = sorted(w for w in ws if not f(w))
    if len(yes) < 3 or len(no) < 3:
        return None
    if R.random() < 0.5:
        a = R.choice(yes)
        return sq("Ein Automat akzeptiert genau die Wörter über {a, b}, %s (%s). Welches Wort wird akzeptiert?" % (beschr, regeln), a, R.sample(no, 3),
                  "„%s“ erfüllt die Bedingung, die anderen nicht." % a)
    a = R.choice(no)
    return sq("Ein Automat akzeptiert genau die Wörter über {a, b}, %s (%s). Welches Wort wird nicht akzeptiert?" % (beschr, regeln), a, R.sample(yes, 3),
              "„%s“ erfüllt die Bedingung nicht." % a)


# ------------------------------------------------------------ Blöcke (Klasse 5–6)
def block_wenn(R):
    v = R.choice(["Zahl", "Punkte", "Alter", "Temperatur"])
    g = R.randint(5, 30)
    x = R.choice([g - R.randint(1, 4), g, g + R.randint(1, 4)])
    a, c = R.choice([("groß", "klein"), ("warm", "kalt"), ("gewonnen", "verloren"), ("ja", "nein")])
    op = R.choice([">", "<"])
    res = a if (x > g if op == ">" else x < g) else c
    lines = ["setze %s auf %d" % (v, x), "falls %s %s %d dann" % (v, op, g), "  sage „%s“" % a, "sonst", "  sage „%s“" % c]
    return sq(code(lines) + "Was sagt die Figur?", "„%s“" % res, ["„%s“" % (c if res == a else a), "Nichts", "„%d“" % x],
              "%s ist %d. Die Bedingung %d %s %d ist %s, darum gilt der %s-Teil." % (v, x, x, "&gt;" if op == ">" else "&lt;", g,
                                                                               "wahr" if res == a else "falsch", "dann" if res == a else "sonst"))


def block_zaehler(R):
    s = R.randint(0, 5)
    n = R.randint(2, 6)
    k = R.randint(2, 5)
    lines = ["setze Punkte auf %d" % s, "wiederhole %d-mal:" % n, "  ändere Punkte um %d" % k]
    if R.random() < 0.4:
        m = R.randint(2, 3)
        lines += ["wiederhole %d-mal:" % m, "  ändere Punkte um 1"]
        v = s + n * k + m
        return nq(code(lines) + "Welchen Wert hat Punkte am Ende?", v, [s + n * k, n * k + m, v + 1], "",
                  "%d + %d · %d + %d · 1 = %d." % (s, n, k, m, v))
    v = s + n * k
    return nq(code(lines) + "Welchen Wert hat Punkte am Ende?", v, [n * k, s + n + k, v + k], "",
              "Start %d, dann %d-mal + %d: %d + %d = %d." % (s, n, k, s, n * k, v))


# ------------------------------------------------------------ Tabellenkalkulation
def tabellenkalk(R):
    cols = "ABC"
    vals = {c + str(r): R.randint(1, 20) for c in cols for r in (1, 2, 3)}
    h = "<table class='sn-table'><tr><th></th>" + "".join("<th>%s</th>" % c for c in cols) + "</tr>"
    for r in (1, 2, 3):
        h += "<tr><th>%d</th>" % r + "".join("<td>%d</td>" % vals[c + str(r)] for c in cols) + "</tr>"
    h += "</table>"
    k = R.randrange(5)
    c = R.choice(cols)
    r = R.choice("123")
    if k == 0:
        f, v = "=SUMME(%s1:%s3)" % (c, c), sum(vals[c + x] for x in "123")
        e = "SUMME addiert %s1 bis %s3: %s = %d." % (c, c, " + ".join(str(vals[c + x]) for x in "123"), v)
        wr = [sum(vals[x + "1"] for x in cols), v - vals[c + "3"], vals[c + "1"] + vals[c + "3"]]
    elif k == 1:
        f, v = "=SUMME(A%s:C%s)" % (r, r), sum(vals[x + r] for x in cols)
        e = "Addiert wird Zeile %s: %s = %d." % (r, " + ".join(str(vals[x + r]) for x in cols), v)
        wr = [sum(vals["A" + x] for x in "123"), v - vals["C" + r], vals["A" + r] + vals["C" + r]]
    elif k == 2:
        a, b_ = R.sample(sorted(vals), 2)
        f, v = "=%s*%s" % (a, b_), vals[a] * vals[b_]
        e = "%s · %s = %d · %d = %d." % (a, b_, vals[a], vals[b_], v)
        wr = [vals[a] + vals[b_], vals[a] * vals[b_] + 1, vals[a]]
    elif k == 3:
        f, v = "=MAX(A%s:C%s)" % (r, r), max(vals[x + r] for x in cols)
        e = "MAX sucht den größten Wert in Zeile %s: %d." % (r, v)
        wr = [min(vals[x + r] for x in cols), sum(vals[x + r] for x in cols), vals["A" + r]]
    else:
        a, b_ = R.sample(sorted(vals), 2)
        f, v = "=%s+%s-2" % (a, b_), vals[a] + vals[b_] - 2
        e = "%d + %d − 2 = %d." % (vals[a], vals[b_], v)
        wr = [vals[a] + vals[b_], vals[a] - vals[b_] + 2, v + 2]
    return nq(h + "Welches Ergebnis zeigt eine Zelle mit der Formel <b>%s</b>?" % f, v, wr, "", e)
