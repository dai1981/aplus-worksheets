# -*- coding: utf-8 -*-
"""Sverige / Programmering nivå 2 (Gy25, ämnet programmering): objektorientering med arv, rekursion, effektiva algoritmer,
datastrukturer (länkade listor, hashtabeller, träd och grafer), filer och databaser, testning och versionshantering samt händelsestyrda program."""
import math
from se_inf import I
import se_inf_gen as D
from se_inf_gen import sq, nq, pyout, pynum, lst

VQ = "Vad betyder begreppet ”{k}”?"
VB = "Vilket begrepp passar till beskrivningen: {v}?"


def std(K, T, G, TF, a, b):
    return [("Begrepp", [(K.P(T, VQ, VB), 20)]), ("Sortera", [(K.G(G), 20)]),
            ("Sant eller falskt?", [(K.TF(*TF, topic=a), 10), (K.TF(*TF, topic=b), 10)]),
            ("Tillämpa", [(K.P(T, "Vad används ”{k}” till?"), 10), (K.G(G), 10)]),
            ("Blandade uppgifter", [(K.P(T, VQ, VB), 7), (K.G(G), 7), (K.TF(*TF, topic=a), 6)])]


# ============================================================ generatorer
DJUR = [("Djur", "Hund", "Voff"), ("Djur", "Katt", "Mjau"), ("Djur", "Ko", "Mu"), ("Djur", "Anka", "Kvack"), ("Djur", "Får", "Bä"), ("Fordon", "Bil", "Tut"),
        ("Fordon", "Cykel", "Pling"), ("Fordon", "Tag", "Tuut"), ("Instrument", "Trumma", "Bom"), ("Instrument", "Klocka", "Ding")]


def arv(R):
    o, u, ljud = R.choice(DJUR)
    u = u.replace("å", "a")
    k = R.randrange(4)
    if k == 0:
        L = ["class %s:" % o, "  def ljud(self):", "    return 'tyst'", "class %s(%s):" % (u, o), "  def ljud(self):", "    return '%s'" % ljud, "x = %s()" % u, "print(x.ljud())"]
        return pyout(L, ["tyst", "%styst" % ljud, "None"], "%s skriver över (överskuggar) metoden ljud i superklassen %s, så den nya metoden används." % (u, o))
    if k == 1:
        n = R.randint(2, 8)
        L = ["class %s:" % o, "  def __init__(self):", "    self.antal = %d" % n, "class %s(%s):" % (u, o), "  pass", "x = %s()" % u, "print(x.antal)"]
        return pynum(L, [n + 1, n * 2, n + 2, n - 1], "%s ärver konstruktorn och därmed attributet antal från %s." % (u, o))
    if k == 2:
        a, b = R.randint(2, 9), R.randint(2, 9)
        L = ["class Form:", "  def area(self):", "    return 0", "class Rektangel(Form):", "  def __init__(self, b, h):", "    self.b = b", "    self.h = h", "  def area(self):", "    return self.b * self.h",
             "class Kvadrat(Rektangel):", "  def __init__(self, s):", "    super().__init__(s, s)", "former = [Rektangel(%d, %d), Kvadrat(%d)]" % (a, b, b), "print(sum(f.area() for f in former))"]
        return pynum(L, [a * b, b * b, a * b + b, 0], "Polymorfism: varje objekt använder sin egen area-metod: %d · %d + %d · %d = %d." % (a, b, b, b, a * b + b * b))
    return sq("Klassen <b>%s</b> ärver från <b>%s</b>. Vilket påstående stämmer?" % (u, o), "%s är subklass och %s är superklass." % (u, o),
              ["%s är subklass och %s är superklass." % (o, u), "%s ärver alla metoder från %s." % (o, u), "Klasserna har inget med varandra att göra."],
              "Klassen som ärver kallas subklass; den tar över attribut och metoder från superklassen.")


def mergeq(R):
    k = R.randrange(3)
    if k == 0:
        a = sorted(R.sample(range(1, 60), 3))
        b = sorted(R.sample([x for x in range(1, 60) if x not in a], 3))
        m = sorted(a + b)
        i = R.randint(2, 5)
        return sq("Merge sort slår ihop de sorterade listorna %s och %s. Vilket tal hamnar på plats %d (räknat från 1)?" % (lst(a), lst(b), i), str(m[i - 1]),
                  [str(x) for x in m if x != m[i - 1]], "Ihopslagen lista: %s." % lst(m))
    if k == 1:
        xs = R.sample(range(1, 40), 6)
        p = xs[0]
        left = [x for x in xs[1:] if x < p]
        right = [x for x in xs[1:] if x > p]
        if not left or not right:
            return None
        return sq("Quicksort med första talet som pivot (%d) delar upp %s. Vilka tal hamnar i den vänstra delen?" % (p, lst(xs)), lst(left),
                  [lst(right), lst(sorted(xs[1:])[:len(left) + 1]), lst(left + right[:1])], "Till vänster hamnar talen som är mindre än pivoten %d, i listans ordning." % p)
    n = R.choice([8, 16, 32, 64, 128, 1024])
    l = int(math.log2(n))
    return nq("Merge sort delar en lista med %s element på mitten om och om igen. Hur många nivåer av delningar behövs tills varje del har ett element?" % D.mil(n), l,
              [n // 2, l + 1, n, l * 2], "", "2<sup>%d</sup> = %s, alltså %d nivåer." % (l, D.mil(n), l))


def rek2(R):
    k = R.randrange(4)
    n = R.randint(3, 9)
    if k == 0:
        f = [1, 1]
        while len(f) < n:
            f.append(f[-1] + f[-2])
        return pynum(["def fib(n):", "  if n <= 2:", "    return 1", "  return fib(n - 1) + fib(n - 2)", "print(fib(%d))" % n], [f[-2], f[-1] + 1, n * 2, f[-1] + f[-2]],
                     "fib(n) är summan av de två föregående värdena: 1, 1, 2, 3, 5, … alltså fib(%d) = %d." % (n, f[-1]))
    if k == 1:
        x = R.randint(100, 9999)
        return pynum(["def siffersumma(n):", "  if n < 10:", "    return n", "  return n % 10 + siffersumma(n // 10)", "print(siffersumma(%d))" % x],
                     [sum(map(int, str(x))) + 1, x % 10, len(str(x)), x // 10], "Funktionen lägger rekursivt till sista siffran: siffersumman av %s." % D.mil(x))
    if k == 2:
        a, b = R.randint(12, 90), R.randint(12, 90)
        return pynum(["def sgd(a, b):", "  if b == 0:", "    return a", "  return sgd(b, a % b)", "print(sgd(%d, %d))" % (a, b)], [a * b, min(a, b), abs(a - b), math.gcd(a, b) * 2],
                     "Euklides algoritm: sgd(a, b) = sgd(b, a % b) tills b är 0.")
    w = R.choice(["HEJSAN", "OTTO", "PROGRAM", "TRAD", "KAJAK", "STACK", "PYTHON", "ROTOR", "LISTA", "REGNBAGE"])
    return pyout(["def vand(s):", "  if s == '':", "    return s", "  return vand(s[1:]) + s[0]", "print(vand('%s'))" % w], [w[1:] + w[0], w[:-1], w[0] + w[1:][::-1], w.lower()],
                 "Första bokstaven läggs sist efter den vända resten.")


def hashq(R):
    k = R.randrange(3)
    m = R.choice([7, 10, 11, 13])
    if k == 0:
        x = R.randint(20, 300)
        return nq("En hashtabell har %d platser och hashfunktionen h(x) = x mod %d. På vilket index hamnar nyckeln %d?" % (m, m, x), x % m if x % m else m,
                  [(x // m) % m, (x + 1) % m, m - x % m, x % (m + 1)], "", "%d mod %d = %d." % (x, m, x % m)) if x % m else None
    if k == 1:
        xs = R.sample(range(10, 99), 5)
        idx = [x % m for x in xs]
        c = sum(1 for i in range(len(idx)) if idx[i] in idx[:i])
        if c == 0:
            return None
        return nq("Nycklarna %s läggs in i en hashtabell med h(x) = x mod %d. Hur många kollisioner uppstår (en nyckel får ett index som redan är upptaget)?" % (lst(xs), m), c,
                  [c + 1, c - 1 if c > 1 else 5, len(set(idx)), 0], "", "Indexen blir %s; %d av dem har redan använts av en tidigare nyckel." % (lst(idx), c))
    d = {"apa": R.randint(1, 9), "bil": R.randint(1, 9), "cykel": R.randint(1, 9)}
    key = R.choice(sorted(d))
    v = R.randint(10, 20)
    L = ["d = {'apa': %d, 'bil': %d, 'cykel': %d}" % (d["apa"], d["bil"], d["cykel"]), "d['%s'] = d['%s'] + %d" % (key, key, v), "print(d['%s'])" % key]
    return pynum(L, [v, d[key], d[key] * v, sum(d.values())], "En ordbok (dictionary) är en hashtabell: värdet för '%s' ökar från %d till %d." % (key, d[key], d[key] + v))


def lankad(R):
    xs = R.sample(range(1, 50), R.randint(4, 6))
    k = R.randrange(3)
    if k == 0:
        i = R.randint(2, len(xs))
        return nq("En enkellänkad lista innehåller %s. Hur många noder måste man gå igenom från huvudet för att nå talet %d (huvudet räknas med)?" % (" → ".join(map(str, xs)), xs[i - 1]), i,
                  [i - 1, len(xs), 1, i + 1], "", "Man följer pekarna nod för nod: %d steg." % i)
    if k == 1:
        v = R.randint(51, 99)
        p = R.randint(1, len(xs) - 1)
        ys = xs[:p] + [v] + xs[p:]
        return sq("Listan är %s. Man sätter in %d efter talet %d. Hur ser listan ut?" % (" → ".join(map(str, xs)), v, xs[p - 1]), " → ".join(map(str, ys)),
                  [" → ".join(map(str, xs[:p - 1] + [v] + xs[p - 1:])), " → ".join(map(str, [v] + xs)), " → ".join(map(str, xs + [v]))],
                  "Den nya noden pekar på den gamla efterföljaren, och %d pekar på den nya noden." % xs[p - 1])
    j = R.randint(1, len(xs) - 2)
    ys = xs[:j] + xs[j + 1:]
    return sq("Listan är %s. Man tar bort talet %d genom att låta föregående nod peka på nästa. Hur ser listan ut?" % (" → ".join(map(str, xs)), xs[j]), " → ".join(map(str, ys)),
              [" → ".join(map(str, xs[:j])), " → ".join(map(str, xs[1:])), " → ".join(map(str, xs[:j + 1] + xs[j + 2:]))], "Noden före %d pekar nu direkt på %d." % (xs[j], xs[j + 1]))


def dijkstra(R):
    nodes = "ABCDE"
    while True:
        es = {}
        for i, a in enumerate(nodes):
            for b in nodes[i + 1:]:
                if R.random() < 0.55:
                    es[(a, b)] = R.randint(1, 9)
        dist, done = {"A": 0}, set()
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
    kanter = ", ".join("%s–%s: %d" % (a, b, w) for (a, b), w in sorted(es.items()))
    return nq("En viktad graf har kanterna %s. Hur lång är den kortaste vägen från A till %s (Dijkstras algoritm)?" % (kanter, t), dist[t],
              [direct if direct and direct != dist[t] else dist[t] + 2, dist[t] + 1, sum(es.values()) // 2, dist[t] + 3], "",
              "Dijkstra väljer alltid den ej färdiga nod som har kortast känt avstånd och förbättrar grannarnas avstånd. Svar: %d." % dist[t])


def fil(R):
    rader = R.sample(["Ali;17", "Ebba;15", "Hugo;19", "Maja;16", "Noah;18", "Saga;14", "Elsa;20", "Leo;13"], 4)
    k = R.randrange(3)
    pre = ["rader = %s" % ("[" + ", ".join("'%s'" % r for r in rader) + "]")]
    if k == 0:
        L = pre + ["summa = 0", "for rad in rader:", "  namn, poang = rad.split(';')", "  summa = summa + int(poang)", "print(summa)"]
        s = sum(int(r.split(";")[1]) for r in rader)
        return pynum(L, [s + 1, len(rader), max(int(r.split(";")[1]) for r in rader), s - 1], "Varje rad delas vid semikolon och poängen omvandlas till heltal och summeras.",
                     q="Raderna kommer från en CSV-fil. Vad skriver programmet ut?")
    if k == 1:
        g = R.randint(15, 18)
        L = pre + ["for rad in rader:", "  namn, poang = rad.split(';')", "  if int(poang) >= %d:" % g, "    print(namn, end=' ')"]
        a = " ".join(r.split(";")[0] for r in rader if int(r.split(";")[1]) >= g)
        if not a:
            return None
        return pyout([x for x in L], [" ".join(r.split(";")[0] for r in rader), " ".join(r.split(";")[0] for r in rader if int(r.split(";")[1]) < g) or "inget",
                                      " ".join(r.split(";")[0] for r in rader if int(r.split(";")[1]) > g) or "inget"],
                     "Bara namnen med minst %d poäng skrivs ut, med mellanslag emellan." % g, q="Raderna kommer från en CSV-fil. Vilka namn skrivs ut (i ordning)?")
    i = R.randint(0, 3)
    L = pre + ["delar = rader[%d].split(';')" % i, "print(delar[0])"]
    return pyout(L, [rader[i].split(";")[1], rader[i], rader[(i + 1) % 4].split(";")[0]], "split(';') ger en lista; index 0 är namnet.")


def testfall(R):
    lo = R.choice([0, 1, 5, 10, 18, 20])
    hi = lo + R.choice([9, 10, 20, 30, 40, 47, 50, 80, 100])
    k = R.randrange(2)
    if k == 0:
        return sq("En funktion ska godkänna heltal från %d till och med %d. Vilket testvärde är ett <b>gränsvärde</b> som bör testas?" % (lo, hi), str(hi + 1),
                  [str((lo + hi) // 2), str((lo + hi) // 2 + 1), str((lo + hi) // 2 - 1)], "Fel uppstår ofta precis vid gränserna; därför testar man %d, %d, %d och %d." % (lo - 1, lo, hi, hi + 1))
    ok = R.choice([lo, hi, (lo + hi) // 2])
    bad = R.choice([lo - 1, hi + 1])
    return sq("Villkoret ska vara sant för heltal från %d till och med %d. Vilket villkor är rätt?" % (lo, hi), "%d &lt;= x and x &lt;= %d" % (lo, hi),
              ["%d &lt; x and x &lt; %d" % (lo, hi), "%d &lt;= x or x &lt;= %d" % (lo, hi), "%d &lt;= x and x &lt; %d" % (lo, hi)],
              "Med &lt; skulle gränsvärdena %d och %d felaktigt underkännas. Testa med t.ex. %d (ska godkännas) och %d (ska underkännas)." % (lo, hi, ok, bad))


# ============================================================ tabeller
OO = [("arv", "en klass tar över attribut och metoder från en annan klass"), ("superklass", "klassen som det ärvs från"), ("subklass", "klassen som ärver"),
      ("överskuggning", "en subklass skriver en ny version av en ärvd metod"), ("polymorfism", "samma metodanrop ger olika beteende beroende på objektets klass"),
      ("inkapsling", "attribut döljs och ändras bara via metoder"), ("abstrakt klass", "klass som man inte skapar objekt av, bara subklasser"),
      ("gränssnitt (interface)", "anger vilka metoder en klass måste ha"), ("komposition", "ett objekt innehåller andra objekt"), ("super()", "anropar en metod i superklassen")]
OO_G = {"är-en-relationer (arv)": ["Hund – Djur", "Cykel – Fordon", "Kvadrat – Rektangel", "Sparkonto – Konto", "Lärare – Person", "Cirkel – Form"],
        "har-en-relationer (komposition)": ["Bil – Motor", "Skola – Klassrum", "Bok – Sida", "Dator – Hårddisk", "Hus – Dörr", "Klass – Elev"]}
OO_TF = (["En subklass kan skriva över en ärvd metod.", "Arv beskriver en är-en-relation.", "Man skapar inga objekt av en abstrakt klass.", "Polymorfism gör att samma anrop fungerar för olika objekt.",
          "Gemensam kod i superklassen minskar upprepningar."],
         [("Superklassen ärver från subklassen.", "Subklassen ärver från superklassen."), ("En bil är en motor, så Bil ska ärva från Motor.", "En bil har en motor; det är komposition."),
          ("En subklass kan inte ha egna metoder.", "Den kan både lägga till och skriva över metoder."), ("Inkapsling betyder att alla attribut är publika.", "Inkapsling döljer attributen.")])
REK = [("rekursion", "en funktion anropar sig själv"), ("basfall", "fallet där funktionen inte anropar sig själv igen"), ("rekursivt anrop", "funktionen anropar sig själv med ett mindre problem"),
       ("anropsstack", "sparar alla funktionsanrop som inte är klara"), ("stack overflow", "fel när anropsstacken blir full, t.ex. utan basfall"), ("iteration", "upprepning med en loop i stället för självanrop"),
       ("söndra och härska", "dela problemet i mindre delproblem av samma slag"), ("fakultet", "produkten 1 · 2 · … · n"), ("Fibonaccitalen", "1, 1, 2, 3, 5, 8, där varje tal är summan av de två föregående")]
REK_TF = (["Varje rekursiv funktion behöver ett basfall.", "All rekursion kan skrivas om med en loop.", "Merge sort är en rekursiv algoritm.", "Problemet måste bli mindre vid varje rekursivt anrop."],
          [("En rekursiv funktion behöver inget basfall.", "Utan basfall tar anropen aldrig slut."), ("Rekursion och iteration är samma sak.", "Rekursion använder självanrop, iteration en loop."),
           ("5! = 25.", "5! = 1 · 2 · 3 · 4 · 5 = 120."), ("Problemet blir större vid varje anrop.", "Det måste bli mindre.")])
SRT = [("merge sort", "delar listan, sorterar halvorna och slår ihop dem"), ("quicksort", "delar listan med en pivot i mindre och större värden"), ("pivot", "jämförelsevärdet som quicksort delar listan vid"),
       ("O(n log n)", "tidskomplexiteten för merge sort"), ("O(n²)", "tidskomplexiteten för bubbelsortering"), ("O(log n)", "tidskomplexiteten för binärsökning"),
       ("bästa fall", "indata där algoritmen går snabbast"), ("värsta fall", "indata där algoritmen tar längst tid"), ("stabil sortering", "lika värden behåller sin inbördes ordning")]
SRT_TF = (["Merge sort har O(n log n) även i värsta fall.", "Quicksort kan bli kvadratisk i värsta fall.", "För stora listor är O(n log n) mycket snabbare än O(n²).", "Binärsökning kräver en sorterad lista."],
          [("Merge sort har tidskomplexiteten O(n²).", "Merge sort har O(n log n)."), ("Pivoten måste vara det största talet.", "Den kan vara vilket tal som helst."),
           ("Bubbelsortering är snabbast för en miljon tal.", "Den är kvadratisk och mycket långsam."), ("Binärsökning fungerar i osorterade listor.", "Listan måste vara sorterad.")])
DS = [("länkad lista", "noder där varje nod pekar på nästa"), ("nod", "ett element som innehåller ett värde och en pekare"), ("pekare (referens)", "visar var nästa element finns i minnet"),
      ("hashtabell", "lagrar värden på ett index som räknas fram med en hashfunktion"), ("hashfunktion", "räknar fram ett index från en nyckel"), ("kollision", "två nycklar får samma index i en hashtabell"),
      ("stack", "LIFO: det som lades in sist tas ut först"), ("kö", "FIFO: det som lades in först tas ut först"), ("ordbok (dictionary)", "Pythons hashtabell med par av nyckel och värde"),
      ("array", "element i följd med direkt åtkomst via index")]
DS_G = {"snabbt i en länkad lista": ["sätta in ett element i början", "ta bort det första elementet", "sätta in efter en känd nod"],
        "snabbt i en array": ["läsa element nummer 500", "ändra värdet på index 3", "hoppa direkt till sista elementet"],
        "snabbt i en hashtabell": ["slå upp ett telefonnummer via namn", "kontrollera om ett användarnamn finns", "hitta priset för en vara via streckkod"]}
DS_TF = (["En ordbok i Python bygger på en hashtabell.", "I en länkad lista måste man gå från början för att nå ett element.", "Kollisioner hanteras t.ex. med listor på varje index.", "En stack fungerar enligt LIFO."],
         [("I en länkad lista når man element 100 direkt.", "Man måste följa pekarna från början."), ("Två nycklar kan aldrig få samma index.", "Det kallas kollision och händer ofta."),
          ("En kö fungerar enligt LIFO.", "En kö fungerar enligt FIFO."), ("En hashtabell måste sökas igenom från början.", "Indexet räknas fram direkt.")])
TG = [("träd", "datastruktur med en rot, grenar och löv"), ("binärt sökträd", "mindre värden till vänster, större till höger"), ("löv", "nod utan barn"), ("rot", "den översta noden i ett träd"),
      ("inorder", "vänster delträd, roten, höger delträd"), ("graf", "noder som binds ihop av kanter"), ("viktad graf", "kanterna har vikter, t.ex. avstånd"),
      ("bredden-först-sökning", "besöker noderna nivå för nivå med en kö"), ("djupet-först-sökning", "går så långt som möjligt med en stack eller rekursion"), ("Dijkstras algoritm", "hittar kortaste vägar i grafer med icke-negativa vikter")]
TG_TF = (["Inorder ger värdena i ett binärt sökträd i sorterad ordning.", "Ett navigationssystem använder grafer.", "Dijkstra fungerar inte med negativa vikter.", "Ett träd har exakt en rot."],
         [("Ett löv har två barn.", "Ett löv har inga barn."), ("Djupet-först-sökning använder en kö.", "Den använder en stack eller rekursion."),
          ("Dijkstra hittar den längsta vägen.", "Den hittar den kortaste vägen."), ("Ett träd innehåller alltid en cykel.", "Ett träd saknar cykler.")])
DB = [("relationsdatabas", "data i tabeller som kopplas ihop med nycklar"), ("primärnyckel", "identifierar varje rad unikt"), ("främmande nyckel", "pekar på primärnyckeln i en annan tabell"),
      ("JOIN", "kopplar ihop rader i två tabeller via en gemensam kolumn"), ("SELECT", "väljer vilka kolumner som ska visas"), ("WHERE", "filtrerar rader med ett villkor"),
      ("CSV-fil", "textfil där värdena skiljs åt med komma eller semikolon"), ("JSON", "textformat för data med nycklar och värden"), ("öppna en fil i läsläge", "open(filnamn, 'r')"),
      ("with-sats", "stänger filen automatiskt när blocket är klart")]
DB_TF = (["Primärnyckeln får inte förekomma två gånger.", "En CSV-fil kan öppnas i ett kalkylprogram.", "with-satsen stänger filen automatiskt.", "JOIN kopplar ihop tabeller via en nyckel."],
         [("En främmande nyckel måste vara unik.", "Den får förekomma flera gånger."), ("WHERE sorterar resultatet.", "Sortering görs med ORDER BY."),
          ("Läsläget 'r' raderar filens innehåll.", "Det är skrivläget 'w' som skriver över filen."), ("JSON kan bara lagra tal.", "JSON lagrar text, tal, listor och objekt.")])
TV = [("enhetstest", "testar en enskild funktion eller metod"), ("integrationstest", "testar att flera delar fungerar tillsammans"), ("gränsvärde", "värde precis vid eller utanför en gräns"),
      ("testfall", "indata tillsammans med förväntat resultat"), ("assert", "avbryter programmet om ett villkor inte är sant"), ("versionshantering", "sparar alla ändringar i koden så att man kan gå tillbaka"),
      ("commit", "en sparad ändring i Git med ett meddelande"), ("branch (gren)", "en egen utvecklingslinje som kan slås ihop senare"), ("merge-konflikt", "två ändringar på samma rad som Git inte kan slå ihop själv"),
      ("kodgranskning", "en annan person läser koden och föreslår förbättringar")]
TV_G = {"testning": ["enhetstest", "gränsvärdestest", "integrationstest", "assert", "testfall"], "versionshantering": ["commit", "branch", "merge", "push", "pull"]}
TV_TF = (["Man bör testa gränsvärden.", "Git sparar historiken över alla ändringar.", "Ett enhetstest testar en liten del av programmet.", "En branch gör att man kan arbeta utan att störa huvudgrenen."],
         [("Det räcker att testa ett enda värde.", "Man testar flera värden, särskilt gränsvärden."), ("En commit raderar äldre versioner.", "Alla versioner sparas."),
          ("Tester skrivs först när programmet är levererat.", "Man testar under hela utvecklingen."), ("En merge-konflikt löser alltid sig själv.", "Man måste ofta lösa den för hand.")])
HG = [("händelsestyrt program", "programmet väntar på och reagerar på händelser"), ("händelse", "t.ex. ett musklick eller en knapptryckning"), ("händelsehanterare", "funktion som körs när en händelse inträffar"),
      ("grafiskt användargränssnitt (GUI)", "fönster, knappar och fält som användaren klickar på"), ("widget", "en komponent i ett GUI, t.ex. en knapp"), ("huvudloop", "loop som hela tiden väntar på nya händelser"),
      ("callback", "funktion som skickas med och anropas senare"), ("tillgänglighet", "att gränssnittet går att använda för alla, t.ex. med skärmläsare"), ("användbarhet", "hur lätt och effektivt ett gränssnitt är att använda")]
HG_G = {"händelser": ["musklick", "tangenttryckning", "fönstret stängs", "en timer går ut", "musen flyttas"], "widgets": ["knapp", "textfält", "kryssruta", "rullgardinsmeny", "etikett"]}
HG_TF = (["Ett GUI-program väntar ofta i en huvudloop.", "En händelsehanterare körs när en händelse inträffar.", "God kontrast gör ett gränssnitt mer tillgängligt.", "En knapp är ett exempel på en widget."],
         [("Ett händelsestyrt program körs alltid uppifrån och ned utan att vänta.", "Det väntar på händelser."), ("En händelsehanterare körs när programmet startar.", "Den körs när händelsen inträffar."),
          ("Färg är det enda sättet att visa ett fel.", "Visa även text eller symboler för den som inte ser färger."), ("Ett textfält är en händelse.", "Ett textfält är en widget.")])


def UNITS(grade):
    return [
        I("OO", "arv-och-polymorfism", "Arv, polymorfism och inkapsling", "Arv och polymorfism",
          "Eleven använder arv, överskuggning och polymorfism, kapslar in data och skiljer mellan arv och komposition i objektorienterade program.",
          "superklass och subklass, överskuggning, super(), polymorfism, inkapsling, abstrakta klasser, gränssnitt och komposition",
          "Arv är en är-en-relation", "Subklassen tar över superklassens attribut och metoder och kan skriva över dem; samma anrop kan då ge olika beteende.",
          ["En <b>subklass</b> ärver attribut och metoder från sin <b>superklass</b> och kan lägga till eller <b>skriva över</b> metoder.",
           "<b>Polymorfism</b>: anropet f.area() fungerar för både rektanglar och kvadrater, men varje klass har sin egen metod.", "En hund <b>är ett</b> djur (arv), en bil <b>har en</b> motor (komposition)."],
          [("Hund ärver från Djur och skriver över ljud(). Vad ger Hund().ljud()?", ["Subklassens metod används."], "Hundens version")],
          [("Använda arv för en har-en-relation.", "En bil har en motor; använd komposition."), ("Blanda ihop riktningen.", "Subklassen ärver från superklassen.")],
          [("Varför arv?", "Gemensam kod skrivs bara en gång i superklassen."), ("Vad gör super()?", "Anropar metoden i superklassen, t.ex. dess konstruktor.")],
          lambda K: [("Program med arv", [(D_F(K, arv), 20)]), ("Är-en eller har-en?", [(K.G(OO_G), 20)]), ("Begrepp", [(K.P(OO, VQ, VB), 20)]),
                     ("Sant eller falskt?", [(K.TF(*OO_TF, topic="arv"), 10), (K.TF(*OO_TF, topic="polymorfism"), 10)]),
                     ("Blandade uppgifter", [(D_F(K, arv), 7), (K.F(D.klass), 7), (K.G(OO_G), 6)])]),
        I("AD", "rekursion", "Rekursion och rekursiva algoritmer", "Rekursion",
          "Eleven skriver och följer rekursiva funktioner, bestämmer basfall och jämför rekursion med iteration.",
          "självanrop, basfall, anropsstacken, fakultet, Fibonacci, siffersumma, Euklides algoritm och vända strängar",
          "Varje rekursion behöver ett basfall", "Vid varje anrop blir problemet mindre, tills basfallet kan lösas direkt.",
          ["En <b>rekursiv</b> funktion anropar sig själv med ett mindre problem.", "<b>Basfallet</b> avslutar rekursionen; utan det blir anropsstacken full (stack overflow).",
           "All rekursion kan skrivas om som <b>iteration</b> med en loop."],
          [("fak(n) = n · fak(n − 1) och fak(1) = 1. Vad är fak(4)?", ["fak(4) = 4 · fak(3).", "= 4 · 3 · 2 · 1."], "24")],
          [("Glömma basfallet.", "Då anropar funktionen sig själv i all oändlighet."), ("Inte minska problemet.", "Parametern måste närma sig basfallet.")],
          [("Är rekursion långsammare?", "Ofta lite, eftersom varje anrop tar plats på stacken; men vissa problem blir mycket enklare att lösa."), ("Var används rekursion?", "I sorteringsalgoritmer, trädstrukturer och filsystem med mappar i mappar.")],
          lambda K: [("Rekursiva program", [(K.F(D.rekursion), 10), (D_F(K, rek2), 10)]), ("Begrepp", [(K.P(REK, VQ, VB), 20)]), ("Följ programmet", [(D_F(K, rek2), 20)]),
                     ("Sant eller falskt?", [(K.TF(*REK_TF, topic="rekursion"), 10), (K.TF(*REK_TF, topic="basfall"), 10)]),
                     ("Blandade uppgifter", [(D_F(K, rek2), 12), (K.F(D.rekursion), 8)])]),
        I("AD", "effektiva-sorteringsalgoritmer", "Effektiva sorteringsalgoritmer och tidskomplexitet", "Merge sort och quicksort",
          "Eleven följer merge sort och quicksort, förklarar söndra och härska och jämför algoritmers tidskomplexitet.",
          "söndra och härska, sammanslagning av sorterade listor, pivot, bästa och värsta fall, O(n log n), O(n²) och O(log n)",
          "Dela, sortera, slå ihop", "Merge sort behöver alltid O(n log n) steg och är för stora listor mycket snabbare än bubbelsortering.",
          ["<b>Merge sort</b> delar listan på mitten, sorterar halvorna rekursivt och <b>slår ihop</b> dem.", "<b>Quicksort</b> väljer en <b>pivot</b> och delar i mindre och större tal; i värsta fall blir den kvadratisk.",
           "En lista med n element har log₂ n nivåer av delningar."],
          [("Slå ihop [2, 7, 9] och [3, 4, 10].", ["Ta alltid det minsta av de två första talen."], "[2, 3, 4, 7, 9, 10]")],
          [("Slå ihop osorterade listor.", "Bara sorterade dellistor slås ihop."), ("Blanda ihop O(n log n) och O(n²).", "Bubbelsortering är kvadratisk.")],
          [("Vilken sortering använder Python?", "sorted() använder Timsort, en blandning av merge sort och insättningssortering."), ("När är quicksort långsam?", "Om pivoten alltid är det minsta eller största talet.")],
          lambda K: [("Sammanslagning och delning", [(D_F(K, mergeq), 20)]), ("Enkla sorteringar", [(K.F(D.bubble), 7), (K.F(D.selection), 7), (K.F(D.insertion), 6)]),
                     ("Begrepp", [(K.P(SRT, VQ, VB), 20)]), ("Sant eller falskt?", [(K.TF(*SRT_TF, topic="sortering"), 10), (K.TF(*SRT_TF, topic="tidskomplexitet"), 10)]),
                     ("Blandade uppgifter", [(D_F(K, mergeq), 10), (K.F(D.komplexitet), 10)])]),
        I("AD", "lankade-listor-och-hashtabeller", "Länkade listor, hashtabeller och andra datastrukturer", "Datastrukturer",
          "Eleven beskriver och använder länkade listor, hashtabeller, stackar och köer och väljer lämplig datastruktur för ett problem.",
          "noder och pekare, insättning och borttagning i länkade listor, hashfunktioner och kollisioner, ordböcker, stackar, köer och arrayer",
          "Välj datastruktur efter vad som ska gå snabbt", "En hashtabell hittar värden direkt via nyckeln, en länkad lista gör det lätt att sätta in och ta bort element.",
          ["I en <b>länkad lista</b> pekar varje nod på nästa; man sätter in genom att ändra pekare.",
           "En <b>hashtabell</b> räknar fram index med en <b>hashfunktion</b>, t.ex. x mod 10. Får två nycklar samma index blir det en <b>kollision</b>.", "Pythons <b>ordbok</b> (dictionary) är en hashtabell."],
          [("h(x) = x mod 10. Var hamnar 47?", ["47 mod 10 = 7."], "på index 7")],
          [("Tro att man når element 100 direkt i en länkad lista.", "Man måste följa pekarna."), ("Tro att kollisioner inte kan hända.", "De är vanliga och måste hanteras.")],
          [("Varför är uppslag i en ordbok så snabbt?", "Indexet räknas fram direkt från nyckeln, så man behöver inte söka igenom alla element."), ("När är en länkad lista bra?", "När man ofta sätter in eller tar bort element mitt i.")],
          lambda K: [("Hashtabeller", [(D_F(K, hashq), 20)]), ("Länkade listor", [(D_F(K, lankad), 20)]), ("Begrepp", [(K.P(DS, VQ, VB), 20)]),
                     ("Vad går snabbt?", [(K.G(DS_G), 14), (K.F(D.stack_queue), 6)]),
                     ("Blandade uppgifter", [(K.TF(*DS_TF, topic="datastrukturer"), 10), (D_F(K, hashq), 5), (D_F(K, lankad), 5)])]),
        I("AD", "trad-och-grafer", "Träd, grafer och kortaste vägen", "Träd och grafer",
          "Eleven bygger binära sökträd, genomlöper träd och grafer och beräknar kortaste vägar med Dijkstras algoritm.",
          "rot, noder och löv, binära sökträd, inorder, grafer, bredden-först- och djupet-först-sökning och Dijkstras algoritm",
          "Bredden först med kö, djupet först med stack", "Dijkstra väljer alltid noden med kortast känt avstånd och förbättrar sedan avstånden till dess grannar.",
          ["I ett <b>binärt sökträd</b> hamnar mindre värden till vänster och större till höger; <b>inorder</b> ger dem i sorterad ordning.",
           "<b>Bredden-först-sökning</b> besöker nivå för nivå, <b>djupet-först-sökning</b> går så långt som möjligt först.", "<b>Dijkstras algoritm</b> hittar kortaste vägen i grafer med icke-negativa vikter."],
          [("Kanter A–B: 4, A–C: 1, C–B: 2. Kortaste väg från A till B?", ["Direkt: 4.", "Via C: 1 + 2 = 3."], "3")],
          [("Tro att den direkta kanten alltid är kortast.", "En omväg kan vara kortare."), ("Blanda ihop bredden först och djupet först.", "Bredden först nivå för nivå, djupet först så långt som möjligt.")],
          [("Var används grafer?", "I navigationsappar, sociala nätverk och när datapaket skickas genom internet."), ("Varför ska ett sökträd vara balanserat?", "Annars blir det som en lista och sökningen tar O(n).")],
          lambda K: [("Träd", [(K.F(D.trad), 20)]), ("Grafsökning", [(K.F(D.graf), 20)]), ("Dijkstras algoritm", [(D_F(K, dijkstra), 20)]),
                     ("Begrepp", [(K.P(TG, VQ, VB), 20)]), ("Sant eller falskt?", [(K.TF(*TG_TF, topic="träd"), 10), (K.TF(*TG_TF, topic="grafer"), 10)])]),
        I("PM", "filer-och-databaser", "Filer, CSV och databaser", "Filer och databaser",
          "Eleven läser och skriver data i filer, bearbetar CSV-data och hämtar data ur relationsdatabaser med SQL.",
          "öppna, läsa och skriva filer, with-satsen, CSV och JSON, split, relationsdatabaser, nycklar, SELECT, WHERE och JOIN",
          "Data som ska sparas hamnar i filer eller databaser", "En CSV-rad delas med split; i en databas kopplar främmande nycklar ihop tabellerna.",
          ["Filer öppnas med <b>open</b>; <b>with</b> stänger filen automatiskt. Läge 'r' läser, 'w' skriver över och 'a' lägger till.",
           "En <b>CSV-fil</b> har en post per rad; <b>split(';')</b> delar raden i fält som sedan omvandlas med int.", "I en <b>relationsdatabas</b> hämtar man data med SELECT … FROM … WHERE och kopplar tabeller med JOIN."],
          [("Raden är 'Ebba;15'. Vad ger rad.split(';')[1]?", ["split ger ['Ebba', '15'].", "Index 1."], "'15'")],
          [("Glömma att omvandla text till tal.", "Använd int() innan du räknar."), ("Öppna med 'w' när man vill lägga till.", "'w' skriver över filen; använd 'a'.")],
          [("Varför with-satsen?", "Filen stängs även om ett fel uppstår."), ("När databas i stället för fil?", "När mycket data ska sökas, kopplas ihop och ändras av flera användare samtidigt.")],
          lambda K: [("Läsa CSV-data", [(D_F(K, fil), 20)]), ("SQL-frågor", [(K.F(D.sql), 20)]), ("Begrepp", [(K.P(DB, VQ, VB), 20)]),
                     ("Sant eller falskt?", [(K.TF(*DB_TF, topic="filer"), 10), (K.TF(*DB_TF, topic="databaser"), 10)]),
                     ("Blandade uppgifter", [(D_F(K, fil), 10), (K.F(D.sql), 10)])]),
        I("FT", "testning-och-versionshantering", "Testning, felsökning och versionshantering", "Testning och Git",
          "Eleven planerar och skriver tester, väljer gränsvärden, hanterar undantag och använder versionshantering i projekt.",
          "testfall, gränsvärden, enhets- och integrationstester, assert, undantag, Git med commit, branch och merge samt kodgranskning",
          "Testa gränserna", "Fel uppstår ofta precis vid gränsvärden; Git sparar varje ändring så att man kan gå tillbaka och arbeta tillsammans.",
          ["Ett <b>testfall</b> består av indata och förväntat resultat. Testa särskilt <b>gränsvärden</b>, t.ex. 0, 100 och 101.",
           "<b>Undantag</b> fångas med try och except så att programmet inte kraschar.", "Med <b>Git</b> sparar man ändringar som commits och arbetar i egna <b>brancher</b>."],
          [("Godkända värden är 1–10. Vilka gränsvärden testar du?", ["Vid gränserna och precis utanför."], "0, 1, 10 och 11")],
          [("Bara testa ett typiskt värde.", "Testa även gränser och felaktig indata."), ("Skriva vaga commit-meddelanden.", "Beskriv vad ändringen gör.")],
          [("Vad är testdriven utveckling?", "Man skriver testet först och sedan koden som får testet att gå igenom."), ("Vad är en merge-konflikt?", "Två ändringar på samma rad; man väljer själv hur koden ska bli.")],
          lambda K: [("Gränsvärden och villkor", [(D_F(K, testfall), 20)]), ("Undantag", [(K.F(D.undantag), 20)]), ("Begrepp", [(K.P(TV, VQ, VB), 20)]),
                     ("Testning eller Git?", [(K.G(TV_G), 14), (K.F(D.depura), 6)]),
                     ("Sant eller falskt?", [(K.TF(*TV_TF, topic="testning"), 10), (K.TF(*TV_TF, topic="versionshantering"), 10)])]),
        I("PM", "handelsestyrda-program-och-granssnitt", "Händelsestyrda program och grafiska gränssnitt", "Händelsestyrda program",
          "Eleven beskriver hur händelsestyrda program och grafiska användargränssnitt fungerar och bedömer gränssnitts användbarhet och tillgänglighet.",
          "händelser, händelsehanterare och callbacks, huvudloopen, widgets, användbarhet och tillgänglighet",
          "Programmet väntar och reagerar", "I ett händelsestyrt program kör en huvudloop och anropar rätt händelsehanterare när användaren klickar eller skriver.",
          ["Ett <b>händelsestyrt program</b> väntar i en <b>huvudloop</b> på händelser som klick och tangenttryckningar.",
           "En <b>händelsehanterare</b> (callback) kopplas till en <b>widget</b>, t.ex. en knapp, och körs när händelsen inträffar.", "Ett bra gränssnitt är <b>användbart</b> och <b>tillgängligt</b>, t.ex. med god kontrast och tydliga texter."],
          [("Vad händer när man klickar på en knapp med en kopplad funktion?", ["Huvudloopen märker klicket.", "Funktionen anropas."], "händelsehanteraren körs")],
          [("Anropa hanteraren direkt när knappen skapas.", "Skicka med funktionen; den anropas vid klicket."), ("Bara visa fel med röd färg.", "Visa även text för den som inte ser färger.")],
          [("Vad är tkinter?", "Pythons inbyggda bibliotek för grafiska gränssnitt."), ("Varför tillgänglighet?", "Alla ska kunna använda programmet, även med skärmläsare eller nedsatt syn.")],
          lambda K: std(K, HG, HG_G, HG_TF, "händelsestyrda program", "gränssnitt")),
    ]


def D_F(K, f):
    return K.F(f)
