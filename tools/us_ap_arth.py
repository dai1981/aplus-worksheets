# -*- coding: utf-8 -*-
"""Makers for AP Art History practice (us_ap.py), built from us_ap_arth_data.W and TERMS."""
from us_ap_own import item, body
import us_ap_psych as P
import us_ap_arth_data as D

UNITS = {1: (1, 2), 2: (3,), 3: (4,), 4: (5, 6), 5: (7, 8), 6: (9, 10)}
AREA_NAME = {a: n for a, n in D.AREAS.items()}


def works(u):
    return [w for w in D.W if w[0] in UNITS[u]]


def gap(a, b):
    lo = min(a, b)
    need = 25 if lo >= 1850 else 60 if lo >= 1400 else 150 if lo >= 0 else 400
    return abs(a - b) >= need


def century(y):
    if y < 0:
        c = (-y - 1) // 100 + 1
        if c > 20:
            return "%s millennium BCE" % ["first", "second", "third", "fourth", "fifth", "sixth", "seventh"][min(6, (-y - 1) // 1000)] if -y < 8000 else "before 8000 BCE"
        return "%s century BCE" % ordinal(c)
    c = (y - 1) // 100 + 1 if y > 0 else 1
    return "%s century CE" % ordinal(c)


def ordinal(n):
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def ttl(w):
    return "<i>%s</i>" % w[1]


def pick(R, ws, n, ok, near=None):
    c = [x for x in ws if ok(x)]
    R.shuffle(c)
    if near is not None:
        c.sort(key=lambda x: abs(len(x[1]) - len(near)))
        c = c[:max(n + 4, 7)]
        R.shuffle(c)
    out, seen = [], set()
    for x in c:
        if x[1] not in seen:
            seen.add(x[1])
            out.append(x)
        if len(out) == n:
            break
    return out


def named(w):
    m = w[2].lower()
    return not any(k in m for k in ("unknown", "culture", "peoples", "people", "builders", "artists", "egypt", "greece", "rome", "dynasty",
                                    "period", "kingdom", "maya", "inka", "mexica", "etruscan", "sumerian", "persian", "babylonian",
                                    "christians", "monks", "illuminators", "embroiderers", "franks", "islanders", "puebloans", "scribes",
                                    "nabataeans", "potter", "shona", "edo", "asante", "kuba", "kongo", "chokwe", "baule", "mende", "igbo",
                                    "luba", "bamileke", "fang", "lapita", "paleolithic", "neolithic", "workshop", "circle of", "attributed",
                                    "based on", "rededicated", "bureau", "umayyad", "nasrid", "qin", "han", "silla", "sailendra", "khmer",
                                    "chandella", "chola", "ming", "yuan", "imperial", "saudeleur"))


def maker_maker(u):
    ws = works(u)

    def mk(R, lv):
        w = R.choice(ws)
        k = R.randrange(10)
        if k == 0:
            o = pick(R, ws, 3, lambda x: x[2] != w[2])
            q = ("Who created %s?" if named(w) else "Which artist or culture produced %s?") % ttl(w)
            return item(q, w[2], [x[2] for x in o], "%s is by %s (%s)." % (w[1], w[2], w[3]))
        if k == 1 and named(w):
            o = pick(R, ws, 3, lambda x: x[2] != w[2], w[1])
            return item("Which work is by %s?" % w[2], w[1], [x[1] for x in o], "%s made %s (%s)." % (w[2], w[1], w[3]))
        if k == 2:
            o = pick(R, ws, 3, lambda x: gap(x[4], w[4]) and x[3] != w[3])
            return item("When was %s made?" % ttl(w), w[3], [x[3] for x in o], "%s dates to %s." % (w[1], w[3]))
        if k == 3:
            o = pick(R, ws, 3, lambda x: gap(x[4], w[4]), w[1])
            return item("Which work dates to %s?" % w[3], w[1], [x[1] for x in o], "%s dates to %s." % (w[1], w[3]))
        if k == 4:
            o = pick(R, ws, 3, lambda x: not (set(x[5].replace(",", "").split()) & set(w[5].replace(",", "").split()) - {"and", "with", "on", "of", "a"}))
            return item("What is the medium of %s?" % ttl(w), w[5], [x[5] for x in o], "%s: %s." % (w[1], w[5]))
        if k == 5:
            o = pick(R, ws, 3, lambda x: not (set(x[5].replace(",", "").split()) & set(w[5].replace(",", "").split()) - {"and", "with", "on", "of", "a"}), w[1])
            return item("Which work is made of %s?" % w[5], w[1], [x[1] for x in o], "%s is %s." % (w[1], w[5]))
        if k == 6:
            o = pick(R, ws, 3, lambda x: x[6] != w[6])
            return item("Where does %s come from (or where is it)?" % ttl(w), w[6], [x[6] for x in o], "%s: %s." % (w[1], w[6]))
        if k == 7:
            o = pick(R, ws, 3, lambda x: x[6] != w[6], w[1])
            return item("Which work comes from %s?" % w[6], w[1], [x[1] for x in o], "%s comes from %s." % (w[1], w[6]))
        if k == 8:
            o = pick(R, ws, 3, lambda x: x[7] != w[7], w[1])
            return item("Which work %s?" % w[7], w[1], [x[1] for x in o], "%s %s." % (w[1], w[7]))
        c = century(w[4])
        o = sorted({century(x[4]) for x in ws if gap(x[4], w[4]) and century(x[4]) != c})
        R.shuffle(o)
        return item("In which period was %s begun or made?" % ttl(w), c, o, "%s dates to %s." % (w[1], w[3]))
    return mk


def statement_maker(u):
    ws = works(u)

    def mk(R, lv):
        w = R.choice(ws)
        o = pick(R, ws, 3, lambda x: x[7] != w[7])
        if R.random() < 0.5:
            return item("Which statement about %s is accurate?" % ttl(w), "It %s." % w[7], ["It %s." % x[7] for x in o],
                        "%s %s." % (w[1], w[7]))
        F = [(3, "It dates to %s."), (5, "Its medium is %s."), (6, "It comes from %s.")]
        fi, ft = R.choice(F)
        alt = pick(R, ws, 1, lambda x: x[fi] != w[fi] and (fi != 3 or gap(x[4], w[4])) and (fi != 5 or not (set(x[5].replace(",", "").split()) & set(w[5].replace(",", "").split()) - {"and", "with", "on", "of", "a"})) and (fi != 6 or x[6].split(",")[-1].strip() != w[6].split(",")[-1].strip()))
        if not alt:
            return None
        tr = ["It %s." % w[7]] + [t % w[j] for j, t in F if j != fi]
        return item("Which statement about %s is NOT accurate?" % ttl(w), ft % alt[0][fi], tr,
                    "%s: %s, %s, from %s. That statement fits %s instead." % (w[1], w[3], w[5], w[6], alt[0][1]))
    return mk


def chrono_maker(u, after=True):
    ws = works(u)

    def mk(R, lv):
        w = R.choice(ws)
        later = [x for x in ws if gap(x[4], w[4]) and (x[4] > w[4]) == after]
        earlier = [x for x in ws if gap(x[4], w[4]) and (x[4] > w[4]) != after]
        if not later or len(earlier) < 3:
            return None
        a = R.choice(later)
        o = pick(R, earlier, 3, lambda x: True, a[1])
        return item("Which work was made %s %s (%s)?" % ("after" if after else "before", ttl(w), w[3]), a[1], [x[1] for x in o],
                    "%s dates to %s; %s to %s." % (a[1], a[3], w[1], w[3]))
    return mk


def earliest_maker(u):
    ws = works(u)

    def mk(R, lv):
        s = pick(R, ws, 4, lambda x: True)
        s.sort(key=lambda x: x[4])
        if not all(gap(s[i][4], s[i + 1][4]) for i in range(3)):
            return None
        first = R.random() < 0.5
        a = s[0] if first else s[-1]
        lst = sorted(s, key=lambda x: x[1])
        q = "Which of these works is the %s: %s?" % ("oldest" if first else "most recent", ", ".join(ttl(x) for x in lst))
        return item(q, a[1], [x[1] for x in s if x != a], "In order: %s." % "; ".join("%s (%s)" % (x[1], x[3]) for x in s))
    return mk


def area_maker(u):
    ws = works(u)

    def mk(R, lv):
        w = R.choice(ws)
        a = D.AREAS[w[0]]
        o = [D.AREAS[x] for x in D.AREAS if x != w[0]]
        R.shuffle(o)
        return item("Which content area does %s belong to?" % ttl(w), a, o, "%s (%s, %s) belongs to %s." % (w[1], w[6], w[3], a))
    return mk


GN = {"tec": "art-historical vocabulary"}
MAKERS = {}
for _u in UNITS:
    MAKERS["ah_work%d" % _u] = maker_maker(_u)
    MAKERS["ah_stmt%d" % _u] = statement_maker(_u)
    MAKERS["ah_after%d" % _u] = chrono_maker(_u, True)
    MAKERS["ah_before%d" % _u] = chrono_maker(_u, False)
    MAKERS["ah_order%d" % _u] = earliest_maker(_u)
    MAKERS["ah_area%d" % _u] = area_maker(_u)
    MAKERS["ah_terms%d" % _u] = P.term_maker(_u, [r for a in UNITS[_u] for r in D.TERMS[a]] if len(UNITS[_u]) == 1 or D.TERMS[UNITS[_u][0]] is not D.TERMS[UNITS[_u][1]]
                                             else D.TERMS[UNITS[_u][0]], lambda g: GN[g], {})


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "ah1": (body(["Prehistoric works were made for ritual, burial and survival; dates are approximate and often span thousands of years.",
                  "Ancient Near Eastern and Egyptian art uses <b>registers</b>, <b>hierarchical scale</b> and composite views to show order and power.",
                  "Greek art moves from Archaic stiffness to Classical <b>contrapposto</b> and Hellenistic drama; Rome adds verism, concrete and public works."],
                 [("Which work shows a king wearing the crowns of Upper and Lower Egypt?", ["Predynastic Egypt", "Unification imagery"], "Palette of King Narmer")],
                 ["Mixing up the Archaic smile of a kouros with Classical contrapposto.", "Thinking the Doryphoros we see is Greek bronze; it is a Roman marble copy.",
                  "Placing Etruscan works in Greece instead of Italy."]),
            _f(("How should I learn dates for ancient works?", "Learn the order and the broad period (Old Kingdom, Archaic, Hellenistic, Imperial Rome) rather than exact years."),
               ("What is the difference between Greek and Roman portraits?", "Greek sculpture idealizes; Republican Roman portraits use verism, showing age and wrinkles as signs of wisdom."))),
    "ah2": (body(["Early Christian and Byzantine art turns from naturalism toward symbolic, otherworldly images: mosaics, icons and domes.",
                  "Medieval Europe builds Romanesque pilgrimage churches and Gothic cathedrals with rib vaults, flying buttresses and stained glass.",
                  "The Renaissance revives antiquity with linear perspective; the Baroque adds drama, and colonial Americas mix European and Indigenous traditions."],
                 [("Which painting uses tenebrism as Christ points to a tax collector?", ["Baroque Rome", "Strong light from one side"], "Calling of Saint Matthew")],
                 ["Calling every pointed arch Romanesque; pointed arches and rib vaults are Gothic.", "Confusing Northern Renaissance oil painting with Italian fresco.",
                  "Forgetting colonial works such as casta paintings and the Codex Mendoza."]),
            _f(("What is the difference between Mannerism and the High Renaissance?", "High Renaissance art is balanced and harmonious; Mannerism stretches figures and uses odd colors and crowded space."),
               ("Why are casta paintings important?", "They show how colonial Spanish America classified people by mixed ancestry."))),
    "ah3": (body(["From 1750 to 1980, styles change quickly: Rococo, Neoclassicism, Romanticism, Realism, Impressionism, Post-Impressionism and the modernisms.",
                  "New media such as photography, lithography and readymades challenge what art can be.",
                  "Architecture moves from Neoclassical and Gothic Revival to steel-frame skyscrapers, International Style and Postmodernism."],
                 [("Which painting shows five women with mask-like faces and fractured bodies?", ["1907", "Early Cubism"], "Les Demoiselles d’Avignon")],
                 ["Mixing up the two works called The Kiss (Klimt’s painting and Brancusi’s sculpture).", "Calling Courbet an Impressionist; he is a Realist.",
                  "Thinking Duchamp’s Fountain was handmade; it is a readymade."]),
            _f(("How can I tell Impressionism from Post-Impressionism?", "Impressionists record light and moments; Post-Impressionists such as Cézanne and Van Gogh stress structure or emotion."),
               ("Why is photography important in this period?", "It changed how artists saw motion and reality and became an art form itself, from Daguerre to Stieglitz."))),
    "ah4": (body(["Indigenous American works serve ritual, power and identity: Inka masonry, Mexica temples, Puebloan pottery and Northwest Coast masks.",
                  "African art is often made for use in performance, healing, leadership and memory, not for display alone.",
                  "Learn the culture, the material and the function of each work, and how it was used in its community."],
                 [("Which Kongo object is studded with nails to seal oaths?", ["Central Africa", "Spiritual power"], "Power figure (Nkisi n’kondi)")],
                 ["Treating African masks as static sculpture; most were danced in masquerade.", "Mixing up Inka (Andes) and Mexica (central Mexico).",
                  "Forgetting that many works were made of perishable materials such as feathers and fiber."]),
            _f(("Why do dates for African works span centuries?", "Many objects were collected without records, so their dates are estimated from style and history."),
               ("What is ashlar masonry?", "Stones cut to fit tightly without mortar, as in Inka walls in Cusco and Machu Picchu."))),
    "ah5": (body(["West and Central Asian works include sacred sites (the Kaaba, Dome of the Rock), mosques with iwans and illustrated books.",
                  "South, East and Southeast Asian art reflects Buddhism, Hinduism, Confucian court life and Daoist landscape ideals.",
                  "Notice materials and formats: handscrolls, hanging scrolls, porcelain, woodblock prints and monumental temples."],
                 [("Which shrine is an octagon over a sacred rock in Jerusalem?", ["Umayyad", "691–692 CE"], "Dome of the Rock")],
                 ["Confusing stupas (Buddhist) with Hindu temple towers (shikharas).", "Mixing up Chinese, Korean and Japanese works.",
                  "Forgetting that the Bamiyan Buddhas were destroyed in 2001."]),
            _f(("What is an iwan?", "A vaulted hall open on one side to a courtyard; the Great Mosque of Isfahan has four."),
               ("Why is Fan Kuan’s painting important?", "It is a model of the Northern Song monumental landscape, with a towering mountain and tiny travelers."))),
    "ah6": (body(["Pacific arts express status, genealogy and spiritual power (mana) through feathers, tapa, wood and performance.",
                  "Global contemporary art since about 1980 uses installation, video, performance and appropriation to address identity and globalization.",
                  "Many works are ephemeral or site-specific, so their meaning depends on place, time and audience."],
                 [("Which work is a hanging cloth of flattened bottle caps?", ["2003", "Ghana-based artist"], "Old Man’s Cloth")],
                 ["Treating Pacific objects as decorative rather than sacred or political.", "Mixing up artists of global contemporary works.",
                  "Ignoring the place for site-specific works such as Shibboleth or The Gates."]),
            _f(("What is tapa?", "Cloth made from beaten bark, decorated by painting or stamping, as in hiapo from Niue."),
               ("What makes art global contemporary?", "It is made roughly since 1980, crosses borders and media, and often addresses identity, history and globalization."))),
}
