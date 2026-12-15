# -*- coding: utf-8 -*-
"""Weitere eigene Abitur-Aufgaben (Wissensfragen in vielen Formen):
Biologie: Nervenzelle, Synapse und Synapsengifte, Hormone, Regelkreise, Immunsystem, Blutgruppen;
Deutsch: Sprachvarietäten, Bedeutungswandel, Lautverschiebung, Entlehnungen, Spracherwerb, Kommunikationsmodelle, Sprechakte, Zeichen.
Wird am Ende von de_abitur_own.py geladen und trägt sich in MAKERS ein."""
from de_abitur_own import mk
from de_sci import it


def _w(R, pool, ans, n=3):
    xs = sorted({p for p in pool if p != ans})
    return R.sample(xs, n) if len(xs) >= n else None


def tab(R, rows, fwd, back, efmt):
    """rows = [(Begriff, Beschreibung)]; fwd: Begriff → Beschreibung, back: Beschreibung → Begriff"""
    k, v = R.choice(rows)
    if R.random() < 0.5:
        w = _w(R, [b for a, b in rows], v)
        return w and it(fwd % k, v, w, efmt % (k, v))
    w = _w(R, [a for a, b in rows], k)
    return w and it(back % v, k, w, efmt % (k, v))


def statement(R, topic, true, false):
    """Welche Aussage ist richtig/falsch? (eine richtige und drei falsche oder umgekehrt)"""
    if R.random() < 0.5:
        a = R.choice(true)
        return it("Welche Aussage über %s ist richtig?" % topic, a, R.sample(false, 3), "Richtig: %s" % a)
    a = R.choice(false)
    return it("Welche Aussage über %s ist falsch?" % topic, a, R.sample(true, 3), "Falsch: %s" % a)


# ============================================================ Biologie: Nervenzelle
NERV = [
    ("Ruhepotenzial", "Spannung von etwa −70 mV an der unerregten Membran"),
    ("Aktionspotenzial", "kurze Umpolung der Membran nach dem Alles-oder-nichts-Prinzip"),
    ("Depolarisation", "Na⁺ strömt ein, das Membranpotenzial wird positiver"),
    ("Repolarisation", "K⁺ strömt aus, das Membranpotenzial wird wieder negativ"),
    ("Hyperpolarisation", "das Potenzial ist kurz negativer als das Ruhepotenzial"),
    ("absolute Refraktärzeit", "Phase, in der kein neues Aktionspotenzial ausgelöst werden kann"),
    ("Schwellenwert", "etwa −50 mV; wird er erreicht, entsteht ein Aktionspotenzial"),
    ("Natrium-Kalium-Pumpe", "transportiert unter ATP-Verbrauch 3 Na⁺ hinaus und 2 K⁺ hinein"),
    ("saltatorische Erregungsleitung", "Erregung springt von Schnürring zu Schnürring"),
    ("kontinuierliche Erregungsleitung", "Erregung wandert lückenlos an einem marklosen Axon entlang"),
    ("Ranvier-Schnürring", "nicht isolierter Abschnitt zwischen zwei Myelinabschnitten"),
    ("Myelinscheide", "isolierende Hülle aus Schwann-Zellen um das Axon"),
    ("Axonhügel", "Ursprung des Axons, an dem Aktionspotenziale entstehen"),
    ("Dendrit", "kurzer Fortsatz, der Signale anderer Zellen aufnimmt"),
    ("Endknöpfchen", "Ende des Axons, das Transmitter in den synaptischen Spalt abgibt"),
    ("synaptischer Spalt", "schmaler Raum zwischen prä- und postsynaptischer Membran"),
    ("Acetylcholinesterase", "Enzym, das Acetylcholin im synaptischen Spalt spaltet"),
    ("EPSP", "erregendes postsynaptisches Potenzial, eine Depolarisation"),
    ("IPSP", "hemmendes postsynaptisches Potenzial, meist eine Hyperpolarisation"),
    ("räumliche Summation", "gleichzeitige Potenziale mehrerer Synapsen addieren sich"),
    ("zeitliche Summation", "schnell aufeinanderfolgende Potenziale einer Synapse addieren sich"),
    ("Rezeptorpotenzial", "Potenzial einer Sinneszelle, dessen Höhe von der Reizstärke abhängt"),
    ("adäquater Reiz", "Reiz, für den eine Sinneszelle besonders empfindlich ist"),
    ("Reflex", "schnelle, gleichbleibende Reaktion auf einen Reiz ohne Beteiligung des Großhirns"),
]
NERV_T = ["Am Axonhügel werden Aktionspotenziale ausgelöst.",
          "Aktionspotenziale sind frequenzmoduliert: Ein stärkerer Reiz erhöht ihre Frequenz.",
          "Das Rezeptorpotenzial ist amplitudenmoduliert.",
          "Die Refraktärzeit verhindert, dass ein Aktionspotenzial zurückläuft.",
          "Markhaltige Axone leiten schneller als gleich dicke marklose Axone.",
          "Beim Ruhepotenzial ist die Innenseite der Membran negativ geladen.",
          "Die Natrium-Kalium-Pumpe verbraucht ATP.",
          "Beim Aktionspotenzial öffnen sich zuerst spannungsgesteuerte Na⁺-Kanäle.",
          "Ein dickeres Axon leitet die Erregung schneller.",
          "Am Ruhepotenzial ist die Membran vor allem für K⁺ durchlässig.",
          "Unterschwellige Reize lösen kein Aktionspotenzial aus.",
          "Beim Kniesehnenreflex gibt es nur eine Synapse im Rückenmark."]
NERV_F = ["Ein stärkerer Reiz erzeugt ein höheres Aktionspotenzial.",
          "Beim Ruhepotenzial ist die Innenseite der Membran positiv geladen.",
          "Die Depolarisation entsteht durch Ausstrom von K⁺-Ionen.",
          "Die Natrium-Kalium-Pumpe arbeitet ohne Energie.",
          "Marklose Axone leiten schneller als markhaltige.",
          "Aktionspotenziale entstehen an den Dendriten.",
          "Während der absoluten Refraktärzeit kann ein stärkerer Reiz ein neues Aktionspotenzial auslösen.",
          "Die Myelinscheide besteht aus Muskelzellen.",
          "Ein Aktionspotenzial wird auf dem Weg entlang des Axons immer schwächer.",
          "Die Natrium-Kalium-Pumpe bringt 3 K⁺ in die Zelle und 2 Na⁺ hinaus.",
          "Reflexe werden immer im Großhirn verschaltet.",
          "Die Höhe des Rezeptorpotenzials hängt nicht von der Reizstärke ab."]


@mk("b_nerv")
def b_nerv(R, lv):
    if R.random() < 0.65:
        return tab(R, NERV, "Was beschreibt der Begriff „%s“?", "Welcher Begriff passt: %s?", "%s: %s.")
    return statement(R, "Nervenzellen und Erregung", NERV_T, NERV_F)


# ============================================================ Synapse und Gifte
GIFT = [  # (Stoff, Wirkort/Mechanismus, Folge, Typ)
    ("Curare", "blockiert die Acetylcholin-Rezeptoren an der motorischen Endplatte", "schlaffe Lähmung", "L"),
    ("Botulinumtoxin", "verhindert die Ausschüttung von Acetylcholin", "schlaffe Lähmung", "L"),
    ("Tetrodotoxin", "blockiert spannungsgesteuerte Na⁺-Kanäle", "keine Aktionspotenziale, Lähmung", "L"),
    ("Sarin", "hemmt die Acetylcholinesterase", "Dauererregung und Krämpfe", "K"),
    ("E 605 (Parathion)", "hemmt die Acetylcholinesterase", "Dauererregung und Krämpfe", "K"),
    ("α-Latrotoxin (Schwarze Witwe)", "löst eine massive Ausschüttung von Acetylcholin aus", "Muskelkrämpfe", "K"),
    ("Strychnin", "blockiert Glycin-Rezeptoren hemmender Synapsen", "Krämpfe", "K"),
    ("Nikotin", "aktiviert nikotinische Acetylcholin-Rezeptoren", "Erregung wie durch Acetylcholin", "A"),
    ("Atropin", "blockiert muskarinische Acetylcholin-Rezeptoren", "z. B. weite Pupillen", "A"),
    ("Kokain", "hemmt die Wiederaufnahme von Dopamin und Noradrenalin", "Transmitter bleibt länger im Spalt", "A"),
]
SYN = [  # Ablauf an der chemischen Synapse
    "Ein Aktionspotenzial erreicht das Endknöpfchen.",
    "Spannungsgesteuerte Ca²⁺-Kanäle öffnen sich, Ca²⁺ strömt ein.",
    "Vesikel verschmelzen mit der Membran und geben Acetylcholin frei.",
    "Acetylcholin bindet an Rezeptoren der postsynaptischen Membran.",
    "Na⁺-Kanäle öffnen sich, es entsteht ein EPSP.",
    "Acetylcholinesterase spaltet Acetylcholin in Acetat und Cholin.",
]


@mk("b_synapse")
def b_synapse(R, lv):
    k = R.choice(["wie", "wer", "folge", "nach", "vor", "folge"])
    if k in ("wie", "wer", "folge"):
        s, m, f, t = R.choice(GIFT)
        if k == "wie":
            w = _w(R, [x[1] for x in GIFT], m)
            return w and it("Wie wirkt %s an der Synapse?" % s, m, w, "%s %s (Folge: %s)." % (s, m, f))
        if k == "wer":
            ok = [x for x in GIFT if x[1] == m]
            w = _w(R, [x[0] for x in GIFT if x[1] != m], s)
            return w and it("Welcher Stoff %s?" % m, s, w, "%s %s." % (s, m))
        if t == "A":
            return None
        ans = "schlaffe Lähmung" if t == "L" else "Krämpfe durch Dauererregung"
        return it("Welche Folge hat eine Vergiftung mit %s?" % s, ans,
                  ["Krämpfe durch Dauererregung" if t == "L" else "schlaffe Lähmung", "keine Wirkung auf die Muskulatur", "dauerhaft erhöhte Schmerzschwelle"],
                  "%s %s → <b>%s</b>." % (s, m, ans))
    i = R.randrange(len(SYN) - 1)
    if k == "nach":
        w = [SYN[j] for j in range(len(SYN)) if j not in (i, i + 1)]
        return it("Was geschieht an der Synapse direkt nach diesem Schritt: „%s“" % SYN[i], SYN[i + 1], R.sample(w, 3),
                  "Reihenfolge: " + " → ".join("(%d) %s" % (j + 1, x.rstrip(".")) for j, x in enumerate(SYN)))
    i += 1
    w = [SYN[j] for j in range(len(SYN)) if j not in (i, i - 1)]
    return it("Was geschieht an der Synapse direkt vor diesem Schritt: „%s“" % SYN[i], SYN[i - 1], R.sample(w, 3),
              "Reihenfolge: " + " → ".join("(%d) %s" % (j + 1, x.rstrip(".")) for j, x in enumerate(SYN)))


# ============================================================ Hormone
HORM = [  # (Hormon, Bildungsort, Wirkung)
    ("Insulin", "B-Zellen der Bauchspeicheldrüse", "senkt den Blutzuckerspiegel"),
    ("Glukagon", "A-Zellen der Bauchspeicheldrüse", "erhöht den Blutzuckerspiegel durch Glykogenabbau in der Leber"),
    ("Adrenalin", "Nebennierenmark", "bereitet bei akutem Stress auf Kampf oder Flucht vor"),
    ("Cortisol", "Nebennierenrinde", "stellt bei langem Stress Glucose bereit und dämpft das Immunsystem"),
    ("Thyroxin", "Schilddrüse", "steigert den Grundumsatz"),
    ("TSH", "Hypophysenvorderlappen", "regt die Schilddrüse zur Thyroxinbildung an"),
    ("TRH", "Hypothalamus", "regt die Hypophyse zur Ausschüttung von TSH an"),
    ("ADH", "Hypothalamus (abgegeben über den Hypophysenhinterlappen)", "fördert die Wasserrückresorption in der Niere"),
    ("Testosteron", "Hoden", "steuert männliche Geschlechtsmerkmale und die Spermienbildung"),
    ("Progesteron", "Gelbkörper", "bereitet die Gebärmutterschleimhaut auf die Einnistung vor"),
    ("Melatonin", "Zirbeldrüse", "steuert den Schlaf-Wach-Rhythmus"),
    ("Somatotropin", "Hypophysenvorderlappen", "fördert das Körperwachstum"),
    ("Oxytocin", "Hypothalamus (abgegeben über den Hypophysenhinterlappen)", "löst Wehen und den Milchfluss aus"),
]
HORM_T = ["Hormone werden mit dem Blut im ganzen Körper verteilt.",
          "Ein Hormon wirkt nur auf Zellen mit passenden Rezeptoren.",
          "Insulin und Glukagon wirken als Gegenspieler.",
          "Steroidhormone können durch die Zellmembran in die Zelle gelangen.",
          "Peptidhormone binden an Rezeptoren in der Zellmembran.",
          "Ein hoher Thyroxinspiegel hemmt die Ausschüttung von TRH und TSH.",
          "Bei Diabetes Typ 1 bilden die B-Zellen kein Insulin mehr.",
          "Bei Diabetes Typ 2 sprechen die Zellen schlechter auf Insulin an.",
          "Hormonelle Signale wirken langsamer, aber länger als Nervensignale.",
          "Das Nebennierenmark wird bei Stress über das sympathische Nervensystem aktiviert."]
HORM_F = ["Hormone wirken auf alle Körperzellen gleich.",
          "Insulin erhöht den Blutzuckerspiegel.",
          "Glukagon wird in der Schilddrüse gebildet.",
          "Ein hoher Thyroxinspiegel steigert die Ausschüttung von TSH.",
          "Hormone werden über Nervenfasern weitergeleitet.",
          "Bei Diabetes Typ 1 wird zu viel Insulin gebildet.",
          "Adrenalin senkt die Herzfrequenz.",
          "ADH verringert die Wasserrückresorption in der Niere.",
          "Hormonelle Signale wirken schneller als Nervensignale.",
          "Steroidhormone können die Zellmembran nicht durchdringen."]
BZ = [  # Situation, Hormon, Richtung
    ("nach einer kohlenhydratreichen Mahlzeit", "Insulin", "steigt"),
    ("nach dem Frühstück mit Brot und Marmelade", "Insulin", "steigt"),
    ("nach einem süßen Getränk", "Insulin", "steigt"),
    ("bei einem langen Lauf ohne Essen", "Glukagon", "sinkt"),
    ("nach zwölf Stunden ohne Nahrung", "Glukagon", "sinkt"),
    ("bei anstrengender Arbeit vor dem Mittagessen", "Glukagon", "sinkt"),
]


@mk("b_hormon")
def b_hormon(R, lv):
    k = R.choice(["ort", "wirk", "wer", "wer2", "aussage", "bz"])
    h, o, w_ = R.choice(HORM)
    if k == "ort":
        w = _w(R, [x[1] for x in HORM if x[1] != o], o)
        return w and it("Wo wird %s gebildet?" % h, o, w, "%s: %s; %s." % (h, o, w_))
    if k == "wirk":
        w = _w(R, [x[2] for x in HORM], w_)
        return w and it("Welche Wirkung hat %s?" % h, w_, w, "%s %s." % (h, w_))
    if k == "wer":
        w = _w(R, [x[0] for x in HORM], h)
        return w and it("Welches Hormon %s?" % w_, h, w, "%s (%s) %s." % (h, o, w_))
    if k == "wer2":
        if sum(x[1] == o for x in HORM) > 1:
            return None
        w = _w(R, [x[0] for x in HORM if x[1] != o], h)
        return w and it("Welches Hormon wird in folgendem Organ gebildet: %s?" % o, h, w, "%s: %s." % (o, h))
    if k == "aussage":
        return statement(R, "Hormone", HORM_T, HORM_F)
    sit, hh, rich = R.choice(BZ)
    q = "Der Blutzuckerspiegel %s %s. Welches Hormon schüttet die Bauchspeicheldrüse jetzt vermehrt aus?" % (rich, sit)
    return it(q, hh, ["Glukagon" if hh == "Insulin" else "Insulin", "Thyroxin", "ADH"],
              "Blutzucker %s → <b>%s</b> %s." % (rich, hh, "senkt ihn wieder" if hh == "Insulin" else "hebt ihn wieder an"))


# ============================================================ Regelkreise
REGEL = {  # Regelkreis: {Glied: Beispiel}
    "Blutzuckerregulation": {"Regelgröße": "Glucosekonzentration im Blut", "Fühler": "A- und B-Zellen der Bauchspeicheldrüse",
                             "Stellglied": "Leber, Muskel- und Fettzellen", "Störgröße": "Mahlzeit oder Sport", "Stellgröße": "Insulin und Glukagon"},
    "Thermoregulation": {"Regelgröße": "Körpertemperatur", "Fühler": "Thermorezeptoren in Haut und Hypothalamus", "Regler": "Hypothalamus",
                         "Stellglied": "Blutgefäße der Haut, Schweißdrüsen, Muskeln", "Störgröße": "kalte Umgebung"},
    "Wasserhaushalt": {"Regelgröße": "osmotischer Wert des Blutes", "Fühler": "Osmorezeptoren im Hypothalamus",
                       "Stellglied": "Sammelrohre der Niere", "Störgröße": "starkes Schwitzen", "Stellgröße": "ADH"},
    "Thyroxinregulation": {"Regelgröße": "Thyroxinspiegel im Blut", "Regler": "Hypothalamus und Hypophyse",
                           "Stellglied": "Schilddrüse", "Stellgröße": "TSH", "Störgröße": "Jodmangel"},
}
GLIED = {"Regelgröße": "die Größe, die konstant gehalten wird", "Fühler": "misst den Istwert",
         "Regler": "vergleicht Ist- und Sollwert und gibt eine Stellgröße aus", "Stellglied": "verändert die Regelgröße",
         "Störgröße": "verändert die Regelgröße von außen", "Stellgröße": "Signal des Reglers an das Stellglied",
         "Sollwert": "der angestrebte Wert der Regelgröße", "negative Rückkopplung": "eine Abweichung wird ausgeglichen"}


@mk("b_regel")
def b_regel(R, lv):
    if R.random() < 0.25:
        return tab(R, sorted(GLIED.items()), "Was bezeichnet im Regelkreis der Begriff „%s“?", "Welcher Begriff des Regelkreises passt: %s?", "%s: %s.")
    rk = R.choice(sorted(REGEL))
    d = REGEL[rk]
    g = R.choice(sorted(d))
    if R.random() < 0.5:
        w = _w(R, [v for k, v in d.items() if k != g], d[g])
        if not w:
            w = _w(R, [v for r in REGEL.values() for k, v in r.items() if k != g and v != d[g]], d[g])
        art = {"Stellglied": "das", "Fühler": "der", "Regler": "der"}.get(g, "die")
        return w and it("Was ist bei der %s %s %s?" % (rk, art, g), d[g], w, "%s: %s = %s." % (rk, g, d[g]))
    others = [k for k in GLIED if k not in ("Sollwert", "negative Rückkopplung") and k != g]
    return it("Welche Rolle hat „%s“ im Regelkreis der %s?" % (d[g], rk), g, R.sample(others, 3), "%s ist hier %s (%s)." % (d[g], g, GLIED[g]))


# ============================================================ Immunsystem
IMMUN = [
    ("Makrophage", "Fresszelle, die Erreger aufnimmt und Antigene präsentiert"),
    ("T-Helferzelle", "aktiviert B-Zellen und T-Killerzellen über Botenstoffe"),
    ("T-Killerzelle", "tötet infizierte Körperzellen"),
    ("Plasmazelle", "aus einer B-Zelle entstandene Zelle, die Antikörper bildet"),
    ("Gedächtniszelle", "sorgt bei einem zweiten Kontakt für eine schnellere Immunantwort"),
    ("regulatorische T-Zelle", "beendet und dämpft die Immunreaktion"),
    ("Antikörper", "Y-förmiges Protein, das spezifisch an ein Antigen bindet"),
    ("Antigen", "Molekül, gegen das sich eine Immunreaktion richtet"),
    ("Agglutination", "Verklumpung durch Antigen-Antikörper-Reaktion"),
    ("aktive Immunisierung", "Impfung mit abgeschwächten Erregern oder Antigenen; langer Schutz"),
    ("passive Immunisierung", "Gabe fertiger Antikörper; sofortiger, kurzer Schutz"),
    ("humorale Immunantwort", "Abwehr über Antikörper in den Körperflüssigkeiten"),
    ("zelluläre Immunantwort", "Abwehr über T-Killerzellen"),
    ("unspezifische Abwehr", "angeborene Abwehr, die gegen viele Erreger gleich wirkt"),
    ("klonale Selektion", "nur die zum Antigen passende Lymphozyte wird vermehrt"),
    ("Allergie", "überschießende Immunreaktion auf einen harmlosen Stoff"),
    ("Autoimmunerkrankung", "das Immunsystem greift körpereigene Zellen an"),
]
IMM_T = ["HIV befällt vor allem T-Helferzellen.",
         "Antibiotika wirken gegen Bakterien, aber nicht gegen Viren.",
         "Bei einer Impfung werden Gedächtniszellen gebildet.",
         "Die zweite Immunantwort auf denselben Erreger ist schneller und stärker.",
         "Jede Plasmazelle bildet Antikörper gegen ein bestimmtes Antigen.",
         "Fieber kann die Vermehrung vieler Erreger verlangsamen.",
         "Muttermilch enthält Antikörper und schützt das Neugeborene passiv.",
         "Makrophagen gehören zur unspezifischen Abwehr."]
IMM_F = ["Antibiotika wirken gegen Viren.",
         "HIV befällt vor allem rote Blutkörperchen.",
         "Bei einer passiven Immunisierung bildet der Körper Gedächtniszellen.",
         "Die zweite Immunantwort ist langsamer als die erste.",
         "Antikörper werden von T-Killerzellen gebildet.",
         "Ein Antikörper bindet an jedes beliebige Antigen.",
         "Eine aktive Impfung wirkt sofort nach der Spritze.",
         "Makrophagen bilden Antikörper."]
FALL = [("Ein Mann wird von einem tollwutverdächtigen Hund gebissen und bekommt sofort Antikörper gespritzt.", "passive Immunisierung"),
        ("Ein Kind wird gegen Masern geimpft.", "aktive Immunisierung"),
        ("Eine Patientin erhält nach einer Verletzung Tetanus-Antikörper, weil ihr Impfschutz unklar ist.", "passive Immunisierung"),
        ("Vor einer Reise wird man gegen Hepatitis A geimpft.", "aktive Immunisierung"),
        ("Ein Säugling erhält über die Plazenta Antikörper der Mutter.", "passive Immunisierung"),
        ("Eine Seniorin erhält jedes Jahr die Grippeimpfung.", "aktive Immunisierung"),
        ("Ein Schüler hat die Windpocken überstanden und erkrankt nicht wieder.", "natürliche aktive Immunisierung")]


@mk("b_immun")
def b_immun(R, lv):
    k = R.random()
    if k < 0.55:
        return tab(R, IMMUN, "Was ist bzw. was macht: %s?", "Welcher Begriff passt: %s?", "%s: %s.")
    if k < 0.8:
        return statement(R, "das Immunsystem", IMM_T, IMM_F)
    s, a = R.choice(FALL)
    opts = ["aktive Immunisierung", "passive Immunisierung", "natürliche aktive Immunisierung", "unspezifische Abwehr"]
    return it("Welche Form der Immunisierung liegt vor? %s" % s, a, [o for o in opts if o != a],
              "%s → <b>%s</b>." % (s, a))


# ============================================================ Blutgruppen
AG = {"A": {"A"}, "B": {"B"}, "AB": {"A", "B"}, "0": set()}
AK = {"A": "Anti-B", "B": "Anti-A", "AB": "keine (weder Anti-A noch Anti-B)", "0": "Anti-A und Anti-B"}
TYPES = [g + r for g in ("A", "B", "AB", "0") for r in ("+", "−")]


def _ok(spender, empf):
    gs, rs, ge, re_ = spender[:-1], spender[-1], empf[:-1], empf[-1]
    return AG[gs] <= AG[ge] and (rs == "−" or re_ == "+")


@mk("b_blut")
def b_blut(R, lv):
    k = R.choice(["empf", "empf", "spend", "ak", "ag"])
    if k == "ak":
        g = R.choice(sorted(AG))
        return it("Welche Antikörper enthält das Blutplasma eines Menschen mit Blutgruppe %s?" % g, AK[g], [v for h, v in sorted(AK.items()) if h != g],
                  "Blutgruppe %s hat Antigene %s auf den Erythrocyten und im Plasma <b>%s</b>." % (g, " und ".join(sorted(AG[g])) or "keine", AK[g]))
    if k == "ag":
        g = R.choice(sorted(AG))
        names = {"A": "nur Antigen A", "B": "nur Antigen B", "AB": "Antigen A und Antigen B", "0": "weder Antigen A noch Antigen B"}
        return it("Welche Antigene tragen die roten Blutkörperchen bei Blutgruppe %s?" % g, names[g], [v for h, v in sorted(names.items()) if h != g],
                  "Blutgruppe %s: <b>%s</b>." % (g, names[g]))
    e_ = R.choice(TYPES)
    if k == "empf":
        good = [s for s in TYPES if _ok(s, e_)]
        bad = [s for s in TYPES if not _ok(s, e_)]
        if len(bad) < 3:
            return None
        s = R.choice(good)
        return it("Welches Spenderblut (Erythrocyten-Konzentrat) kann eine Person mit Blutgruppe %s erhalten?" % e_, s, R.sample(bad, 3),
                  "Die Erythrocyten des Spenders dürfen keine Antigene tragen, gegen die der Empfänger Antikörper bildet. Passend für %s: %s." % (e_, ", ".join(good)))
    s = e_
    good = [x for x in TYPES if _ok(s, x)]
    bad = [x for x in TYPES if not _ok(s, x)]
    if len(bad) < 3 or len(good) == 8:
        return None
    a = R.choice(good)
    return it("Wer kann Erythrocyten eines Spenders mit Blutgruppe %s erhalten?" % s, "eine Person mit %s" % a, ["eine Person mit %s" % b for b in R.sample(bad, 3)],
              "%s passt zu: %s." % (s, ", ".join(good)))


# ============================================================ Deutsch: Sprachvarietäten
VARIET = [
    ("Dialekt", "regional begrenzte Sprachform mit eigener Lautung und eigenem Wortschatz"),
    ("Soziolekt", "Sprachform einer sozialen Gruppe, z. B. einer Berufs- oder Altersgruppe"),
    ("Jugendsprache", "Sprachform Jugendlicher zur Abgrenzung und Gruppenbildung"),
    ("Fachsprache", "präziser Wortschatz eines Fachgebiets"),
    ("Standardsprache", "überregional gültige, normierte Form des Deutschen"),
    ("Umgangssprache", "alltägliche, gesprochene Sprache zwischen Dialekt und Standard"),
    ("Idiolekt", "die persönliche Sprechweise eines einzelnen Menschen"),
    ("Ethnolekt", "Sprachform, die in mehrsprachigen Gruppen entsteht, z. B. Kiezdeutsch"),
    ("Regiolekt", "regionale Umgangssprache mit Dialektfärbung"),
    ("Code-Switching", "Wechsel zwischen zwei Sprachen oder Varietäten im Gespräch"),
]
BSP_VAR = [("„Moin, wat is’ los?“", "Dialekt"), ("„Grüß Gott, magst a Brezn?“", "Dialekt"), ("„Ischgeh Bahnhof, lan.“", "Ethnolekt"),
           ("„Das ist voll cringe, digga.“", "Jugendsprache"), ("„Der Patient zeigt eine Tachykardie.“", "Fachsprache"),
           ("„Die Fraktur des Radius wird reponiert.“", "Fachsprache"), ("„Sehr geehrte Damen und Herren, …“", "Standardsprache"),
           ("„Lass uns nachher noch kurz was essen gehen.“", "Umgangssprache"), ("„Ey, das war echt lost.“", "Jugendsprache"),
           ("„Ich muss noch die Präsi machen, weißt du, so mit Slides.“", "Code-Switching")]


@mk("d_varietaet")
def d_varietaet(R, lv):
    if R.random() < 0.6:
        return tab(R, VARIET, "Was bezeichnet der Begriff „%s“?", "Welche Varietät ist gemeint: %s?", "%s: %s.")
    s, a = R.choice(BSP_VAR)
    return it("Welcher Sprachvarietät lässt sich diese Äußerung am ehesten zuordnen? %s" % s, a,
              R.sample([v for v in ["Dialekt", "Ethnolekt", "Jugendsprache", "Fachsprache", "Standardsprache", "Umgangssprache", "Code-Switching"] if v != a], 3),
              "%s → <b>%s</b> (%s)." % (s, a, dict(VARIET)[a]))


# ============================================================ Bedeutungswandel, Lautwandel, Entlehnung
BEDW = [  # Wort, früher, heute, Art
    ("Hochzeit", "jedes hohe Fest", "Fest der Eheschließung", "Bedeutungsverengung"),
    ("fahren", "jede Fortbewegung", "Fortbewegung mit einem Fahrzeug", "Bedeutungsverengung"),
    ("Mut", "Gemüt, Stimmung", "Tapferkeit", "Bedeutungsverengung"),
    ("Sache", "Rechtsstreit", "beliebiger Gegenstand oder Umstand", "Bedeutungserweiterung"),
    ("Öl", "Olivenöl", "jede fettige Flüssigkeit", "Bedeutungserweiterung"),
    ("Marschall", "Pferdeknecht", "hoher Offizier", "Bedeutungsverbesserung"),
    ("Minister", "Diener", "Mitglied der Regierung", "Bedeutungsverbesserung"),
    ("Kanzler", "Schreiber an den Gerichtsschranken", "Regierungschef", "Bedeutungsverbesserung"),
    ("Weib", "Frau (neutral)", "abwertende Bezeichnung für eine Frau", "Bedeutungsverschlechterung"),
    ("Dirne", "junges Mädchen", "Prostituierte", "Bedeutungsverschlechterung"),
    ("gemein", "gemeinsam, allgemein", "niederträchtig", "Bedeutungsverschlechterung"),
    ("billig", "angemessen, gerecht", "preiswert, minderwertig", "Bedeutungsverschlechterung"),
    ("Maus", "Nagetier", "Eingabegerät am Computer", "Bedeutungsübertragung"),
    ("Birne", "Frucht", "Glühlampe", "Bedeutungsübertragung"),
    ("Netz", "Geflecht zum Fangen", "Internet", "Bedeutungsübertragung"),
]
ARTEN = ["Bedeutungsverengung", "Bedeutungserweiterung", "Bedeutungsverbesserung", "Bedeutungsverschlechterung", "Bedeutungsübertragung"]
LV = [  # englisch / niederdeutsch, hochdeutsch, Wandel
    ("pepper", "Pfeffer", "p → pf / ff"), ("apple", "Apfel", "p → pf"), ("pound", "Pfund", "p → pf"), ("ship", "Schiff", "p → ff"),
    ("sleep", "schlafen", "p → f"), ("ten", "zehn", "t → z"), ("two", "zwei", "t → z"), ("heart", "Herz", "t → z"),
    ("water", "Wasser", "t → ss"), ("eat", "essen", "t → ss"), ("street", "Straße", "t → ß"), ("make", "machen", "k → ch"),
    ("book", "Buch", "k → ch"), ("cake", "Kuchen", "k → ch"), ("sit", "sitzen", "t → tz"), ("tongue", "Zunge", "t → z")]
ENTL = [  # Wort, Art
    ("Fenster", "Lehnwort aus dem Lateinischen"), ("Mauer", "Lehnwort aus dem Lateinischen"), ("Straße", "Lehnwort aus dem Lateinischen"),
    ("Keller", "Lehnwort aus dem Lateinischen"), ("Ziegel", "Lehnwort aus dem Lateinischen"), ("Wein", "Lehnwort aus dem Lateinischen"),
    ("Restaurant", "Fremdwort aus dem Französischen"), ("Trottoir", "Fremdwort aus dem Französischen"), ("Portemonnaie", "Fremdwort aus dem Französischen"),
    ("Chauffeur", "Fremdwort aus dem Französischen"), ("Handy", "Scheinanglizismus"), ("Beamer", "Scheinanglizismus"), ("Oldtimer", "Scheinanglizismus"),
    ("Public Viewing", "Scheinanglizismus"), ("Wolkenkratzer", "Lehnübersetzung aus dem Englischen"), ("Gehirnwäsche", "Lehnübersetzung aus dem Englischen"),
    ("Flutlicht", "Lehnübersetzung aus dem Englischen"), ("Konto", "Lehnwort aus dem Italienischen"), ("Bankrott", "Lehnwort aus dem Italienischen"),
    ("Algebra", "Lehnwort aus dem Arabischen"), ("Matratze", "Lehnwort aus dem Arabischen")]
ENT_E = {"Lehnwort aus dem Lateinischen": "kam mit den Römern ins Germanische und wurde an Lautung und Schreibung angepasst",
         "Fremdwort aus dem Französischen": "behält französische Schreibung und Aussprache",
         "Scheinanglizismus": "klingt englisch, wird im Englischen aber nicht so verwendet",
         "Lehnübersetzung aus dem Englischen": "englisches Wort Glied für Glied ins Deutsche übersetzt",
         "Lehnwort aus dem Italienischen": "stammt aus der Sprache des italienischen Handels- und Bankwesens",
         "Lehnwort aus dem Arabischen": "kam über das mittelalterliche Latein bzw. Spanisch ins Deutsche"}


@mk("d_wandel")
def d_wandel(R, lv):
    k = R.choice(["art", "art", "lv", "lv2", "entl", "entl"])
    if k == "art":
        w, a, b, art = R.choice(BEDW)
        return it("Das Wort „%s“ bedeutete früher „%s“, heute „%s“. Welche Art des Bedeutungswandels liegt vor?" % (w, a, b), art,
                  R.sample([x for x in ARTEN if x != art], 3), "„%s“: %s → %s = <b>%s</b>." % (w, a, b, art))
    if k == "lv":
        en, de, wd = R.choice(LV)
        w = _w(R, [x[2] for x in LV if x[2] != wd and x[2].split(" → ")[0] != wd.split(" → ")[0]] + ["d → t", "b → p", "g → k", "f → p"], wd)
        return w and it("Englisch „%s“ – deutsch „%s“: Welcher Lautwandel der zweiten Lautverschiebung zeigt sich?" % (en, de), wd, w,
                        "In der zweiten (hochdeutschen) Lautverschiebung wurden p, t, k zu pf/ff, z/ss, ch: %s → %s (<b>%s</b>)." % (en, de, wd))
    if k == "lv2":
        en, de, wd = R.choice(LV)
        w = _w(R, [x[1] for x in LV], de)
        return w and it("Welches hochdeutsche Wort entspricht dem englischen „%s“ (zweite Lautverschiebung: %s)?" % (en, wd), de, w,
                        "%s → <b>%s</b> (%s)." % (en, de, wd))
    w, art = R.choice(ENTL)
    ww = _w(R, ENT_E.keys(), art)
    return ww and it("Wie lässt sich das Wort „%s“ einordnen?" % w, art, ww, "„%s“: %s – %s." % (w, art, ENT_E[art]))


# ============================================================ Spracherwerb
PHASE = [("Lallphase", "etwa ab dem 6. Monat", "„babababa“"), ("Einwortphase", "etwa ab dem 12. Monat", "„Ball!“"),
         ("Zweiwortphase", "etwa ab dem 18. Monat", "„Ball haben.“"), ("Mehrwortphase", "etwa ab dem 2. Lebensjahr", "„Mama Ball holen jetzt.“")]
PH_BSP = [("„Wauwau!“", "Einwortphase"), ("„Mama!“", "Einwortphase"), ("„Saft!“ (gemeint: Ich will Saft.)", "Einwortphase"),
          ("„Papa weg.“", "Zweiwortphase"), ("„Auto kaputt.“", "Zweiwortphase"), ("„Mehr Keks.“", "Zweiwortphase"),
          ("„Lena auch Eis haben will.“", "Mehrwortphase"), ("„Ich hab den Ball gefindet.“", "Mehrwortphase"),
          ("„dadada“", "Lallphase"), ("„mamamam“", "Lallphase")]
THEORIE = [("Behaviorismus", "B. F. Skinner", "Sprache wird durch Nachahmung und Verstärkung gelernt"),
           ("Nativismus", "Noam Chomsky", "Kinder besitzen eine angeborene Universalgrammatik"),
           ("Kognitivismus", "Jean Piaget", "Die Sprache folgt der geistigen Entwicklung des Kindes"),
           ("Interaktionismus", "Jerome Bruner", "Sprache entsteht in der Interaktion mit Bezugspersonen (LASS)")]
UEBERG = [("gehte", "ging"), ("gefindet", "gefunden"), ("singte", "sang"), ("gesitzt", "gesessen"), ("trinkte", "trank"), ("geesst", "gegessen"),
          ("schwimmte", "schwamm"), ("gebringt", "gebracht")]


@mk("d_erwerb")
def d_erwerb(R, lv):
    k = R.choice(["phase", "bsp", "bsp", "th", "th2", "ueb"])
    if k == "phase":
        p, alt, b = R.choice(PHASE)
        return it("Welche Phase des Spracherwerbs beginnt %s (typische Äußerung: %s)?" % (alt, b), p, [x[0] for x in PHASE if x[0] != p],
                  "%s: %s, z. B. %s." % (p, alt, b))
    if k == "bsp":
        s, p = R.choice(PH_BSP)
        return it("Ein Kind sagt %s. Zu welcher Phase passt diese Äußerung am besten?" % s, p, [x[0] for x in PHASE if x[0] != p], "%s → <b>%s</b>." % (s, p))
    if k == "th":
        t, n, i = R.choice(THEORIE)
        return it("Welche Spracherwerbstheorie vertritt die These: „%s“?" % i, t, [x[0] for x in THEORIE if x[0] != t], "%s (%s): %s." % (t, n, i))
    if k == "th2":
        t, n, i = R.choice(THEORIE)
        return it("Mit welcher Spracherwerbstheorie ist der Name %s verbunden?" % n, t, [x[0] for x in THEORIE if x[0] != t], "%s: %s – %s." % (n, t, i))
    f, r = R.choice(UEBERG)
    return it("Ein Kind sagt „%s“ statt „%s“. Was zeigt dieser Fehler?" % (f, r), "Es wendet eine gelernte Regel auf ein unregelmäßiges Verb an (Übergeneralisierung).",
              ["Es ahmt einen Fehler der Eltern nach.", "Es kennt noch keine Vergangenheitsformen.", "Es befindet sich noch in der Lallphase."],
              "„%s“ folgt der Regel für schwache Verben – das Kind hat die Regel erkannt und <b>übergeneralisiert</b> sie." % f)


# ============================================================ Kommunikation, Sprechakte, Zeichen
VIER = [  # Nachricht, {Ebene: Botschaft}
    ("Die Ampel ist grün.", {"Sachinhalt": "Die Ampel zeigt Grün.", "Selbstkundgabe": "Ich habe es eilig.", "Beziehung": "Du brauchst meine Hilfe beim Fahren.", "Appell": "Fahr los!"}),
    ("Der Müll ist schon wieder voll.", {"Sachinhalt": "Der Mülleimer ist voll.", "Selbstkundgabe": "Ich bin genervt.", "Beziehung": "Du kümmerst dich nie darum.", "Appell": "Bring den Müll raus!"}),
    ("Es zieht hier.", {"Sachinhalt": "Durch das offene Fenster kommt kalte Luft.", "Selbstkundgabe": "Mir ist kalt.", "Beziehung": "Du denkst nicht an mich.", "Appell": "Mach das Fenster zu!"}),
    ("Hast du die Hausaufgaben gemacht?", {"Sachinhalt": "Es gibt Hausaufgaben.", "Selbstkundgabe": "Ich mache mir Sorgen um deine Noten.", "Beziehung": "Ich traue dir das nicht zu.", "Appell": "Mach sie jetzt!"}),
    ("Das Essen ist kalt.", {"Sachinhalt": "Das Essen hat keine Wärme mehr.", "Selbstkundgabe": "Ich bin enttäuscht.", "Beziehung": "Du hast dir keine Mühe gegeben.", "Appell": "Wärm es bitte auf!"}),
    ("Wir sind schon spät dran.", {"Sachinhalt": "Es ist schon spät.", "Selbstkundgabe": "Ich bin nervös.", "Beziehung": "Du trödelst immer.", "Appell": "Beeil dich!"}),
]
AXIOM = [("Man kann nicht nicht kommunizieren.", "Auch Schweigen und Wegsehen teilen etwas mit."),
         ("Jede Kommunikation hat einen Inhalts- und einen Beziehungsaspekt.", "Der Beziehungsaspekt bestimmt, wie der Inhalt verstanden wird."),
         ("Die Natur einer Beziehung ist durch die Interpunktion der Kommunikationsabläufe bedingt.", "Jeder sieht den Anfang eines Streits beim anderen."),
         ("Menschliche Kommunikation bedient sich digitaler und analoger Modalitäten.", "Neben Worten zählen Mimik, Gestik und Tonfall."),
         ("Kommunikation ist symmetrisch oder komplementär.", "Partner sind gleichgestellt oder ergänzen sich wie Lehrer und Schüler.")]
AX_BSP = [("Ein Schüler starrt schweigend aus dem Fenster, als ihn die Lehrerin anspricht.", 0),
          ("„Schön, dass du auch mal kommst!“ – der Satz ist freundlich, der Ton spöttisch.", 1),
          ("Sie: „Ich meckere, weil du dich zurückziehst.“ Er: „Ich ziehe mich zurück, weil du meckerst.“", 2),
          ("Er sagt „Alles gut“, verschränkt aber die Arme und schaut weg.", 3),
          ("Eine Ärztin erklärt, der Patient hört zu und fragt nach.", 4),
          ("Zwei Kollegen übertrumpfen sich gegenseitig mit Vorschlägen.", 4)]
SAKT = [  # Searle
    ("Repräsentativ (Assertiv)", "der Sprecher behauptet oder stellt etwas fest", ["„Es regnet.“", "„Berlin ist die Hauptstadt Deutschlands.“", "„Der Zug hat Verspätung.“"]),
    ("Direktiv", "der Sprecher will den Hörer zu etwas bewegen", ["„Schließ bitte die Tür.“", "„Kannst du mir das Salz reichen?“", "„Gib mir das Heft!“"]),
    ("Kommissiv", "der Sprecher verpflichtet sich selbst", ["„Ich verspreche, morgen pünktlich zu sein.“", "„Ich helfe dir beim Umzug.“", "„Ich zahle es dir zurück.“"]),
    ("Expressiv", "der Sprecher drückt ein Gefühl oder eine Haltung aus", ["„Herzlichen Glückwunsch!“", "„Es tut mir leid.“", "„Danke für deine Hilfe!“"]),
    ("Deklarativ", "die Äußerung verändert die Wirklichkeit durch eine Institution", ["„Hiermit erkläre ich Sie zu Mann und Frau.“", "„Die Sitzung ist eröffnet.“", "„Sie sind entlassen.“"]),
]
ZEICHEN = [("Rauch als Hinweis auf Feuer", "Index"), ("Fieber als Hinweis auf eine Krankheit", "Index"), ("Fußspuren im Schnee", "Index"),
           ("Piktogramm eines Fußgängers auf einem Verkehrsschild", "Ikon"), ("ein Porträtfoto", "Ikon"), ("die Lautmalerei „kikeriki“", "Ikon"),
           ("das Wort „Baum“", "Symbol"), ("das Ziffernzeichen „7“", "Symbol"), ("eine weiße Taube als Zeichen für Frieden", "Symbol")]
ZE = {"Index": "steht in einem ursächlichen Zusammenhang mit dem Bezeichneten", "Ikon": "ist dem Bezeichneten ähnlich",
      "Symbol": "beruht auf Vereinbarung (Konvention)"}
MODELL = [("Vier-Seiten-Modell", "Friedemann Schulz von Thun", "Jede Nachricht hat Sachinhalt, Selbstkundgabe, Beziehung und Appell."),
          ("Kommunikationsaxiome", "Paul Watzlawick", "Fünf Grundregeln, z. B.: Man kann nicht nicht kommunizieren."),
          ("Organon-Modell", "Karl Bühler", "Das Zeichen hat Darstellungs-, Ausdrucks- und Appellfunktion."),
          ("Sender-Empfänger-Modell", "Claude Shannon und Warren Weaver", "Eine Nachricht wird codiert, über einen Kanal gesendet und decodiert."),
          ("Sprechakttheorie", "John Searle", "Äußerungen sind Handlungen, z. B. Versprechen oder Auffordern."),
          ("Bilaterales Zeichenmodell", "Ferdinand de Saussure", "Das Zeichen verbindet Lautbild (Signifikant) und Vorstellung (Signifikat)."),
          ("Sprachliches Relativitätsprinzip", "Edward Sapir und Benjamin Lee Whorf", "Die Sprache beeinflusst, wie wir die Welt wahrnehmen und denken.")]


@mk("d_komm")
def d_komm(R, lv):
    k = R.choice(["vier", "vier", "ax", "akt", "akt", "zei", "mod", "mod2"])
    if k == "vier":
        n, d = R.choice(VIER)
        e_, b = R.choice(sorted(d.items()))
        return it("Nachricht: „%s“ Auf welcher Seite des Vier-Seiten-Modells liegt die Botschaft „%s“?" % (n, b), e_, [x for x in d if x != e_],
                  "„%s“ gehört zur Seite <b>%s</b> (Schulz von Thun)." % (b, e_))
    if k == "ax":
        s, i = R.choice(AX_BSP)
        return it("Welches Axiom von Watzlawick zeigt dieses Beispiel? %s" % s, AXIOM[i][0], R.sample([a for j, (a, b) in enumerate(AXIOM) if j != i], 3),
                  "%s – %s" % (AXIOM[i][0], AXIOM[i][1]))
    if k == "akt":
        t, d, bs = R.choice(SAKT)
        b = R.choice(bs)
        return it("Zu welcher Klasse der Sprechakte (Searle) gehört die Äußerung %s?" % b, t, R.sample([x[0] for x in SAKT if x[0] != t], 3),
                  "%s: %s – <b>%s</b>." % (b, d, t))
    if k == "zei":
        s, t = R.choice(ZEICHEN)
        return it("Welcher Zeichentyp (nach Peirce) ist %s?" % s, t, [x for x in ZE if x != t] + ["Signifikat"], "%s ist ein <b>%s</b>: Es %s." % (s, t, ZE[t]))
    m, n, i = R.choice(MODELL)
    if k == "mod":
        return it("Auf wen geht das %s zurück?" % m if not m.startswith(("Kommunikations", "Sprechakt")) else "Auf wen geht die %s zurück?" % (m if m.startswith("Sprechakt") else "Lehre der " + m),
                  n, [x[1] for x in R.sample([x for x in MODELL if x[1] != n], 3)], "%s – %s: %s" % (m, n, i))
    return it("Welches Modell bzw. welche Theorie wird beschrieben? „%s“" % i, m, [x[0] for x in R.sample([x for x in MODELL if x[0] != m], 3)], "%s (%s)." % (m, n))

SPR_T = ["Dialekte sind vollwertige Sprachsysteme mit eigenen Regeln.",
         "Sprachwandel ist ein normaler Vorgang in jeder lebendigen Sprache.",
         "Jugendsprache dient oft der Abgrenzung von Erwachsenen.",
         "Anglizismen werden im Deutschen häufig an die deutsche Grammatik angepasst, z. B. „gedownloadet“.",
         "Die Standardsprache ist überregional verständlich.",
         "Viele heutige Lehnwörter wurden einmal als Fremdwörter übernommen.",
         "Sprachkritik kann sich gegen verschleiernde oder abwertende Wörter richten.",
         "Ein Euphemismus beschönigt einen Sachverhalt, z. B. „Preisanpassung“ für eine Erhöhung.",
         "Mehrsprachige Menschen wechseln je nach Situation zwischen Sprachen oder Varietäten.",
         "Ein Wort kann im Lauf der Zeit seine Bedeutung verengen oder erweitern."]
SPR_F = ["Dialekte sind fehlerhaftes Hochdeutsch.",
         "Eine Sprache bleibt über Jahrhunderte unverändert.",
         "Jugendsprache wird von allen Altersgruppen gleich verwendet.",
         "Anglizismen werden im Deutschen nie an die Grammatik angepasst.",
         "Die Standardsprache ist nur in einer Region verständlich.",
         "Lehnwörter erkennt man immer an ihrer fremden Schreibung.",
         "Sprachkritik bedeutet, Dialekte zu verbieten.",
         "Ein Euphemismus übertreibt einen Sachverhalt ins Negative.",
         "Code-Switching zeigt, dass jemand keine der beiden Sprachen beherrscht.",
         "Die Bedeutung eines Wortes kann sich nicht verändern."]


@mk("d_sprachaussage")
def d_sprachaussage(R, lv):
    return statement(R, "Sprache und Sprachwandel", SPR_T, SPR_F)


# ============================================================ weitere Biologie
AP_PHASEN = ["Ruhepotenzial (etwa −70 mV)", "Depolarisation bis zum Schwellenwert (etwa −50 mV)", "Öffnung der Na⁺-Kanäle, Spitze bei etwa +30 mV",
             "Repolarisation durch K⁺-Ausstrom", "Hyperpolarisation (etwa −80 mV)", "Wiederherstellung des Ruhepotenzials"]
HUMORAL = ["Ein Erreger dringt in den Körper ein.", "Makrophagen nehmen den Erreger auf und präsentieren Antigene.",
           "T-Helferzellen erkennen das präsentierte Antigen.", "T-Helferzellen aktivieren passende B-Zellen.",
           "B-Zellen teilen sich und werden zu Plasmazellen.", "Plasmazellen bilden Antikörper, die die Erreger verklumpen.",
           "Makrophagen fressen die verklumpten Erreger, Gedächtniszellen bleiben zurück."]
GEN = {"A": ["AA", "A0"], "B": ["BB", "B0"], "AB": ["AB"], "0": ["00"]}


def _ph(g):
    s = set(g)
    if s == {"A", "B"}:
        return "AB"
    if "A" in s:
        return "A"
    if "B" in s:
        return "B"
    return "0"


def _kinder(g1, g2):
    return sorted({_ph(a + b) for a in g1 for b in g2})


SZEN = [  # (Situation, Antwort, [falsche])
    ("Bei einem Menschen mit Jodmangel ist der Thyroxinspiegel niedrig. Was geschieht mit der TSH-Ausschüttung?", "Sie steigt, die Schilddrüse vergrößert sich (Kropf).",
     ["Sie sinkt, die Schilddrüse schrumpft.", "Sie bleibt gleich.", "Sie hört ganz auf."]),
    ("Ein Patient nimmt über längere Zeit zu viel Thyroxin ein. Wie reagieren Hypothalamus und Hypophyse?", "Sie schütten weniger TRH und TSH aus.",
     ["Sie schütten mehr TRH und TSH aus.", "Sie bilden selbst Thyroxin.", "Sie schütten mehr Insulin aus."]),
    ("Nach starkem Schwitzen ist das Blut konzentrierter. Was passiert?", "Mehr ADH wird ausgeschüttet, die Niere gibt weniger Wasser ab.",
     ["Weniger ADH wird ausgeschüttet, die Niere gibt mehr Wasser ab.", "Mehr Insulin wird ausgeschüttet.", "Die Schweißproduktion steigt weiter."]),
    ("Jemand trinkt in kurzer Zeit zwei Liter Wasser. Was passiert?", "Weniger ADH wird ausgeschüttet, es entsteht viel verdünnter Harn.",
     ["Mehr ADH wird ausgeschüttet, es entsteht wenig Harn.", "Der Blutzuckerspiegel steigt stark.", "Die Schilddrüse bildet mehr Thyroxin."]),
    ("Eine Person geht im Winter ohne Jacke nach draußen. Was geschieht zuerst zur Wärmeerhaltung?", "Die Blutgefäße der Haut verengen sich.",
     ["Die Blutgefäße der Haut erweitern sich.", "Die Schweißproduktion steigt.", "Die Atmung wird flacher."]),
    ("Beim Joggen in der Sonne steigt die Körpertemperatur. Wie reagiert der Körper?", "Die Hautgefäße erweitern sich, Schweiß wird abgegeben.",
     ["Die Hautgefäße verengen sich, die Muskeln zittern.", "Die Schilddrüse bildet mehr Thyroxin.", "Die Atmung wird langsamer."]),
    ("Ein Mensch erschrickt vor einem bellenden Hund. Was bewirkt das ausgeschüttete Adrenalin?", "Herzschlag und Blutzucker steigen.",
     ["Herzschlag und Blutzucker sinken.", "Die Verdauung wird verstärkt.", "Die Pupillen werden enger."]),
    ("Bei einem Menschen mit Diabetes Typ 1 fehlt Insulin. Was ist die Folge ohne Behandlung?", "Der Blutzuckerspiegel bleibt dauerhaft zu hoch.",
     ["Der Blutzuckerspiegel ist dauerhaft zu niedrig.", "Die Leber speichert besonders viel Glykogen.", "Es wird mehr Glukagon abgebaut."]),
    ("Ein Diabetiker spritzt Insulin und treibt dann lange Sport, ohne zu essen. Welche Gefahr besteht?", "Unterzuckerung (Hypoglykämie)",
     ["Überzuckerung (Hyperglykämie)", "Jodmangel", "Wassermangel durch zu viel ADH"]),
    ("Eine Rhesus-negative Frau erwartet zum zweiten Mal ein Rhesus-positives Kind. Welche Gefahr besteht ohne Vorbeugung?",
     "Ihre Anti-D-Antikörper können die roten Blutkörperchen des Kindes zerstören.",
     ["Das Kind bildet Antikörper gegen die Mutter.", "Es besteht keine Gefahr, weil sich die Blutkreisläufe nie berühren.", "Die Mutter verliert ihre Blutgruppe."]),
    ("Gegen welche Zellen richtet sich das Immunsystem bei Diabetes Typ 1?", "gegen die B-Zellen der Bauchspeicheldrüse",
     ["gegen die A-Zellen der Bauchspeicheldrüse", "gegen die Schilddrüse", "gegen rote Blutkörperchen"]),
    ("Warum muss die Grippeimpfung jedes Jahr wiederholt werden?", "Die Grippeviren verändern ihre Oberflächenantigene ständig.",
     ["Gedächtniszellen leben nur wenige Tage.", "Der Impfstoff enthält fertige Antikörper.", "Grippeviren werden durch Antibiotika verändert."]),
    ("Warum ist eine HIV-Infektion für das gesamte Immunsystem gefährlich?", "Ohne T-Helferzellen werden B-Zellen und T-Killerzellen kaum aktiviert.",
     ["HIV zerstört alle roten Blutkörperchen.", "HIV bildet selbst Antikörper gegen den Körper.", "HIV verhindert die Bildung von Makrophagen im Darm."]),
    ("Bei einem Heuschnupfen-Patienten werden Antihistaminika eingesetzt. Was hemmen sie?", "die Wirkung von Histamin aus Mastzellen",
     ["die Bildung von Antikörpern in Plasmazellen", "die Teilung von Pollen", "die Atmung der Bronchien"]),
    ("Warum leitet ein Myelin-geschädigtes Axon (z. B. bei Multipler Sklerose) schlechter?", "Die saltatorische Erregungsleitung ist gestört.",
     ["Es bildet kein Acetylcholin mehr.", "Das Ruhepotenzial wird positiv.", "Die Natrium-Kalium-Pumpe arbeitet zu schnell."]),
    ("Ein Arzt klopft unterhalb der Kniescheibe, das Bein schnellt nach vorn. Welche Art Reflex ist das?", "ein monosynaptischer Eigenreflex",
     ["ein polysynaptischer Fremdreflex", "ein bedingter Reflex", "eine bewusste Handlung des Großhirns"]),
    ("Man zieht die Hand von einer heißen Herdplatte zurück. Welche Art Reflex ist das?", "ein polysynaptischer Fremdreflex",
     ["ein monosynaptischer Eigenreflex", "ein bedingter Reflex", "eine hormonelle Reaktion"]),
]


@mk("b_ablauf")
def b_ablauf(R, lv):
    k = R.choice(["ap", "hum", "hum", "erb", "erb", "erb", "szen", "szen"])
    if k in ("ap", "hum"):
        L = AP_PHASEN if k == "ap" else HUMORAL
        what = "beim Aktionspotenzial" if k == "ap" else "bei der humoralen Immunantwort"
        i = R.randrange(len(L) - 1)
        if R.random() < 0.5:
            w = [L[j] for j in range(len(L)) if j not in (i, i + 1)]
            return it("Was folgt %s direkt auf diesen Schritt: „%s“" % (what, L[i]), L[i + 1], R.sample(w, 3),
                      "Ablauf: " + " → ".join(x.rstrip(".") for x in L))
        i += 1
        w = [L[j] for j in range(len(L)) if j not in (i, i - 1)]
        return it("Was geht %s direkt diesem Schritt voraus: „%s“" % (what, L[i]), L[i - 1], R.sample(w, 3),
                  "Ablauf: " + " → ".join(x.rstrip(".") for x in L))
    if k == "erb":
        p1, p2 = R.choice(sorted(GEN)), R.choice(sorted(GEN))
        g1, g2 = R.choice(GEN[p1]), R.choice(GEN[p2])
        ks = _kinder(g1, g2)
        alle = ["A", "B", "AB", "0"]
        nein = [x for x in alle if x not in ks]
        sg = lambda g: g.replace("0", "0")
        if R.random() < 0.5 and len(nein) >= 1 and len(ks) >= 3:
            a = R.choice(nein)
            return it("Vater %s (Genotyp %s), Mutter %s (Genotyp %s). Welche Blutgruppe kann ein Kind dieser Eltern nicht haben?" % (p1, sg(g1), p2, sg(g2)), a, ks,
                      "Mögliche Kombinationen: %s → Kinder: %s. Nicht möglich: <b>%s</b>." % (", ".join(sorted({a_ + b_ for a_ in g1 for b_ in g2})), ", ".join(ks), a))
        if len(nein) < 3:
            return None
        a = R.choice(ks)
        return it("Vater %s (Genotyp %s), Mutter %s (Genotyp %s). Welche Blutgruppe kann ein Kind dieser Eltern haben?" % (p1, sg(g1), p2, sg(g2)), a, R.sample(nein, 3),
                  "Mögliche Kombinationen: %s → Kinder: %s." % (", ".join(sorted({a_ + b_ for a_ in g1 for b_ in g2})), ", ".join(ks)))
    s, a, w = R.choice(SZEN)
    return it(s, a, w, a + ".")


# ============================================================ weitere Deutsch
SAKT2 = {"Repräsentativ (Assertiv)": ["„Morgen ist Feiertag.“", "„Das Buch erschien 1774.“", "„Ich glaube, er hat recht.“"],
         "Direktiv": ["„Bitte setzt euch.“", "„Würden Sie das Fenster öffnen?“", "„Komm sofort her!“"],
         "Kommissiv": ["„Ich bringe dir das Buch morgen mit.“", "„Wir kümmern uns darum.“", "„Ich werde dich anrufen.“"],
         "Expressiv": ["„Willkommen in Weimar!“", "„Wie schön, dich zu sehen!“", "„Entschuldige bitte die Verspätung.“"],
         "Deklarativ": ["„Ich taufe dich auf den Namen Anna.“", "„Das Urteil lautet: schuldig.“", "„Hiermit kündige ich.“"]}
VIER2 = [
    ("Du, da vorne ist ein Parkplatz frei.", {"Sachinhalt": "Dort ist ein freier Parkplatz.", "Selbstkundgabe": "Ich möchte endlich parken.", "Beziehung": "Ohne mich findest du nichts.", "Appell": "Park dort!"}),
    ("Die Musik ist ziemlich laut.", {"Sachinhalt": "Die Lautstärke ist hoch.", "Selbstkundgabe": "Ich kann mich nicht konzentrieren.", "Beziehung": "Du nimmst keine Rücksicht.", "Appell": "Dreh leiser!"}),
    ("Im Kühlschrank ist keine Milch mehr.", {"Sachinhalt": "Die Milch ist alle.", "Selbstkundgabe": "Ich hätte gern Milch.", "Beziehung": "Du vergisst immer das Einkaufen.", "Appell": "Kauf Milch!"}),
    ("Der Termin war um acht.", {"Sachinhalt": "Der Termin begann um 8 Uhr.", "Selbstkundgabe": "Ich bin verärgert.", "Beziehung": "Du bist unzuverlässig.", "Appell": "Sei nächstes Mal pünktlich!"}),
]
ZEICHEN2 = [("ein Donnergrollen als Hinweis auf ein Gewitter", "Index"), ("rote Flecken als Zeichen für Masern", "Index"),
            ("eine Landkarte", "Ikon"), ("ein Emoji mit lachendem Gesicht", "Ikon"), ("das Paragrafenzeichen „§“", "Symbol"),
            ("ein Ehering als Zeichen der Ehe", "Symbol"), ("das grüne Kreuz einer Apotheke", "Symbol")]
KOMM_T = ["Nach Schulz von Thun kann der Empfänger eine Nachricht mit „vier Ohren“ hören.",
          "Missverständnisse entstehen oft, wenn Sender und Empfänger verschiedene Seiten einer Nachricht betonen.",
          "Mimik und Gestik gehören zur analogen Kommunikation.",
          "Ein Sprechakt kann indirekt sein: „Kannst du das Fenster schließen?“ ist meist eine Aufforderung.",
          "Nach Saussure ist die Verbindung von Lautbild und Bedeutung meist willkürlich (arbiträr).",
          "Im Organon-Modell steht die Ausdrucksfunktion für den Bezug zum Sender.",
          "Bei komplementärer Kommunikation ergänzen sich ungleiche Rollen.",
          "Metakommunikation ist Kommunikation über die Kommunikation."]
KOMM_F = ["Nach Schulz von Thun hat jede Nachricht nur eine Seite.",
          "Schweigen ist nach Watzlawick keine Kommunikation.",
          "Mimik und Gestik gehören zur digitalen Kommunikation.",
          "Eine Frage kann nie eine Aufforderung sein.",
          "Nach Saussure ähnelt jedes Wort immer dem Gegenstand, den es bezeichnet.",
          "Im Organon-Modell steht die Appellfunktion für den Bezug zum Gegenstand.",
          "Symmetrische Kommunikation bedeutet, dass ein Partner dem anderen untergeordnet ist.",
          "Metakommunikation bedeutet, absichtlich nichts zu sagen."]
ERW_T = ["Kinder verstehen meist mehr Wörter, als sie selbst sprechen.",
         "Übergeneralisierungen zeigen, dass Kinder Regeln selbst erschließen.",
         "Nach Chomsky reicht der sprachliche Input allein nicht aus, um Grammatik zu erklären (Argument der Reizarmut).",
         "Bezugspersonen passen ihre Sprache oft an das Kind an (kindgerichtete Sprache).",
         "Die Zweiwortphase beginnt meist im zweiten Lebensjahr.",
         "Auch gehörlose Kinder durchlaufen beim Erwerb der Gebärdensprache ähnliche Phasen."]
ERW_F = ["Kinder lernen Sprache ausschließlich durch Nachahmung.",
         "Übergeneralisierungen zeigen, dass ein Kind keine Regeln kennt.",
         "Chomsky meint, Sprache werde nur durch Belohnung gelernt.",
         "Kinder sprechen zuerst ganze Nebensätze und dann einzelne Wörter.",
         "Die Lallphase beginnt erst nach dem dritten Lebensjahr.",
         "Kinder verstehen immer genau so viele Wörter, wie sie selbst sprechen."]
LV2 = [("door", "Tür", "d → t"), ("day", "Tag", "d → t"), ("deep", "tief", "d → t"), ("drink", "trinken", "d → t"), ("open", "offen", "p → ff"),
       ("cat", "Katze", "t → tz"), ("hope", "hoffen", "p → ff"), ("let", "lassen", "t → ss")]
BSP_VAR2 = [("„Heute mache ich blau.“", "Umgangssprache"), ("„Der Angeklagte legte Revision ein.“", "Fachsprache"),
            ("„Isch schwör, das war so.“", "Ethnolekt"), ("„Gehma Kino?“", "Ethnolekt"), ("„Na, wie isset?“", "Dialekt"),
            ("„Das ist ja mega nice.“", "Jugendsprache"), ("„Gemäß § 3 der Satzung wird der Vorstand gewählt.“", "Fachsprache"),
            ("„Kannste mal kurz rüberkommen?“", "Umgangssprache"), ("„Gestern war ich beim Meeting, und danach haben wir gechillt.“", "Code-Switching")]


@mk("d_komm2")
def d_komm2(R, lv):
    k = R.choice(["akt", "vier", "zei", "kt", "et", "lv", "var"])
    if k == "akt":
        t = R.choice(sorted(SAKT2))
        b = R.choice(SAKT2[t])
        return it("Welche Klasse von Sprechakt (nach Searle) ist %s?" % b, t, R.sample([x for x in SAKT2 if x != t], 3), "%s ist <b>%s</b>." % (b, t))
    if k == "vier":
        n, d = R.choice(VIER2)
        e_, b = R.choice(sorted(d.items()))
        return it("Jemand sagt: „%s“ Der Empfänger hört: „%s“ Mit welchem Ohr (Schulz von Thun) hört er?" % (n, b), e_, [x for x in d if x != e_],
                  "„%s“ betrifft die Seite <b>%s</b>." % (b, e_))
    if k == "zei":
        s, t = R.choice(ZEICHEN2)
        return it("Um welchen Zeichentyp (nach Peirce) handelt es sich bei %s?" % s, t, [x for x in ZE if x != t] + ["Signifikant"], "%s: <b>%s</b> – es %s." % (s, t, ZE[t]))
    if k == "kt":
        return statement(R, "Kommunikationsmodelle", KOMM_T, KOMM_F)
    if k == "et":
        return statement(R, "den Spracherwerb", ERW_T, ERW_F)
    if k == "lv":
        en, de, wd = R.choice(LV2 + LV)
        w = _w(R, [x[1] for x in LV2 + LV], de)
        return w and it("Englisch „%s“ entspricht nach der zweiten Lautverschiebung (%s) welchem deutschen Wort?" % (en, wd), de, w, "%s → <b>%s</b>." % (en, de))
    s, a = R.choice(BSP_VAR2)
    return it("Ordne die Äußerung %s einer Sprachvarietät zu." % s, a,
              R.sample([v for v in ["Dialekt", "Ethnolekt", "Jugendsprache", "Fachsprache", "Umgangssprache", "Code-Switching"] if v != a], 3),
              "%s → <b>%s</b>." % (s, a))
