# -*- coding: utf-8 -*-
"""Makers for AP U.S. History (us_ap.py): terms, chronology, causation, people, primary-source excerpts and periodization,
from us_ap_ush_data1–3 (CED periods 1–9)."""
from us_ap_own import item
import us_ap_psych as P
import us_ap_ush_data1 as D1
import us_ap_ush_data2 as D2
import us_ap_ush_data3 as D3

T = {1: D1.T1, 2: D1.T2, 3: D1.T3, 4: D2.T4, 5: D2.T5, 6: D2.T6, 7: D3.T7, 8: D3.T8, 9: D3.T9}
E = {1: D1.E1, 2: D1.E2, 3: D1.E3, 4: D2.E4, 5: D2.E5, 6: D2.E6, 7: D3.E7, 8: D3.E8, 9: D3.E9}
C = {1: D1.C1, 2: D1.C2, 3: D1.C3, 4: D2.C4, 5: D2.C5, 6: D2.C6, 7: D3.C7, 8: D3.C8, 9: D3.C9}
PP = {1: D1.P1, 2: D1.P2, 3: D1.P3, 4: D2.P4, 5: D2.P5, 6: D2.P6, 7: D3.P7, 8: D3.P8, 9: D3.P9}
Q = D1.Q + D2.Q + D3.Q
WHOSE = "U.S."
SPAN = {1: (1491, 1607), 2: (1607, 1754), 3: (1754, 1800), 4: (1800, 1848), 5: (1844, 1877), 6: (1865, 1898),
        7: (1890, 1945), 8: (1945, 1980), 9: (1980, 2030)}


def label(p):
    a, b = SPAN[p]
    return "%d–%s" % (a, "present" if p == 9 else str(b))


GN = {"nat": "Native American societies before contact", "exp": "European exploration", "col": "Spanish colonization and the Columbian Exchange",
      "reg": "the English colonies", "lab": "colonial labor and slavery", "rel": "colonial religion and ideas", "pol": "politics",
      "nat2": "colonial relations with Native Americans", "fiw": "imperial conflict and British policy", "rev": "the American Revolution",
      "gov": "creating the Constitution", "early": "the early republic", "econ": "economic change", "ref": "reform movements",
      "west": "westward expansion and Native Americans", "sl": "slavery and the South", "sec": "the sectional crisis", "war": "the Civil War",
      "rec": "Reconstruction", "ind": "industry and big business", "imm": "immigration and cities", "south": "the New South",
      "prog": "the Progressive Era", "imp": "imperialism and World War I", "20s": "the 1920s", "dep": "the Depression and the New Deal",
      "ww2": "World War II", "cw": "the Cold War", "cr": "civil rights movements", "soc": "postwar society", "viet": "Vietnam and the 1970s",
      "rea": "the conservative resurgence", "end": "foreign policy after the Cold War"}
GN9 = dict(GN, econ="the economy and technology since 1980", soc="American society since 1980", pol="Gilded Age politics and Populism")
REL = {"exp": ("col",), "col": ("exp", "nat"), "nat": ("col",), "reg": ("rel", "pol", "lab"), "rel": ("reg",), "pol": ("reg", "rel"),
       "lab": ("reg",), "nat2": ("reg",), "fiw": ("rev",), "rev": ("fiw", "gov"), "gov": ("rev", "early"), "early": ("gov",),
       "econ": ("pol", "sl"), "ref": ("sl",), "west": ("pol",), "sl": ("econ", "ref"), "sec": ("exp", "war"), "war": ("sec", "rec"), "rec": ("war",),
       "ind": ("lab", "pol"), "imm": ("lab", "south"), "south": ("pol",), "prog": ("imp", "20s"), "imp": ("prog", "ww2"), "20s": ("prog",),
       "dep": ("ww2",), "ww2": ("dep", "imp"), "cw": ("viet",), "cr": ("soc",), "soc": ("cr",), "viet": ("cw", "soc"),
       "rea": ("econ", "soc"), "end": (), }
REL6 = dict(REL, pol=("ind", "south", "lab"), lab=("ind", "imm"), west=())


def cap(s):
    return s[0].upper() + s[1:]


def _near(cands, y, R, k=3, ans=None):
    cands = sorted(cands, key=lambda c: (abs(c[1] - y), R.random()))
    out = []
    for c in cands:
        if c[0] not in [o[0] for o in out]:
            out.append(c)
        if len(out) >= (k + 4 if ans else k):
            break
    if ans:
        n = len(ans.split())
        out.sort(key=lambda c: (abs(len(c[0].split()) - n), R.random()))
    return out[:k]


def events_maker(p):
    ev = E[p]

    def mk(R, lv):
        i = R.randrange(len(ev))
        e, y = ev[i]
        k = R.randrange(6)
        if k in (0, 1):
            before = k == 0
            good = [x for x in ev if (x[1] < y - 1 if before else x[1] > y + 1)]
            bad = [x for x in ev if (x[1] > y if before else x[1] < y) and x[0] != e]
            if not good or len(bad) < 3:
                return None
            a = R.choice(good)
            w = _near(bad, y, R, ans=a[0])
            q = "Event: %s. Which of these took place %s this event?" % (cap(e), "before" if before else "after")
            return item(q, cap(a[0]), [cap(x[0]) for x in w],
                        "%s (%d) came %s %s (%d)." % (cap(a[0]), a[1], "before" if before else "after", e, y))
        if k == 2:
            d = y // 10 * 10
            ws = [d + s for s in (-20, -10, 10, 20)]
            R.shuffle(ws)
            return item("In which decade did this happen: %s?" % e, "The %ds" % d, ["The %ds" % x for x in ws[:3]],
                        "%s happened in %d." % (cap(e), y))
        if k == 3:
            srt = sorted(ev, key=lambda x: x[1])
            lo = [x for x in srt if x[1] < y - 1]
            hi = [x for x in srt if x[1] > y + 1]
            if not lo or not hi:
                return None
            a, b = R.choice(lo[-6:]), R.choice(hi[:6])
            out = [x for x in ev if (x[1] < a[1] or x[1] > b[1]) and x[0] not in (a[0], b[0])]
            if len(out) < 3:
                return None
            w = _near(out, y, R, ans=e)
            return item("Event A: %s. Event B: %s. Which of these took place after Event A and before Event B?" % (cap(a[0]), cap(b[0])), cap(e), [cap(x[0]) for x in w],
                        "%s took place in %d." % (cap(e), y))
        if k == 4:
            for _ in range(20):
                four = R.sample(ev, 4)
                ys = sorted(x[1] for x in four)
                ln = [len(x[0].split()) for x in four]
                if len(set(ys)) == 4 and min(b - a for a, b in zip(ys, ys[1:])) >= (1 if lv > .6 else 3) and max(ln) <= 1.4 * min(ln) + 1:
                    break
            else:
                return None
            k2 = R.randrange(3)
            if k2 == 2:
                a = sorted(four, key=lambda x: x[1])[1]
                q = "Put these events in time order. Which one comes second?"
            else:
                a = (min if k2 == 0 else max)(four, key=lambda x: x[1])
                q = "Which of these happened %s?" % ("first" if k2 == 0 else "last")
            return item(q, cap(a[0]), [cap(x[0]) for x in four if x is not a],
                        "; ".join("%s (%d)" % (cap(x[0]), x[1]) for x in sorted(four, key=lambda x: x[1])) + ".")
        # same decade
        d = y // 10
        same = [x for x in ev if x[1] // 10 == d and x[0] != e]
        diff = [x for x in ev if abs(x[1] - y) >= 4 and x[1] // 10 != d]
        if not same or len(diff) < 3:
            return None
        a = R.choice(same)
        w = _near(diff, y, R, ans=a[0])
        return item("Event: %s. Which of these took place in the same decade?" % cap(e), cap(a[0]), [cap(x[0]) for x in w],
                    "Both happened in the %d0s: %s (%d) and %s (%d)." % (d, e, y, a[0], a[1]))
    return mk


ALL_E = [(e, y, p) for p in E for e, y in E[p]]


def period_maker(p):
    def mk(R, lv):
        e, y = R.choice(E[p])
        bad = [q for q in SPAN if not (SPAN[q][0] <= y <= SPAN[q][1])]
        bad.sort(key=lambda q: (abs(q - p), R.random()))
        bl = []
        for q in bad:
            if label(q) not in bl and label(q) != label(p):
                bl.append(label(q))
        if p not in [q for q in SPAN if SPAN[q][0] <= y <= SPAN[q][1]] or len(bl) < 3:
            return None
        return item("In which period of %s history did this take place: %s?" % (WHOSE, e), label(p), bl[:3],
                    "%s took place in %d, during the period %s." % (cap(e), y, label(p)))
    return mk


ALL_C = [(c, ef, a, b) for p in C for c, ef, a, b in C[p]]


def cause_maker(p):
    rows = C[p]

    def mk(R, lv):
        c, ef, a, b = R.choice(rows)
        k = R.randrange(4)
        if k in (0, 1):
            bad = [(x[1], x[3]) for x in ALL_C if x[3] < a and x[1] != ef]
            if len(bad) < 3:
                return None
            w = _near(bad, a, R, ans=ef)
            q = ("Which of these was a direct result of %s?" if k == 0 else "Historians would most likely describe which development as a consequence of %s?") % c
            return item(q, cap(ef), [cap(x[0]) for x in w], "%s (%d) led to %s." % (cap(c), a, ef))
        bad = [(x[0], x[2]) for x in ALL_C if x[2] > b and x[0] != c]
        if len(bad) < 3:
            return None
        w = _near(bad, b, R, ans=c)
        q = ("Which of these most directly contributed to %s?" if k == 2 else "Which development best explains the cause of %s?") % ef
        return item(q, cap(c), [cap(x[0]) for x in w], "%s led to %s (%d)." % (cap(c), ef, b))
    return mk


def people_maker(p):
    rows = PP[p]

    def mk(R, lv):
        i = R.randrange(len(rows))
        n, w = rows[i]
        oth = [r for j, r in enumerate(rows) if j != i and r[0] != n]
        R.shuffle(oth)
        oth = oth[:8]
        k = R.randrange(3)
        if k == 1:
            nw = len(w.split())
            oth.sort(key=lambda r: abs(len(r[1].split()) - nw))
        if k == 0:
            return item("Which person is best known for %s?" % w, n, [r[0] for r in oth], "%s is known for %s." % (n, w))
        if k == 1:
            return item("%s is best known for" % n, w, [r[1] for r in oth], "%s is known for %s." % (n, w))
        return item("Which person is remembered for %s?" % w, n, [r[0] for r in oth], "%s is known for %s." % (n, w))
    return mk


def quotes_maker(p):
    rows = [q for q in Q if q[3] == p] or Q

    def mk(R, lv):
        ex, src, idea, _ = R.choice(rows)
        oth = [q for q in Q if q[1] != src]
        oth.sort(key=lambda q: (abs(q[3] - p), R.random()))
        k = R.randrange(3)
        if k == 0:
            return item("This excerpt comes from which source? " + ex, cap(src), [cap(q[1]) for q in oth[:3]],
                        "The words come from %s, which argues that %s." % (src, idea))
        if k == 1:
            ideas = []
            for q in oth:
                if q[2] not in ideas:
                    ideas.append(q[2])
            return item("Which idea does this excerpt from %s express? " % src + ex, cap(idea), [cap(x) for x in ideas[:3]],
                        "%s argues here that %s." % (cap(src), idea))
        import re
        y = int(re.search(r"\((\d{4})\)", src).group(1))
        bad = [q for q in SPAN if not (SPAN[q][0] <= y <= SPAN[q][1])]
        bad.sort(key=lambda q: (abs(q - p), R.random()))
        good = [q for q in SPAN if SPAN[q][0] <= y <= SPAN[q][1]]
        bl = []
        for q in bad:
            if label(q) not in bl and label(q) != label(good[0]):
                bl.append(label(q))
        if len(bl) < 3:
            return None
        return item("This excerpt was written during which period of %s history? " % WHOSE + ex, label(good[0]), bl[:3],
                    "It comes from %s." % src)
    return mk


MAKERS = {}
for _p in range(1, 10):
    MAKERS["ush_terms%d" % _p] = P.term_maker(_p, T[_p], (lambda g, _p=_p: (GN9 if _p == 9 else GN)[g] if not (_p == 6 and g == "pol") else GN9["pol"]),
                                              REL6 if _p == 6 else REL)
    MAKERS["ush_events%d" % _p] = events_maker(_p)
    MAKERS["ush_period%d" % _p] = period_maker(_p)
    MAKERS["ush_cause%d" % _p] = cause_maker(_p)
    MAKERS["ush_people%d" % _p] = people_maker(_p)
    MAKERS["ush_quotes%d" % _p] = quotes_maker(_p)


def _body(think, ex, mist):
    from us_ap_own import body
    return body(think, ex, mist)


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "u1": (_body(["Before 1492, Native societies differed by environment: <b>maize farming</b> supported towns in the Southwest and Mississippi Valley, while hunting, gathering and fishing shaped life on the Plains, the Great Basin and the Northwest Coast.",
                  "European exploration grew from new ships and tools and the search for wealth, converts and glory. The <b>Columbian Exchange</b> moved crops, animals and diseases between hemispheres.",
                  "Spain built an empire on Native and then African labor through the <b>encomienda</b> and a ranked <b>casta system</b>, and debated how Native people should be treated."],
                 [("Smallpox kills most of a Native town’s people before Spanish soldiers arrive. What does this show?", ["Native people had no immunity to European diseases", "Disease spread ahead of settlement"], "The Columbian Exchange")],
                 ["Treating all Native societies as alike; they differed by region and environment.",
                  "Thinking the encomienda was land ownership; it was the right to Native labor and tribute.",
                  "Forgetting that the Columbian Exchange also carried American crops such as maize and potatoes to Europe and Africa."]),
           _f(("What does Period 1 (1491–1607) cover?", "Native American societies before contact, European exploration, the Columbian Exchange and Spanish colonization."),
              ("Why did the Spanish turn to enslaved Africans?", "Disease and overwork killed huge numbers of Native laborers, and reformers such as Las Casas criticized Native slavery."))),
    "u2": (_body(["English colonies differed by region: tobacco and indentured servants in the <b>Chesapeake</b>, Puritan towns in <b>New England</b>, diverse grain farms in the <b>middle colonies</b> and rice plantations in the <b>southern colonies</b>.",
                  "After Bacon’s Rebellion, planters turned to <b>chattel slavery</b>, and the Atlantic slave trade grew. Slave codes made slavery hereditary and race-based.",
                  "Britain regulated trade through <b>mercantilism</b> and the Navigation Acts but often practiced <b>salutary neglect</b>. The Great Awakening and the Enlightenment shaped colonial ideas."],
                 [("A Virginia planter gets fifty acres for each servant he brings to the colony. What policy is this?", ["Land was granted per person transported", "It drew indentured servants"], "The headright system")],
                 ["Mixing up the Puritans (purify the Church of England) and the Quakers (inner light, toleration and pacifism).",
                  "Thinking slavery existed only in the South; it was legal in every colony.",
                  "Confusing salutary neglect (loose enforcement) with the Navigation Acts themselves."]),
           _f(("What does Period 2 (1607–1754) cover?", "The founding of the English colonies, regional economies, colonial labor and slavery, relations with Native Americans, religion and British imperial policy."),
              ("Why did colonists develop self-government?", "Distance and salutary neglect let elected assemblies such as the House of Burgesses make many decisions."))),
    "u3": (_body(["Britain’s victory in the <b>French and Indian War</b> left a large debt. New taxes such as the Stamp Act and Townshend Acts, and the Proclamation of 1763, angered colonists.",
                  "Colonists argued for <b>no taxation without representation</b>, organized boycotts and finally declared independence in 1776, winning with French help.",
                  "The weak <b>Articles of Confederation</b> gave way to the Constitution of 1787. Debates over Hamilton’s plans and the French Revolution created the first political parties."],
                 [("Massachusetts farmers close courts to stop foreclosures, and Congress cannot raise troops. What does this event show?", ["It is Shays’ Rebellion", "The national government was weak"], "The weakness of the Articles of Confederation")],
                 ["Saying the Proclamation of 1763 was a tax; it banned settlement west of the Appalachians.",
                  "Confusing the Treaty of Paris of 1763 (end of the French and Indian War) with that of 1783 (independence).",
                  "Thinking the Federalist Party and the Federalists who backed ratification had the same opponents in every debate."]),
           _f(("What does Period 3 (1754–1800) cover?", "The French and Indian War, British imperial policy, the Revolution, the Articles of Confederation, the Constitution and the early republic."),
              ("Why did France help the Americans?", "After the American victory at Saratoga in 1777, France saw a chance to weaken its rival Britain and signed an alliance in 1778."))),
    "u4": (_body(["Jefferson’s election, the <b>Louisiana Purchase</b> and the War of 1812 shaped the early republic. John Marshall’s Supreme Court strengthened federal power.",
                  "The <b>market revolution</b> — canals, steamboats, factories and the cotton gin — tied regions together, with free labor in the North and slavery spreading in the South.",
                  "The <b>Second Great Awakening</b> fueled reforms such as temperance, abolition and women’s rights. Jacksonian democracy expanded white male suffrage while forcing Native nations west."],
                 [("Congress admits Maine as free and Missouri as slave and draws a line at 36°30′. What is this?", ["Balance of free and slave states", "A line across the Louisiana Purchase"], "The Missouri Compromise")],
                 ["Saying the Monroe Doctrine was backed by a strong navy in 1823; Britain’s navy did more to enforce it.",
                  "Confusing Worcester v. Georgia (Cherokee sovereignty) with Gibbons v. Ogden (interstate commerce).",
                  "Thinking Jacksonian democracy expanded voting for women or Black men; it mainly helped white men."]),
           _f(("What does Period 4 (1800–1848) cover?", "Jeffersonian and Jacksonian politics, the market revolution, reform movements, westward expansion and Native removal, and the growth of slavery."),
              ("How did the cotton gin affect slavery?", "It made short-staple cotton profitable, so slavery spread into the Deep South and the domestic slave trade grew."))),
    "u5": (_body(["<b>Manifest Destiny</b> drove the annexation of Texas, the Oregon Treaty and the Mexican–American War, which raised the question of slavery in new lands.",
                  "Compromises failed: the Compromise of 1850, the <b>Kansas–Nebraska Act</b>, Bleeding Kansas and the Dred Scott decision deepened the split, and Lincoln’s election led to secession.",
                  "The Union won the Civil War and ended slavery. <b>Reconstruction</b> amendments promised citizenship and voting rights, but white Southern resistance and the Compromise of 1877 ended federal protection."],
                 [("A law lets settlers vote on slavery north of 36°30′. What did it overturn?", ["It is the Kansas–Nebraska Act", "It used popular sovereignty"], "The Missouri Compromise line")],
                 ["Thinking the Emancipation Proclamation freed enslaved people in the border states; it applied only to areas in rebellion.",
                  "Mixing up the Thirteenth (abolition), Fourteenth (citizenship and equal protection) and Fifteenth (voting and race) Amendments.",
                  "Saying sharecropping gave freedpeople land; they worked others’ land for a share of the crop."]),
           _f(("What does Period 5 (1844–1877) cover?", "Manifest Destiny and the Mexican–American War, the sectional crisis, the Civil War and Reconstruction."),
              ("Why did Reconstruction end?", "Northern interest faded, white Southern violence grew, and the Compromise of 1877 withdrew the last federal troops."))),
    "u6": (_body(["Railroads, steel and oil created a national economy and huge corporations that used <b>vertical and horizontal integration</b> and trusts.",
                  "Workers formed unions such as the Knights of Labor and the AFL, but strikes like Homestead and Pullman were often crushed. New immigrants crowded into cities run by political machines.",
                  "In the West, settlement and the destruction of the bison broke Native resistance, and the <b>Dawes Act</b> pushed assimilation. Farmers formed the Grange and the Populist Party, while the New South built Jim Crow."],
                 [("A steel company buys iron mines, coal fields and railroads. What strategy is this?", ["It controls every stage of production", "Not buying rival steelmakers"], "Vertical integration")],
                 ["Mixing up vertical integration (every stage) and horizontal integration (buying competitors).",
                  "Thinking the Sherman Antitrust Act quickly broke up trusts; courts used it weakly and even against unions at first.",
                  "Confusing the Knights of Labor (open to all) with the AFL (skilled craft unions)."]),
           _f(("What does Period 6 (1865–1898) cover?", "Industrialization and big business, labor, immigration and cities, the West and Native Americans, Gilded Age politics, Populism and the New South."),
              ("What did the Populists want?", "Free silver, a graduated income tax, government ownership of railroads and the direct election of senators."))),
    "u7": (_body(["<b>Progressives</b> used government and journalism to fight monopolies, corruption and unsafe conditions, winning amendments for the income tax, direct election of senators and woman suffrage.",
                  "The United States became a world power through the <b>Spanish–American War</b> and World War I, then rejected the League of Nations. The 1920s brought consumer culture and cultural conflict.",
                  "The Great Depression led to Franklin Roosevelt’s <b>New Deal</b>, which expanded the federal role. World War II ended the Depression and made the United States a global leader."],
                 [("A journalist exposes unsafe meatpacking, and Congress passes inspection laws. What kind of writer is this?", ["The writer exposes social problems", "Typical of the Progressive Era"], "A muckraker")],
                 ["Confusing the Roosevelt Corollary (intervention in Latin America) with the Open Door Policy (trade in China).",
                  "Thinking the New Deal ended the Depression; wartime spending did.", "Mixing up the Sixteenth (income tax) and Seventeenth (direct election of senators) Amendments."]),
           _f(("What does Period 7 (1890–1945) cover?", "The Progressive Era, imperialism, World War I, the 1920s, the Great Depression, the New Deal and World War II."),
              ("Why did the Senate reject the Treaty of Versailles?", "Many senators feared the League of Nations would commit the United States to foreign wars without Congress’s approval."))),
    "u8": (_body(["After 1945 the United States led the fight to <b>contain communism</b> through the Truman Doctrine, the Marshall Plan, NATO and wars in Korea and Vietnam, while fear of communism fed McCarthyism.",
                  "The <b>civil rights movement</b> used courts, boycotts, sit-ins and marches to win Brown v. Board, the Civil Rights Act of 1964 and the Voting Rights Act of 1965, inspiring other movements.",
                  "A booming economy built suburbs and the Sun Belt. Johnson’s <b>Great Society</b> expanded federal programs, but Vietnam, Watergate and stagflation shook trust in government."],
                 [("The United States sends aid to Greece and Turkey to stop communist takeovers. What policy is this?", ["Stopping communism’s spread", "Announced in 1947"], "Containment (the Truman Doctrine)")],
                 ["Thinking the Civil Rights Act of 1964 ended literacy tests; the Voting Rights Act of 1965 did.",
                  "Confusing the Bay of Pigs (failed 1961 invasion) with the Cuban Missile Crisis (1962 standoff).",
                  "Saying détente ended the Cold War; it only eased tensions in the 1970s."]),
           _f(("What does Period 8 (1945–1980) cover?", "The Cold War, the civil rights movement and other rights movements, postwar prosperity and the suburbs, the Great Society, Vietnam and the 1970s."),
              ("Why did the Tet Offensive matter?", "Though a military defeat for the North Vietnamese, it convinced many Americans that the war could not be won soon."))),
    "u9": (_body(["A <b>conservative resurgence</b> elected Ronald Reagan in 1980. He cut taxes, reduced regulation and built up the military, and the New Right gained power.",
                  "The <b>Cold War ended</b> with the fall of the Berlin Wall and the Soviet collapse. After the September 11 attacks, the War on Terror reshaped foreign policy.",
                  "<b>Globalization</b>, digital technology and immigration from Latin America and Asia changed the economy and society, while the Great Recession of 2008 deepened debates over government’s role."],
                 [("Income tax rates fall sharply, and rules on airlines and banks are loosened. What program is this?", ["Cutting taxes and regulation", "Reagan’s policy"], "Reaganomics")],
                 ["Thinking the end of the Cold War ended U.S. military commitments abroad; new conflicts followed in the Gulf, the Balkans and the Middle East.",
                  "Confusing deindustrialization (fewer factory jobs) with deregulation (fewer government rules).",
                  "Saying NAFTA created a single currency; it removed tariffs among three countries."]),
           _f(("What does Period 9 (1980–present) cover?", "The conservative resurgence, the end of the Cold War, the War on Terror, globalization and technology, and demographic change."),
              ("What caused the Great Recession?", "A housing bubble built on risky subprime mortgages burst, and the losses spread through the banking system in 2007–2008."))),
}
