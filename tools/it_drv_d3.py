# -*- coding: utf-8 -*-
"""Quiz patente B, parte 3: patente e punti, alcol e distrazioni, passeggeri e utenti vulnerabili, luci, incidenti ed equipaggiamento (drv.py it conducente-e-sicurezza)."""
import drv
from sci_common import item
from it_drv_d1 import ctx, pick3, GEN, GENP
from it_drv_d2 import num, opts_m, lateral


def U(*a, **k):
    return drv.U("it", *a, **k)


GENL = ["", "Hai la patente B.", "Guidi da qualche anno.", "Stai preparando l’esame di teoria.", "Stai ripassando il Codice della strada."]


def n2(x):
    return ("%.2f" % (round(x * 100) / 100.0)).rstrip("0").rstrip(".").replace(".", ",")


def pts(p):
    return "nessun punto" if p == 0 else ("1 punto" if p == 1 else "%d punti" % p)


def Pts(p):
    t = pts(p)
    return t[:1].upper() + t[1:]


def eur(x):
    s = "%d" % x
    return (s[:-3] + "." + s[-3:] if len(s) > 3 else s) + " €"


# ================================================================ patente e punti
PAT_QA = [
    ("Con quanti punti parte la patente?", "20 punti", ["10 punti", "12 punti", "30 punti"],
     "Ogni patente parte con 20 punti, che vengono tolti per le violazioni elencate nella tabella del Codice."),
    ("Quanti punti si possono avere al massimo con i bonus?", "30 punti", ["20 punti", "25 punti", "40 punti"],
     "Chi non commette violazioni per 2 anni riceve 2 punti di bonus, fino a un massimo di 30 punti."),
    ("Ogni quanto tempo si ricevono 2 punti di bonus senza violazioni?", "Ogni 2 anni", ["Ogni anno", "Ogni 5 anni", "Ogni 6 mesi"],
     "Senza violazioni che tolgono punti, ogni 2 anni si aggiungono 2 punti, fino a 30."),
    ("Per quanti anni si è considerati neopatentati con la patente B?", "Per 3 anni", ["Per 1 anno", "Per 2 anni", "Per 5 anni"],
     "Dal 2024 le regole per i neopatentati valgono per i primi 3 anni dalla patente B."),
    ("Che cosa succede ai punti tolti a un neopatentato?", "Sono il doppio di quelli normali", ["Sono la metà", "Sono gli stessi", "Non gli vengono tolti punti"],
     "Nei primi 3 anni di patente i punti tolti per ogni violazione sono raddoppiati."),
    ("A che età si può ottenere la patente B?", "A 18 anni", ["A 16 anni", "A 17 anni", "A 21 anni"],
     "La patente B si può conseguire a 18 anni. A 17 anni, con la patente AM, si può fare la guida accompagnata."),
    ("Quante domande ci sono all’esame di teoria della patente B?", "30 domande vero o falso", ["40 domande a scelta multipla", "20 domande vero o falso", "60 domande a scelta multipla"],
     "L’esame di teoria ha 30 affermazioni a cui rispondere vero o falso, in 20 minuti."),
    ("Quanti errori al massimo si possono fare all’esame di teoria?", "3 errori", ["5 errori", "Nessun errore", "1 errore"],
     "Con 3 errori al massimo l’esame è superato; con 4 o più errori è da rifare."),
    ("Quanti punti si possono recuperare con un corso di aggiornamento?", "Fino a 6 punti", ["Fino a 2 punti", "Tutti i punti", "Fino a 15 punti"],
     "Con la frequenza di un corso presso un’autoscuola si recuperano fino a 6 punti per la patente B."),
    ("Che cosa succede quando la patente arriva a 0 punti?", "Bisogna rifare l’esame di teoria e di guida (revisione della patente)", ["La patente vale un altro anno",
     "Si paga solo una multa", "Si ricevono di nuovo 20 punti"], "Con 0 punti la patente va in revisione: per guidare di nuovo bisogna superare gli esami."),
    ("Quanti punti si possono perdere al massimo per più violazioni commesse insieme?", "15 punti", ["8 punti", "20 punti", "30 punti"],
     "Per violazioni contestate nello stesso momento si possono togliere al massimo 15 punti (salvo casi molto gravi)."),
    ("Quanto dura la validità della patente B per chi ha meno di 50 anni?", "10 anni", ["5 anni", "3 anni", "Tutta la vita"],
     "La patente B vale 10 anni fino a 50 anni, 5 anni da 50 a 70, 3 anni da 70 a 80 e 2 anni dopo gli 80."),
    ("Che limite di potenza hanno i neopatentati per 3 anni?", "Non possono guidare auto con più di 75 kW per tonnellata", ["Nessun limite",
     "Non possono guidare auto con più di 30 kW", "Possono guidare solo auto elettriche"],
     "Nei primi 3 anni i neopatentati non possono guidare veicoli con potenza specifica superiore a 75 kW/t, salvo con un istruttore o un accompagnatore."),
]
PAT_TF = [
    "la patente parte con [20|10|12|30] punti",
    "con i bonus si possono avere al massimo [30|20|25|40] punti",
    "senza violazioni, ogni [2 anni|anno|5 anni|6 mesi] si ricevono 2 punti di bonus",
    "le regole per i neopatentati valgono per [3 anni|1 anno|2 anni|5 anni] dal conseguimento della patente",
    "a un neopatentato vengono tolti [il doppio dei punti|la metà dei punti|gli stessi punti|zero punti]",
    "la patente B si può ottenere a [18|16|17|21] anni",
    "l’esame di teoria ha [30|40|20|60] domande vero o falso",
    "all’esame di teoria si possono fare al massimo [3|5|0|1] errori",
    "l’esame di teoria dura [20|30|10|60] minuti",
    "un corso di aggiornamento fa recuperare fino a [6|2|15|20] punti",
    "per più violazioni commesse insieme si perdono al massimo [15|8|20|30] punti",
    "fino a 50 anni la patente B vale [10|5|3|20] anni",
    ("con 0 punti la patente va in revisione e bisogna rifare gli esami", "con 0 punti la patente vale ancora per 6 mesi"),
    ("i neopatentati non possono superare i 100 km/h in autostrada", "i neopatentati possono andare a 130 km/h in autostrada"),
]

OFF = [("usare il telefono tenendolo in mano", 5), ("non allacciare la cintura di sicurezza", 5), ("passare con il semaforo rosso", 6),
       ("non fermarsi a uno STOP", 5), ("non dare la precedenza a un altro veicolo", 5), ("non dare la precedenza a un pedone sulle strisce", 8),
       ("non rispettare la distanza di sicurezza", 3), ("superare di 15 km/h il limite di velocità", 3), ("superare di 25 km/h il limite di velocità", 3),
       ("superare di 45 km/h il limite di velocità", 6), ("superare di 65 km/h il limite di velocità", 10), ("guidare con un tasso alcolemico di 0,6 g/l", 10)]


def punti(R, lv):
    o, p = R.choice(OFF)
    young = R.random() < 0.3
    pp = p * 2 if young else p
    a = Pts(pp)
    w = [x for x in ["3 punti", "5 punti", "6 punti", "8 punti", "10 punti", "12 punti", "16 punti", "20 punti"] if x != a]
    R.shuffle(w)
    return item("%sQuanti punti fa perdere questa violazione: %s?" % ("Hai la patente da un anno. " if young else "", o), a, w[:3],
                "%s: %s.%s" % (o[:1].upper() + o[1:], pts(p), " Per un neopatentato i punti sono raddoppiati: %s." % pts(pp) if young else ""))


def punti_sum(R, lv):
    n = R.choice([2, 3])
    offs = R.sample(OFF, n)
    tot = sum(p for _, p in offs)
    start = R.choice([20, 20, 22, 24, 18, 14])
    rest = max(0, start - tot)
    lst = "; ".join(o for o, _ in offs)
    if R.randrange(2) == 0:
        r = opts_m(R, tot, [tot + 1, tot - 1, tot + 3, max(1, tot - 3), tot * 2], "punti")
        if not r:
            return None
        return item("In giorni diversi un conducente commette queste violazioni: %s. Quanti punti perde in tutto?" % lst, r[0], r[1],
                    " + ".join(str(p) for _, p in offs) + " = %d punti." % tot)
    a = "%d punti" % rest if rest > 1 else ("1 punto" if rest == 1 else "0 punti: la patente va in revisione")
    w = ["%d punti" % x for x in sorted({start, start - tot + 2, start - tot - 2, tot}) if 1 < x <= 30 and x != rest]
    w += ["0 punti: la patente va in revisione"] if rest else []
    w = [x for x in dict.fromkeys(w) if x != a]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Un conducente ha %d punti. In giorni diversi commette: %s. Quanti punti gli restano?" % (start, lst), a, w[:3],
                "%d − (%s) = %d.%s" % (start, " + ".join(str(p) for _, p in offs), start - tot, " Con 0 punti la patente va in revisione." if not rest else ""))


def bonus(R, lv):
    y = R.choice([2, 4, 6, 8, 10, 12])
    start = R.choice([20, 20, 22, 24])
    p = min(30, start + y)
    a = "%d punti" % p
    w = ["%d punti" % x for x in sorted({start, start + y // 2, p + 2, 30, start + 2 * y}) if x != p and x <= 40]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return item("Hai %d punti e per %d anni non commetti nessuna violazione che toglie punti. Quanti punti avrai?" % (start, y), a, w[:3],
                "Ogni 2 anni senza violazioni: +2 punti, fino a 30. %d anni = %d punti di bonus: %d + %d = %d%s." % (y, y, start, y, start + y, " (massimo 30)" if start + y > 30 else ""))


def same_time(R, lv):
    offs = R.sample(OFF, 3)
    tot = sum(p for _, p in offs)
    if tot <= 15:
        return None
    a = "15 punti"
    w = [x for x in dict.fromkeys(["%d punti" % tot, "8 punti", "20 punti", "10 punti", "12 punti"]) if x != a]
    return item("Nello stesso controllo un conducente viene multato per: %s. Quanti punti può perdere al massimo?" % "; ".join(o for o, _ in offs), a, w[:3],
                "Queste violazioni valgono %d punti, ma per violazioni contestate insieme si perdono al massimo 15 punti." % tot)


def validita(R, lv):
    age = R.choice([19, 25, 34, 42, 49, 52, 58, 63, 69, 72, 76, 79, 82, 86])
    yrs = 10 if age < 50 else 5 if age < 70 else 3 if age < 80 else 2
    a = "%d anni" % yrs
    w = [x for x in ["10 anni", "5 anni", "3 anni", "2 anni", "1 anno"] if x != a]
    R.shuffle(w)
    return item("Rinnovi la patente B a %d anni. Per quanto tempo vale la nuova patente?" % age, a, w[:3],
                "Validità della patente B: 10 anni fino a 50 anni, 5 anni da 50 a 70, 3 anni da 70 a 80, 2 anni oltre gli 80.")


# ================================================================ alcol, droghe e distrazioni
ALC_QA = [
    ("Qual è il limite del tasso alcolemico per chi ha la patente da più di 3 anni e più di 21 anni?", "0,5 g/l", ["0,8 g/l", "0,2 g/l", "1,5 g/l"],
     "Il limite generale è 0,5 grammi di alcol per litro di sangue."),
    ("Qual è il limite del tasso alcolemico per un neopatentato?", "0 g/l: non si può bere", ["0,5 g/l", "0,2 g/l", "0,8 g/l"],
     "Neopatentati (primi 3 anni), conducenti con meno di 21 anni e conducenti professionali devono avere tasso zero."),
    ("Che cosa fa abbassare il tasso alcolemico?", "Solo il passare del tempo", ["Un caffè", "Una doccia fredda", "Mangiare una caramella"],
     "Il corpo elimina l’alcol lentamente. Caffè, acqua o aria fresca non cambiano il tasso."),
    ("Che effetto ha l’alcol sulla guida?", "Allunga i tempi di reazione e restringe il campo visivo", ["Rende più attenti", "Migliora la vista di notte",
     "Accorcia lo spazio di frenatura"], "L’alcol rallenta i riflessi, fa sottovalutare i rischi e riduce il campo visivo."),
    ("Che cosa rischi con un tasso tra 0,5 e 0,8 g/l?", "Una multa da 543 a 2.170 €, la sospensione da 3 a 6 mesi e 10 punti",
     ["Solo un avvertimento", "Solo 50 € di multa", "Il carcere per 5 anni"], "Tra 0,5 e 0,8 g/l è un illecito amministrativo; oltre 0,8 g/l è un reato."),
    ("Oltre quale tasso alcolemico la guida in stato di ebbrezza è un reato?", "Oltre 0,8 g/l", ["Oltre 0,2 g/l", "Oltre 1,5 g/l", "Oltre 2,5 g/l"],
     "Sopra 0,8 g/l la guida in stato di ebbrezza è un reato, con pene più gravi sopra 1,5 g/l."),
    ("Puoi usare il telefono con un auricolare o in vivavoce mentre guidi?", "Sì, se non devi usare le mani", ["No, mai", "Sì, ma solo in autostrada",
     "Sì, tenendolo in mano"], "Sono permessi vivavoce e auricolare, se non richiedono l’uso delle mani. Tenere il telefono in mano è vietato."),
    ("Quanto costa usare il telefono in mano mentre si guida?", "Da 250 a 1.000 € e 5 punti", ["Da 50 a 100 € senza punti", "Solo un avvertimento", "10.000 € e 20 punti"],
     "Dal 2024 la multa va da 250 a 1.000 € con 5 punti tolti; se ripetuto, si rischia anche la sospensione."),
    ("Ogni quanto è consigliabile fare una pausa in un lungo viaggio?", "Ogni 2 ore circa", ["Ogni 6 ore", "Solo quando si ha sonno", "Mai, per arrivare prima"],
     "Una pausa ogni 2 ore circa aiuta a restare attenti; al primo segnale di sonno bisogna fermarsi."),
    ("Che cosa fai se hai sonno alla guida?", "Mi fermo in un posto sicuro e riposo", ["Apro il finestrino e continuo", "Alzo il volume della radio", "Accelero per arrivare prima"],
     "Finestrino e musica non tolgono il sonno: solo una pausa o un breve riposo."),
    ("Che cosa significa un farmaco con il pittogramma del triangolo sulla confezione?", "Che può ridurre la capacità di guidare", ["Che è un farmaco per la stanchezza",
     "Che si può prendere solo di notte", "Che non ha effetti sulla guida"], "Alcuni farmaci causano sonnolenza: leggi il foglietto e chiedi al medico o al farmacista."),
]
ALC_TF = [
    "il limite generale del tasso alcolemico è [0,5|0,8|0,2|1,5] g/l",
    "i neopatentati devono avere un tasso alcolemico di [0|0,5|0,2|0,8] g/l",
    "i conducenti con meno di 21 anni devono avere un tasso alcolemico di [0|0,5|0,2|0,8] g/l",
    "il tasso alcolemico si abbassa solo con [il tempo|un caffè|una doccia fredda|l’acqua]",
    "oltre [0,8|0,2|0,5|2,5] g/l la guida in stato di ebbrezza è un reato",
    "con un tasso tra 0,5 e 0,8 g/l si perdono [10|3|5|20] punti",
    "usare il telefono tenendolo in mano fa perdere [5|1|10|20] punti",
    "mentre si guida è permesso telefonare [con il vivavoce o l’auricolare|tenendo il telefono in mano|scrivendo messaggi al semaforo|guardando video]",
    "l’alcol [allunga|accorcia|non cambia|annulla] i tempi di reazione",
    "in un lungo viaggio conviene fare una pausa ogni [2 ore|6 ore|10 ore|mezza giornata]",
    ("al primo segnale di sonno bisogna fermarsi a riposare", "per vincere il sonno basta aprire il finestrino"),
    ("anche un solo bicchiere può essere troppo per un neopatentato", "un neopatentato può bere due bicchieri senza problemi"),
]


def tasso(R, lv):
    n = R.choice([1, 2, 3, 4, 5])
    h = R.choice([0, 1, 2, 3, 4])
    young = R.random() < 0.35
    t = max(0.0, n * 0.2 - 0.15 * h)
    lim = 0.0 if young else 0.5
    if not young and abs(t - lim) < 0.03:
        return None
    if R.randrange(2) == 0:
        if t == 0:
            return None
        ws = [x for x in dict.fromkeys(round(c, 2) for c in [n * 0.2, t + 0.15, t + 0.3, t - 0.15, 0.15 * h, t + 0.1]) if x > 0 and abs(x - t) > 0.01]
        R.shuffle(ws)
        if len(ws) < 3:
            return None
        return item("Calcola circa 0,2 g/l per ogni bicchiere e circa 0,15 g/l eliminati ogni ora. Bevi %d %s, %s. Quale tasso stimato hai?"
                    % (n, "bicchiere" if n == 1 else "bicchieri", "e poi ti metti subito al volante" if h == 0 else "e poi aspetti %d %s" % (h, "ora" if h == 1 else "ore")),
                    n2(t) + " g/l", [n2(x) + " g/l" for x in ws[:3]],
                    "%d × 0,2 = %s g/l; %d × 0,15 = %s g/l; %s − %s ≈ %s g/l." % (n, n2(n * 0.2), h, n2(0.15 * h), n2(n * 0.2), n2(0.15 * h), n2(t)))
    ok = (t == 0) if young else (t < lim)
    a = "Sì, il tasso stimato è sotto il limite" if ok else "No, il tasso stimato supera il limite"
    w = [x for x in ["Sì, il tasso stimato è sotto il limite", "No, il tasso stimato supera il limite", "Sì, se bevo un caffè", "Sì, se guido piano"] if x != a]
    return item("%s Calcola circa 0,2 g/l per bicchiere e 0,15 g/l eliminati ogni ora. Hai bevuto %d %s %s. Puoi guidare?"
                % ("Hai la patente da un anno (tasso zero)." if young else "Hai la patente da 10 anni (limite 0,5 g/l).", n, "bicchiere" if n == 1 else "bicchieri",
                   "proprio adesso" if h == 0 else "%d %s fa" % (h, "ora" if h == 1 else "ore")), a, w,
                "Tasso stimato: %s g/l. Limite: %s g/l. È solo una stima: la cosa più sicura è non bere prima di guidare." % (n2(t), n2(lim)))


def sanzione(R, lv):
    t = R.choice([0.3, 0.4, 0.6, 0.7, 0.9, 1.1, 1.4, 1.7, 2.0])
    young = R.random() < 0.3
    if young and t < 0.5:
        a = "Multa: il neopatentato deve avere tasso zero"
    elif t < 0.5:
        a = "Nessuna sanzione per il tasso"
    elif t <= 0.8:
        a = "Multa da 543 a 2.170 €, sospensione da 3 a 6 mesi e 10 punti"
    elif t <= 1.5:
        a = "Reato: ammenda, arresto fino a 6 mesi e sospensione da 6 a 12 mesi"
    else:
        a = "Reato: ammenda, arresto da 6 mesi a 1 anno e sospensione da 1 a 2 anni"
    opts = ["Nessuna sanzione per il tasso", "Multa: il neopatentato deve avere tasso zero", "Multa da 543 a 2.170 €, sospensione da 3 a 6 mesi e 10 punti",
            "Reato: ammenda, arresto fino a 6 mesi e sospensione da 6 a 12 mesi", "Reato: ammenda, arresto da 6 mesi a 1 anno e sospensione da 1 a 2 anni"]
    w = pick3(R, opts, a)
    return item("%s Un controllo misura %s g di alcol per litro di sangue. Che sanzione è prevista?"
                % ("Hai la patente da un anno." if young else "Hai la patente da molti anni.", n2(t)), a, w,
                "Limite 0,5 g/l (tasso zero per neopatentati e conducenti sotto i 21 anni). Tra 0,5 e 0,8: illecito amministrativo. Oltre 0,8: reato; oltre 1,5 le pene sono più gravi.")


def telefono(R, lv):
    s = R.choice([("mentre guidi, telefonare tenendo il telefono in mano", "Vietato: da 250 a 1.000 € e 5 punti"),
                  ("scrivere un messaggio mentre sei fermo al semaforo rosso, con il motore acceso", "Vietato: da 250 a 1.000 € e 5 punti"),
                  ("mentre guidi, telefonare con un auricolare, senza usare le mani", "Permesso"),
                  ("mentre guidi, seguire il navigatore fissato su un supporto, senza toccarlo", "Permesso"),
                  ("mentre guidi, telefonare in vivavoce con il telefono nel supporto, senza toccarlo", "Permesso"),
                  ("controllare i social con il telefono in mano mentre sei in coda", "Vietato: da 250 a 1.000 € e 5 punti"),
                  ("telefonare dopo aver parcheggiato in uno stallo, a motore spento", "Permesso")])
    a = s[1]
    w = pick3(R, ["Vietato: da 250 a 1.000 € e 5 punti", "Permesso", "Vietato: 50 € senza punti", "Permesso solo in città", "Vietato: 10.000 € e 20 punti"], a)
    return item("Vuoi %s. È permesso?" % s[0], a, w,
                "Il telefono tenuto in mano è vietato anche fermi al semaforo: da 250 a 1.000 € e 5 punti. Vivavoce, auricolare e navigatore fissato sono permessi; "
                "anche telefonare dopo aver parcheggiato a motore spento.")


def pausa(R, lv):
    d = R.choice([300, 400, 500, 600, 700, 800, 900])
    v = R.choice([90, 100, 110])
    h = d / v
    n = int(h // 2)
    if h % 2 == 0:
        n -= 1
    if n < 1:
        return None
    a = "Almeno %d" % n
    w = ["Almeno %d" % x for x in sorted({max(0, n - 1), n + 1, n + 2, 0}) if x != n]
    R.shuffle(w)
    return item("Devi percorrere %d km a circa %d km/h di media. Con una pausa ogni 2 ore, quante pause fai almeno?" % (d, v), a, w[:3],
                "Durata ≈ %d ÷ %d ≈ %s h di guida. Una pausa ogni 2 ore: almeno %d %s." % (d, v, num(h), n, "pausa" if n == 1 else "pause"))


# ================================================================ passeggeri e utenti vulnerabili
PAS_QA = [
    ("Fino a che altezza un bambino deve viaggiare con un seggiolino o un adattatore omologato?", "Fino a 1,50 m", ["Fino a 1 m", "Fino a 1,20 m", "Fino a 1,80 m"],
     "I bambini di statura inferiore a 1,50 m devono usare un sistema di ritenuta adatto al loro peso e alla loro altezza."),
    ("Per i bambini di quale età è obbligatorio il dispositivo antiabbandono?", "Meno di 4 anni", ["Meno di 1 anno", "Meno di 10 anni", "Meno di 14 anni"],
     "Per i bambini sotto i 4 anni il seggiolino deve avere un dispositivo che avvisa se il bambino resta in auto."),
    ("Monti un seggiolino rivolto all’indietro sul sedile anteriore. Che cosa devi fare?", "Disattivare l’airbag del passeggero", ["Lasciare l’airbag attivo",
     "Girare il seggiolino in avanti", "Togliere la cintura"], "Un airbag che si apre davanti a un seggiolino rivolto all’indietro può ferire gravemente il bambino."),
    ("Un passeggero di 15 anni non ha allacciato la cintura. Chi risponde della violazione?", "Il conducente, o chi a bordo deve sorvegliare il minore",
     ["Solo il passeggero", "Nessuno", "Il proprietario della casa"], "Per i minori risponde il conducente oppure, se è a bordo, chi ha il dovere di sorvegliarli. Un passeggero maggiorenne risponde da sé."),
    ("Quanti punti perde il conducente che non allaccia la cintura?", "5 punti", ["1 punto", "10 punti", "Nessun punto"],
     "Il conducente che non usa la cintura perde 5 punti e paga una multa."),
    ("A che età minima si può guidare un monopattino elettrico?", "14 anni", ["10 anni", "16 anni", "18 anni"],
     "I monopattini elettrici si possono guidare dai 14 anni, con il casco e su strade urbane con limite fino a 50 km/h."),
    ("Che cosa è obbligatorio per chi guida un monopattino elettrico, dal 2024?", "Il casco, a qualsiasi età", ["Il casco solo per i minorenni", "Nessuna protezione",
     "La patente B"], "Dal 2024 il casco è obbligatorio per tutti i conducenti di monopattino elettrico."),
    ("Dove non può circolare un monopattino elettrico?", "Sul marciapiede, salvo condotto a mano", ["Sulle piste ciclabili", "Sulle strade urbane", "Nelle zone 30"],
     "Il monopattino non circola sui marciapiedi; lo si può solo condurre a mano."),
    ("Che cosa fai davanti alle strisce pedonali se un pedone sta per attraversare?", "Mi fermo e gli do la precedenza", ["Suono il clacson", "Accelero per passare prima",
     "Passo se il pedone non è ancora sulla strada"], "Bisogna dare la precedenza ai pedoni che attraversano o stanno per attraversare. La violazione toglie 8 punti."),
    ("Che cosa è la «casa avanzata» a un semaforo?", "Uno spazio davanti alla linea di arresto delle auto riservato alle biciclette", ["Un parcheggio per moto",
     "Una corsia per gli autobus", "Una zona dove le auto si fermano con il rosso"], "Le auto si fermano prima della casa avanzata: quello spazio è per i ciclisti."),
    ("Come apri la portiera per vedere se arrivano ciclisti?", "Con la mano più lontana dalla portiera, girandomi a guardare", ["Di colpo", "Senza guardare",
     "Suonando prima il clacson"], "Aprire con la mano opposta fa girare il busto e la testa verso dietro."),
    ("Uno scuolabus è fermo e fa salire dei bambini. Che cosa fai?", "Rallento molto e sono pronto a fermarmi: i bambini possono attraversare",
     ["Suono il clacson", "Lo sorpasso in fretta", "Continuo alla stessa velocità"], "Un bambino può sbucare davanti o dietro allo scuolabus."),
]
PAS_TF = [
    "i bambini più bassi di [1,50|1,20|1|1,80] m devono usare un sistema di ritenuta",
    "il dispositivo antiabbandono è obbligatorio per i bambini sotto [i 4 anni|l’anno di età|i 10 anni|i 14 anni]",
    "davanti a un seggiolino rivolto all’indietro sul sedile anteriore si [disattiva l’airbag|lascia l’airbag attivo|toglie la cintura|gira il seggiolino in avanti]",
    "il conducente che non allaccia la cintura perde [5|1|10|20] punti",
    "non dare la precedenza a un pedone sulle strisce fa perdere [8|3|5|1] punti",
    "il monopattino elettrico si può guidare dai [14|10|16|18] anni",
    "dal 2024 il casco per il monopattino elettrico è obbligatorio [per tutti|solo per i minorenni|solo di notte|solo in città]",
    "sul marciapiede il monopattino elettrico [non può circolare, salvo condotto a mano|può circolare piano|è consigliato|può andare a 20 km/h]",
    "al semaforo rosso l’auto si ferma [prima della casa avanzata|dentro la casa avanzata|dopo il semaforo|sulle strisce pedonali]",
    "per sorpassare un ciclista si lasciano, dove possibile, almeno [1,5 m|1 m|50 cm|3 m]",
    "per vedere i ciclisti si apre la portiera con la mano [più lontana|più vicina|sinistra sempre|destra sempre]",
    ("per un passeggero minorenne senza cintura risponde il conducente o chi lo sorveglia", "per un passeggero minorenne senza cintura non risponde nessuno"),
    ("vicino a uno scuolabus fermo bisogna aspettarsi bambini che attraversano", "uno scuolabus fermo non richiede nessuna prudenza particolare"),
]

AGES = [(1, "In un seggiolino rivolto all’indietro"), (3, "In un seggiolino rivolto in avanti con le cinture del seggiolino"),
        (6, "Su un adattatore con schienale"), (9, "Su un adattatore, se è più basso di 1,50 m"),
        (12, "Con la cintura come un adulto, se è alto almeno 1,50 m")]


def bambino(R, lv):
    age, how = R.choice(AGES)
    if R.randrange(2) == 0:
        a = "Solo rivolto all’indietro con l’airbag del passeggero disattivato" if age < 2 else "Sì, con un sistema di ritenuta adatto"
        if age >= 12:
            a = "Sì, con la cintura, se è alto almeno 1,50 m"
        w = [x for x in ["Solo rivolto all’indietro con l’airbag del passeggero disattivato", "Sì, con un sistema di ritenuta adatto",
                         "Sì, con la cintura, se è alto almeno 1,50 m", "Sì, in braccio a un adulto", "No, mai, a nessuna età"] if x != a]
        R.shuffle(w)
        return item("Il tuo passeggero ha %d %s. Può sedersi sul sedile anteriore?" % (age, "anno" if age == 1 else "anni"), a, w[:3],
                    "In Italia i bambini possono viaggiare davanti con un sistema di ritenuta adatto; con un seggiolino rivolto all’indietro l’airbag va disattivato. "
                    "Mai in braccio a un adulto. Dietro è comunque il posto più sicuro.")
    a = how
    w = [x[1] for x in AGES if x[1] != how] + ["In braccio a un adulto"]
    R.shuffle(w)
    return item("Come si sistema di solito in auto un bambino di %d %s?" % (age, "anno" if age == 1 else "anni"), a, w[:3],
                "Il sistema dipende da peso e altezza: seggiolino rivolto all’indietro per i più piccoli, poi seggiolino con cinture, poi adattatore fino a 1,50 m.")


BELT = [("tu, il conducente, non hai allacciato la cintura", "Io, il conducente: multa e 5 punti"),
        ("il tuo passeggero di 16 anni, che viaggia senza genitori, non ha allacciato la cintura", "Io, il conducente: multa"),
        ("il tuo passeggero di 30 anni non ha allacciato la cintura", "Il passeggero: multa"),
        ("tuo figlio di 5 anni viaggia senza seggiolino", "Io, il conducente: multa")]


def cintura(R, lv):
    s, a = R.choice(BELT)
    w = [x for x in ["Io, il conducente: multa e 5 punti", "Io, il conducente: multa", "Il passeggero: multa", "Nessuno, non è obbligatorio"] if x != a]
    return item("Durante un controllo, %s. Chi viene multato?" % s, a, w,
                "Per i minori risponde il conducente (o chi li sorveglia, se a bordo); un passeggero maggiorenne paga da sé. I 5 punti si tolgono al conducente per la sua cintura.")


VUL = [("un ciclista va davanti a te su una strada stretta", "Restare dietro finché posso sorpassarlo lasciando almeno 1,5 m"),
       ("una persona anziana inizia ad attraversare lentamente fuori dalle strisce", "Rallentare, fermarmi se serve e lasciarla attraversare"),
       ("un bambino gioca con il pallone sul bordo del marciapiede", "Rallentare ed essere pronto a frenare"),
       ("un cavaliere procede sul bordo di una strada di campagna", "Rallentare, non suonare e lasciare molto spazio nel sorpasso"),
       ("un monopattino arriva sulla pista ciclabile alla tua destra mentre svolti a destra", "Lasciarlo passare prima di svoltare"),
       ("un gregge di pecore attraversa la strada", "Fermarmi e aspettare che il gregge sia passato")]


def vulnerabili(R, lv):
    s, a = R.choice(VUL)
    w = pick3(R, [x[1] for x in VUL] + ["Suonare il clacson perché si sposti", "Passargli vicino, perché è sulla mia strada"], a)
    return item("%s. Che cosa fai?" % (s[:1].upper() + s[1:]), a, w,
                "Gli utenti vulnerabili (pedoni, ciclisti, cavalieri, bambini) non hanno carrozzeria: si rallenta, si tiene la distanza e si lascia loro il passaggio.")


TIME = ["", "È l’uscita da scuola.", "È notte.", "Piove.", "È sabato mattina, giorno di mercato.", "Sei un po’ in ritardo.", "C’è vento.", "Sono le 8 di mattina."]
MONO = [("il tuo vicino di 13 anni vuole andare in monopattino elettrico sulla pista ciclabile", "No, è vietato sotto i 14 anni"),
        ("tua cugina di 16 anni va in monopattino elettrico sulla pista ciclabile, con il casco", "Sì, è permesso"),
        ("un adulto va in monopattino elettrico sul marciapiede", "No, sul marciapiede può solo condurlo a mano"),
        ("due amici salgono insieme sullo stesso monopattino elettrico", "No, il monopattino trasporta una sola persona"),
        ("un adulto spinge a mano il monopattino sul marciapiede", "Sì, è permesso"),
        ("un adulto va in monopattino elettrico senza casco", "No, il casco è obbligatorio per tutti")]


def monopattino(R, lv):
    s, a = R.choice(MONO)
    if a.startswith("Sì"):
        w = ["No, è vietato sotto i 14 anni", "No, il casco è obbligatorio per tutti", "No, il monopattino trasporta una sola persona"]
        w = [x for x in w if x not in s]
    else:
        w = ["Sì, è permesso", "Sì, se va piano"] + [x[1] for x in MONO if x[1].startswith("No") and x[1] != a][:1]
    return item("In città, %s. È permesso?" % s, a, w[:3],
                "Monopattino elettrico: dai 14 anni, casco obbligatorio per tutti, una sola persona, niente marciapiede (si può solo condurre a mano).")


DOOR = [("aprire la portiera dal lato della strada dopo aver parcheggiato", "Guardare nello specchietto e aprire con la mano più lontana girandomi"),
        ("far scendere un bambino", "Farlo scendere dal lato del marciapiede"),
        ("svoltare a destra mentre arriva un ciclista alla tua destra", "Controllare l’angolo cieco e lasciar passare il ciclista"),
        ("passare accanto a uno scuolabus fermo che fa scendere bambini", "Rallentare molto e aspettarmi bambini che attraversano"),
        ("passare davanti a strisce pedonali dove una persona aspetta", "Fermarmi e lasciarla attraversare")]


def porta(R, lv):
    s, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Fare in fretta per non disturbare nessuno", "Suonare il clacson per avvisare"], a)
    return item("Devi %s. Che cosa fai?" % s, a, w, "Pedoni, ciclisti e bambini sono vulnerabili: guarda prima di agire, rallenta e lascia loro il passaggio.")


# ================================================================ luci, meteo, incidenti ed equipaggiamento
MET_QA = [
    ("Quando si accendono i proiettori anabbaglianti di giorno?", "Sempre, quando si circola fuori dai centri abitati", ["Mai di giorno", "Solo in autostrada",
     "Solo quando piove"], "Fuori dai centri abitati gli anabbaglianti devono essere accesi anche di giorno."),
    ("Quando si usa la luce posteriore per nebbia (retronebbia)?", "Quando la visibilità è inferiore a 50 metri", ["Ogni volta che piove", "Di notte in autostrada",
     "In galleria illuminata"], "Il retronebbia abbaglia chi segue: si accende solo con nebbia o neve che riducono la visibilità sotto i 50 m."),
    ("Fino a che distanza illuminano circa gli anabbaglianti?", "Circa 40 metri", ["Circa 100 metri", "Circa 10 metri", "Circa 300 metri"],
     "Gli anabbaglianti illuminano circa 40 m; gli abbaglianti almeno 100 m."),
    ("Quando passi dagli abbaglianti agli anabbaglianti?", "Quando incrocio o seguo un altro veicolo", ["Solo nei centri abitati", "Mai di notte", "Solo sotto la pioggia"],
     "Si passa agli anabbaglianti per non abbagliare chi arriva di fronte o chi si segue."),
    ("Che cosa fai in caso di aquaplaning?", "Tolgo il piede dall’acceleratore e tengo fermo il volante, senza frenare di colpo", ["Freno forte", "Accelero", "Sterzo di colpo"],
     "Le gomme non toccano più l’asfalto: si rilascia l’acceleratore e si tiene il volante diritto finché le gomme non fanno di nuovo presa."),
    ("Qual è la profondità minima del battistrada delle gomme?", "1,6 mm", ["0,5 mm", "3 mm", "5 mm"],
     "Sotto 1,6 mm la gomma è consumata e non scarica più l’acqua: va cambiata."),
    ("Quali dotazioni devono essere sempre nell’auto?", "Il triangolo e il giubbotto retroriflettente", ["Un estintore e una cassetta di pronto soccorso",
     "Un etilometro", "Le catene tutto l’anno"], "Il triangolo e il giubbotto retroriflettente sono obbligatori."),
    ("A che distanza si mette il triangolo dietro un veicolo fermo?", "Almeno 50 metri, in modo che si veda da almeno 100 metri", ["5 metri", "Proprio accanto all’auto", "1 chilometro"],
     "Fuori dai centri abitati il triangolo va posto ad almeno 50 m dal veicolo e deve essere visibile da almeno 100 m."),
    ("Quando è obbligatorio indossare il giubbotto retroriflettente?", "Quando si scende dal veicolo fuori dai centri abitati di notte o con scarsa visibilità, o sulla corsia di emergenza",
     ["Sempre, anche in città di giorno", "Mai, è solo consigliato", "Solo in autostrada di giorno"],
     "Il giubbotto si indossa prima di scendere, fuori dai centri abitati, di notte o con scarsa visibilità, e nelle corsie o piazzole di emergenza."),
    ("Qual è il numero unico di emergenza?", "Il 112", ["Il 911", "Il 999", "Lo 0800"],
     "Il 112 è il numero unico europeo; in Italia ci sono anche il 113 (polizia), il 115 (vigili del fuoco) e il 118 (emergenza sanitaria)."),
    ("Che cosa fai con un ferito privo di coscienza che respira?", "Lo metto in posizione laterale di sicurezza", ["Gli do da bere", "Lo faccio camminare",
     "Lo lascio sulla schiena senza controllarlo"], "La posizione laterale di sicurezza evita che il ferito soffochi. Si controlla il respiro fino all’arrivo dei soccorsi."),
    ("Che cosa fai con un motociclista ferito che ha il casco?", "Non gli tolgo il casco, salvo che non respiri", ["Gli tolgo subito il casco", "Lo faccio alzare",
     "Gli do da bere"], "Togliere il casco può peggiorare una lesione alla colonna vertebrale."),
    ("Quando si fa la prima revisione di un’auto nuova?", "Dopo 4 anni dall’immatricolazione", ["Dopo 1 anno", "Dopo 10 anni", "Mai per un’auto nuova"],
     "La prima revisione si fa dopo 4 anni, poi ogni 2 anni."),
    ("Se sei coinvolto in un incidente con feriti, che cosa devi fare?", "Fermarmi e prestare assistenza ai feriti", ["Andarmene se non è colpa mia",
     "Spostare subito i feriti", "Aspettare in auto senza fare nulla"], "Non fermarsi e non prestare assistenza ai feriti (omissione di soccorso) è un reato."),
]
MET_TF = [
    "fuori dai centri abitati gli anabbaglianti si accendono [anche di giorno|solo di notte|solo con la pioggia|solo in galleria]",
    "il retronebbia si usa quando la visibilità è inferiore a [50|100|200|10] metri",
    "gli anabbaglianti illuminano circa [40|100|10|300] metri",
    "la profondità minima del battistrada è [1,6|0,5|3|5] mm",
    "il triangolo si mette ad almeno [50|5|10|500] metri dal veicolo",
    "il triangolo deve essere visibile da almeno [100|20|50|500] metri",
    "il numero unico di emergenza europeo è il [112|113|115|118]",
    "i vigili del fuoco si chiamano al [115|113|118|117]",
    "l’emergenza sanitaria si chiama al [118|113|115|117]",
    "un ferito incosciente che respira si mette in [posizione laterale di sicurezza|posizione seduta|piedi|posizione a pancia in giù]",
    "in caso di aquaplaning si [toglie il piede dall’acceleratore e si tiene il volante|frena forte|accelera|sterza di colpo]",
    "la prima revisione di un’auto nuova si fa dopo [4|2|6|10] anni",
    "dopo la prima revisione, l’auto va in revisione ogni [2|4|3|5] anni",
    ("non si toglie il casco a un motociclista ferito, salvo che non respiri", "al motociclista ferito si toglie sempre il casco"),
    ("dopo un incidente con feriti bisogna fermarsi e prestare assistenza", "dopo un incidente si può andare via se non si è colpevoli"),
]

LUCI = [("È notte su una strada di campagna senza illuminazione e non arriva nessuno di fronte", "Gli abbaglianti"),
        ("È notte su una strada di campagna e un’auto arriva di fronte", "Gli anabbaglianti"),
        ("Una nebbia fitta riduce la visibilità a 40 m", "Gli anabbaglianti, i fendinebbia e il retronebbia"),
        ("Piove forte di giorno su una strada extraurbana, senza nebbia", "Gli anabbaglianti"),
        ("Di notte segui da vicino un’altra auto fuori dal centro abitato", "Gli anabbaglianti"),
        ("Attraversi una galleria", "Gli anabbaglianti"),
        ("È giorno, c’è il sole e viaggi su una strada extraurbana", "Gli anabbaglianti")]


def fari(R, lv):
    s, a = R.choice(LUCI)
    w = pick3(R, ["Gli abbaglianti", "Gli anabbaglianti", "Gli anabbaglianti, i fendinebbia e il retronebbia", "Solo il retronebbia",
                  "Nessuna luce", "Le luci di emergenza"], a)
    return item("%s. Quali luci accendi?" % s, a, w,
                "Abbaglianti sulle strade non illuminate quando non abbagli nessuno; anabbaglianti quando incroci o segui qualcuno, in galleria, con la pioggia "
                "e sempre fuori dai centri abitati; retronebbia solo con visibilità sotto i 50 m.")


CALL = [("un’auto ha preso fuoco", "Il 112 o il 115 (vigili del fuoco)"), ("un ferito grave non risponde", "Il 112 o il 118 (emergenza sanitaria)"),
        ("assisti a un incidente in cui il responsabile scappa", "Il 112 o il 113 (polizia)"),
        ("sei in vacanza in un altro paese europeo", "Il 112")]


def chiama(R, lv):
    s, a = R.choice(CALL)
    w = [x for x in ["Il 112 o il 115 (vigili del fuoco)", "Il 112 o il 118 (emergenza sanitaria)", "Il 112 o il 113 (polizia)", "Il 112", "Il 911"] if x != a]
    if a == "Il 112":
        w = [x for x in w if x != "Il 112"]
    R.shuffle(w)
    return item("Sulla strada %s. Quale numero è il più adatto?" % s, a, w[:3],
                "112: numero unico europeo, valido ovunque in Europa. In Italia anche 113 polizia, 115 vigili del fuoco, 118 emergenza sanitaria; in molte regioni rispondono tutti al 112.")


FASI = ["Proteggere", "Avvisare", "Soccorrere"]
FASE_ACT = [("accendere le luci di emergenza e mettere il triangolo", "Proteggere"), ("chiamare il 112", "Avvisare"),
            ("mettere un ferito incosciente che respira in posizione laterale di sicurezza", "Soccorrere"),
            ("indossare il giubbotto prima di scendere dall’auto", "Proteggere"), ("dire al telefono il luogo esatto e il numero dei feriti", "Avvisare"),
            ("premere su una ferita che sanguina molto", "Soccorrere"), ("spegnere il motore delle auto incidentate", "Proteggere")]


def fasi(R, lv):
    s, a = R.choice(FASE_ACT)
    w = [x for x in FASI if x != a] + ["Aspettare"]
    return item("Su un incidente devi %s. A quale fase del primo soccorso corrisponde?" % s, a, w,
                "Proteggere (evitare altri incidenti), Avvisare (chiamare i soccorsi con informazioni precise), Soccorrere (gesti di primo soccorso).")


def triangolo(R, lv):
    v = R.choice([50, 70, 90, 110])
    d = R.choice([10, 20, 30, 40, 60, 80])
    ok = d >= 50
    a = "Sì, almeno 50 m" if ok else "No, servono almeno 50 m"
    w = [x for x in ["Sì, almeno 50 m", "No, servono almeno 50 m", "Sì, bastano 5 m", "No, servono almeno 500 m"] if x != a]
    return item("La tua auto è ferma per un guasto su una strada extraurbana con limite di %d km/h. Metti il triangolo %d m dietro l’auto. Va bene?" % (v, d), a, w,
                "Fuori dai centri abitati il triangolo va messo ad almeno 50 m dal veicolo e deve vedersi da almeno 100 m; più lontano se una curva o un dosso nasconde l’auto.")


def consumo(R, lv):
    c = R.choice([5, 6, 7, 8])
    d = R.choice([150, 200, 300, 400, 450, 600])
    p = R.choice([1.7, 1.8, 1.9])
    L = c * d / 100
    if R.random() < 0.5:
        r = opts_m(R, L, [L * 2, L / 2, c * d / 10, L + 5], "litri")
        if not r:
            return None
        return item("La tua auto consuma %d litri ogni 100 km. Quanti litri servono per %d km?" % (c, d), r[0], r[1],
                    "%d × %d ÷ 100 = %s litri." % (c, d, num(L)))
    cost = round(L * p, 2)
    ws = [x for x in dict.fromkeys(round(c_, 2) for c_ in [cost * 2, cost / 2, cost + 10, L, cost * 1.5]) if abs(x - cost) > 0.5]
    R.shuffle(ws)
    return item("La tua auto consuma %d litri ogni 100 km e il carburante costa %s € al litro. Quanto costa un viaggio di %d km?" % (c, n2(p), d),
                n2(cost) + " €", [n2(x) + " €" for x in ws[:3]], "%d × %d ÷ 100 = %s litri; × %s € = %s €." % (c, d, num(L), n2(p), n2(cost)))


def gomme(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0])
    ok = mm >= 1.6
    a = "No, la gomma è ancora sopra il minimo" if ok else "Sì, è sotto il minimo di 1,6 mm"
    w = [x for x in ["No, la gomma è ancora sopra il minimo", "Sì, è sotto il minimo di 1,6 mm", "No, il minimo è 0,5 mm", "Sì, il minimo è 5 mm"] if x != a]
    return item("Il battistrada della tua gomma è di %s mm. Devi cambiarla per legge?" % num(mm), a, w,
                "La legge chiede almeno 1,6 mm. Ma la tenuta sul bagnato cala molto prima: conviene cambiare le gomme verso i 3 mm.")


def revisione(R, lv):
    y = R.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    a = "Dopo 4 anni dall’immatricolazione" if y < 4 else "Ogni 2 anni dopo la prima revisione"
    k = R.randrange(2)
    if k == 0:
        nxt = 4 if y < 4 else (y + 2 if y % 2 == 0 else y + 1)
        a = "Quando l’auto avrà %d anni" % nxt
        w = ["Quando l’auto avrà %d anni" % x for x in sorted({nxt + 1, nxt + 2, max(1, nxt - 1), 10}) if x != nxt and x > y]
        R.shuffle(w)
        if len(w) < 3:
            return None
        return item("La tua auto, comprata nuova, ha %d %s e non ha mai saltato una revisione. Quando dovrà fare la prossima revisione?" % (y, "anno" if y == 1 else "anni"),
                    a, w[:3], "Prima revisione a 4 anni dall’immatricolazione, poi ogni 2 anni: 4, 6, 8, 10… anni.")
    w = [x for x in ["Dopo 4 anni dall’immatricolazione", "Ogni 2 anni dopo la prima revisione", "Ogni anno", "Mai, se l’auto va bene"] if x != a]
    return item("Quando va fatta la revisione di un’auto che ha %d %s?" % (y, "anno" if y == 1 else "anni"), a, w,
                "La prima revisione si fa 4 anni dopo l’immatricolazione, poi ogni 2 anni.")


UNITS = [
    U("patente-e-punti", 1, "Patente e punti: 20 punti, neopatentati, bonus e revisione", "Patente e punti",
      "Quiz patente B: patente a punti, punti tolti per le violazioni, neopatentati, bonus, corso di recupero, revisione, esame di teoria e validità della patente. 1000 domande.",
      "20 punti all’inizio, fino a 30 con i bonus", "Punti iniziali e bonus, punti tolti per ogni violazione, doppio per i neopatentati, massimo 15 punti insieme, corso di recupero e validità.",
      "Patente a punti, neopatentati, esame di teoria e validità della patente B",
      ["La patente parte con <b>20 punti</b>. Ogni 2 anni senza violazioni si aggiungono <b>2 punti</b>, fino a <b>30</b>.",
       "Esempi di punti tolti: telefono in mano <b>5</b>, cintura <b>5</b>, semaforo rosso <b>6</b>, pedone sulle strisce <b>8</b>. Nei primi <b>3 anni</b> di patente i punti sono <b>doppi</b>.",
       "Per violazioni contestate insieme si perdono al massimo <b>15 punti</b>. Un corso fa recuperare fino a <b>6 punti</b>; a <b>0 punti</b> la patente va in revisione."],
      [("Hai 20 punti. Passi con il rosso e telefoni con il telefono in mano, in giorni diversi. Quanti punti ti restano?", ["Rosso: 6 punti", "Telefono: 5 punti", "20 − 11 = 9"],
        "9 punti")],
      ["Credere di avere 30 punti appena presa la patente.", "Dimenticare che i neopatentati perdono il doppio dei punti.", "Pensare che un corso faccia tornare tutti i punti."],
      [("Come si recuperano i punti senza corso?", "Non commettendo violazioni: dopo 2 anni senza violazioni il punteggio torna a 20 (se era più basso), poi si ricevono i bonus."),
       ("Che cosa cambia per i neopatentati?", "Per 3 anni: tasso alcolemico zero, limiti di 100 km/h in autostrada e 90 km/h sulle extraurbane principali, limiti di potenza e punti tolti raddoppiati.")],
      dict(qa=PAT_QA, tf=PAT_TF, topic="la patente a punti"),
      [(18, ctx(punti, GENL)), (20, ctx(punti_sum, GENL)), (10, ctx(bonus, GENL)), (8, ctx(same_time, GENL)), (8, ctx(validita, GENL))]),
    U("alcol-droghe-e-distrazioni", 2, "Alcol, droghe, telefono e stanchezza alla guida", "Alcol e distrazioni",
      "Quiz patente B: tasso alcolemico, tasso zero per neopatentati e under 21, sanzioni, droghe, telefono e auricolare, stanchezza e farmaci. 1000 domande con risposte.",
      "0,5 g/l, e tasso zero per i neopatentati", "Limiti del tasso alcolemico, stima del tasso, sanzioni da 0,5 a oltre 1,5 g/l, droghe, telefono in mano e vivavoce, stanchezza e farmaci.",
      "Alcol, droghe, farmaci, telefono e stanchezza: regole e sanzioni",
      ["Limite: <b>0,5 g/l</b> di sangue. <b>Tasso zero</b> per i neopatentati (primi 3 anni), per chi ha meno di 21 anni e per i conducenti professionali.",
       "Tra 0,5 e 0,8 g/l: multa da <b>543 a 2.170 €</b>, sospensione da 3 a 6 mesi e <b>10 punti</b>. Oltre 0,8 g/l è un <b>reato</b>. Solo il <b>tempo</b> abbassa il tasso.",
       "Telefono in mano: <b>da 250 a 1.000 € e 5 punti</b>; vivavoce e auricolare sono permessi. Stanchezza: una pausa ogni <b>2 ore</b>."],
      [("Bevi 3 bicchieri. Contando 0,2 g/l per bicchiere e 0,15 g/l eliminati ogni ora, dopo quante ore scendi sotto 0,5 g/l?",
        ["3 × 0,2 = 0,6 g/l", "0,6 − 0,5 = 0,1 g/l da eliminare", "0,1 ÷ 0,15 ≈ 40 minuti"], "Dopo circa 40 minuti, secondo la stima (e molto di più per arrivare a zero)")],
      ["Credere che un caffè o una doccia abbassino il tasso.", "Pensare di poter scrivere messaggi fermi al semaforo.", "Combattere il sonno aprendo il finestrino invece di fermarsi."],
      [("Quanto bisogna aspettare dopo aver bevuto?", "Non c’è una regola sicura: l’eliminazione cambia da persona a persona. La cosa più sicura è non bere prima di guidare."),
       ("Il navigatore è permesso?", "Sì, se è fissato su un supporto e non va tenuto in mano.")],
      dict(qa=ALC_QA, tf=ALC_TF, topic="l’alcol e le distrazioni"),
      [(22, ctx(tasso, GENP)), (16, ctx(sanzione, GENP)), (16, ctx(telefono, GEN)), (10, ctx(pausa, GEN))]),
    U("passeggeri-e-utenti-vulnerabili", 3, "Passeggeri, bambini e utenti vulnerabili", "Passeggeri e utenti vulnerabili",
      "Quiz patente B: cinture, seggiolini e airbag, dispositivo antiabbandono, chi risponde per i minori, ciclisti, casa avanzata, monopattini elettrici, pedoni e scuolabus. 1000 domande.",
      "Cintura per tutti, seggiolino sotto 1,50 m", "Cinture e sanzioni, seggiolini e airbag, antiabbandono, ciclisti e casa avanzata, monopattini elettrici, pedoni e scuolabus.",
      "Sicurezza dei passeggeri e convivenza con gli utenti vulnerabili della strada",
      ["Tutti allacciano la <b>cintura</b>. Per i passeggeri minorenni risponde il <b>conducente</b> (o chi li sorveglia, se è a bordo).",
       "Sotto <b>1,50 m</b> il bambino usa un sistema di ritenuta; sotto i <b>4 anni</b> serve il dispositivo <b>antiabbandono</b>; con il seggiolino rivolto all’indietro davanti, <b>airbag disattivato</b>.",
       "Ciclisti: <b>1,5 m</b> nel sorpasso, dove possibile; l’auto si ferma <b>prima della casa avanzata</b>. Monopattini: dai <b>14 anni</b>, con il <b>casco</b>, mai sul marciapiede."],
      [("Il tuo passeggero di 17 anni non ha allacciato la cintura. Chi viene multato?", ["Ha meno di 18 anni", "Risponde il conducente (o chi lo sorveglia)"],
        "Il conducente")],
      ["Montare un seggiolino rivolto all’indietro davanti a un airbag attivo.", "Fermarsi dentro la casa avanzata dei ciclisti.", "Aprire la portiera senza guardare dietro."],
      [("Un bambino può viaggiare in braccio a un adulto?", "No, mai: in un urto l’adulto non riesce a trattenerlo."),
       ("I monopattini elettrici possono andare sul marciapiede?", "No. Circolano sulla strada o sulle piste ciclabili; sul marciapiede si conducono a mano.")],
      dict(qa=PAS_QA, tf=PAS_TF, topic="i passeggeri e gli utenti vulnerabili"),
      [(16, ctx(ctx(bambino, GEN), TIME)), (10, ctx(ctx(cintura, GEN), TIME)), (18, ctx(ctx(vulnerabili, GEN), TIME)), (10, ctx(ctx(lateral, GEN), TIME)),
       (10, ctx(monopattino, GEN)), (10, ctx(ctx(porta, GEN), TIME))]),
    U("luci-incidenti-ed-equipaggiamento", 4, "Luci, maltempo, incidenti ed equipaggiamento del veicolo", "Luci, incidenti ed equipaggiamento",
      "Quiz patente B: abbaglianti, anabbaglianti e retronebbia, pioggia e aquaplaning, primo soccorso, numeri di emergenza, triangolo, giubbotto, gomme e revisione. 1000 domande.",
      "Proteggere, avvisare, soccorrere", "Scegliere le luci, guidare con la pioggia, comportarsi dopo un incidente, numeri di emergenza, triangolo e giubbotto, gomme, revisione e consumi.",
      "Dispositivi di illuminazione, condizioni meteo, primo soccorso, dotazioni obbligatorie e manutenzione del veicolo",
      ["<b>Anabbaglianti</b> sempre fuori dai centri abitati, anche di giorno; <b>abbaglianti</b> sulle strade buie se non abbagli nessuno; <b>retronebbia</b> solo con visibilità sotto i 50 m.",
       "Dopo un incidente: <b>proteggere</b> (luci di emergenza, giubbotto, triangolo ad almeno 50 m), <b>avvisare</b> (112), <b>soccorrere</b>. Fermarsi e prestare assistenza è obbligatorio.",
       "Gomme: almeno <b>1,6 mm</b> di battistrada. Revisione: dopo <b>4 anni</b> dall’immatricolazione, poi ogni <b>2 anni</b>."],
      [("La tua auto consuma 6 litri ogni 100 km. Quanti litri per 350 km?", ["6 × 350 ÷ 100"], "21 litri")],
      ["Accendere il retronebbia con la pioggia.", "Togliere il casco a un motociclista ferito.", "Scendere dall’auto fuori città di notte senza giubbotto."],
      [("Il triangolo va messo anche in autostrada?", "Sì, se si può fare senza pericolo; prima si indossa il giubbotto e si fanno allontanare i passeggeri oltre il guard-rail."),
       ("Che cosa dire quando si chiamano i soccorsi?", "Il luogo esatto, che cosa è successo, il numero dei feriti e le loro condizioni, ed eventuali pericoli (fuoco, carburante).")],
      dict(qa=MET_QA, tf=MET_TF, topic="le luci, gli incidenti e l’equipaggiamento"),
      [(14, ctx(fari, GEN)), (10, ctx(chiama, GEN)), (10, ctx(fasi, GEN)), (10, ctx(triangolo, GEN)), (12, ctx(consumo, GEN)), (8, ctx(gomme, GEN)), (8, ctx(revisione, GEN))]),
]
