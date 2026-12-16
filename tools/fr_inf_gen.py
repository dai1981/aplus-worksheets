# -*- coding: utf-8 -*-
"""France / Informatique (SNT, NSI) : générateurs de questions (en français). fn(R) -> item ou None.
Le code Python est exécuté pour obtenir la réponse (run)."""
import io
import contextlib
from fr_sci import it, nq

NB = " "
SORTIE = "Qu’affiche ce programme ?"


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def code(lines):
    return "<span class='code'>" + "<br>".join(esc(x).replace("  ", NB + NB) for x in lines) + "</span>"


def run(lines):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec("\n".join(lines), {})
    return buf.getvalue().strip()


BLANK_Q = {
    "fr": ("Quel nombre faut-il écrire à la place de ____ pour que le programme affiche <b>{t}</b> ?",
           "Avec {v}, le programme affiche {t}. Les autres nombres donnent un autre résultat."),
    "br": ("Que número deve ocupar o lugar de ____ para que o programa mostre <b>{t}</b> na tela?",
           "Com {v}, o programa mostra {t}. Os outros números dão outro resultado."),
    "es": ("¿Qué número debe ir en lugar de ____ para que el programa muestre <b>{t}</b>?",
           "Con {v}, el programa muestra {t}. Los otros números dan otro resultado."),
    "id": ("Bilangan berapa yang harus mengisi ____ agar program menampilkan <b>{t}</b>?",
           "Dengan {v}, program menampilkan {t}. Bilangan lain memberi hasil yang berbeda."),
    "it": ("Quale numero va scritto al posto di ____ perché il programma stampi <b>{t}</b>?",
           "Con {v} il programma stampa {t}. Gli altri numeri danno un risultato diverso."),
    "kr": ("____에 들어갈 수로 알맞은 것은? (실행 결과: <b>{t}</b>)",
           "{v}을 넣으면 {t}이 출력됩니다. 다른 수를 넣으면 다른 결과가 나옵니다."),
    "nl": ("Welk getal moet op de plaats van ____ staan, zodat het programma <b>{t}</b> laat zien?",
           "Met {v} laat het programma {t} zien. De andere getallen geven een andere uitkomst."),
    "pl": ("Jaką liczbę trzeba wpisać w miejsce ____, aby program wyświetlił <b>{t}</b>?",
           "Dla liczby {v} program wyświetli {t}. Inne liczby dają inny wynik."),
    "se": ("Vilket tal ska stå i stället för ____ för att programmet ska skriva ut <b>{t}</b>?",
           "Med {v} skriver programmet ut {t}. De andra talen ger ett annat resultat."),
    "th": ("ต้องใส่จำนวนใดแทน ____ โปรแกรมจึงจะแสดงผล <b>{t}</b>",
           "เมื่อใส่ {v} โปรแกรมแสดงผล {t} ส่วนจำนวนอื่นให้ผลต่างออกไป"),
    "tw": ("____ 中應填入哪個數，程式才會輸出 <b>{t}</b>？",
           "填入 {v} 時，程式輸出 {t}；填入其他數，結果都不同。"),
    "vn": ("Cần điền số nào vào chỗ ____ để chương trình in ra <b>{t}</b>?",
           "Điền {v} thì chương trình in ra {t}. Các số khác cho kết quả khác."),
}
BLANK_RATE = 0.3


class _TooLong(Exception):
    pass


def _safe_run(lines, limit=20000):
    """run with a step limit (a changed number can make a loop endless)"""
    import sys as _sys
    n = [0]

    def tr(frame, event, arg):
        n[0] += 1
        if n[0] > limit:
            raise _TooLong()
        return tr
    old = _sys.gettrace()
    _sys.settrace(tr)
    try:
        return run(lines)
    finally:
        _sys.settrace(old)


def blank_form(lines, target, lang):
    """Replace one number in the code by ____ (deterministic by the code): (question, answer, wrongs, explanation) or None."""
    import hashlib
    import random as _random
    import re as _re
    if lang not in BLANK_Q:
        return None
    src = "\n".join(lines)
    R = _random.Random(hashlib.md5(src.encode("utf-8")).hexdigest())
    if R.random() >= BLANK_RATE:
        return None
    spots = []
    for li, ln in enumerate(lines):
        for m in _re.finditer(r"(?<![\w.])\d+(?![\w.])", ln):
            before = ln[:m.start()]
            if before.count("'") % 2 or before.count('"') % 2 or "#" in before:
                continue
            spots.append((li, m.start(), m.end(), int(m.group())))
    R.shuffle(spots)
    for li, a, z, v in spots[:6]:
        def put(x):
            ls = list(lines)
            ls[li] = ls[li][:a] + str(x) + ls[li][z:]
            return ls
        wr = []
        for c in (v + 1, v - 1, v + 2, v * 2, v - 2, v + 3, v + 10):
            if c == v or c < 0 or c in wr:
                continue
            try:
                o = _safe_run(put(c))
            except BaseException:
                continue
            if o != str(target) and o:
                wr.append(c)
        if len(wr) < 3:
            continue
        shown = code(put("____"))
        q, e = BLANK_Q[lang]
        return shown + q.format(t=esc(str(target))), v, wr, e.format(v=v, t=esc(str(target)))
    return None


def pyout(R, lines, wrongs, e, q=SORTIE):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(R, lines, wrongs, e, q=SORTIE):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = blank_form(lines, a, "fr")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


def lst(xs):
    return "[" + ", ".join(repr(x) for x in xs) + "]"


# ------------------------------------------------------------ bases
def b(n, w=8):
    return format(n, "0%db" % w)


def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Quelle est la valeur décimale du nombre binaire <b>%s</b>₂ ?" % s, n, [int(s[::-1], 2), n + 1, n - 1, int(s, 10) if len(s) < 7 else n * 2], "",
                  "On additionne les puissances de 2 sous les 1 : %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Comment s’écrit <b>%d</b> en binaire ?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Divisions successives par 2 : %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Quelle est la valeur décimale de <b>%s</b>₁₆ ?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Comment s’écrit <b>%d</b> en hexadécimal ?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)],
                  "%d = %d × 16 + %d, soit %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Comment s’écrit <b>%s</b>₂ en hexadécimal ?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "On regroupe les bits par 4 : %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Quel est le plus grand entier naturel que l’on peut écrire avec <b>%d bits</b> ?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Avec %d bits on code 2^%d = %d valeurs, de 0 à %d." % (w, w, 2 ** w, 2 ** w - 1))


def bin_add(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Calcule en binaire : <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, soit %s en binaire (avec les retenues)." % (a, c, s, b(s)))


def complement2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Quelle est l’écriture de <b>−%d</b> en complément à 2 sur 8 bits ?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "On écrit %d = %s, on inverse les bits (%s) puis on ajoute 1 : %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("Le mot de 8 bits <b>%s</b> code un entier relatif en complément à 2. Quelle est sa valeur ?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Le bit de poids fort vaut 1 : le nombre est négatif. %d − 256 = %d." % (n, n - 256), neg=True)
    if k == 2:
        w = R.choice([4, 8, 16])
        lo = -(2 ** (w - 1))
        return nq("En complément à 2 sur <b>%d bits</b>, quel est le plus petit entier représentable ?" % w, lo, [-(2 ** w), lo + 1, -(2 ** (w - 1) - 1) - 2, -(2 ** w - 1)], "",
                  "Sur %d bits on code de −2^%d = %d à 2^%d − 1 = %d." % (w, w - 1, lo, w - 1, -lo - 1), neg=True)
    w = R.choice([4, 8, 16])
    hi = 2 ** (w - 1) - 1
    return nq("En complément à 2 sur <b>%d bits</b>, quel est le plus grand entier représentable ?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Sur %d bits on code de %d à %d." % (w, -hi - 1, hi))


# ------------------------------------------------------------ texte
def texte(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVWXYZ")
        return nq("En ASCII, le code de « A » est 65. Quel est le code de « %s » ?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Les lettres se suivent : %s est la %de lettre, donc 65 + %d = %d." % (c, ord(c) - 64, ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghkmnprstvwxyz")
        return nq("En ASCII, le code de « a » est 97. Quel est le code de « %s » ?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "",
                  "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["été", "café", "élève", "Noël", "forêt", "garçon", "hôtel", "maïs", "fenêtre", "début", "là", "ça"])
    n = len(w.encode("utf-8"))
    return nq("Combien d’octets occupe le mot <b>%s</b> codé en UTF-8 ?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Les lettres ASCII prennent 1 octet, les lettres accentuées 2 octets en UTF-8 : %d octets." % n)


# ------------------------------------------------------------ booléens
def booleen(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ops = [("a > 5 and b < 10", "and"), ("a > 5 or b < 10", "or"), ("not (a == b)", "not"), ("a % 2 == 0 and b % 2 == 0", "and"),
           ("a > b or a == 0", "or"), ("not a > b and b > 3", "not"), ("(a + b) > 20", "cmp"), ("a != b and not b == 0", "and")]
    ex, _ = R.choice(ops)
    lines = ["a = %d" % a, "b = %d" % c, "print(%s)" % ex]
    return pyout(R, lines, ["True", "False", "Erreur", str(a), "None"], "Il faut évaluer chaque comparaison puis combiner : and est vrai si les deux sont vrais, or si au moins un est vrai.")


PORTES = {"ET": lambda x, y: x & y, "OU": lambda x, y: x | y, "OU exclusif": lambda x, y: x ^ y, "NON-ET": lambda x, y: 1 - (x & y), "NON-OU": lambda x, y: 1 - (x | y)}


def porte(R):
    g = R.choice(sorted(PORTES))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = PORTES[g](x, y)
        return sq("Quelle est la sortie de la porte <b>%s</b> pour les entrées a = %d et b = %d ?" % (g, x, y), str(v), [str(1 - v), "2", "Impossible à dire"],
                  "Table de vérité de %s : pour (%d, %d) la sortie vaut %d." % (g, x, y, v))
    c = sum(PORTES[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("Dans la table de vérité de la porte <b>%s</b> à deux entrées, combien de lignes donnent la sortie 1 ?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "On teste les 4 combinaisons (0,0), (0,1), (1,0), (1,1) : %d donnent 1." % c)


# ------------------------------------------------------------ Python : bases
def affect(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        lines = ["a = %d" % a, "b = %d" % c, "a = a + b", "b = a - b", "print(a, b)"]
        return pyout(R, lines, ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)], "On suit les affectations ligne par ligne.")
    if k == 1:
        lines = ["x = %d" % (a * 3 + c), "print(x // %d, x %% %d)" % (c, c)]
        x = a * 3 + c
        return pyout(R, lines, ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)], "// donne le quotient entier et % le reste de la division euclidienne.")
    if k == 2:
        lines = ["x = %d" % a, "x = x * 2", "x = x - %d" % c, "print(x)"]
        return pynum(R, lines, [a * 2, a - c, (a - c) * 2, a * 2 + c], "x vaut %d, puis %d, puis %d." % (a, 2 * a, 2 * a - c))
    lines = ["print(%d ** 2 + %d / 2)" % (c, a * 2)]
    return pyout(R, lines, [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a * 2 // 2 + 1) + ".0", "%d" % (c * c + a)], "** est la puissance et / donne toujours un flottant.")


def boucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        lines = ["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"]
        s = sum(range(a, c))
        return pynum(R, lines, [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a], "range(%d, %d) va de %d à %d (la borne de fin est exclue) : s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n = R.randint(20, 90)
        d = R.choice([2, 3, 5])
        lines = ["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"]
        return pynum(R, lines, [n // d, n % d + 1, 1, 7], "On divise %d par %d jusqu’à 0 et on compte les tours." % (n, d))
    if k == 2:
        n = R.randint(3, 6)
        m = R.randint(2, 5)
        lines = ["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"]
        return pynum(R, lines, [n + m, n * m + 1, n, m], "Boucles imbriquées : %d × %d = %d tours." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    lines = ["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"]
    c = sum(1 for x in xs if x > v)
    return pynum(R, lines, [c + 1, 6 - c, c - 1 if c else 6, len(xs)], "On compte les éléments strictement supérieurs à %d." % v)


def condition(R):
    x = R.randint(-5, 25)
    lines = ["x = %d" % x, "if x < 0:", "  print('négatif')", "elif x < 10:", "  print('petit')", "elif x < 20:", "  print('moyen')", "else:", "  print('grand')"]
    return pyout(R, lines, ["négatif", "petit", "moyen", "grand"], "Python teste les conditions dans l’ordre et exécute seulement le premier bloc vrai.")


def tableau(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(7)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout(R, [T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Les indices commencent à 0 : t[%d] est le %de élément." % (i, i + 1))
    if k == 1:
        return pyout(R, [T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] est le dernier élément et t[0] le premier.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout(R, [T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append ajoute un élément à la fin : la longueur augmente de 1.")
    if k == 3:
        return pyout(R, [T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "La liste en compréhension garde les éléments pairs et les multiplie par 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout(R, [T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "La tranche t[%d:%d] s’arrête avant l’indice %d." % (a, a + 2, a + 2))
    if k == 5:
        lines = [T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"]
        return pyout(R, lines, [min(xs), xs[0], xs[-1], sum(xs)], "C’est l’algorithme du maximum : m garde la plus grande valeur rencontrée.")
    n = R.randint(2, 4)
    return pyout(R, ["t = [[0] * %d for i in range(%d)]" % (n + 1, n), "t[1][2] = 5", "print(len(t), len(t[0]))"], ["%d %d" % (n + 1, n), "%d %d" % (n, n), "%d %d" % (n + 1, n + 1), "5 %d" % n],
                 "Il y a %d lignes de %d éléments." % (n, n + 1))


def tuple_dico(R):
    k = R.randrange(6)
    noms = R.sample(["Léa", "Hugo", "Inès", "Tom", "Jade", "Nathan", "Chloé", "Louis"], 3)
    notes = R.sample(range(8, 20), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(noms, notes)) + "}"
    if k == 0:
        return pyout(R, [D, "print(d['%s'])" % noms[1]], [notes[0], notes[2], noms[1], "KeyError"], "On accède à une valeur par sa clé.")
    if k == 1:
        return pyout(R, [D, "d['Zoé'] = 14", "print(len(d))"], ["3", "14", "5", "1"], "Ajouter une nouvelle clé ajoute un couple : 4 éléments.")
    if k == 2:
        return pyout(R, [D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(notes) + 1), noms[0], str(max(notes)), "3"], "Parcourir un dictionnaire parcourt ses clés ; d[c] donne la valeur.")
    if k == 3:
        a, c = R.randint(1, 9), R.randint(10, 20)
        return pyout(R, ["p = (%d, %d)" % (a, c), "x, y = p", "print(y - x)"], [str(a - c), str(a + c), "(%d, %d)" % (a, c), str(c)], "On décompose le p-uplet : x = %d et y = %d." % (a, c))
    if k == 4:
        return pyout(R, ["p = (3, 5, 7)", "p[0] = 1", "print(p)"], ["(1, 5, 7)", "(3, 5, 7)", "(1, 3, 5, 7)", "TypeError"], "Un p-uplet n’est pas modifiable : Python lève une TypeError.", q="Que se passe-t-il ?")
    return pyout(R, [D, "print('%s' in d)" % R.choice(noms + ["Zoé"])], ["True", "False", "None", "KeyError"], "in teste la présence d’une clé.")


def fonction(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(3)
    if k == 0:
        lines = ["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"]
        return pynum(R, lines, [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d puis f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        lines = ["def somme(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(somme(%d))" % n]
        return pynum(R, lines, [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)], "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    lines = ["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)]
    return pynum(R, lines, [2 * a, c + a, a + c + 1, 0], "g(%d) = %d et g(%d) = %d." % (c + a, a, c, c + a))


def chaine(R):
    w = R.choice(["informatique", "algorithme", "python", "ordinateur", "réseau", "données", "binaire", "variable"])
    k = R.randrange(4)
    if k == 0:
        return pyout(R, ["m = '%s'" % w, "print(len(m))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len donne le nombre de caractères.")
    if k == 1:
        return pyout(R, ["m = '%s'" % w, "print(m[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "La tranche m[1:4] prend les indices 1, 2 et 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(R, ["m = '%s'" % w, "n = 0", "for c in m:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "On compte les « %s » : %d." % (c, w.count(c)))
    return pyout(R, ["m = '%s'" % w, "print(m[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "La tranche [::-1] renverse la chaîne.")


# ------------------------------------------------------------ algorithmes de première
def tri_insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x = t[i]
        j = i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("On applique le tri par insertion à %s. Quel est le tableau après le traitement des indices 1 à %d ?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k]) + xs[k:]), lst(sorted(xs[:k + 2]) + xs[k + 2:])],
              "Après %d étapes, les %d premiers éléments sont triés entre eux ; les autres n’ont pas bougé." % (k, k + 1))


def tri_selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("On applique le tri par sélection à %s. Quel est le tableau après %d étape%s ?" % (lst(xs), k, "s" if k > 1 else ""), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "À chaque étape, on cherche le minimum de la partie non triée et on l’échange avec le premier élément de cette partie.")


def dichotomie(R):
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if R.random() < 0.45:
        import math
        c = math.floor(math.log2(n)) + 1
        return nq("Dans un tableau trié de <b>%s</b> éléments, combien de comparaisons faut-il au maximum pour une recherche dichotomique ?" % format(n, ",").replace(",", NB), c,
                  [n // 2, n, c * 2, c + 3], "", "À chaque étape on divise la zone par 2 : environ log₂(n) + 1 = %d comparaisons." % c)
    t = sorted(R.sample(range(1, 99), 9))
    x = R.choice(t)
    g, d, s = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        s.append(t[m])
        if t[m] == x:
            break
        if t[m] < x:
            g = m + 1
        else:
            d = m - 1
    return nq("On cherche <b>%d</b> par dichotomie dans %s (milieu = (g + d) // 2). Combien de valeurs sont comparées à %d ?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Valeurs comparées : %s." % ", ".join(map(str, s)))


PIECES = [200, 100, 50, 20, 10, 5, 2, 1]


def glouton(R):
    v = R.randint(13, 399)
    r, rest = [], v
    for p in PIECES:
        while rest >= p:
            r.append(p)
            rest -= p
    if R.random() < 0.5:
        return nq("On rend <b>%d centimes</b> avec l’algorithme glouton et les pièces de 200, 100, 50, 20, 10, 5, 2 et 1 centimes. Combien de pièces rend-on ?" % v, len(r),
                  [len(r) + 1, len(r) - 1, v // 50, len(set(r))], "", "On prend toujours la plus grande pièce possible : %s." % " + ".join(map(str, r)))
    return sq("On rend <b>%d centimes</b> avec l’algorithme glouton (pièces de 200, 100, 50, 20, 10, 5, 2 et 1). Quelle est la première pièce rendue ?" % v, "%d c" % r[0],
              ["%d c" % p for p in PIECES if p != r[0]][:6], "Le glouton choisit d’abord la plus grande pièce inférieure ou égale à %d : %d." % (v, r[0]))


def knn(R):
    pts = []
    while len(pts) < 7:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["rouge", "bleu"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3, 5])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    if k > 1 and (d[k - 1][0] - x) ** 2 + (d[k - 1][1] - y) ** 2 == (d[k][0] - x) ** 2 + (d[k][1] - y) ** 2:
        return None
    if k == 1 and (d[0][0] - x) ** 2 + (d[0][1] - y) ** 2 == (d[1][0] - x) ** 2 + (d[1][1] - y) ** 2:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(set(vote), key=vote.count)
    txt = ", ".join("(%d ; %d) %s" % p for p in pts)
    return sq("Points connus : %s. Avec la distance euclidienne et <b>k = %d</b>, quelle classe l’algorithme des k plus proches voisins donne-t-il au point (%d ; %d) ?" % (txt, k, x, y),
              a, ["rouge" if a == "bleu" else "bleu", "les deux à égalité", "aucune"], "Les %d plus proches voisins sont : %s." % (k, ", ".join("(%d ; %d) %s" % p for p in d[:k])))


# ------------------------------------------------------------ données en tables (CSV)
VILLES = [("Paris", "Île-de-France", 2100000), ("Marseille", "Provence-Alpes-Côte d’Azur", 870000), ("Lyon", "Auvergne-Rhône-Alpes", 520000),
          ("Toulouse", "Occitanie", 500000), ("Nice", "Provence-Alpes-Côte d’Azur", 340000), ("Nantes", "Pays de la Loire", 320000),
          ("Montpellier", "Occitanie", 300000), ("Strasbourg", "Grand Est", 290000), ("Bordeaux", "Nouvelle-Aquitaine", 260000),
          ("Lille", "Hauts-de-France", 235000), ("Rennes", "Bretagne", 225000), ("Grenoble", "Auvergne-Rhône-Alpes", 160000)]


def csv_table(rows):
    return "<span class='code'>ville,region,habitants<br>" + "<br>".join("%s,%s,%d" % r for r in rows) + "</span>"


def table_donnees(R):
    rows = R.sample(VILLES, 6)
    k = R.randrange(4)
    if k == 0:
        reg = R.choice(sorted({r[1] for r in rows}))
        c = sum(1 for r in rows if r[1] == reg)
        return nq("Le fichier CSV contient :" + csv_table(rows) + "Combien de lignes donne la sélection des villes de la région <b>%s</b> ?" % reg, c, [c + 1, 6, 6 - c, c + 2], "",
                  "On garde les lignes dont le descripteur region vaut %s." % reg)
    if k == 1:
        s = sorted(rows, key=lambda r: -r[2])
        return sq("Le fichier CSV contient :" + csv_table(rows) + "On trie la table par nombre d’habitants décroissant. Quelle ville est en premier ?", s[0][0],
                  [s[-1][0], rows[0][0], s[1][0]], "Ordre décroissant : la plus grande valeur vient en premier (%s)." % s[0][0])
    if k == 2:
        return nq("Le fichier CSV contient :" + csv_table(rows) + "Combien de descripteurs (colonnes) a cette table ?", 3, [6, 7, 2, 18], "", "Les descripteurs sont ville, region et habitants.")
    return nq("Le fichier CSV contient :" + csv_table(rows) + "Combien d’enregistrements (lignes de données) contient cette table ?", 6, [7, 3, 5, 18], "", "La première ligne est l’en-tête ; il reste 6 enregistrements.")


# ------------------------------------------------------------ réseau
def ip_reseau(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    ip = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Quelle est l’adresse du réseau de la machine <b>%s/%d</b> ?" % (ip, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "Le masque /%d garde les %d premiers bits (%d octets) et met les autres à 0." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Combien de machines peut-on adresser dans un réseau <b>/%d</b> ?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Il reste %d bits pour les machines : 2^%d − 2 = %s (on retire l’adresse du réseau et celle de diffusion)." % (32 - m, 32 - m, format(h, ",").replace(",", NB)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == ip.split(".")[:m // 8]
    return sq("Les machines <b>%s</b> et <b>%s</b> ont le masque /%d. Sont-elles sur le même réseau ?" % (ip, o, m), "oui" if same else "non",
              ["non" if same else "oui", "seulement avec un routeur", "on ne peut pas savoir"], "On compare les %d premiers octets des deux adresses." % (m // 8))


def debit(R):
    mo = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mo * 8 / d
    if t != int(t):
        return None
    return nq("Combien de secondes faut-il pour transférer un fichier de <b>%d Mo</b> avec un débit de <b>%d Mbit/s</b> ?" % (mo, d), int(t), [mo / d if mo % d == 0 and mo // d != t else t + 1, mo * d, t * 8, t / 2 if t % 2 == 0 else t + 2], "s",
              "%d Mo = %d Mbit ; %d ÷ %d = %d s." % (mo, mo * 8, mo * 8, d, t))


def image(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (3000, 2000), (640, 480)])
    if k == 0:
        px = w * h
        return nq("Combien de pixels contient une image de <b>%d × %d</b> pixels ?" % (w, h), px, [w + h, px * 3, px // 2, px * 8], "", "%d × %d = %s pixels." % (w, h, format(px, ",").replace(",", NB)))
    if k == 1:
        mo = w * h * 3 / 1000000
        return nq("Une image de <b>%d × %d</b> pixels est codée en RVB sur 3 octets par pixel, sans compression. Quelle est sa taille en Mo (1 Mo = 10⁶ octets) ?" % (w, h), mo,
                  [w * h / 1000000, mo * 8, mo / 3 * 24, mo * 2], "Mo", "%d × %d × 3 octets = %s octets." % (w, h, format(w * h * 3, ",").replace(",", NB)))
    r, g, bb = R.choice([(255, 0, 0, "rouge"), (0, 255, 0, "vert"), (0, 0, 255, "bleu"), (255, 255, 255, "blanc"), (0, 0, 0, "noir"), (255, 255, 0, "jaune")])[:3]
    nom = {(255, 0, 0): "rouge", (0, 255, 0): "vert", (0, 0, 255): "bleu", (255, 255, 255): "blanc", (0, 0, 0): "noir", (255, 255, 0): "jaune"}[(r, g, bb)]
    return sq("Quelle couleur correspond au codage RVB <b>(%d, %d, %d)</b> ?" % (r, g, bb), nom, [x for x in ["rouge", "vert", "bleu", "blanc", "noir", "jaune"] if x != nom],
              "Rouge + vert donne jaune ; les trois à 255 donnent blanc ; les trois à 0 donnent noir.")


# ------------------------------------------------------------ graphes
def _graphe(R, n=6):
    s = "ABCDEFGH"[:n]
    while True:
        e = set()
        for i in range(1, n):
            e.add(tuple(sorted((s[i], s[R.randrange(i)]))))
        while len(e) < n + R.randint(0, 2):
            a, c = R.sample(s, 2)
            e.add(tuple(sorted((a, c))))
        return s, sorted(e)


def graphe(R):
    s, e = _graphe(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = ", ".join("%s–%s" % p for p in e)
    k = R.randrange(4)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("Un graphe non orienté a les arêtes : %s. Quel est le degré du sommet <b>%s</b> ?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s est relié à %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Un graphe non orienté a les arêtes : %s. Combien a-t-il d’arêtes ?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "On compte les couples listés : %d." % len(e))
    if k == 2:
        seen, q = ["A"], ["A"]
        while q:
            x = q.pop(0)
            for y in adj[x]:
                if y not in seen:
                    seen.append(y)
                    q.append(y)
        dfs, st = [], ["A"]
        def go(x):
            dfs.append(x)
            for y in adj[x]:
                if y not in dfs:
                    go(y)
        go("A")
        return sq("Graphe : %s. Quel est l’ordre de visite du parcours en largeur depuis A (voisins pris dans l’ordre alphabétique) ?" % txt, " ".join(seen),
                  [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "Le parcours en largeur visite tous les voisins de A, puis les voisins de leurs voisins (file).")
    dfs = []
    def go(x):
        dfs.append(x)
        for y in adj[x]:
            if y not in dfs:
                go(y)
    go("A")
    seen, q = ["A"], ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in seen:
                seen.append(y)
                q.append(y)
    return sq("Graphe : %s. Quel est l’ordre de visite du parcours en profondeur depuis A (voisins pris dans l’ordre alphabétique) ?" % txt, " ".join(dfs),
              [" ".join(seen), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "Le parcours en profondeur va le plus loin possible avant de revenir en arrière (pile ou récursivité).")


# ------------------------------------------------------------ structures (terminale)
def pile_file(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("dépiler" if k == 0 else "défiler")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("empiler(%d)" if k == 0 else "enfiler(%d)") % x)
    if not st or not out:
        return None
    nom = "pile" if k == 0 else "file"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Une %s vide subit : %s. Quel élément sera retiré au prochain %s ?" % (nom, ", ".join(ops), "dépilement" if k == 0 else "défilement"), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))],
                  "Une pile est LIFO (dernier entré, premier sorti) ; une file est FIFO (premier entré, premier sorti).")
    return sq("Une %s vide subit : %s. Quel est le dernier élément retiré ?" % (nom, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "On suit les opérations une à une : %s retire %s." % ("pile (LIFO)" if k == 0 else "file (FIFO)", "l’élément du sommet" if k == 0 else "l’élément le plus ancien"))


def recursif(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        lines = ["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n]
        import math
        return pynum(R, lines, [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n], "f calcule la factorielle : %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        lines = ["def p(a, n):", "  if n == 0:", "    return 1", "  return a * p(a, n - 1)", "print(p(%d, %d))" % (a, n)]
        return pynum(R, lines, [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p(a, n) calcule a puissance n : %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(3, 8)
        lines = ["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]
        fib = [0, 1]
        for i in range(2, 12):
            fib.append(fib[-1] + fib[-2])
        return pynum(R, lines, [fib[n - 1], fib[n + 1], n, fib[n] + 1], "C’est la suite de Fibonacci : 0, 1, 1, 2, 3, 5, 8, 13, 21… donc f(%d) = %d." % (n, fib[n]))
    n = R.randint(100, 9999)
    lines = ["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n]
    return pynum(R, lines, [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1], "s additionne les chiffres de %d." % n)


def _arbre(R):
    vals = R.sample(range(1, 60), R.randint(5, 8))
    root = None

    def ins(t, v):
        if t is None:
            return [v, None, None]
        if v < t[0]:
            t[1] = ins(t[1], v)
        else:
            t[2] = ins(t[2], v)
        return t
    for v in vals:
        root = ins(root, v)
    return vals, root


def arbre(R):
    vals, t = _arbre(R)

    def h(t):
        return 0 if t is None else 1 + max(h(t[1]), h(t[2]))

    def pre(t):
        return [] if t is None else [t[0]] + pre(t[1]) + pre(t[2])

    def inf(t):
        return [] if t is None else inf(t[1]) + [t[0]] + inf(t[2])

    def suf(t):
        return [] if t is None else suf(t[1]) + suf(t[2]) + [t[0]]
    q = "On insère dans cet ordre %s dans un arbre binaire de recherche vide. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Quelle est la hauteur de l’arbre (un arbre réduit à sa racine a une hauteur de 1) ?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "La hauteur est le nombre de nœuds sur la plus longue branche : %d." % h(t))
    if k == 1:
        return sq(q + "Quel est le parcours infixe de l’arbre ?", " ".join(map(str, inf(t))), [" ".join(map(str, pre(t))), " ".join(map(str, suf(t))), " ".join(map(str, vals))],
                  "Le parcours infixe d’un arbre binaire de recherche donne les valeurs dans l’ordre croissant.")
    if k == 2:
        return sq(q + "Quel est le parcours préfixe de l’arbre ?", " ".join(map(str, pre(t))), [" ".join(map(str, inf(t))), " ".join(map(str, suf(t))), " ".join(map(str, sorted(vals, reverse=True)))],
                  "Préfixe : on note la racine, puis le sous-arbre gauche, puis le sous-arbre droit.")
    return sq(q + "Quel est le parcours suffixe de l’arbre ?", " ".join(map(str, suf(t))), [" ".join(map(str, inf(t))), " ".join(map(str, pre(t))), " ".join(map(str, vals[::-1]))],
              "Suffixe : sous-arbre gauche, sous-arbre droit, puis la racine.")


ELEVES = [("Léa", "2A", 15), ("Hugo", "2B", 12), ("Inès", "2A", 17), ("Tom", "2C", 9), ("Jade", "2B", 14), ("Nathan", "2C", 11), ("Chloé", "2A", 13), ("Louis", "2B", 18)]


def sql_tab(rows):
    return ("<b>Eleve</b><table class='sn-table'><tr><th>nom</th><th>classe</th><th>note</th></tr>"
            + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>")


def sql(R):
    rows = R.sample(ELEVES, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([10, 12, 13, 14, 15])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Combien de lignes renvoie la requête ?<span class='code'>SELECT nom FROM Eleve WHERE note &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "On garde les notes supérieures ou égales à %d." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Que renvoie la requête ?<span class='code'>SELECT MAX(note) FROM Eleve WHERE classe = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), max(r[2] for r in rows) + 1], "", "La meilleure note de la %s est %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Que renvoie la requête ?<span class='code'>SELECT COUNT(DISTINCT classe) FROM Eleve;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT ne compte chaque classe qu’une fois.")
    if k == 3:
        o = sorted(rows, key=lambda r: r[2])
        return sq(sql_tab(rows) + "Quel nom est en première ligne ?<span class='code'>SELECT nom FROM Eleve ORDER BY note;</span>", o[0][0], [o[-1][0], rows[0][0], o[1][0]],
                  "ORDER BY trie par ordre croissant par défaut : la plus petite note vient en premier.")
    n = R.randint(1, 3)
    return sq("Que fait la requête ?<span class='code'>UPDATE Eleve SET note = note + %d WHERE classe = '2A';</span>" % n, "elle augmente de %d la note des élèves de 2A" % n,
              ["elle ajoute une ligne à la table", "elle augmente de %d toutes les notes" % n, "elle supprime les élèves de 2A"], "UPDATE modifie des lignes existantes ; WHERE choisit lesquelles.")


def ordonnancement(R):
    ps = [("P1", 0, R.randint(2, 5)), ("P2", R.randint(1, 2), R.randint(1, 4)), ("P3", R.randint(2, 4), R.randint(1, 3))]
    k = R.randrange(2)
    if k == 0:
        t, fin = 0, {}
        for p, a, d in ps:
            t = max(t, a) + d
            fin[p] = t
        p = R.choice(["P2", "P3"])
        return nq("Processus (nom, arrivée, durée) : %s. Avec l’ordonnancement FIFO (premier arrivé, premier servi), à quel instant <b>%s</b> se termine-t-il ?" % (", ".join("(%s, %d, %d)" % x for x in ps), p),
                  fin[p], [fin[p] + 1, fin[p] - 1, sum(d for _, _, d in ps), dict((x, d) for x, _, d in ps)[p]], "", "Les processus s’exécutent l’un après l’autre dans l’ordre d’arrivée : %s." % ", ".join("%s finit à %d" % (x, fin[x]) for x in fin))
    q = 1
    rest = {p: d for p, _, d in ps}
    order = []
    queue = [p for p, _, _ in ps]
    while queue:
        p = queue.pop(0)
        order.append(p)
        rest[p] -= q
        if rest[p] > 0:
            queue.append(p)
    s = " ".join(order[:6])
    wr = [" ".join(sorted(order[:6])), " ".join(["P1"] * 3 + ["P2"] * 3), " ".join((["P1", "P2", "P3"] * 3)[:6])]
    if s in wr:
        wr = [w for w in wr if w != s] + [" ".join(order[1:7])]
    return sq("Processus présents dès le départ avec les durées %s. Avec le tourniquet (quantum = 1, ordre P1, P2, P3), quelles sont les 6 premières unités de temps ?" % ", ".join("%s : %d" % (p, d) for p, _, d in ps), s, wr,
              "Chaque processus reçoit 1 unité à tour de rôle ; un processus terminé quitte la file.")


def rip(R):
    s = "ABCDEF"
    while True:
        e = {}
        for i in range(1, 6):
            e[tuple(sorted((s[i], s[R.randrange(i)])))] = R.randint(1, 9)
        while len(e) < 8:
            a, c = R.sample(s, 2)
            e[tuple(sorted((a, c)))] = R.randint(1, 9)
        break
    import heapq

    def best(w):
        d = {x: 10 ** 9 for x in s}
        d["A"] = 0
        h = [(0, "A")]
        while h:
            c, x = heapq.heappop(h)
            if c > d[x]:
                continue
            for (a, b2), v in e.items():
                for u, y in ((a, b2), (b2, a)):
                    if u == x and c + w(v) < d[y]:
                        d[y] = c + w(v)
                        heapq.heappush(h, (d[y], y))
        return d
    t = R.choice("DEF")
    txt = ", ".join("%s–%s (coût %d)" % (a, c, v) for (a, c), v in sorted(e.items()))
    if R.random() < 0.5:
        d = best(lambda v: 1)[t]
        return nq("Réseau de routeurs : %s. Avec le protocole RIP, quelle est la distance (en sauts) de A à <b>%s</b> ?" % (txt, t), d, [d + 1, d - 1 if d > 1 else 3, best(lambda v: v)[t], 5], "",
                  "RIP compte le nombre de routeurs traversés ; le plus court chemin de A à %s en compte %d." % (t, d))
    d = best(lambda v: v)[t]
    return nq("Réseau de routeurs : %s. Avec le protocole OSPF, quel est le coût minimal de A à <b>%s</b> ?" % (txt, t), d, [best(lambda v: 1)[t], d + 1, d + 2, d - 1], "",
              "OSPF additionne les coûts des liaisons et choisit le chemin de coût minimal : %d." % d)


def cesar(R):
    w = R.choice(["SECRET", "PYTHON", "RESEAU", "ROUTEUR", "BINAIRE", "DONNEES", "MESSAGE", "CLAVIER"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("On chiffre <b>%s</b> avec le chiffrement de César de clé %d (décalage vers la droite). Quel est le message chiffré ?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Chaque lettre avance de %d rangs dans l’alphabet." % k)
    return sq("Le message <b>%s</b> a été chiffré par César avec la clé %d. Quel est le message en clair ?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "On recule chaque lettre de %d rangs." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Calcule le OU exclusif bit à bit : <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)],
              "Le XOR donne 1 quand les deux bits sont différents. Chiffrer deux fois avec la même clé rend le message de départ.")


def tri_fusion(R):
    a = sorted(R.sample(range(1, 50), 4))
    c = sorted(R.sample([x for x in range(1, 50) if x not in a], 4))
    m = sorted(a + c)
    if R.random() < 0.5:
        return sq("On fusionne les listes triées %s et %s. Quel est le résultat ?" % (lst(a), lst(c)), lst(m), [lst(a + c), lst(c + a), lst(sorted(a + c, reverse=True))],
                  "La fusion compare les têtes des deux listes et prend à chaque fois la plus petite.")
    n = R.choice([8, 16, 32, 64, 1024])
    import math
    return nq("Combien de niveaux de découpage le tri fusion fait-il pour une liste de <b>%d</b> éléments (jusqu’aux listes d’un élément) ?" % n, int(math.log2(n)), [n // 2, n, int(math.log2(n)) + 1, n - 1], "",
              "À chaque niveau on coupe en deux : log₂(%d) = %d niveaux." % (n, int(math.log2(n))))


def prog_dyn(R):
    if R.random() < 0.5:
        coins = R.choice([[1, 3, 4], [1, 5, 6], [1, 4, 6], [1, 7, 10]])
        v = R.randint(8, 20)
        d = [0] + [10 ** 9] * v
        for i in range(1, v + 1):
            for p in coins:
                if p <= i:
                    d[i] = min(d[i], d[i - p] + 1)
        g, rest = 0, v
        for p in sorted(coins, reverse=True):
            g += rest // p
            rest %= p
        return nq("Avec des pièces de %s, quel est le nombre minimal de pièces pour rendre <b>%d</b> (programmation dynamique) ?" % (", ".join(map(str, coins)), v), d[v],
                  [g if g != d[v] else d[v] + 1, d[v] + 2, v // max(coins) + 1 if v // max(coins) + 1 != d[v] else d[v] - 1, v], "",
                  "On calcule le minimum pour chaque montant de 1 à %d en réutilisant les résultats déjà trouvés. Le glouton donnerait %d pièces." % (v, g))
    n = R.randint(5, 9)
    fib = [0, 1]
    calls = [1, 1]
    for i in range(2, n + 1):
        fib.append(fib[-1] + fib[-2])
        calls.append(calls[i - 1] + calls[i - 2] + 1)
    return nq("La fonction récursive naïve fib(n) = fib(n − 1) + fib(n − 2) (avec fib(0) = 0, fib(1) = 1) fait combien d’appels au total pour calculer <b>fib(%d)</b> ?" % n,
              calls[n], [n + 1, calls[n - 1], fib[n], 2 * n], "", "Le nombre d’appels explose ; la mémoïsation ne ferait que %d appels utiles." % (n + 1))


def occurrences(R):
    t = R.choice(["ABRACADABRA", "ATTAGATTACA", "BANANANA", "GCATCGCAGAGAGTATACAGTACG", "TATATATA", "CACAOCACAO"])
    m = R.choice([t[i:i + R.randint(2, 3)] for i in range(len(t) - 3)])
    pos = [i for i in range(len(t) - len(m) + 1) if t[i:i + len(m)] == m]
    if R.random() < 0.5:
        return nq("Combien de fois le motif <b>%s</b> apparaît-il dans le texte <b>%s</b> (les occurrences peuvent se chevaucher) ?" % (m, t), len(pos), [len(pos) + 1, t.count(m) if t.count(m) != len(pos) else len(pos) - 1, len(t) // len(m), 1 if len(pos) > 1 else 3], "",
                  "Le motif apparaît aux positions %s." % ", ".join(map(str, pos)))
    return nq("À quelle position (en comptant à partir de 0) se trouve la première occurrence de <b>%s</b> dans <b>%s</b> ?" % (m, t), pos[0], [pos[0] + 1, pos[-1] if pos[-1] != pos[0] else pos[0] + 2, len(t) - len(m), pos[0] + len(m)], "",
              "On fait glisser le motif sur le texte ; il correspond pour la première fois à la position %d." % pos[0])


def poo(R):
    a, c = R.randint(10, 90), R.randint(1, 30)
    k = R.randrange(3)
    if k == 0:
        lines = ["class Compte:", "  def __init__(self, solde):", "    self.solde = solde", "  def depot(self, x):", "    self.solde = self.solde + x",
                 "c = Compte(%d)" % a, "c.depot(%d)" % c, "c.depot(%d)" % c, "print(c.solde)"]
        return pynum(R, lines, [a + c, a, c * 2, a + 3 * c], "Le constructeur fixe le solde à %d ; chaque appel de depot ajoute %d." % (a, c))
    if k == 1:
        lines = ["class Point:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def deplace(self, dx):", "    self.x = self.x + dx",
                 "p = Point(%d, %d)" % (a, c), "q = Point(%d, %d)" % (c, a), "p.deplace(5)", "print(p.x + q.x)"]
        return pynum(R, lines, [a + c, a + 5, c + 5, a + c + 10], "Chaque objet a ses propres attributs : seul p est déplacé.")
    lines = ["class Pile:", "  def __init__(self):", "    self.t = []", "  def empiler(self, x):", "    self.t.append(x)", "  def depiler(self):", "    return self.t.pop()",
             "p = Pile()", "p.empiler(%d)" % a, "p.empiler(%d)" % c, "print(p.depiler())"]
    return pynum(R, lines, [a, a + c, 2, 0], "Une pile renvoie le dernier élément empilé.")
