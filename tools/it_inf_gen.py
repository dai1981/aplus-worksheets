# -*- coding: utf-8 -*-
"""Italia / Informatica (liceo scientifico, opzione scienze applicate): generatori di domande in italiano.
fn(R) -> item o None. Il codice Python viene eseguito per ottenere la risposta."""
import math
from it_sci import it, nq
from fr_inf_gen import code, run, lst, b, blank_form as _blank

NB = " "
OUT = "Che cosa stampa questo programma?"


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = _blank(lines, a, "it")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


def mil(n):
    s = str(n)
    return s if len(s) < 5 else format(n, ",").replace(",", NB)


# ------------------------------------------------------------ codifica dei numeri
def basi(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Qual è il valore decimale del numero binario <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Si sommano le potenze di 2 dove c’è un 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Come si scrive <b>%d</b> in binario?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Divisioni successive per 2, leggendo i resti dal basso verso l’alto: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Qual è il valore decimale di <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Come si scrive <b>%d</b> in esadecimale?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d, cioè %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Come si scrive <b>%s</b>₂ in esadecimale?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Si raggruppano i bit a gruppi di 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Qual è il numero naturale più grande rappresentabile con <b>%d bit</b>?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Con %d bit si hanno 2^%d = %s combinazioni, da 0 a %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def somma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Calcola in binario: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, cioè %s in binario (con i riporti)." % (a, c, s, b(s)))


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Come si rappresenta <b>−%d</b> in complemento a 2 su 8 bit?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Si scrive %d = %s, si invertono i bit (%s) e si aggiunge 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("La parola di 8 bit <b>%s</b> rappresenta un intero in complemento a 2. Quanto vale?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Il bit più significativo è 1: il numero è negativo. %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("In complemento a 2 su <b>%d bit</b>, qual è il numero più piccolo rappresentabile?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Su %d bit si va da %s a %s." % (w, mil(lo).replace("-", "−"), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("In complemento a 2 su <b>%d bit</b>, qual è il numero più grande rappresentabile?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Su %d bit si va da −%s a %s." % (w, mil(hi + 1), mil(hi)))


def testo(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("In ASCII il codice di «A» è 65. Qual è il codice di «%s»?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Le lettere sono consecutive: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("In ASCII il codice di «a» è 97. Qual è il codice di «%s»?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["città", "perché", "così", "caffè", "università", "più", "papà", "virtù", "lunedì", "età", "né", "già"])
    n = len(w.encode("utf-8"))
    return nq("Quanti byte occupa la parola <b>%s</b> codificata in UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Le lettere ASCII occupano 1 byte, quelle accentate 2 byte in UTF-8: %d byte." % n)


def immagine(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Quanti pixel ha un’immagine di <b>%d × %d</b> pixel?" % (w, h), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%d × %d = %s pixel." % (w, h, mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Un’immagine di <b>%d × %d</b> pixel è codificata in RGB con 3 byte per pixel, senza compressione. Quanti MB occupa (1 MB = 10⁶ byte)?" % (w, h), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%d × %d × 3 = %s byte." % (w, h, mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Con una profondità di colore di <b>%d bit</b> per pixel, quanti colori diversi si possono rappresentare?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Con %d bit si hanno 2^%d = %s combinazioni." % (bits, bits, mil(2 ** bits)))


# ------------------------------------------------------------ logica
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["a > 5 and b < 10", "a > 5 or b < 10", "not (a == b)", "a % 2 == 0 and b % 2 == 0", "a > b or a == 0", "not a > b and b > 3", "(a + b) > 20", "a != b and not b == 0"])
    return pyout(["a = %d" % a, "b = %d" % c, "print(%s)" % ex], ["True", "False", "Errore", str(a), "None"],
                 "Si valuta ogni confronto: and è vero se entrambi sono veri, or se almeno uno è vero, not inverte.")


PORTE = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def porta(R):
    g = R.choice(sorted(PORTE))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = PORTE[g](x, y)
        return sq("Qual è l’uscita della porta <b>%s</b> con ingressi A = %d e B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Non si può dire"], "Tabella di verità di %s: per (%d, %d) l’uscita è %d." % (g, x, y, v))
    c = sum(PORTE[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("Nella tabella di verità della porta <b>%s</b> a due ingressi, quante righe danno uscita 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Si provano le 4 combinazioni: %d danno 1." % c)


# ------------------------------------------------------------ Python
def assegna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["a = %d" % a, "b = %d" % c, "a = a + b", "b = a - b", "print(a, b)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Si seguono le assegnazioni riga per riga.")
    if k == 1:
        x = a * 3 + c
        return pyout(["x = %d" % x, "print(x // %d, x %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// dà il quoziente intero e % il resto della divisione.")
    if k == 2:
        return pynum(["x = %d" % a, "x = x * 2", "x = x - %d" % c, "print(x)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "x vale %d, poi %d, poi %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** è la potenza e / restituisce sempre un float.")


def ciclo(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) va da %d a %d (l’estremo finale è escluso): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "Si divide %d per %d fino a 0 contando i passi." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Cicli annidati: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Si contano gli elementi maggiori di %d." % v)


def selezione(R):
    x = R.randint(-5, 25)
    return pyout(["x = %d" % x, "if x < 0:", "  print('negativo')", "elif x < 10:", "  print('piccolo')", "elif x < 20:", "  print('medio')", "else:", "  print('grande')"],
                 ["negativo", "piccolo", "medio", "grande"], "Python controlla le condizioni in ordine ed esegue solo il primo blocco vero.")


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Gli indici partono da 0: t[%d] è il %d° elemento." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] è l’ultimo elemento e t[0] il primo.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append aggiunge un elemento in fondo: la lunghezza aumenta di 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "La lista per comprensione tiene gli elementi pari e li moltiplica per 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "La fetta t[%d:%d] si ferma prima dell’indice %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "È l’algoritmo del massimo: m conserva il valore più grande.")


NOMI = ["Giulia", "Marco", "Sofia", "Luca", "Aurora", "Matteo", "Chiara", "Andrea"]


def dizionario(R):
    k = R.randrange(5)
    nn = R.sample(NOMI, 3)
    vv = R.sample(range(4, 11), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Si accede a un valore tramite la sua chiave.")
    if k == 1:
        return pyout([D, "d['Elena'] = 9", "print(len(d))"], ["3", "9", "5", "1"], "Aggiungere una nuova chiave aggiunge una coppia: 4 elementi.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "Il ciclo scorre le chiavi; d[c] dà il valore.")
    if k == 3:
        return pyout(["p = (3, 5, 7)", "p[0] = 1", "print(p)"], ["(1, 5, 7)", "(3, 5, 7)", "(1, 3, 5, 7)", "TypeError"], "Una tupla non è modificabile: Python solleva un TypeError.", q="Che cosa succede?")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Elena"])], ["True", "False", "None", "KeyError"], "in verifica la presenza di una chiave.")


def funzione(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(3)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d, poi f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def somma(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(somma(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d e g(%d) = %d." % (c + a, a, c, c + a))


def stringa(R):
    w = R.choice(["informatica", "algoritmo", "python", "computer", "variabile", "programma", "tastiera", "monitor"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len restituisce il numero di caratteri.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "La fetta s[1:4] prende gli indici 1, 2 e 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Si contano le «%s»: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "La fetta [::-1] inverte la stringa.")


# ------------------------------------------------------------ algoritmi
def ord_insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Si applica l’ordinamento per inserimento a %s. Com’è l’array dopo aver inserito gli elementi di indice da 1 a %d?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Dopo %d passi i primi %d elementi sono ordinati tra loro." % (k, k + 1))


def ord_selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Si applica l’ordinamento per selezione a %s. Com’è l’array dopo %d %s?" % (lst(xs), k, "passi" if k > 1 else "passo"), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "A ogni passo si cerca il minimo della parte non ordinata e lo si scambia con il primo elemento di quella parte.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Bubble sort crescente su %s: com’è l’array dopo la prima passata?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Si confrontano le coppie vicine e si scambiano se sono in ordine sbagliato: alla fine il massimo è in fondo.")
    return nq("Bubble sort crescente su %s: quanti scambi fa la prima passata?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Si contano le coppie vicine scambiate: %d." % sw)


def ricerca_bin(R):
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if R.random() < 0.45:
        c = math.floor(math.log2(n)) + 1
        return nq("In un array ordinato di <b>%s</b> elementi, quanti confronti servono al massimo per una ricerca binaria?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "A ogni passo la zona si dimezza: circa log₂(n) + 1 = %d confronti." % c)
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
    return nq("Si cerca <b>%d</b> con la ricerca binaria in %s (medio = (inizio + fine) // 2). Quanti valori vengono confrontati con %d?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Valori confrontati: %s." % ", ".join(map(str, s)))


def complessita(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Un algoritmo di complessità O(n²) impiega 1 secondo con n = %s. Quanti secondi circa con n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "s",
                  "Se n diventa %d volte più grande, il tempo cresce di %d² = %d volte." % (f, f, f * f))
    if k == 1:
        return nq("Un algoritmo di complessità O(n) impiega 2 secondi con n = %s. Quanti secondi circa con n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "s",
                  "Con complessità lineare il tempo cresce come n: %d × 2 = %d s." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>\u00a0\u00a0for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("ricerca binaria in un array ordinato", "O(log n)"), ("ordinamento per selezione", "O(n²)"), ("merge sort", "O(n log n)"), ("ricerca del massimo in un array", "O(n)")]
    c, a = R.choice(xs)
    return sq("Qual è la complessità temporale di: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Si conta come cresce il numero di operazioni con n: %s." % a)


def bisezione(R):
    a, b_ = R.choice([(1, 2), (2, 3), (1, 3), (0, 2)])
    k = R.choice([2, 3, 5, 6, 7])
    if not (a * a < k < b_ * b_):
        return None
    st = R.randint(2, 4)
    lo, hi = float(a), float(b_)
    for _ in range(st):
        m = (lo + hi) / 2
        if m * m < k:
            lo = m
        else:
            hi = m
    f = lambda x: ("%g" % x).replace(".", ",")
    ans = "[%s; %s]" % (f(lo), f(hi))
    wr = ["[%s; %s]" % (f(lo), f((lo + hi) / 2)), "[%s; %s]" % (f((lo + hi) / 2), f(hi)), "[%s; %s]" % (f(a), f(b_)), "[%s; %s]" % (f(lo - (hi - lo)), f(lo))]
    return sq("Si cerca √%d con il metodo di bisezione per x² − %d = 0, partendo dall’intervallo [%d; %d]. Qual è l’intervallo dopo %d passi?" % (k, k, a, b_, st), ans, wr,
              "A ogni passo si prende il punto medio e si tiene la metà in cui x² − %d cambia segno. Dopo %d passi l’ampiezza è %s." % (k, st, f((b_ - a) / 2 ** st)))


def passi_bisezione(R):
    w = R.choice([1, 2, 4])
    eps = R.choice([0.1, 0.01, 0.001])
    n = 0
    while w / 2 ** n > eps:
        n += 1
    f = lambda x: ("%g" % x).replace(".", ",")
    return nq("Con il metodo di bisezione si parte da un intervallo di ampiezza %d. Quanti passi servono almeno perché l’ampiezza sia minore o uguale a %s?" % (w, f(eps)), n,
              [n + 1, n - 1, int(w / eps), n * 2], "", "Dopo n passi l’ampiezza è %d / 2ⁿ: serve 2ⁿ ≥ %s, cioè n = %d." % (w, f(w / eps), n))


def foglio(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(5)
    if k == 0:
        return nq(tab + "Che valore mostra la cella con la formula <b>=SOMMA(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Somma da A1 ad A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Che valore mostra la cella con la formula <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "Il massimo da B1 a B4 è %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Che valore mostra la formula <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Che valore mostra la formula <b>=CONTA.SE(A1:A4;\">%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Si contano le celle maggiori di %d." % v)
    return sq("La cella C1 contiene <b>=A1+B$1</b>. Che formula si ottiene copiandola in C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "Il riferimento relativo A1 diventa A3; B$1 ha la riga bloccata dal simbolo $.")


# ------------------------------------------------------------ reti
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Qual è l’indirizzo di rete dell’host <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "La maschera /%d tiene i primi %d bit (%d byte) e azzera gli altri." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Quanti host si possono indirizzare in una rete <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Restano %d bit per gli host: 2^%d − 2 = %s (si tolgono l’indirizzo di rete e quello di broadcast)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Gli host <b>%s</b> e <b>%s</b> hanno maschera /%d. Sono nella stessa rete?" % (addr, o, m), "sì" if same else "no", ["no" if same else "sì", "solo con un router", "non si può sapere"],
              "Si confrontano i primi %d byte dei due indirizzi." % (m // 8))


def velocita(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    return nq("Quanti secondi servono per trasferire un file di <b>%d MB</b> con una velocità di <b>%d Mbit/s</b>?" % (mb, d), int(t), [mb / d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t / 2 if t % 2 == 0 else t + 2], "s",
              "%d MB = %d Mbit; %d : %d = %d s." % (mb, mb * 8, mb * 8, d, t))


# ------------------------------------------------------------ strutture e OOP
def pila_coda(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("pop" if k == 0 else "dequeue")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("push(%d)" if k == 0 else "enqueue(%d)") % x)
    if not st or not out:
        return None
    nome = "pila" if k == 0 else "coda"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Una %s vuota subisce: %s. Quale elemento verrà estratto alla prossima operazione %s?" % (nome, ", ".join(ops), "pop" if k == 0 else "dequeue"), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "La pila è LIFO (ultimo entrato, primo uscito); la coda è FIFO (primo entrato, primo uscito).")
    return sq("Una %s vuota subisce: %s. Qual è l’ultimo elemento estratto?" % (nome, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Si seguono le operazioni una per una (%s)." % ("LIFO" if k == 0 else "FIFO"))


def ricorsione(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f calcola il fattoriale: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(a, n):", "  if n == 0:", "    return 1", "  return a * p(a, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p calcola la potenza: %d^%d = %d." % (a, n, a ** n))
    n = R.randint(100, 9999)
    return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                 "s somma le cifre di %d." % n)


def oggetti(R):
    a, c = R.randint(10, 90), R.randint(1, 30)
    k = R.randrange(3)
    if k == 0:
        return pynum(["class Conto:", "  def __init__(self, saldo):", "    self.saldo = saldo", "  def versa(self, x):", "    self.saldo = self.saldo + x",
                      "c = Conto(%d)" % a, "c.versa(%d)" % c, "c.versa(%d)" % c, "print(c.saldo)"], [a + c, a, c * 2, a + 3 * c], "Il costruttore imposta il saldo a %d; ogni versa aggiunge %d." % (a, c))
    if k == 1:
        return pynum(["class Punto:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def sposta(self, dx):", "    self.x = self.x + dx",
                      "p = Punto(%d, %d)" % (a, c), "q = Punto(%d, %d)" % (c, a), "p.sposta(5)", "print(p.x + q.x)"], [a + c, a + 5, c + 5, a + c + 10], "Ogni oggetto ha i propri attributi: solo p viene spostato.")
    return pynum(["class Animale:", "  def zampe(self):", "    return 4", "class Uccello(Animale):", "  def zampe(self):", "    return 2",
                  "a = Animale()", "u = Uccello()", "print(a.zampe() * %d + u.zampe())" % (c % 5 + 1)], [4 * (c % 5 + 1) + 4, 2 * (c % 5 + 1) + 2, 6, 4 * (c % 5 + 1)],
                 "Uccello eredita da Animale ma ridefinisce il metodo zampe (overriding).")


STUD = [("Giulia", "3A", 8), ("Marco", "3B", 6), ("Sofia", "3A", 9), ("Luca", "3C", 5), ("Aurora", "3B", 7), ("Matteo", "3C", 6), ("Chiara", "3A", 7), ("Andrea", "3B", 10)]


def sql_tab(rows):
    return "<b>Studente</b><table class='sn-table'><tr><th>nome</th><th>classe</th><th>voto</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(STUD, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([6, 7, 8])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Quante righe restituisce la query?<span class='code'>SELECT nome FROM Studente WHERE voto &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Si tengono i voti maggiori o uguali a %d." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Che cosa restituisce la query?<span class='code'>SELECT MAX(voto) FROM Studente WHERE classe = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 11], "", "Il voto più alto della %s è %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Che cosa restituisce la query?<span class='code'>SELECT COUNT(DISTINCT classe) FROM Studente;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT conta ogni classe una sola volta.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        if o[0][2] == o[1][2]:
            return None
        return sq(sql_tab(rows) + "Quale nome compare nella prima riga?<span class='code'>SELECT nome FROM Studente ORDER BY voto;</span>", o[0][0], [o[-1][0], rows[0][0], o[1][0]],
                  "ORDER BY ordina in modo crescente per impostazione predefinita.")
    cl = R.choice(sorted({r[1] for r in rows}))
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Quante righe restituisce la query?<span class='code'>SELECT classe, COUNT(*) FROM Studente GROUP BY classe;</span>", len(g), [6, len(g) + 1, max(g.values()), 1], "",
              "GROUP BY crea una riga per ogni classe diversa.")


def cesare(R):
    w = R.choice(["SEGRETO", "PYTHON", "ROUTER", "BINARIO", "MESSAGGIO", "TASTIERA", "SCUOLA", "CHIAVE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("Si cifra <b>%s</b> con il cifrario di Cesare di chiave %d (spostamento a destra, alfabeto di 26 lettere). Qual è il messaggio cifrato?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Ogni lettera avanza di %d posizioni." % k)
    return sq("Il messaggio <b>%s</b> è stato cifrato con Cesare di chiave %d. Qual è il testo in chiaro?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Si sposta ogni lettera indietro di %d posizioni." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Calcola lo XOR bit a bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "Lo XOR dà 1 quando i due bit sono diversi.")


def merge(R):
    a = sorted(R.sample(range(1, 50), 4))
    c = sorted(R.sample([x for x in range(1, 50) if x not in a], 4))
    if R.random() < 0.5:
        return sq("Si fondono le liste ordinate %s e %s. Qual è il risultato?" % (lst(a), lst(c)), lst(sorted(a + c)), [lst(a + c), lst(c + a), lst(sorted(a + c, reverse=True))],
                  "La fusione confronta le teste delle due liste e prende ogni volta la più piccola.")
    n = R.choice([8, 16, 32, 64, 1024])
    return nq("Quanti livelli di divisione fa il merge sort su una lista di <b>%s</b> elementi (fino a liste di un elemento)?" % mil(n), int(math.log2(n)), [n // 2, n, int(math.log2(n)) + 1, n - 1], "",
              "A ogni livello si divide a metà: log₂(%d) = %d livelli." % (n, int(math.log2(n))))


def turing(R):
    s = "".join(R.choice("01") for _ in range(R.randint(4, 7)))
    k = R.randrange(2)
    if k == 0:
        t = "".join("1" if c == "0" else "0" for c in s)
        return sq("Una macchina di Turing parte dal primo simbolo del nastro <b>%s</b>. Regola: in q0, se legge 0 scrive 1, se legge 1 scrive 0, e si sposta a destra; sul blank si ferma. Che cosa c’è sul nastro alla fine?" % s,
                  t, [s, s[::-1], t[::-1] if t[::-1] != t else s + "0"], "La macchina inverte ogni bit e si ferma alla prima cella vuota.")
    n = s.count("1")
    return nq("Una macchina di Turing scorre il nastro <b>%s</b> da sinistra a destra contando gli 1 (stato q0 → q1 a ogni 1 letto e viceversa). Quanti cambi di stato fa?" % s, n,
              [len(s), len(s) - n, n + 1, n - 1 if n else 2], "", "Cambia stato a ogni 1 letto: %d volte. Alla fine lo stato dice se il numero di 1 è pari o dispari." % n)


# ------------------------------------------------------------ aggiunte
def unita(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Quanti byte sono <b>%d %s</b> (con i prefissi del Sistema Internazionale, 1 kB = 1000 byte)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s byte." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Quanti bit sono <b>%d byte</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bit: %d × 8 = %d bit." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("Una chiavetta da <b>%d GB</b> contiene file da %d MB ciascuno. Quanti file ci stanno al massimo (1 GB = 1000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Quanti byte sono <b>%d KiB</b> (1 KiB = 1024 byte)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1024 = %s byte." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("BN") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Una riga di un’immagine in bianco (B) e nero (N) è <b>%s</b>. Come si codifica con la run-length encoding (numero seguito dal colore)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Si contano le ripetizioni consecutive dello stesso colore: %s." % enc)
    return sq("La riga codificata con la run-length encoding <b>%s</b> che cosa rappresenta?" % enc, s, [s[::-1] if s[::-1] != s else s + "B", s[1:] + s[0] if s[1:] + s[0] != s else s + "N", "".join("N" if c == "B" else "B" for c in s)],
              "Si ripete ogni colore il numero di volte indicato.")


def fz(x, d=4):
    s = ("%." + str(d) + "f") % x
    s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


def errori(R):
    k = R.randrange(3)
    if k == 0:
        v, a = R.choice([(3.14159, 3.14), (2.71828, 2.72), (1.41421, 1.41), (1.73205, 1.73), (0.33333, 0.33), (0.66667, 0.67)])
        e = abs(v - a)
        return sq("Il valore esatto è %s e la sua approssimazione è %s. Qual è l’errore assoluto (arrotondato a 4 cifre decimali)?" % (fz(v, 5), fz(a, 2)), fz(e),
                  [fz(e / v), fz(e * 10), fz(v + a, 2), fz(e / 10, 5)], "Errore assoluto = |valore esatto − approssimazione| = %s." % fz(e))
    if k == 1:
        v = R.choice([50, 80, 100, 120, 200, 250, 400, 500])
        e = R.choice([1, 2, 4, 5])
        p = e * 100 / v
        return nq("Una misura vale %d e l’errore assoluto è %d. Qual è l’errore relativo percentuale?" % (v, e), p, [e * 100 / (v - e), e, v / e, p * 10], "%",
                  "Errore relativo = errore assoluto : valore = %d : %d; in percentuale %s%%." % (e, v, fz(p, 2)))
    x = R.choice([2.346, 7.581, 3.149, 12.775, 0.6178, 5.0549])
    d = R.choice([1, 2])
    q = 10 ** d
    tr = math.floor(x * q) / q
    ar = math.floor(x * q + 0.5) / q
    if tr == ar:
        return None
    if R.random() < 0.5:
        return sq("Che cosa si ottiene <b>troncando</b> %s alla %s cifra decimale?" % (fz(x), "prima" if d == 1 else "seconda"), fz(tr, d), [fz(ar, d), fz(x, d + 1), fz(tr + 2 / q, d)],
                  "Il troncamento elimina le cifre successive senza guardarle: %s." % fz(tr, d))
    return sq("Che cosa si ottiene <b>arrotondando</b> %s alla %s cifra decimale?" % (fz(x), "prima" if d == 1 else "seconda"), fz(ar, d), [fz(tr, d), fz(x, d + 1), fz(ar + 1 / q, d)],
              "Si guarda la cifra successiva: se è 5 o più si aumenta di 1. Risultato: %s." % fz(ar, d))


def trapezi(R):
    k = R.randrange(3)
    if k == 0:
        a, c = R.choice([(0, 2), (0, 4), (1, 3), (0, 6), (2, 6)])
        n = R.choice([2, 4])
        h = (c - a) / n
        xs = [a + i * h for i in range(n + 1)]
        f = lambda x: x * x
        s = h * (f(xs[0]) / 2 + sum(f(x) for x in xs[1:-1]) + f(xs[-1]) / 2)
        ex = (c ** 3 - a ** 3) / 3
        return sq("Si approssima l’integrale di f(x) = x² tra %d e %d con il metodo dei trapezi con %d intervalli. Che valore si ottiene?" % (a, c, n), fz(s, 3),
                  [fz(ex, 3), fz(s * 2, 3), fz(h * sum(f(x) for x in xs[:-1]), 3), fz(s / 2, 3)], "h = %s; somma = h · (f(x₀)/2 + … + f(xₙ)/2) = %s. Il valore esatto è %s." % (fz(h), fz(s, 3), fz(ex, 3)))
    if k == 1:
        a, c = R.choice([(0, 2), (0, 4), (1, 5), (0, 6), (2, 8)])
        n = R.choice([2, 4])
        h = (c - a) / n
        f = lambda x: 2 * x + 1
        s = h * sum(f(a + i * h) for i in range(n))
        return sq("Si approssima l’integrale di f(x) = 2x + 1 tra %d e %d con il metodo dei rettangoli (estremo sinistro) e %d intervalli. Che valore si ottiene?" % (a, c, n), fz(s, 3),
                  [fz((c * c + c) - (a * a + a), 3), fz(h * sum(f(a + i * h) for i in range(1, n + 1)), 3), fz(s * 2, 3), fz(s / h, 3)],
                  "h = %s; si sommano le aree dei rettangoli h · f(x) negli estremi sinistri: %s." % (fz(h), fz(s, 3)))
    x0 = R.choice([1, 2, 3])
    kk = R.choice([2, 3, 5, 7, 10])
    x1 = x0 - (x0 * x0 - kk) / (2 * x0)
    return sq("Con il metodo di Newton per f(x) = x² − %d, partendo da x₀ = %d, quanto vale x₁ = x₀ − f(x₀)/f′(x₀)?" % (kk, x0), fz(x1, 4),
              [fz(x0 - (x0 * x0 - kk), 4), fz(x0 + (x0 * x0 - kk) / (2 * x0), 4), fz(kk / x0, 4), fz((x1 + kk / x1) / 2, 4)],
              "f′(x) = 2x; x₁ = %d − (%d − %d)/%d = %s." % (x0, x0 * x0, kk, 2 * x0, fz(x1, 4)))
