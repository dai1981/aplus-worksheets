# -*- coding: utf-8 -*-
"""SAT Reading and Writing: Information and Ideas (central ideas, textual and quantitative evidence, inferences),
Craft and Structure (text structure and purpose, cross-text connections) and Expression of Ideas (rhetorical synthesis)."""
from sci_common import lesson
from us_sat_h import TIER, mcq, pick, tbl, com
from us_sat_rw_bank import REC
from us_sat_rw2 import FIRST, LAST

INFO, CRAFT, EXP = "Information and Ideas", "Craft and Structure", "Expression of Ideas"
GIRLS = {"Ana", "Carmen", "Elena", "Farah", "Hana", "Jada", "Lucia", "Nadia", "Priya", "Rosa", "Tessa", "Uma", "Wen", "Ximena", "Zara", "Bianca", "Dina", "Fiona",
         "Isabel", "Keisha", "Mei", "Olga"}


def art(w):
    return ("an " if w[0] in "aeiou" else "a ") + w


def cap(s):
    return s[0].upper() + s[1:]


def who(R):
    f, l = pick(R, FIRST), pick(R, LAST)
    return f, l, (f in GIRLS)


def setup(R, r):
    f, l, girl = who(R)
    full = "%s %s" % (f, l)
    lead = "%s %s" % (cap(r["role"]), full)
    team = R.choice(("%s and colleagues" % lead, "A team led by %s %s" % (r["role"], full), lead))
    solo = team == lead
    they = ("she" if girl else "he") if solo else "they"
    their = ("her" if girl else "his") if solo else "their"
    return dict(full=full, last=l, team=team, solo=solo, they=they, their=their)


def passage(R, r, p, parts=("bg", "hyp", "meth", "find")):
    s = []
    for k in parts:
        if k == "bg":
            s.append(r["bg"])
        elif k == "hyp":
            s.append("%s hypothesized that %s." % (p["team"], r["hyp"]))
        elif k == "meth":
            s.append("To test this idea, %s %s." % (p["they"], r["meth"]))
        elif k == "find":
            s.append("%s found that %s." % (cap(p["they"]), r["find"]))
        elif k == "impl":
            s.append("These results suggest that %s." % r["impl"])
    return s


def other(R, r, key):
    o = R.choice([x for x in REC if x is not r])
    return o[key]


# ============================================================ 1. central ideas and details
def central(R, lv):
    r = R.choice(REC)
    p = setup(R, r)
    k = pick(R, TIER(lv, ("main", "detail"), ("main", "detail", "main"), ("main", "detail", "main2"), ("main2", "main", "detail")))
    if k in ("main", "main2"):
        parts = ("bg", "hyp", "meth", "find") if k == "main" else ("bg", "hyp", "meth", "find", "impl")
        text = " ".join(passage(R, r, p, parts))
        ans = r["main"]
        wr = ["A study found that %s." % r["weak"], "Research has now proved that %s." % r["over"], "Researchers confirmed the long-held view that %s." % r["old"]]
        return mcq("%s<br><br>Which choice best states the main idea of the text?" % text, ans, wr,
                   "The text describes a study and its central result. The other choices mention a side detail, overstate the result or state the view the study challenges. Answer: <b>%s</b>" % ans)
    text = " ".join(passage(R, r, p, ("bg", "hyp", "meth", "find")))
    ans = "%s found that %s." % ("The researcher" if p["solo"] else "The researchers", r["find"])
    wr = ["%s found that %s." % ("The researcher" if p["solo"] else "The researchers", r["contra"]),
          "%s found that %s." % ("The researcher" if p["solo"] else "The researchers", r["weak"]),
          "%s found that %s." % ("The researcher" if p["solo"] else "The researchers", r["over"])]
    return mcq("%s<br><br>According to the text, what did %s find?" % (text, "the researcher" if p["solo"] else "the researchers"), ans, wr,
               "The last sentence of the text states the result: <b>%s</b>." % r["find"])


def central_ideas(G):
    sets = G.sets([(1, central)])
    body = lesson(
        "<p>The main idea is what the <b>whole</b> text is about, not one detail. Most SAT texts describe a claim and the evidence for it, so the main idea usually combines both: "
        "who studied what, and what they found.</p>"
        "<p>Eliminate choices that (1) mention only a side detail, (2) go further than the text (every, always, proved), or (3) state the view the text argues against.</p>",
        [("A study found city birds sing higher where traffic is loudest.", ["claim + result"], "noise shapes how city birds sing"),
         ("Wrong choice: 'Every city bird has changed its song.'", ["too strong"], "overstatement"),
         ("Wrong choice: 'Great tits nest earlier in cities.'", ["true but beside the point"], "detail")],
        ["Choosing a choice that is true but describes only one detail.",
         "Choosing a choice with absolute words (all, never, proved) that the text does not support.",
         "Confusing the old view that the text challenges with the text's own point."])
    return dict(short="Central Ideas and Details", title="SAT Reading and Writing: Central Ideas and Details",
                meta="SAT Reading and Writing practice: 1000 Central Ideas and Details questions on short science and humanities texts, with every answer explained.",
                kb="The main idea covers the whole text",
                ks="Most texts give a claim and its evidence. Reject choices that state a side detail, overstate the result or repeat the view the text challenges.",
                std="Determine the central idea of a text and interpret its key details",
                body=body, sets=sets,
                faq=[("How do I find the main idea quickly?", "Ask what the text is mostly about and what it concludes. The answer usually names the study and its result."),
                     ("Why is a true statement sometimes wrong?", "Because it describes only one detail, not the main idea of the whole text."),
                     ("What words signal an overstatement?", "All, every, always, never and proved are warning signs unless the text says them too.")])


# ============================================================ 2. command of evidence: textual
def evid(R, lv):
    r = R.choice(REC)
    p = setup(R, r)
    k = pick(R, TIER(lv, ("support",), ("support", "weaken"), ("support", "weaken", "support"), ("weaken", "support")))
    text = " ".join(passage(R, r, p, ("bg", "hyp")))
    nm = "%s's" % p["last"] if p["solo"] else "the researchers'"
    if k == "support":
        ans = "%s." % cap(r["sup"])
        wr = ["%s." % cap(r["weak"]), "%s." % cap(r["contra"]), "%s." % cap(other(R, r, "sup"))]
        return mcq("%s<br><br>Which finding, if true, would most directly support %s hypothesis?" % (text, nm), ans, wr,
                   "The hypothesis is that %s. Only this finding shows that directly: <b>%s</b> The other choices are unrelated, contradict the hypothesis or are about a different topic." % (r["hyp"], ans))
    ans = "%s." % cap(r["contra"])
    wr = ["%s." % cap(r["sup"]), "%s." % cap(r["weak"]), "%s." % cap(other(R, r, "weak"))]
    return mcq("%s<br><br>Which finding, if true, would most directly weaken %s hypothesis?" % (text, nm), ans, wr,
               "The hypothesis is that %s. This finding goes against it: <b>%s</b>" % (r["hyp"], ans))


def textual_evidence(G):
    sets = G.sets([(1, evid)])
    body = lesson(
        "<p>First restate the claim in your own words. Then find the choice that would make the claim <b>more likely</b> (support) or <b>less likely</b> (weaken) to be true. "
        "The right evidence is about exactly the same thing as the claim.</p>"
        "<p>Wrong choices are often true-sounding but irrelevant, about a different topic, or the opposite of what you need.</p>",
        [("Claim: birds sing higher to be heard over traffic.", ["Supports: birds sang lower when the highway was closed."], "same cause, same effect"),
         ("Claim: women ran many businesses.", ["Supports: tax records list women as owners."], "independent evidence"),
         ("Weakens: the blades came from a local volcano.", ["The trade claim is no longer needed."], "contradiction")],
        ["Choosing a fact that is true but has nothing to do with the claim.",
         "Choosing evidence that supports the claim when the question asks what would weaken it.",
         "Picking evidence about the topic in general rather than the specific claim."])
    return dict(short="Command of Evidence: Textual", title="SAT Reading and Writing: Command of Evidence (Textual)",
                meta="SAT Reading and Writing practice: 1000 Command of Evidence questions on which finding would support or weaken a claim, with every answer explained.",
                kb="Match the evidence to the exact claim",
                ks="Restate the claim. Support makes it more likely to be true; weaken makes it less likely. Ignore facts that are true but beside the point.",
                std="Use textual evidence to support, challenge or illustrate a claim",
                body=body, sets=sets,
                faq=[("What does 'most directly support' mean?", "The evidence must be about exactly what the claim says, not just the same general topic."),
                     ("How do I handle 'weaken' questions?", "Look for a result that would be unlikely if the claim were true."),
                     ("Should I use outside knowledge?", "No. Use only the claim in the text and the choices.")])


# ============================================================ 3. command of evidence: quantitative
QT = [("Average daily visitors at four city parks", "Park", ["Elm Park", "Lake Park", "Hill Park", "River Park"], "visitors", (200, 2000)),
      ("Number of nesting pairs of four seabird species on an island", "Species", ["puffins", "terns", "gulls", "cormorants"], "pairs", (50, 900)),
      ("Electric cars sold by four dealerships", "Dealership", ["North Motors", "Bay Auto", "City Cars", "Valley Drive"], "cars", (40, 600)),
      ("Books borrowed from four library branches", "Branch", ["Central", "Eastside", "Westside", "Harbor"], "books", (1000, 9000)),
      ("Students enrolled in four after-school clubs", "Club", ["robotics", "chess", "debate", "art"], "students", (12, 120)),
      ("Tons of food waste collected in four neighborhoods", "Neighborhood", ["Oakwood", "Riverside", "Maple Hill", "Southgate"], "tons", (20, 300)),
      ("Number of bee colonies counted at four farms", "Farm", ["Green Acres", "Sunny Ridge", "Willow Farm", "Stone Creek"], "colonies", (10, 150)),
      ("Riders on four city bus routes (average per weekday)", "Route", ["Route 1", "Route 4", "Route 7", "Route 9"], "riders", (500, 6000))]


def quant(R, lv):
    title, col, ents, unit, (lo, hi) = R.choice(QT)
    y1, y2 = R.choice(((2015, 2020), (2018, 2023), (2010, 2020), (2019, 2024), (2016, 2022)))
    while True:
        a = [R.randint(lo, hi) for _ in ents]
        b = [x + R.randint(-(hi - lo) // 4, (hi - lo) // 2) for x in a]
        b = [max(lo // 2, x) for x in b]
        inc = [y - x for x, y in zip(a, b)]
        if len(set(inc)) == 4 and len(set(b)) == 4 and len(set(a)) == 4 and max(inc) > 0:
            break
    fmt = lambda n: com(n)
    rows = [[e, fmt(x), fmt(y)] for e, x, y in zip(ents, a, b)]
    t = tbl([col, str(y1), str(y2)], rows)
    k = pick(R, TIER(lv, ("most2",), ("most2", "incr"), ("incr", "most2", "least1"), ("incr", "least1", "most2")))
    name = "%s %s" % (pick(R, FIRST), pick(R, LAST))
    chg = lambda x: ("rose from %s to %s" if inc[x] > 0 else "fell from %s to %s") % (fmt(a[x]), fmt(b[x]))
    E = lambda i: ents[i] if col not in ("Species", "Club") else ("the " + ents[i] + (" club" if col == "Club" else ""))
    if k == "most2":
        i = b.index(max(b))
        claim = "In %d, %s had the most %s of the four %ss." % (y2, E(i), unit, col.lower() if col != "Species" else "specie") if False else \
            "In %d, %s had more %s than any of the other %s." % (y2, E(i), unit, {"Park": "parks", "Species": "species", "Dealership": "dealerships", "Branch": "branches",
                                                                                   "Club": "clubs", "Neighborhood": "neighborhoods", "Farm": "farms", "Route": "routes"}[col])
        j = [x for x in range(4) if x != i]
        ans = "In %d, %s had %s %s, while the highest number for any other was %s." % (y2, E(i), fmt(b[i]), unit, fmt(max(b[x] for x in j)))
        i2 = a.index(max(a))
        wr = ["In %d, %s had %s %s, while the highest number for any other was %s." % (y1, E(i2), fmt(a[i2]), unit, fmt(max(a[x] for x in range(4) if x != i2))),
              "In %d, %s had %s %s, while %s had %s." % (y2, E(i), fmt(b[i]), unit, E(j[0]), fmt(b[j[0]])),
              "From %d to %d, %s %s, while %s %s." % (y1, y2, E(j[1]), chg(j[1]), E(i), chg(i))]
    elif k == "incr":
        i = inc.index(max(inc))
        j = [x for x in range(4) if x != i]
        claim = "From %d to %d, %s showed the greatest increase in %s." % (y1, y2, E(i), unit)
        ans = "%s rose from %s to %s %s, an increase of %s, which is more than the increase for any other %s." % (
            cap(E(i)), fmt(a[i]), fmt(b[i]), unit, fmt(inc[i]), {"Park": "park", "Species": "species", "Dealership": "dealership", "Branch": "branch", "Club": "club",
                                                                  "Neighborhood": "neighborhood", "Farm": "farm", "Route": "route"}[col])
        big = b.index(max(b))
        wr = ["In %d, %s had %s %s, while the highest number for any other was %s." % (y2, E(big), fmt(b[big]), unit, fmt(max(b[x] for x in range(4) if x != big)))
              if big != i else "In %d, %s had %s %s, while %s had %s." % (y1, E(j[0]), fmt(a[j[0]]), unit, E(j[1]), fmt(a[j[1]])),
              "From %d to %d, %s %s, while %s %s." % (y1, y2, E(i), chg(i), E(j[0]), chg(j[0])),
              "In %d, %s had %s %s, which was %s than %s had in the same year." % (y1, cap(E(i)), fmt(a[i]), unit, "more" if a[i] > a[j[1]] else "fewer", E(j[1]))]
    else:
        i = a.index(min(a))
        j = [x for x in range(4) if x != i]
        claim = "In %d, %s had fewer %s than any of the other %s." % (y1, E(i), unit, {"Park": "parks", "Species": "species", "Dealership": "dealerships", "Branch": "branches",
                                                                                     "Club": "clubs", "Neighborhood": "neighborhoods", "Farm": "farms", "Route": "routes"}[col])
        ans = "In %d, %s had only %s %s, while every other had at least %s." % (y1, E(i), fmt(a[i]), unit, fmt(min(a[x] for x in j)))
        i3 = b.index(min(b))
        wr = ["In %d, %s had only %s %s, while every other had at least %s." % (y2, E(i3), fmt(b[i3]), unit, fmt(min(b[x] for x in range(4) if x != i3))),
              "In %d, %s had %s %s, while %s had %s." % (y1, E(i), fmt(a[i]), unit, E(j[0]), fmt(a[j[0]])),
              "From %d to %d, %s %s, while %s %s." % (y1, y2, E(i), chg(i), E(j[1]), chg(j[1]))]
    q = ("%s is preparing a presentation and has collected the data in the table.<br><b>%s</b>%s%s claims: &quot;%s&quot;<br><br>"
         "Which choice most effectively uses data from the table to support the claim?" % (name, title, t, name.split()[0], claim))
    return mcq(q, ans, wr, "The claim is that %s. Only this choice gives the numbers that show it: <b>%s</b> The other choices are accurate or inaccurate details that do not prove the claim." % (
        claim[0].lower() + claim[1:-1], ans))


def quantitative_evidence(G):
    sets = G.sets([(1, quant)])
    body = lesson(
        "<p>Read the claim first, then the table's title, row and column labels. The right choice must be <b>accurate</b> (it matches the table) and <b>relevant</b> "
        "(it proves the exact claim — the right year, the right group, the right comparison).</p>"
        "<p>A claim about the greatest increase needs the change for every group, not just the final values. A claim about 'more than any other' needs a comparison, not one number.</p>",
        [("Claim: Elm Park had the most visitors in 2023.", ["Find the 2023 column."], "Elm Park's value with a comparison"),
         ("Claim: terns increased the most.", ["Subtract each row."], "the change for terns vs. others"),
         ("A true number from the wrong year", ["accurate but irrelevant"], "wrong")],
        ["Choosing a true statement from the table that does not prove the claim.",
         "Reading the wrong year or column.",
         "Confusing the largest value with the largest increase."])
    return dict(short="Command of Evidence: Quantitative", title="SAT Reading and Writing: Command of Evidence (Quantitative)",
                meta="SAT Reading and Writing practice: 1000 quantitative evidence questions using tables of data to support claims, with every answer explained.",
                kb="Accurate and relevant to the exact claim",
                ks="Check the claim, then the table labels. The answer must match the data and prove the claim, often by comparing groups or finding a change.",
                std="Use data from informational graphics to support, challenge or complete a claim",
                body=body, sets=sets,
                faq=[("Do I need to do math on these questions?", "Only simple subtraction or comparison, such as finding which group increased the most."),
                     ("Why is an accurate choice sometimes wrong?", "It may describe the wrong year or group, so it does not support the claim."),
                     ("What should I read first?", "The claim. Then look for the data that would prove exactly that.")])


# ============================================================ 4. inferences
def infer(R, lv):
    r = R.choice(REC)
    p = setup(R, r)
    k = pick(R, TIER(lv, ("inf",), ("inf", "impl"), ("inf", "impl", "inf"), ("impl", "inf")))
    if k == "inf":
        text = " ".join(passage(R, r, p, ("bg", "meth", "find")))
        text = text.replace("To test this idea, %s" % p["they"], "%s" % p["team"])
        q = "%s This suggests that ______<br><br>Which choice most logically completes the text?" % text
        ws = [max(r["infw"], key=len), r["old"], r["over"]]
        if len(r["inf"]) > 1.4 * max(len(w) for w in ws):
            ws[ws.index(min(ws, key=len))] = other(R, r, "inf")
        return mcq(q, r["inf"] + ".", [w + "." for w in ws], "The finding (%s) leads most directly to this conclusion: <b>%s.</b> The other choices contradict the finding, go further than the evidence, or are not supported by the text." % (
            r["find"], r["inf"]))
    text = "For years, many researchers assumed that %s. However, %s %s. %s found that %s. Taken together, these findings suggest that ______" % (
        r["old"], p["team"][0].lower() + p["team"][1:], r["meth"], cap(p["they"]), r["find"])
    q = "%s<br><br>Which choice most logically completes the text?" % text
    return mcq(q, r["impl"] + ".", [r["old"] + ".", r["over"] + ".", other(R, r, "impl") + "."],
               "The finding challenges the earlier assumption and points to this conclusion: <b>%s.</b>" % r["impl"])


def inferences(G):
    sets = G.sets([(1, infer)])
    body = lesson(
        "<p>An inference question gives an unfinished text. Choose the conclusion that <b>must follow</b> from what the text says — not something that might be true, "
        "and not something stronger than the evidence.</p>"
        "<p>Use the structure: if the text describes an old view and then new evidence, the ending usually says what the new evidence shows.</p>",
        [("Volunteers who slept remembered more. This suggests that …", ["less sleep, worse memory"], "giving up sleep may hurt recall"),
         ("Old view: villages used only local stone. New: blades came from far away.", ["challenge"], "larger trade network"),
         ("Wrong: 'every tool came from inland'", ["too strong"], "overstatement")],
        ["Choosing an ending that repeats the old view the text has just challenged.",
         "Choosing an ending that is stronger than the evidence (all, never, proves).",
         "Choosing an ending about a different topic."])
    return dict(short="Inferences", title="SAT Reading and Writing: Inferences",
                meta="SAT Reading and Writing practice: 1000 Inferences questions on completing short texts with the most logical conclusion, with every answer explained.",
                kb="Choose what must follow from the text",
                ks="Follow the logic of the text to its end. Reject endings that repeat the old view, go beyond the evidence or change the topic.",
                std="Draw reasonable inferences based on explicit and implicit information in a text",
                body=body, sets=sets,
                faq=[("How is an inference different from a guess?", "An inference follows from the evidence in the text; a guess needs information the text does not give."),
                     ("What do inference questions look like on the SAT?", "A short text ends with a blank, and you choose the most logical completion."),
                     ("What if two endings seem possible?", "Choose the one that is closest to the evidence and makes no extra assumptions.")])


# ============================================================ 6. text structure and purpose
ROLES = {"bg": "It provides background information about the topic of the study.",
         "hyp": "It presents the hypothesis that the researchers set out to test.",
         "meth": "It describes the method the researchers used to test their hypothesis.",
         "find": "It reports the main result of the study.",
         "impl": "It explains what the researchers concluded from their results."}


def struct(R, lv):
    r = R.choice(REC)
    p = setup(R, r)
    k = pick(R, TIER(lv, ("under",), ("under", "purpose"), ("under", "purpose", "old"), ("old", "purpose", "under")))
    if k == "under":
        parts = ["bg", "hyp", "meth", "find", "impl"]
        s = passage(R, r, p, parts)
        i = R.randrange(5)
        s[i] = "<u>%s</u>" % s[i]
        ans = ROLES[parts[i]]
        wr = [ROLES[x] for x in parts if x != parts[i]]
        R.shuffle(wr)
        return mcq("%s<br><br>Which choice best describes the function of the underlined sentence in the text as a whole?" % " ".join(s), ans, wr,
                   "Look at what the sentence does in the text: <b>%s</b>" % ans)
    if k == "purpose":
        s = " ".join(passage(R, r, p, ("bg", "hyp", "meth", "find")))
        ans = "To describe a study that tested whether %s" % r["hyp"]
        wr = ["To argue that %s" % r["old"], "To explain why %s" % r["weak"], "To criticize a study claiming that %s" % r["over"]]
        return mcq("%s<br><br>Which choice best states the main purpose of the text?" % s, ans, wr,
                   "The text gives background, a hypothesis, a method and a result: its purpose is <b>%s</b>." % (ans[0].lower() + ans[1:]))
    # old view, then the study
    s = "Many people have long believed that %s. %s %s. %s found that %s." % (r["old"], p["team"], r["meth"], cap(p["they"]), r["find"])
    ans = "It presents a common belief and then describes a study whose results challenge it."
    wr = ["It describes a study and then explains why its results confirm a common belief.", "It compares two methods that researchers have used to study the same question.",
          "It presents a problem and then argues that the problem cannot be solved."]
    return mcq("%s<br><br>Which choice best describes the overall structure of the text?" % s, ans, wr,
               "The first sentence states an old belief; the rest describes a study whose result goes against it: <b>%s</b>" % ans)


def text_structure(G):
    sets = G.sets([(1, struct)])
    body = lesson(
        "<p>Text Structure and Purpose questions ask what a text — or one sentence in it — <b>does</b>, not what it says. Label each sentence as you read: "
        "background, claim or hypothesis, method, result, conclusion, or a contrasting view.</p>"
        "<p>For an underlined sentence, ask how it connects to the sentences around it. For the purpose of the whole text, choose the verb that fits: describe, argue, explain, compare.</p>",
        [("'To test this idea, they recorded birds in twenty parks.'", ["how they tested"], "describes the method"),
         ("'For years, people believed …' then a new study", ["contrast"], "presents a belief and challenges it"),
         ("Background → hypothesis → method → result", ["purpose"], "to describe a study")],
        ["Describing what a sentence says instead of what it does.",
         "Choosing 'argue' when the text only describes a study.",
         "Missing a contrast signal such as however or for years."])
    return dict(short="Text Structure and Purpose", title="SAT Reading and Writing: Text Structure and Purpose",
                meta="SAT Reading and Writing practice: 1000 Text Structure and Purpose questions on the function of sentences and the purpose and structure of short texts.",
                kb="Ask what the sentence does, not what it says",
                ks="Label sentences as background, hypothesis, method, result or conclusion. The purpose of the text is usually to describe, argue, explain or compare.",
                std="Analyze the structure of a text and the purpose or function of its parts",
                body=body, sets=sets,
                faq=[("How do I find the function of an underlined sentence?", "Read the sentences before and after it and decide what role it plays: background, method, result or conclusion."),
                     ("What is the difference between purpose and main idea?", "The main idea is what the text says; the purpose is why the author wrote it."),
                     ("Are these questions about literature too?", "Yes, on the real test some texts are stories or poems, but the method of labeling each part works the same way.")])


# ============================================================ 7. cross-text connections
def cross(R, lv):
    r = R.choice(REC)
    p = setup(R, r)
    f2, l2, g2 = who(R)
    t1 = "<b>Text 1</b><br>%s Many %ss have concluded that %s. As %s %s, %s, put it, the evidence for this view &quot;seems hard to dispute.&quot;" % (
        r["bg"], r["role"], r["old"], f2, l2, art(r["role"]))
    t2 = "<b>Text 2</b><br>%s %s. %s found that %s." % (p["team"], r["meth"], cap(p["they"]), r["find"])
    k = pick(R, TIER(lv, ("relate",), ("relate", "respond"), ("respond", "relate", "agree"), ("respond", "agree", "relate")))
    nm = p["last"] if p["solo"] else "the researchers in Text 2"
    if k == "relate":
        ans = "Text 2 presents evidence that challenges the view described in Text 1."
        wr = ["Text 2 presents evidence that supports the view described in Text 1.", "Text 2 explains the history of the view described in Text 1.",
              "Text 2 restates the view described in Text 1 in different words."]
        return mcq("%s<br><br>%s<br><br>Which choice best describes how Text 2 relates to Text 1?" % (t1, t2), ans, wr,
                   "Text 1 states that %s; Text 2 reports that %s, which goes against it. <b>%s</b>" % (r["old"], r["find"], ans))
    if k == "respond":
        ans = "By arguing that the finding that %s challenges that view" % r["find"]
        wr = ["By agreeing that %s, since the finding in Text 2 supports that view" % r["old"], "By claiming that the finding in Text 2 proves that %s" % r["over"],
              "By noting that %s, which shows that the view in Text 1 is correct" % r["weak"]]
        return mcq("%s<br><br>%s<br><br>Based on the texts, how would %s most likely respond to the view of the %ss in Text 1?" % (t1, t2, nm, r["role"]), ans, wr,
                   "Text 2's result contradicts Text 1's conclusion, so the response would point to it: <b>%s</b>." % (ans[0].lower() + ans[1:]))
    ans = "Text 1 and Text 2 are both concerned with %s." % r["sub"]
    wr = ["Text 1 and Text 2 reach the same conclusion about %s." % r["sub"], "Text 2 shows that the method described in Text 1 was flawed.",
          "Text 1 and Text 2 both conclude that %s." % r["over"]]
    return mcq("%s<br><br>%s<br><br>Which choice best describes something the two texts have in common?" % (t1, t2), ans, wr,
               "The texts disagree, but they discuss the same subject: <b>%s</b>" % ans)


def cross_text(G):
    sets = G.sets([(1, cross)])
    body = lesson(
        "<p>Read Text 1 and write a few words about its claim. Then read Text 2 and decide: does it <b>agree</b>, <b>disagree</b>, add a <b>qualification</b> or give an <b>example</b>? "
        "Most SAT pairs disagree: Text 2 brings new evidence against Text 1.</p>"
        "<p>When asked how the author of Text 2 would respond to Text 1, base the answer on Text 2's evidence, not on your own opinion.</p>",
        [("Text 1: the villages used only local stone. Text 2: blades came from far away.", ["disagree"], "Text 2 challenges Text 1"),
         ("How would Text 2's author respond?", ["point to the new evidence"], "the finding challenges that view"),
         ("What do both texts share?", ["topic"], "the same subject, different conclusions")],
        ["Assuming the texts agree because they discuss the same topic.",
         "Answering with the author's general topic instead of the specific claim.",
         "Using outside opinions instead of the evidence in Text 2."])
    return dict(short="Cross-Text Connections", title="SAT Reading and Writing: Cross-Text Connections",
                meta="SAT Reading and Writing practice: 1000 Cross-Text Connections questions on how two short texts relate and how one author would respond to another.",
                kb="Agree, disagree, qualify or give an example?",
                ks="Note the claim in Text 1, then decide how Text 2 relates to it. Base any 'response' on Text 2's own evidence.",
                std="Draw connections between two topically related texts, including how one author would respond to another",
                body=body, sets=sets,
                faq=[("How many paired texts are on the SAT?", "Usually one or two in each Reading and Writing module."),
                     ("What is the most common relationship?", "Text 2 presents evidence that challenges or qualifies the claim in Text 1."),
                     ("Should I read both texts before the question?", "Yes, and summarize each one in a few words first.")])


# ============================================================ 8. rhetorical synthesis
def synth(R, lv):
    r = R.choice(REC)
    f, l, girl = who(R)
    full = "%s %s" % (f, l)
    she = "she" if girl else "he"
    her = "her" if girl else "his"
    notes = ["%s is %s." % (full, art(r["role"])), r["bg"], "%s hypothesized that %s." % (l, r["hyp"]), "To test this idea, %s %s." % (she, r["meth"]),
             "%s found that %s." % (cap(she), r["find"])]
    goal = R.choice(("finding", "method", "intro", "hyp", "contrast"))
    S = {"finding": "%s, %s, found that %s." % (full, art(r["role"]), r["find"]),
         "method": "To test %s hypothesis, %s %s." % (her, l, r["meth"]),
         "intro": "%s, %s, has studied %s." % (full, art(r["role"]), r["sub"]),
         "hyp": "%s hypothesized that %s." % (full, r["hyp"]),
         "contrast": "Although many once believed that %s, %s found that %s." % (r["old"], full, r["find"])}
    G = {"finding": "emphasize the result of %s's study" % l, "method": "describe how %s tested %s hypothesis" % (l, her),
         "intro": "introduce %s and the subject of %s research to an audience unfamiliar with it" % (full, her), "hyp": "present %s's hypothesis" % l,
         "contrast": "contrast an earlier view with %s's finding" % l}
    if goal == "contrast":
        notes.insert(1, "Many once believed that %s." % r["old"])
    ans = S[goal]
    wr = [S[x] for x in ("finding", "method", "intro", "hyp", "contrast") if x != goal]
    R.shuffle(wr)
    q = "While researching a topic, a student has taken the following notes:<ul>%s</ul>The student wants to %s. Which choice most effectively uses relevant information from the notes to accomplish this goal?" % (
        "".join("<li>%s</li>" % n for n in notes), G[goal])
    return mcq(q, ans, wr[:3], "The goal is to %s. Only this sentence does that: <b>%s</b>" % (G[goal], ans))


def rhetorical_synthesis(G):
    sets = G.sets([(1, synth)])
    body = lesson(
        "<p>Rhetorical Synthesis questions give a list of notes and a goal. <b>Read the goal first</b> — it tells you exactly what the sentence must do. "
        "Every choice is accurate; only one does what the goal asks.</p>"
        "<ul><li>Emphasize a result → the choice states the finding.</li><li>Describe a method → the choice explains how the study was done.</li>"
        "<li>Introduce to an unfamiliar audience → the choice names the person and explains who they are.</li><li>Contrast → the choice uses although, while or but to set two ideas against each other.</li></ul>",
        [("Goal: emphasize the result", ["look for 'found that'"], "the finding sentence"),
         ("Goal: describe the method", ["look for how the study was done"], "the method sentence"),
         ("Goal: contrast an old view with a new finding", ["look for although"], "the contrast sentence")],
        ["Choosing the choice with the most information instead of the one that meets the goal.",
         "Reading the notes before the goal and losing track of what is asked.",
         "Choosing an accurate sentence that answers a different goal."])
    return dict(short="Rhetorical Synthesis", title="SAT Reading and Writing: Rhetorical Synthesis",
                meta="SAT Reading and Writing practice: 1000 Rhetorical Synthesis questions on using notes to write a sentence that meets a specific goal, with explanations.",
                kb="Read the goal first",
                ks="All choices are accurate. Pick the one that does exactly what the goal says: emphasize a result, describe a method, introduce, or contrast.",
                std="Strategically integrate information and data from notes to meet specified rhetorical goals",
                body=body, sets=sets,
                faq=[("Do I need to read all the notes?", "Read the goal first, then skim the notes. The answer depends mostly on the goal."),
                     ("Why are all the choices accurate?", "Because the question tests whether the sentence meets the goal, not whether it is true."),
                     ("Are these questions hard?", "They are usually quick once you match the goal word (emphasize, describe, introduce, contrast) to the choice.")])


UNITS = [("central-ideas-and-details", 1, central_ideas, INFO, "Central Ideas and Details"),
         ("command-of-evidence-textual", 2, textual_evidence, INFO, "Command of Evidence: Textual"),
         ("command-of-evidence-quantitative", 3, quantitative_evidence, INFO, "Command of Evidence: Quantitative"),
         ("inferences", 4, inferences, INFO, "Inferences"),
         ("text-structure-and-purpose", 6, text_structure, CRAFT, "Text Structure and Purpose"),
         ("cross-text-connections", 7, cross_text, CRAFT, "Cross-Text Connections"),
         ("rhetorical-synthesis", 8, rhetorical_synthesis, EXP, "Rhetorical Synthesis")]
