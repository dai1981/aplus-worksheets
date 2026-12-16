# -*- coding: utf-8 -*-
"""Own question makers for the US adult exams (us_adult.py): GED Social Studies (documents, amendments, court cases,
chronology, powers, data and graphs). maker(R, lv) -> {"q", "c", "a", "e"} or None; lv 0 = starter, 1 = test level.
All facts are checked against primary sources (the Constitution, Supreme Court decisions, the National Archives)."""
import itertools
from us_ap_own import item, num

# ------------------------------------------------------------------ amendments
AMEND = [
    (1, "protects freedom of religion, speech, the press, assembly and petition"),
    (2, "protects the right to keep and bear arms"),
    (3, "bars forcing people to house soldiers in peacetime"),
    (4, "protects against unreasonable searches and seizures"),
    (5, "protects against self-incrimination and double jeopardy and guarantees due process"),
    (6, "guarantees a speedy public trial by jury and the right to a lawyer"),
    (7, "guarantees a jury trial in many civil cases"),
    (8, "bans excessive bail and cruel and unusual punishment"),
    (9, "says rights not listed in the Constitution still belong to the people"),
    (10, "reserves powers not given to the federal government to the states or the people"),
    (11, "limits lawsuits against a state in federal court"),
    (12, "has electors cast separate votes for president and vice president"),
    (13, "abolished slavery"),
    (14, "made all people born in the U.S. citizens and guarantees equal protection"),
    (15, "barred denying the vote because of race or color"),
    (16, "allowed Congress to collect a federal income tax"),
    (17, "provided for the direct election of senators"),
    (18, "banned the making and sale of alcohol (Prohibition)"),
    (19, "barred denying the vote because of sex"),
    (20, "moved the start of presidential and congressional terms to January"),
    (21, "repealed Prohibition"),
    (22, "limited the president to two elected terms"),
    (23, "gave Washington, D.C., electoral votes for president"),
    (24, "banned poll taxes in federal elections"),
    (25, "set rules for presidential succession and disability"),
    (26, "lowered the voting age to 18"),
    (27, "delays congressional pay raises until after the next election"),
]
ORD = {1: "First", 2: "Second", 3: "Third", 4: "Fourth", 5: "Fifth", 6: "Sixth", 7: "Seventh", 8: "Eighth", 9: "Ninth", 10: "Tenth",
       11: "11th", 12: "12th", 13: "13th", 14: "14th", 15: "15th", 16: "16th", 17: "17th", 18: "18th", 19: "19th", 20: "20th",
       21: "21st", 22: "22nd", 23: "23rd", 24: "24th", 25: "25th", 26: "26th", 27: "27th"}
NEAR = {1: [4, 2, 5, 9], 4: [5, 6, 8, 14], 5: [4, 6, 8, 14], 6: [5, 7, 4, 8], 13: [14, 15, 19, 24], 14: [13, 15, 5, 19],
        15: [19, 24, 26, 14], 19: [15, 26, 24, 17], 24: [15, 19, 26, 13], 26: [19, 15, 24, 23], 18: [21, 16, 17, 22], 21: [18, 22, 16, 20]}
SCEN = [
    ("Police search a home without a warrant or consent and find evidence.", 4),
    ("A newspaper is ordered by a state not to print an article criticizing the governor.", 1),
    ("A suspect refuses to answer questions that could show he committed a crime.", 5),
    ("A person accused of a crime has waited three years for a trial.", 6),
    ("A state charges $2 to vote in a federal election.", 24),
    ("A judge sets a $50 million bail for a minor shoplifting charge.", 8),
    ("A 19-year-old is told she is too young to vote for president.", 26),
    ("A citizen is turned away from the polls because of race.", 15),
    ("A person acquitted of a crime is tried again for the same crime.", 5),
    ("A group is denied a permit to hold a peaceful protest in a public park because of its views.", 1),
    ("A state law treats citizens differently by race without good reason.", 14),
    ("The army orders a family to house soldiers in their home in peacetime.", 3),
    ("A defendant who cannot pay is refused a lawyer in a criminal trial.", 6),
    ("A city bans a church from holding services because of its beliefs.", 1),
]
TF_AM = [(19, "women"), (26, "18-year-olds"), (15, "citizens of every race"), (17, "the voters of each state, for senators")]


def amend(R, lv):
    k = R.random()
    if k < 0.35:
        n, d = R.choice(AMEND)
        ws = [x for x in NEAR.get(n, [])] or []
        pool = [a for a, _ in AMEND if a != n]
        R.shuffle(pool)
        wl = ["the %s Amendment" % ORD[w] for w in (ws + pool)]
        return item("Which amendment %s?" % d, "the %s Amendment" % ORD[n], wl,
                    "The %s Amendment %s." % (ORD[n], d))
    if k < 0.7:
        n, d = R.choice(AMEND)
        others = [x for x in AMEND if x[0] != n]
        near = [x for x in others if x[0] in NEAR.get(n, [])]
        R.shuffle(others)
        wl = [x[1] for x in near + others]
        R.shuffle(wl[:len(near)])
        return item("What does the %s Amendment do?" % ORD[n], d, wl, "The %s Amendment %s." % (ORD[n], d))
    s, n = R.choice(SCEN)
    pool = [a for a, _ in AMEND if a != n]
    R.shuffle(pool)
    wl = ["the %s Amendment" % ORD[w] for w in NEAR.get(n, []) + pool]
    d = dict(AMEND)[n]
    return item("Which amendment is most directly involved? " + s, "the %s Amendment" % ORD[n], wl,
                "The %s Amendment %s." % (ORD[n], d))


# ------------------------------------------------------------------ Supreme Court cases
CASES = [
    ("Marbury v. Madison", 1803, "established judicial review, the power of courts to strike down unconstitutional laws"),
    ("McCulloch v. Maryland", 1819, "held that Congress has implied powers and a state cannot tax a federal bank"),
    ("Gibbons v. Ogden", 1824, "held that only Congress may regulate interstate commerce"),
    ("Dred Scott v. Sandford", 1857, "held that enslaved people and their descendants were not citizens"),
    ("Plessy v. Ferguson", 1896, "allowed racial segregation under the rule of “separate but equal”"),
    ("Schenck v. United States", 1919, "held that speech creating a “clear and present danger” can be limited"),
    ("Korematsu v. United States", 1944, "upheld the wartime internment of Japanese Americans"),
    ("Brown v. Board of Education", 1954, "ruled that segregated public schools are unconstitutional"),
    ("Mapp v. Ohio", 1961, "barred illegally obtained evidence from state criminal trials"),
    ("Engel v. Vitale", 1962, "ruled that official prayer in public schools is unconstitutional"),
    ("Gideon v. Wainwright", 1963, "required states to provide lawyers to criminal defendants who cannot afford one"),
    ("Miranda v. Arizona", 1966, "required police to tell suspects of their rights before questioning"),
    ("Loving v. Virginia", 1967, "struck down laws banning interracial marriage"),
    ("Tinker v. Des Moines", 1969, "protected students’ right to symbolic speech at school"),
    ("New York Times Co. v. United States", 1971, "allowed newspapers to publish the Pentagon Papers"),
    ("United States v. Nixon", 1974, "ruled that the president must hand over the Watergate tapes"),
    ("Texas v. Johnson", 1989, "protected flag burning as symbolic speech"),
    ("Hazelwood School District v. Kuhlmeier", 1988, "allowed schools to edit student newspapers for school-related reasons"),
]


def cases(R, lv):
    k = R.random()
    i = R.randrange(len(CASES))
    nm, yr, d = CASES[i]
    others = [c for j, c in enumerate(CASES) if j != i]
    R.shuffle(others)
    if k < 0.45:
        return item("Which Supreme Court case %s?" % d, nm, [c[0] for c in others],
                    "%s (%d) %s." % (nm, yr, d))
    if k < 0.85:
        return item("What did the Supreme Court decide in %s (%d)?" % (nm, yr), "It " + d + ".", ["It " + c[2] + "." for c in others],
                    "%s (%d) %s." % (nm, yr, d))
    # order: which came first
    four = [CASES[i]] + others[:3]
    first = min(four, key=lambda c: c[1])
    return item("Which of these Supreme Court decisions came first? " + "; ".join(c[0] for c in sorted(four, key=lambda c: c[0])) + ".",
                first[0], [c[0] for c in four if c is not first],
                "; ".join("%s (%d)" % (c[0], c[1]) for c in sorted(four, key=lambda c: c[1])) + ".")


# ------------------------------------------------------------------ chronology
EVENTS = [
    ("the Mayflower Compact is signed", 1620), ("the French and Indian War ends", 1763), ("the Stamp Act is passed", 1765),
    ("the Boston Tea Party takes place", 1773), ("the Declaration of Independence is adopted", 1776),
    ("the Articles of Confederation take effect", 1781), ("the Constitution is signed", 1787), ("the Bill of Rights is ratified", 1791),
    ("the Louisiana Purchase is made", 1803), ("the War of 1812 begins", 1812), ("the Monroe Doctrine is announced", 1823),
    ("the Indian Removal Act is passed", 1830), ("the Mexican-American War begins", 1846), ("the Seneca Falls Convention meets", 1848),
    ("the Kansas-Nebraska Act is passed", 1854), ("the Civil War begins", 1861), ("the Emancipation Proclamation takes effect", 1863),
    ("the 13th Amendment abolishes slavery", 1865), ("the transcontinental railroad is completed", 1869),
    ("the Spanish-American War is fought", 1898), ("the United States enters World War I", 1917), ("the 19th Amendment is ratified", 1920),
    ("the stock market crashes", 1929), ("the Social Security Act is passed", 1935), ("Japan attacks Pearl Harbor", 1941),
    ("World War II ends", 1945), ("the Marshall Plan begins", 1948), ("the Korean War begins", 1950),
    ("Brown v. Board of Education is decided", 1954), ("the Montgomery bus boycott begins", 1955), ("the Cuban Missile Crisis occurs", 1962),
    ("the Civil Rights Act is passed", 1964), ("the Voting Rights Act is passed", 1965), ("Apollo 11 lands on the Moon", 1969),
    ("President Nixon resigns", 1974), ("the Berlin Wall falls", 1989), ("the Soviet Union breaks up", 1991),
    ("the September 11 attacks take place", 2001),
]


def chrono(R, lv):
    span = 60 if lv < 0.4 else (30 if lv < 0.75 else 15)
    for _ in range(40):
        four = R.sample(EVENTS, 4)
        ys = sorted(e[1] for e in four)
        if len(set(ys)) < 4 or ys[-1] - ys[0] > span * 4 or min(b - a for a, b in zip(ys, ys[1:])) < (2 if lv > 0.6 else 5):
            continue
        k = R.random()
        if k < 0.4:
            a = min(four, key=lambda e: e[1])
            q = "Which of these happened first?"
        elif k < 0.7:
            a = max(four, key=lambda e: e[1])
            q = "Which of these happened last?"
        else:
            srt = sorted(four, key=lambda e: e[1])
            a = srt[1]
            q = "Put these events in time order. Which is second?"
        cap = lambda s: s[0].upper() + s[1:]
        exp = "; ".join("%s (%d)" % (cap(e[0]), e[1]) for e in sorted(four, key=lambda e: e[1])) + "."
        return item(q, cap(a[0]), [cap(e[0]) for e in four if e is not a], exp)
    return None


# ------------------------------------------------------------------ documents
DOCS = [
    ("the Magna Carta", 1215, "limited the power of the English king and supported the idea of rule of law"),
    ("the Mayflower Compact", 1620, "was an early agreement of colonists to govern themselves"),
    ("the Declaration of Independence", 1776, "explained why the colonies were breaking away from Britain"),
    ("the Articles of Confederation", 1781, "set up a weak national government with no power to tax"),
    ("the Northwest Ordinance", 1787, "set rules for making new states from western lands and banned slavery there"),
    ("the Federalist Papers", 1787, "were essays urging New Yorkers to ratify the Constitution"),
    ("the Bill of Rights", 1791, "is the first ten amendments, protecting individual rights"),
    ("Washington’s Farewell Address", 1796, "warned against political parties and permanent foreign alliances"),
    ("the Monroe Doctrine", 1823, "warned European powers not to set up new colonies in the Americas"),
    ("the Declaration of Sentiments", 1848, "demanded equal rights, including the vote, for women"),
    ("the Emancipation Proclamation", 1863, "declared enslaved people in Confederate-held areas to be free"),
    ("the Gettysburg Address", 1863, "honored fallen Union soldiers and called for “a new birth of freedom”"),
    ("the Fourteen Points", 1918, "was Woodrow Wilson’s plan for peace after World War I"),
    ("the Truman Doctrine", 1947, "promised U.S. support to countries resisting communism"),
]
QUOTES = [
    ("“We hold these truths to be self-evident, that all men are created equal …”", "the Declaration of Independence"),
    ("“We the People of the United States, in Order to form a more perfect Union …”", "the Preamble to the Constitution"),
    ("“Four score and seven years ago our fathers brought forth on this continent, a new nation …”", "the Gettysburg Address"),
    ("“Congress shall make no law respecting an establishment of religion, or prohibiting the free exercise thereof …”", "the First Amendment"),
    ("“… all persons held as slaves within any State or designated part of a State, the people whereof shall then be in rebellion against the United States, shall be then, thenceforward, and forever free …”", "the Emancipation Proclamation"),
    ("“The powers not delegated to the United States by the Constitution, nor prohibited by it to the States, are reserved to the States respectively, or to the people.”", "the 10th Amendment"),
    ("“No State shall … deny to any person within its jurisdiction the equal protection of the laws.”", "the 14th Amendment"),
    ("“The right of citizens of the United States to vote shall not be denied or abridged … on account of sex.”", "the 19th Amendment"),
    ("“The executive Power shall be vested in a President of the United States of America.”", "Article II of the Constitution"),
    ("“All legislative Powers herein granted shall be vested in a Congress of the United States …”", "Article I of the Constitution"),
    ("“The judicial Power of the United States, shall be vested in one supreme Court …”", "Article III of the Constitution"),
    ("“… the American continents … are henceforth not to be considered as subjects for future colonization by any European powers.”", "the Monroe Doctrine"),
    ("“… government of the people, by the people, for the people, shall not perish from the earth.”", "the Gettysburg Address"),
    ("“… whenever any Form of Government becomes destructive of these ends, it is the Right of the People to alter or to abolish it …”", "the Declaration of Independence"),
    ("“The right of the people to be secure in their persons, houses, papers, and effects, against unreasonable searches and seizures, shall not be violated …”", "the Fourth Amendment"),
    ("“Neither slavery nor involuntary servitude, except as a punishment for crime … shall exist within the United States …”", "the 13th Amendment"),
]
QIDEA = [
    ("“… deriving their just powers from the consent of the governed …”", "popular sovereignty: government’s power comes from the people",
     ["the federal government is stronger than the states", "judges may overturn laws they think are unfair", "each state has two senators"]),
    ("“… that they are endowed by their Creator with certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.”",
     "natural rights that government cannot take away", ["the right of states to leave the Union", "the power of Congress to tax", "the duty to serve on a jury"]),
    ("“The powers not delegated to the United States by the Constitution, nor prohibited by it to the States, are reserved to the States respectively, or to the people.”",
     "federalism: powers are divided between the nation and the states", ["judicial review", "the separation of church and state", "the right to a speedy trial"]),
    ("“Every Bill which shall have passed the House of Representatives and the Senate, shall, before it become a Law, be presented to the President …”",
     "checks and balances: the president can approve or veto bills", ["popular sovereignty", "the direct election of senators", "states’ reserved powers"]),
    ("“This Constitution … shall be the supreme Law of the Land …”", "the Constitution is above state laws and constitutions",
     ["states may ignore federal laws they dislike", "the president is above the law", "treaties cannot be made without the states"]),
]


def docs(R, lv):
    k = R.random()
    if k < 0.4:
        txt, src = R.choice(QUOTES)
        pool = sorted({s for _, s in QUOTES if s != src})
        R.shuffle(pool)
        return item("This excerpt comes from which document? " + txt, src, pool, "The words come from %s." % src)
    if k < 0.55:
        txt, a, w = R.choice(QIDEA)
        w = list(w)
        R.shuffle(w)
        return item("Which idea does this excerpt express? " + txt, a, w, "The excerpt expresses %s." % a)
    i = R.randrange(len(DOCS))
    nm, yr, d = DOCS[i]
    others = [x for j, x in enumerate(DOCS) if j != i]
    R.shuffle(others)
    if k < 0.8:
        return item("Which document %s?" % d, nm[0].upper() + nm[1:], [o[0][0].upper() + o[0][1:] for o in others],
                    "%s (%d) %s." % (nm[0].upper() + nm[1:], yr, d))
    return item("What was the main purpose of %s (%d)?" % (nm, yr), "It " + d + ".", ["It " + o[2] + "." for o in others],
                "%s %s." % (nm[0].upper() + nm[1:], d))


# ------------------------------------------------------------------ powers and checks
FED = ["print money", "declare war", "make treaties with other countries", "run the post office", "regulate trade between states",
       "set up an army and navy", "make immigration and naturalization laws", "coin money"]
STATE = ["issue driver’s licenses", "set up public schools", "run elections", "set up local governments", "issue marriage licenses",
         "provide police protection", "license doctors and lawyers", "set rules for businesses inside the state"]
BOTH = ["collect taxes", "borrow money", "make and enforce laws", "set up courts", "build roads", "charter banks"]
CHECKS = [
    ("The president vetoes a bill passed by Congress.", "the executive branch checking the legislative branch"),
    ("Congress overrides a veto with a two-thirds vote in each house.", "the legislative branch checking the executive branch"),
    ("The Senate rejects the president’s nominee for the Supreme Court.", "the legislative branch checking the executive branch"),
    ("The Supreme Court rules that a law passed by Congress is unconstitutional.", "the judicial branch checking the legislative branch"),
    ("A federal court rules that an executive order is unconstitutional.", "the judicial branch checking the executive branch"),
    ("The president appoints federal judges.", "the executive branch checking the judicial branch"),
    ("The House impeaches a federal judge.", "the legislative branch checking the judicial branch"),
    ("The Senate refuses to ratify a treaty the president signed.", "the legislative branch checking the executive branch"),
    ("Congress refuses to fund a program the president wants.", "the legislative branch checking the executive branch"),
    ("The president pardons a person convicted in federal court.", "the executive branch checking the judicial branch"),
]
CHK_ALL = sorted({b for _, b in CHECKS} | {"the judicial branch checking the executive branch", "the executive branch checking the judicial branch"})


def powers(R, lv):
    k = R.random()
    if k < 0.45:
        kind = R.choice(["federal", "state", "both"])
        src = {"federal": FED, "state": STATE, "both": BOTH}[kind]
        x = R.choice(src)
        lab = {"federal": "only the federal government (a delegated power)", "state": "only the states (a reserved power)",
               "both": "both the federal and state governments (a concurrent power)"}
        wl = [v for kk, v in lab.items() if kk != kind] + ["neither the federal nor the state governments"]
        return item("Under the Constitution, which level of government has the power to %s?" % x, lab[kind], wl,
                    "The power to %s belongs to %s." % (x, lab[kind]))
    if k < 0.7:
        kind = R.choice(["federal", "state", "both"])
        src = {"federal": FED, "state": STATE, "both": BOTH}[kind]
        other = [p for kk, s in (("federal", FED), ("state", STATE), ("both", BOTH)) if kk != kind for p in s]
        a = R.choice(src)
        name = {"federal": "a power held only by the federal government", "state": "a power reserved to the states",
                "both": "a concurrent power, shared by the federal and state governments"}[kind]
        R.shuffle(other)
        return item("Which of these is %s?" % name, "to " + a, ["to " + o for o in other],
                    "To %s is %s." % (a, name))
    s, a = R.choice(CHECKS)
    return item("Which check or balance does this show? " + s, a, [x for x in CHK_ALL if x != a],
                "%s This is %s." % (s, a))


# ------------------------------------------------------------------ data and graphs
STATES = ["Arizona", "Colorado", "Georgia", "Idaho", "Iowa", "Kansas", "Maine", "Nevada", "Ohio", "Oregon", "Texas", "Utah",
          "Vermont", "Florida", "Kentucky", "Montana", "Nebraska", "Virginia"]
GROUPS = ["18–29", "30–44", "45–64", "65 and older"]
SECTORS = ["Social Security", "Health care", "Defense", "Interest on debt", "Education", "Transportation"]


def tbl(head, rows):
    h = "".join("<th>%s</th>" % x for x in head)
    b = "".join("<tr>" + "".join("<td>%s</td>" % x for x in r) + "</tr>" for r in rows)
    return "<table class='sn-table'><tr>%s</tr>%s</table>" % (h, b)


def pct(x):
    return num(x) + "%"


def data(R, lv):
    k = R.randrange(10)
    if k == 0:   # unemployment rate
        lf = R.randrange(40, 200) * 1000
        r = R.choice([3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 8, 9, 10, 12])
        un = int(lf * r / 100)
        emp = lf - un
        return item("In a town, %s people are employed and %s are unemployed but looking for work. What is the unemployment rate?"
                    % (num(emp, 9), num(un, 9)), pct(r),
                    [pct(round(un / emp * 100, 1)), pct(round(100 - r, 1)), pct(round(r * 2, 1)), pct(round(r / 2, 1))],
                    "Labor force = %s + %s = %s. Unemployment rate = %s ÷ %s = %s." % (num(emp, 9), num(un, 9), num(lf, 9), num(un, 9), num(lf, 9), pct(r)))
    if k == 1:   # inflation from CPI
        c1 = R.randrange(200, 320)
        r = R.choice([1, 2, 2.5, 3, 4, 5, 6, 8, 10])
        c2 = round(c1 * (1 + r / 100), 1)
        if abs((c2 - c1) / c1 * 100 - r) > 0.05:
            return None
        return item("The Consumer Price Index rose from %s to %s in one year. What was the inflation rate?" % (num(c1, 6), num(c2, 6)), pct(r),
                    [pct(round(c2 - c1, 1)), pct(round((c2 - c1) / c2 * 100, 1)), pct(round(r * 2, 1)), pct(round(100 + r, 1))],
                    "Inflation = (%s − %s) ÷ %s = %s." % (num(c2, 6), num(c1, 6), num(c1, 6), pct(r)))
    if k == 2:   # supply and demand schedule
        p0 = R.choice([1, 2, 3, 4, 5, 10, 20])
        prices = [p0 * i for i in range(1, 6)]
        eq = R.randrange(1, 4)
        base = R.randrange(40, 120, 5)
        sd, ss = R.choice([5, 10, 15]), R.choice([5, 10, 15])
        dem = [base - sd * (i - eq) for i in range(5)]
        sup = [base + ss * (i - eq) for i in range(5)]
        if min(dem + sup) <= 0:
            return None
        t = tbl(["Price", "Quantity demanded", "Quantity supplied"], [("$%d" % p, d, s) for p, d, s in zip(prices, dem, sup)])
        if R.random() < 0.6:
            wl = ["$%d" % p for i, p in enumerate(prices) if i != eq]
            return item("The table shows a market. What is the equilibrium price? " + t, "$%d" % prices[eq], wl,
                        "At $%d the quantity demanded equals the quantity supplied (%d)." % (prices[eq], dem[eq]))
        i = R.choice([j for j in range(5) if j != eq])
        gap = abs(dem[i] - sup[i])
        kind = "shortage" if dem[i] > sup[i] else "surplus"
        other = "surplus" if kind == "shortage" else "shortage"
        return item("Using the table, what happens at a price of $%d? %s" % (prices[i], t), "a %s of %d units" % (kind, gap),
                    ["a %s of %d units" % (other, gap), "a %s of %d units" % (kind, dem[i] + sup[i]), "the market is in equilibrium"],
                    "At $%d, demand is %d and supply is %d, so there is a %s of %d." % (prices[i], dem[i], sup[i], kind, gap))
    if k == 3:   # population change table
        st = R.sample(STATES, 4)
        a = [R.randrange(800, 9000) * 1000 for _ in st]
        g = [R.choice([-3, -1, 2, 4, 5, 7, 9, 12, 15, 18]) for _ in st]
        if len(set(g)) < 4:
            return None
        b = [int(x * (100 + y) / 100) for x, y in zip(a, g)]
        t = tbl(["State", "2010", "2020"], [(s, num(x, 9), num(y, 9)) for s, x, y in zip(st, a, b)])
        if R.random() < 0.5:
            i = max(range(4), key=lambda j: g[j])
            q = "Which state had the greatest percent increase in population? "
        else:
            i = max(range(4), key=lambda j: b[j] - a[j])
            if sorted(b[j] - a[j] for j in range(4))[-2] == b[i] - a[i]:
                return None
            q = "Which state gained the most people? "
        return item(q + t, st[i], [s for j, s in enumerate(st) if j != i],
                    "; ".join("%s: %+d%% (%s people)" % (s, y, ("+" if bb >= aa else "−") + num(abs(bb - aa), 9))
                              for s, y, aa, bb in zip(st, g, a, b)) + ".")
    if k == 4:   # budget shares
        sh = R.sample([5, 8, 10, 12, 15, 20, 22, 25, 30], 4)
        tot = R.choice([500, 800, 1200, 2000, 4000, 6000])
        sec = R.sample(SECTORS, 4)
        i = R.randrange(4)
        amt = tot * sh[i] / 100
        t = tbl(["Spending area", "Share of budget"], [(s, "%d%%" % p) for s, p in zip(sec, sh)])
        return item("A government’s budget is $%s billion. How much does it spend on %s? %s" % (num(tot, 6), sec[i].lower(), t),
                    "$%s billion" % num(amt), ["$%s billion" % num(x) for x in (tot * sh[(i + 1) % 4] / 100, amt * 10, tot - amt, sh[i])],
                    "%d%% of $%s billion = $%s billion." % (sh[i], num(tot, 6), num(amt)))
    if k == 5:   # electoral votes
        h = R.randrange(1, 53)
        return item("A state has %d member%s in the House of Representatives. How many electoral votes does it have?" % (h, "" if h == 1 else "s"),
                    str(h + 2), [str(h), str(h + 1), str(2 * h)],
                    "Electoral votes = House seats + 2 senators = %d + 2 = %d." % (h, h + 2))
    if k == 6:   # population density
        p = R.randrange(2, 90) * 100000
        a = R.choice([2000, 4000, 5000, 8000, 10000, 20000, 25000, 40000, 50000])
        d = p / a
        if d != int(d):
            return None
        return item("A region has %s people living on %s square miles. What is its population density?" % (num(p, 9), num(a, 9)),
                    "%s people per square mile" % num(d, 9),
                    ["%s people per square mile" % num(x) for x in (d * 10, d / 10, a / p * 1000) if x > 0 and x != d],
                    "Density = %s ÷ %s = %s people per square mile." % (num(p, 9), num(a, 9), num(d, 9)))
    if k == 7:   # turnout bar data
        v = R.sample(range(30, 80, 3), 4)
        t = tbl(["Age group", "Voter turnout"], [(g, "%d%%" % x) for g, x in zip(GROUPS, v)])
        if R.random() < 0.5:
            i = max(range(4), key=lambda j: v[j])
            return item("Which age group had the highest voter turnout? " + t, GROUPS[i], [g for j, g in enumerate(GROUPS) if j != i],
                        "The highest turnout was %d%%, for ages %s." % (v[i], GROUPS[i]))
        a, b = R.sample(range(4), 2)
        dd = abs(v[a] - v[b])
        return item("How many percentage points apart was turnout for ages %s and ages %s? %s" % (GROUPS[a], GROUPS[b], t),
                    "%d percentage points" % dd, ["%d percentage points" % x for x in (v[a] + v[b], dd + 10, abs(dd - 4) or 1, max(v[a], v[b]))],
                    "%d%% − %d%% = %d percentage points." % (max(v[a], v[b]), min(v[a], v[b]), dd))
    if k == 8:   # time zones
        z = [("Eastern", 0), ("Central", -1), ("Mountain", -2), ("Pacific", -3)]
        a, b = R.sample(z, 2)
        h = R.randrange(6, 20)
        t = h + b[1] - a[1]
        f = lambda x: "%d:00 %s" % ((x - 1) % 12 + 1, "a.m." if x % 24 < 12 else "p.m.")
        return item("It is %s in the %s time zone. What time is it in the %s time zone?" % (f(h), a[0], b[0]), f(t),
                    [f(h - (b[1] - a[1])), f(h), f(t + 1 if t + 1 != h else t - 1)],
                    "Each zone to the west is one hour earlier; from %s to %s is %+d hour(s)." % (a[0], b[0], b[1] - a[1]))
    # map scale
    sc = R.choice([10, 20, 25, 50, 100, 200, 250])
    d = R.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6])
    m = sc * d
    return item("On a map, 1 inch stands for %d miles. Two cities are %s inches apart on the map. How far apart are they?" % (sc, num(d)),
                "%s miles" % num(m), ["%s miles" % num(x) for x in (sc + d, m / 2, m * 2, sc / d) if x != m],
                "%s × %d = %s miles." % (num(d), sc, num(m)))


# ------------------------------------------------------------------ reasoning: fact or opinion, cause and effect, bias
FACT = ["The Constitution was signed in 1787.", "The Senate has 100 members.", "The 19th Amendment was ratified in 1920.",
        "The Mississippi River flows into the Gulf of Mexico.", "The House of Representatives has 435 voting members.",
        "Congress passed the Civil Rights Act in 1964.", "The Louisiana Purchase roughly doubled the size of the United States.",
        "The president is elected to a four-year term.", "Alaska is the largest state by area.", "The Federal Reserve sets a target for interest rates."]
OPIN = ["The Constitution is the best plan of government ever written.", "The Senate should have more members.",
        "Women’s suffrage was the most important reform of the 1900s.", "The Mississippi is the most beautiful river in the country.",
        "Members of Congress are paid too much.", "The Civil Rights Act should have passed years earlier.",
        "The Louisiana Purchase was a bargain that no one should have questioned.", "Four years is too short for a presidential term.",
        "Alaska is the most interesting state to visit.", "The Federal Reserve should never raise interest rates."]
CAUSE = [
    ("The stock market crashed in 1929.", "Banks failed and unemployment rose sharply."),
    ("Japan attacked Pearl Harbor.", "The United States entered World War II."),
    ("Southern states seceded after Lincoln’s election.", "The Civil War began."),
    ("The cotton gin made cotton cheaper to clean.", "Demand for enslaved labor in the South grew."),
    ("The Dust Bowl destroyed farms on the Great Plains.", "Many farm families moved west to California."),
    ("The Erie Canal opened.", "Shipping costs between the Great Lakes and New York City fell."),
    ("Gold was discovered in California in 1848.", "Thousands of people rushed west."),
    ("The Soviet Union placed missiles in Cuba.", "The United States set up a naval blockade around Cuba."),
    ("Britain taxed the colonies without their consent.", "Colonists protested “no taxation without representation.”"),
    ("Factories in Northern cities needed workers in World War I.", "Many African Americans moved north in the Great Migration."),
]


def reasoning(R, lv):
    k = R.random()
    if k < 0.45:
        i = R.randrange(len(FACT))
        want = R.random() < 0.5
        if want:
            ws = R.sample([o for j, o in enumerate(OPIN) if j != i], 3)
            return item("Which statement is a fact, not an opinion?", FACT[i], ws,
                        "A fact can be checked and proved; the others are judgments.")
        ws = R.sample([f for j, f in enumerate(FACT) if j != i], 3)
        return item("Which statement is an opinion, not a fact?", OPIN[i], ws,
                    "Words such as “best”, “should” and “too” show a judgment that cannot be proved.")
    i = R.randrange(len(CAUSE))
    c, e = CAUSE[i]
    others = [x for j, x in enumerate(CAUSE) if j != i]
    R.shuffle(others)
    if R.random() < 0.5:
        return item("What was one effect of this event? " + c, e, [o[1] for o in others], "%s As a result: %s" % (c, e))
    return item("What was one cause of this event? " + e, c, [o[0] for o in others], "%s This led to: %s" % (c, e))


MAKERS = {"ss_amend": amend, "ss_cases": cases, "ss_chrono": chrono, "ss_docs": docs, "ss_powers": powers, "ss_data": data,
          "ss_reason": reasoning}
