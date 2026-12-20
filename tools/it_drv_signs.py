# -*- coding: utf-8 -*-
"""
Segnali per i quiz della patente B (drv.py it), disegnati in un quadrato 100 x 100.
Famiglie del Codice della strada e del Regolamento: pericolo, precedenza, divieto, obbligo e indicazione.
Si circola a destra; nella rotatoria si gira in senso antiorario.
  SIGNS[key] : group, name, meaning, action, draw
  sign(key), one(key), board([keys]) come in fr_drv_signs.
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import fr_drv_signs as FR
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light

RED, BLU, BLK, WHT, YEL = UK.RED, UK.BLU, UK.BLK, UK.WHT, UK.YEL
GRN, BRN = "#1f7a3a", "#7a4a1e"
ring, blue, tri = UK.ring, UK.blue, UK.tri

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def fr(k):
    return FR.SIGNS[k]["draw"]


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def centro(end=False):
    g = rect(4, 22, 92, 56, WHT, BLK, 3, 4) + T(50, 48, "MONTALTO", 13) + T(50, 66, "Comune", 9)
    if end:
        g += path("M12 74L88 26", RED, 6)
    return g


def autostrada(end=False):
    g = rect(4, 14, 92, 72, GRN, r=6) + path("M26 82L44 38M74 82L56 38", WHT, 5) + path("M50 82V70M50 60V50", WHT, 3)
    g += path("M18 34Q50 18 82 34", WHT, 5)
    if end:
        g += path("M10 80L90 20", RED, 6)
    return g


def ztl():
    return (rect(4, 4, 92, 92, WHT, BLK, 1.5, 6) + circ(50, 34, 24, WHT, RED, 6) + T(50, 76, "ZONA TRAFFICO", 9) + T(50, 88, "LIMITATO", 9))


def zona30():
    return rect(4, 8, 92, 84, WHT, BLK, 1.5, 6) + circ(50, 40, 25, WHT, RED, 6) + T(50, 50, "30", 26) + T(50, 85, "ZONA", 15)


def rotatoria():
    return blue(UK.circ_arrows(WHT, 50, 50, 22, False, 5, 11))


def end_speed(v):
    return FR.end_speed(v)


# ---------------------------------------------------------------- pericolo
S("altri-pericoli", "pericolo", "Altri pericoli", "un pericolo che non ha un segnale specifico; un pannello integrativo può indicarne la natura",
  "Rallentare e cercare il pericolo segnalato.", uk("other-danger"))
S("curva-destra", "pericolo", "Curva pericolosa a destra", "una curva pericolosa verso destra si avvicina", "Rallentare prima della curva.", uk("bend-right"))
S("doppia-curva", "pericolo", "Doppia curva, la prima a sinistra", "due curve si seguono, la prima verso sinistra",
  "Rallentare per tempo e tenere la destra.", uk("double-bend"))
S("strada-deformata", "pericolo", "Strada deformata", "il fondo stradale è irregolare, con dossi o buche", "Rallentare per non perdere il controllo del veicolo.",
  uk("uneven-road"))
S("strettoia", "pericolo", "Strettoia simmetrica", "la carreggiata si restringe su entrambi i lati", "Rallentare e fare attenzione ai veicoli che arrivano di fronte.",
  uk("road-narrows"))
S("strada-sdrucciolevole", "pericolo", "Strada sdrucciolevole", "la strada può essere scivolosa, soprattutto con la pioggia",
  "Rallentare ed evitare frenate e sterzate brusche.", uk("slippery-road"))
S("pl-barriere", "pericolo", "Passaggio a livello con barriere", "un passaggio a livello con barriere o semibarriere si avvicina",
  "Rallentare e osservare le barriere e le luci rosse lampeggianti.", uk("level-crossing-barrier"))
S("pl-senza-barriere", "pericolo", "Passaggio a livello senza barriere", "un passaggio a livello senza barriere si avvicina",
  "Rallentare e guardare da entrambi i lati prima di attraversare i binari.", uk("level-crossing-no-barrier"))
S("bambini", "pericolo", "Bambini", "possono attraversare dei bambini, per esempio vicino a una scuola", "Rallentare ed essere pronti a fermarsi.", uk("children"))
S("attraversamento-pedonale", "pericolo", "Attraversamento pedonale", "si avvicina un attraversamento pedonale", "Rallentare e dare la precedenza ai pedoni.",
  uk("pedestrians"))
S("animali-selvatici", "pericolo", "Animali selvatici vaganti", "possono attraversare animali selvatici, soprattutto all’alba e al tramonto",
  "Rallentare e osservare i bordi della strada.", de("wildwechsel"))
S("discesa", "pericolo", "Discesa pericolosa", "si avvicina una discesa con forte pendenza", "Scalare marcia prima della discesa e usare il freno motore.",
  uk("steep-hill-down"))
S("semaforo", "pericolo", "Semaforo", "si avvicina un incrocio regolato da semaforo", "Rallentare ed essere pronti a fermarsi.", uk("traffic-signals"))
S("ciclisti", "pericolo", "Attraversamento ciclabile", "possono attraversare o immettersi dei ciclisti", "Fare attenzione ai ciclisti e lasciare loro spazio.",
  uk("cycle-route"))
S("lavori", "pericolo", "Lavori", "ci sono lavori in corso sulla strada; questo segnale temporaneo ha il fondo giallo",
  "Rallentare e fare attenzione agli operai e ai mezzi di lavoro.", fr("travaux"))
S("croce-santandrea", "pericolo", "Croce di Sant’Andrea", "posizione di un passaggio a livello senza barriere; i treni hanno la precedenza",
  "Fermarsi se arriva un treno e attraversare solo a binari liberi.", DE.andreas)
S("circolazione-rotatoria", "pericolo", "Circolazione rotatoria", "si avvicina un incrocio con circolazione rotatoria",
  "Rallentare e prepararsi a dare la precedenza ai veicoli nell’anello.", fr("giratoire"))

# ---------------------------------------------------------------- precedenza
S("precedenza-destra", "precedenza", "Intersezione con precedenza a destra", "al prossimo incrocio vale la precedenza a destra",
  "Rallentare e dare la precedenza ai veicoli che arrivano da destra.", DE.x102)
S("intersezione-precedenza", "precedenza", "Intersezione con diritto di precedenza", "hai la precedenza solo al prossimo incrocio",
  "Proseguire con prudenza; la precedenza vale solo per questo incrocio.", DE.bar301)
S("dare-precedenza", "precedenza", "Dare precedenza", "devi dare la precedenza ai veicoli della strada che incroci",
  "Rallentare, fermarsi se necessario e dare la precedenza.", DE.give_way)
S("stop", "precedenza", "Fermarsi e dare precedenza (STOP)", "devi fermarti alla linea e dare la precedenza",
  "Fermarsi completamente alla linea di arresto, poi dare la precedenza.", lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("diritto-precedenza", "precedenza", "Diritto di precedenza", "sei su una strada con diritto di precedenza a tutti gli incroci seguenti",
  "Proseguire con prudenza fino al segnale di fine.", DE.priority_road)
S("fine-diritto-precedenza", "precedenza", "Fine del diritto di precedenza", "la strada non ha più il diritto di precedenza",
  "Aspettarsi di nuovo la precedenza a destra o altri segnali.", fr("fin-prioritaire"))

# ---------------------------------------------------------------- divieto
S("transito-vietato", "divieto", "Divieto di transito", "nessun veicolo può transitare in entrambi i sensi", "Non entrare; si può spingere la bicicletta a mano.",
  lambda: ring())
S("senso-vietato", "divieto", "Senso vietato", "non puoi entrare in questa strada in questo senso", "Non entrare e scegliere un altro percorso.", uk("no-entry"))
S("divieto-sinistra", "divieto", "Divieto di svolta a sinistra", "non puoi svoltare a sinistra al prossimo incrocio", "Proseguire diritto o svoltare a destra.",
  uk("no-left-turn"))
S("divieto-inversione", "divieto", "Divieto di inversione del senso di marcia", "non puoi fare inversione a U", "Non fare inversione; cercare un punto in cui è permessa.",
  uk("no-u-turn"))
S("divieto-sorpasso", "divieto", "Divieto di sorpasso", "non puoi sorpassare i veicoli a motore, salvo i veicoli a due ruote",
  "Restare dietro al veicolo che precede fino alla fine del divieto.", de("ueberholverbot"))
S("divieto-pedoni", "divieto", "Divieto di transito ai pedoni", "i pedoni non possono passare", "Per un pedone: prendere un’altra strada.", uk("no-pedestrians"))
S("divieto-biciclette", "divieto", "Divieto di transito alle biciclette", "le biciclette non possono circolare qui", "Per un ciclista: scendere e spingere la bicicletta.",
  uk("no-cycling"))
for v in (30, 50, 70, 90, 110, 130):
    S("limite-%d" % v, "divieto", "Limite massimo di velocità %d km/h" % v, "non puoi superare i %d km/h" % v,
      "Non superare i %d km/h e adattare la velocità alle condizioni." % v, speed(v))
S("divieto-sosta", "divieto", "Divieto di sosta", "la sosta è vietata, ma la fermata è permessa",
  "Non lasciare il veicolo in sosta; una breve fermata per far salire o scendere qualcuno è permessa.", uk("no-waiting"))
S("divieto-fermata", "divieto", "Divieto di fermata", "sono vietate sia la fermata sia la sosta", "Non fermarsi, neppure per far scendere un passeggero.", uk("no-stopping"))
S("fine-divieti", "divieto", "Via libera", "finiscono tutti i divieti imposti prima (velocità, sorpasso)",
  "Applicare di nuovo le regole generali, per esempio 90 km/h su una strada extraurbana secondaria.", DE.end_all)
S("fine-limite-70", "divieto", "Fine del limite massimo di velocità (70 km/h)", "il limite di 70 km/h finisce",
  "Riprendere il limite generale previsto per quella strada.", lambda: end_speed(70))
S("zona-30", "divieto", "Zona 30", "in tutta la zona la velocità è limitata a 30 km/h", "Non superare i 30 km/h in tutta la zona e fare attenzione a pedoni e ciclisti.",
  zona30)
S("ztl", "divieto", "Zona a traffico limitato (ZTL)", "possono entrare solo i veicoli autorizzati, negli orari indicati",
  "Entrare solo se si ha l’autorizzazione o fuori dagli orari indicati.", ztl)

# ---------------------------------------------------------------- obbligo
S("obbligo-destra", "obbligo", "Direzione obbligatoria a destra", "devi svoltare a destra al prossimo incrocio", "Svoltare a destra al prossimo incrocio.",
  fr("tourner-droite"))
S("obbligo-diritto", "obbligo", "Direzione obbligatoria diritto", "devi proseguire diritto al prossimo incrocio", "Proseguire diritto, senza svoltare.", uk("ahead-only"))
S("passaggio-destra", "obbligo", "Passaggio obbligatorio a destra", "devi passare a destra dell’ostacolo o dell’isola di traffico", "Passare a destra del segnale.",
  fr("contournement-droite"))
S("rotatoria", "obbligo", "Rotatoria", "devi girare intorno all’isola centrale in senso antiorario", "Girare in senso antiorario e uscire con la freccia a destra.",
  rotatoria)
S("pista-ciclabile", "obbligo", "Pista ciclabile", "questa corsia è riservata alle biciclette", "Non circolare né sostare in auto sulla pista ciclabile.", de("radweg"))

# ---------------------------------------------------------------- indicazione
S("parcheggio", "indicazione", "Parcheggio", "qui c’è un’area di parcheggio", "Parcheggiare qui rispettando le regole indicate.", DE.p_sign)
S("senso-unico", "indicazione", "Senso unico parallelo", "la strada è a senso unico nella direzione della freccia",
  "Circolare solo nel senso della freccia.", fr("sens-unique"))
S("strada-senza-uscita", "indicazione", "Strada senza uscita", "la strada non ha uscita", "Entrare solo se si deve andare in quella strada.", DE.dead_end)
S("passaggio-pedonale", "indicazione", "Attraversamento pedonale (indicazione)", "qui c’è un attraversamento pedonale",
  "Rallentare e dare la precedenza ai pedoni che attraversano o stanno per attraversare.", DE.crossing350)
S("zona-residenziale", "indicazione", "Zona residenziale", "inizia una zona residenziale con regole speciali a tutela dei pedoni",
  "Procedere molto piano e dare la precedenza ai pedoni.", de("verkehrsberuhigt"))
S("extraurbana-principale", "indicazione", "Inizio strada extraurbana principale", "inizia una strada extraurbana principale",
  "Applicare le sue regole, per esempio 110 km/h al massimo; pedoni, biciclette e ciclomotori non possono circolare.", DE.kfz_road)
S("autostrada", "indicazione", "Inizio autostrada", "inizia un’autostrada", "Applicare le regole dell’autostrada, per esempio 130 km/h al massimo con asfalto asciutto.",
  autostrada)
S("fine-autostrada", "indicazione", "Fine autostrada", "l’autostrada finisce", "Riprendere le regole della strada normale, con limiti più bassi.",
  lambda: autostrada(True))
S("centro-abitato", "indicazione", "Inizio centro abitato", "entri in un centro abitato; il limite è 50 km/h", "Rallentare a 50 km/h al massimo.", centro)
S("fine-centro-abitato", "indicazione", "Fine centro abitato", "esci dal centro abitato; valgono i limiti fuori dai centri abitati",
  "Applicare i limiti fuori dai centri abitati, per esempio 90 km/h su una strada extraurbana secondaria.", lambda: centro(True))

GROUP_NAMES = {"pericolo": "un segnale di pericolo", "precedenza": "un segnale di precedenza", "divieto": "un segnale di divieto",
               "obbligo": "un segnale di obbligo", "indicazione": "un segnale di indicazione"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Segnale stradale'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='quattro segnali da A a D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- semafori (in Italia non c’è la fase rosso e giallo) ----------
LIGHTS = [
    ("rosso", ["on", None, None], "la luce rossa", "Fermarsi prima della linea di arresto e aspettare il verde."),
    ("giallo", [None, "on", None], "la luce gialla fissa", "Fermarsi, a meno che non si sia così vicini da non potersi fermare in sicurezza."),
    ("verde", [None, None, "on"], "la luce verde", "Passare se la strada è libera, dando la precedenza ai pedoni quando si svolta."),
]


def light_svg(states, flash=False):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='semaforo'>%s</svg></div>" % light(states, flash)


# ---------- segnaletica orizzontale (si circola a destra, verso l’alto) ----------
CENTRE = {
    "continua": ("una striscia continua", "S", False),
    "doppia": ("una doppia striscia continua", "SS", False),
    "discontinua": ("una striscia discontinua", "B", True),
    "mista-disc": ("una striscia affiancata, discontinua dal tuo lato", "BS", True),
    "mista-cont": ("una striscia affiancata, continua dal tuo lato", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='strada vista dall’alto con la segnaletica al centro'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
