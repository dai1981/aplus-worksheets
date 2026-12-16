# -*- coding: utf-8 -*-
"""
CBSE Class 10 English (184), Section B grammar, for cbse_exam: subject–verb concord, modals, reported speech
(own makers here) plus the grammar makers of en_core with the English pack en_en (tenses, determiners, reported speech).
Indian names; sentences from everyday Indian school life.
"""
import re
from sci_common import item as _item


def item(q, a, ws, e):
    try:
        return _item(q, a, ws, e)
    except AssertionError:
        return None
from in_common import GIRLS, BOYS
import en_core

# en_core writes Western names and places; the CBSE units use Indian ones
WEST = {"g": list(en_core.GIRLS), "b": list(en_core.BOYS)}
en_core.GIRLS[:] = GIRLS[:16]
en_core.BOYS[:] = BOYS[:16]
en_core.TOWNS[:] = ["Delhi", "Mumbai", "Pune", "Jaipur", "Lucknow", "Chennai", "Kochi", "Bhopal", "Patna", "Indore", "Mysuru", "Shimla"]
_SWAP = {}
for i, w in enumerate(WEST["g"]):
    _SWAP[w] = GIRLS[16 + i % max(1, len(GIRLS) - 16)] if len(GIRLS) > 16 else GIRLS[i % len(GIRLS)]
for i, w in enumerate(WEST["b"]):
    _SWAP[w] = BOYS[16 + i % max(1, len(BOYS) - 16)] if len(BOYS) > 16 else BOYS[i % len(BOYS)]
_SWAP_RE = re.compile(r"\b(%s)\b" % "|".join(sorted(_SWAP, key=len, reverse=True)))
_FIX = [("£", "₹"), ("in Year 7", "in Class 7"), ("Year ", "Class "), ("pounds", "rupees"), ("Christmas", "Diwali"), ("the King", "the Prime Minister"),
        ("football", "football"), ("Mr Smith", "Mr Sharma"), ("Mrs Brown", "Mrs Iyer")]


def efix(t):
    t = _SWAP_RE.sub(lambda m: _SWAP[m.group(1)], t)
    for a, b in _FIX:
        t = t.replace(a, b)
    return t


def epost(it):
    if not it:
        return None
    it["q"], it["e"] = efix(it["q"]), efix(it["e"])
    it["c"] = [efix(c) for c in it["c"]]
    if len(set(it["c"])) != 4:
        return None
    return it

BL = "____"


def _nm(R, subj=""):
    if " her " in subj + " ":
        return R.choice(GIRLS)
    if " his " in subj + " ":
        return R.choice(BOYS)
    return R.choice(GIRLS + BOYS)


# ------------------------------------------------------------------ subject–verb concord
SV_BE = ("is", "are", "am", "be")
SV_HAVE = ("has", "have", "having", "to have")


def _fam(v):
    """(singular, plural, wrong1, wrong2) for a verb"""
    if v == "be":
        return SV_BE
    if v == "have":
        return SV_HAVE
    if v == "do":
        return ("does", "do", "doing", "to do")
    s = v + ("es" if v.endswith(("s", "sh", "ch", "x", "o")) else "s")
    if v.endswith("y") and v[-2] not in "aeiou":
        s = v[:-1] + "ies"
    ing = (v[:-1] if v.endswith("e") and not v.endswith("ee") else v) + "ing"
    return (s, v, ing, "to " + v)


# (subject, singular?, kind, rule)  kind: p = people, t = thing, a = amount
_R = {
 "each": "‘each of’ + plural noun takes a singular verb", "every": "‘every … and every …’ takes a singular verb",
 "one": "‘one of’ + plural noun: the subject is ‘one’, so the verb is singular", "neither": "‘neither of’ takes a singular verb in formal English",
 "either": "‘either of’ takes a singular verb", "indef": "everyone, everybody, nobody and someone take a singular verb",
 "anum": "‘a number of’ (= many) takes a plural verb", "thenum": "‘the number of’ takes a singular verb",
 "news": "‘news’ looks plural but takes a singular verb", "subj": "subjects such as mathematics, physics and economics take a singular verb",
 "plur": "this noun is always plural", "pair": "with ‘a pair of’ the verb agrees with ‘pair’ (singular)",
 "unc": "an uncountable noun takes a singular verb", "one_idea": "two nouns that make one idea take a singular verb",
 "and": "two subjects joined by ‘and’ take a plural verb", "along": "with ‘along with / as well as / together with’ the verb agrees with the first subject",
 "near": "with ‘either … or / neither … nor / not only … but also’ the verb agrees with the nearer subject",
 "amt": "an amount of time, money or distance taken as one sum takes a singular verb", "coll": "a collective noun acting as one group takes a singular verb",
 "many": "‘many a’ + singular noun takes a singular verb", "part": "with ‘most / some / half / all of’ the verb agrees with the noun after ‘of’",
 "head": "the verb agrees with the head noun, not with the noun after ‘of’", "the_adj": "‘the’ + adjective for a group of people takes a plural verb",
 "people": "‘people’ is plural",
}
SUBJ = [
 ("Each of the students", 1, "p", "each"), ("Every boy and every girl in the class", 1, "p", "every"), ("Each boy and each girl", 1, "p", "every"),
 ("One of my cousins", 1, "p", "one"), ("One of the players", 1, "p", "one"), ("Neither of the boys", 1, "p", "neither"), ("Either of my sisters", 1, "p", "either"),
 ("Everyone in the hostel", 1, "p", "indef"), ("Nobody in our colony", 1, "p", "indef"), ("Somebody at the gate", 1, "p", "indef"), ("Everybody in my family", 1, "p", "indef"),
 ("A number of students", 0, "p", "anum"), ("A number of visitors", 0, "p", "anum"), ("The number of students in our school", 1, "n", "thenum"),
 ("The number of cars on the road", 1, "n", "thenum"),
 ("The news from the village", 1, "t", "news"), ("Mathematics", 1, "s", "subj"), ("Economics", 1, "s", "subj"), ("Physics", 1, "s", "subj"),
 ("The police", 0, "p", "plur"), ("The cattle in the field", 0, "c", "plur"), ("My spectacles", 0, "t", "plur"), ("These trousers", 0, "t", "plur"),
 ("A pair of scissors", 1, "t", "pair"), ("A pair of shoes", 1, "t", "pair"),
 ("The furniture in this room", 1, "t", "unc"), ("The information on the notice board", 1, "t", "unc"), ("Your luggage", 1, "t", "unc"), ("The advice of the doctor", 1, "t", "unc"),
 ("Bread and butter", 1, "f", "one_idea"), ("Rice and dal", 1, "f", "one_idea"),
 ("{n} and her brother", 0, "p", "and"), ("The principal and the teachers", 0, "p", "and"), ("My father and my uncle", 0, "p", "and"),
 ("The captain, along with his players,", 1, "p", "along"), ("The teacher, as well as her students,", 1, "p", "along"), ("The students, together with their teacher,", 0, "p", "along"),
 ("{n}, along with her parents,", 1, "p", "along"),
 ("Either {n} or her friends", 0, "p", "near"), ("Neither the players nor the coach", 1, "p", "near"), ("Not only the boys but also their sister", 1, "p", "near"),
 ("Neither {n} nor his parents", 0, "p", "near"), ("Either the teacher or the students", 0, "p", "near"), ("Neither my friends nor I", None, "p", "near"),
 ("Ten kilometres", 1, "a", "amt"), ("Five hundred rupees", 1, "m", "amt"), ("Two hours", 1, "h", "amt"),
 ("The committee", 1, "p", "coll"), ("The jury", 1, "p", "coll"), ("Our team", 1, "p", "coll"),
 ("Many a student", 1, "p", "many"), ("Many a soldier", 1, "p", "many"),
 ("Most of the water in the tank", 1, "w", "part"), ("Most of the books in the library", 0, "b", "part"), ("Some of the milk", 1, "w", "part"),
 ("Half of the mangoes", 0, "f", "part"), ("All of the students", 0, "p", "part"), ("All of the rice", 1, "f", "part"),
 ("The quality of these mangoes", 1, "q", "head"), ("The box of pencils", 1, "b", "head"), ("The leaves of the neem tree", 0, "l", "head"),
 ("The colour of the walls", 1, "q", "head"), ("The price of vegetables", 1, "m", "head"), ("The players in the team", 0, "p", "head"),
 ("The rich", 0, "p", "the_adj"), ("The poor", 0, "p", "the_adj"), ("The people of this town", 0, "p", "people"),
]
# (verb, rest, kinds that suit)
REST = [
 ("be", "ready for the exam.", "p"), ("be", "in the next room.", "pbt"), ("be", "very helpful.", "pts"), ("be", "important to us.", "stq"),
 ("have", "a lot of work to finish.", "p"), ("have", "already left for Delhi.", "p"), ("want", "to visit Jaipur.", "p"), ("like", "spicy food.", "p"),
 ("know", "the answer.", "p"), ("go", "to the market every Sunday.", "p"), ("make", "a lot of noise.", "pc"), ("need", "more time.", "p"),
 ("look", "very new.", "tb"), ("cost", "too much.", "tmb"), ("seem", "to be correct.", "t"), ("be", "my favourite subject.", "s"),
 ("be", "on the table.", "fbt"), ("be", "enough for a long walk.", "a"), ("be", "a long time to wait.", "h"), ("be", "not enough for the trip.", "m"),
 ("be", "going up every year.", "nm"), ("be", "good for health.", "f"), ("be", "not fit for drinking.", "w"), ("be", "grazing near the river.", "c"),
 ("have", "turned yellow.", "l"), ("be", "falling in autumn.", "l"), ("be", "not good this year.", "q"), ("be", "fading.", "q"),
 ("do", "not need any help.", "p"), ("teach", "us patience.", "s"), ("have", "a lot of pages.", "b"), ("be", "kept in the cupboard.", "b"),
]


def _fit(subj, rest):
    return subj[2] in rest[2]


def _pick(R):
    for _ in range(50):
        sj, rs = R.choice(SUBJ), R.choice(REST)
        if _fit(sj, rs):
            return sj, rs
    return None, None


def _forms(sj, rs):
    f = _fam(rs[0])
    if sj[1] is None:  # Neither my friends nor I + be
        if rs[0] == "be":
            return "am", [x for x in ("is", "are", "be") ]
        return f[1], [f[0], f[2], f[3]]
    good = f[0] if sj[1] else f[1]
    return good, [x for x in f if x != good]


def sva(R, lv):
    sj, rs = _pick(R)
    if not sj:
        return None
    subj = sj[0].replace("{n}", _nm(R, sj[0]))
    why = _R[sj[3]]
    good, ws = _forms(sj, rs)
    if R.random() < 0.5:
        q = "Fill in the blank with the correct form of the verb: %s %s %s" % (subj, BL, rs[1])
        return item(q, good, ws[:3], "%s: %s %s %s" % (why[0].upper() + why[1:], subj, good, rs[1]))
    right = "%s %s %s" % (subj, good, rs[1])
    wrongs = ["%s %s %s" % (subj, ws[0], rs[1])]
    for _ in range(40):
        sj2, rs2 = _pick(R)
        if not sj2 or sj2[0] == sj[0] or sj2[1] is None:
            continue
        g2, w2 = _forms(sj2, rs2)
        bad = _fam(rs2[0])[1] if sj2[1] else _fam(rs2[0])[0]
        w = "%s %s %s" % (sj2[0].replace("{n}", _nm(R, sj2[0])), bad, rs2[1])
        if w not in wrongs:
            wrongs.append(w)
        if len(wrongs) == 3:
            break
    if len(wrongs) < 3:
        return None
    return item("Which sentence shows correct subject–verb agreement?", right, wrongs, "%s: %s" % (why[0].upper() + why[1:], right))


def sva_error(R, lv):
    sj, rs = _pick(R)
    if not sj or sj[1] is None:
        return None
    subj = sj[0].replace("{n}", _nm(R, sj[0]))
    good, ws = _forms(sj, rs)
    bad = ws[0]
    q = "Choose the correction for the error in this sentence: “%s %s %s”" % (subj, bad, rs[1])
    opts = ["%s → %s" % (bad, x) for x in ws[1:3]] + ["no error"]
    w = _R[sj[3]]
    return item(q, "%s → %s" % (bad, good), opts, "%s, so the verb is ‘%s’." % (w[0].upper() + w[1:], good))


# ------------------------------------------------------------------ modals
# (sentence with ____, answer, function, wrong modals)
MOD = [
    ("Students {b} wear their uniform on all school days. It is a rule.", "must", "obligation", ["might", "may", "could"]),
    ("You {b} not use your mobile phone during the exam.", "must", "prohibition", ["need", "would", "can"]),
    ("Visitors {b} not park their cars in front of the gate.", "must", "prohibition", ["need", "would", "might"]),
    ("You {b} take an umbrella; it may rain this afternoon.", "should", "advice", ["must not", "would", "need not"]),
    ("You {b} see a doctor about that cough.", "should", "advice", ["may", "would", "need"]),
    ("{n} {b} swim when she was only five.", "could", "ability in the past", ["can", "must", "should"]),
    ("My grandfather is eighty, but he {b} still read without glasses.", "can", "ability", ["must", "should", "would"]),
    ("{b} I borrow your pen for a minute, please?", "May", "polite permission", ["Must", "Should", "Need"]),
    ("{b} you please pass me the salt?", "Could", "polite request", ["Must", "Should", "Need"]),
    ("You {b} come to school tomorrow; it is a holiday.", "need not", "absence of necessity", ["must not", "should not", "cannot"]),
    ("The sky is dark. It {b} rain at any moment.", "may", "possibility", ["must", "need", "should"]),
    ("He has been working all night. He {b} be very tired.", "must", "strong deduction", ["need", "shall", "may not"]),
    ("That {b} be {n}; she is in Chennai this week.", "cannot", "impossibility", ["need not", "should", "must"]),
    ("{b} we go for a walk after dinner?", "Shall", "suggestion", ["Must", "Need", "Would"]),
    ("If I were rich, I {b} build a school in my village.", "would", "imagined result", ["shall", "must", "can"]),
    ("You {b} have told me about the test; I would have studied.", "should", "regret about the past", ["must", "can", "may"]),
    ("When I was young, I {b} walk five kilometres to school.", "would", "past habit", ["should", "must", "shall"]),
    ("We {b} respect our elders.", "ought to", "moral duty", ["need", "may", "would"]),
    ("{n} {b} finish the project by Friday, so she is working late.", "has to", "obligation from outside", ["may", "would", "might"]),
    ("I {b} get up early yesterday because I had a train to catch.", "had to", "past obligation", ["must", "should", "need"]),
    ("The doctor says I {b} eat less sugar.", "should", "advice", ["may", "can", "would"]),
    ("{b} you help me carry this box?", "Will", "request", ["Must", "Need", "Shall"]),
    ("I {b} help you with your homework if you like.", "can", "offer", ["must", "need", "ought"]),
    ("With hard work, you {b} pass the exam easily.", "can", "possibility", ["must", "need", "ought"]),
    ("We {b} not waste water; it is precious.", "should", "advice", ["need", "can", "might"]),
    ("Passengers {b} not lean out of the window of a moving train.", "must", "prohibition", ["need", "might", "would"]),
    ("{n} {b} be at home now; her bag is here.", "must", "strong deduction", ["need", "shall", "ought"]),
    ("The parcel {b} arrive tomorrow, but I am not sure.", "might", "weak possibility", ["must", "need", "shall"]),
    ("You {b} be quiet in the library.", "must", "obligation", ["might", "would", "may"]),
    ("{b} I come in, ma’am?", "May", "permission", ["Must", "Should", "Would"]),
    ("You {b} not shout; I can hear you clearly.", "need", "absence of necessity", ["must", "may", "would"]),
    ("I wish I {b} speak French.", "could", "unreal ability", ["can", "must", "shall"]),
    ("{n} {b} have taken the bus; the car is still here.", "must", "deduction about the past", ["should", "need", "shall"]),
    ("You {b} have seen {n} at the mall; she was in class all day.", "cannot", "impossibility in the past", ["must", "should", "need"]),
    ("Children {b} not play with fire.", "should", "advice", ["need", "can", "might"]),
    ("He {b} lift that heavy box by himself; it is too heavy.", "cannot", "inability", ["need not", "should", "must"]),
    ("Our team {b} win the match if they practise hard.", "may", "possibility", ["must", "need", "ought"]),
    ("All candidates {b} bring their admit cards.", "must", "obligation", ["might", "may", "would"]),
    ("{b} you like a cup of tea?", "Would", "polite offer", ["Must", "Should", "Need"]),
    ("It is late. We {b} leave now.", "had better", "strong advice", ["could have", "would", "might"]),
    ("I {b} finish this work before I go home.", "must", "personal obligation", ["might", "may", "would"]),
    ("You {b} buy a new bag; the old one is fine.", "need not", "absence of necessity", ["must not", "cannot", "should not"]),
    ("{n} {b} come to the party; she hasn’t decided yet.", "may", "possibility", ["must", "need", "shall"]),
    ("Long live the President! {b} God bless you!", "May", "wish", ["Can", "Must", "Shall"]),
    ("Drivers {b} stop at a red light.", "must", "obligation", ["might", "may", "would"]),
]
MODS = ["must", "should", "can", "could", "may", "might", "would", "shall", "need not", "ought to", "has to", "had to", "cannot", "will", "had better"]


def modal_fill(R, lv):
    s, a, fn, ws = R.choice(MOD)
    n = _nm(R)
    q = "Fill in the blank with a suitable modal: " + s.replace("{b}", BL).replace("{n}", n)
    return item(q, a, ws, "‘%s’ shows %s: %s" % (a, fn, s.replace("{b}", a).replace("{n}", n)))


FUNCS = sorted({x[2] for x in MOD})


def modal_func(R, lv):
    s, a, fn, ws = R.choice(MOD)
    n = _nm(R)
    sent = s.replace("{b}", "<u>%s</u>" % a).replace("{n}", n)
    near = {"obligation": ["advice", "possibility", "permission"], "prohibition": ["absence of necessity", "advice", "possibility"],
            "advice": ["obligation", "permission", "ability"], "possibility": ["obligation", "permission", "ability"]}
    pool = [f for f in FUNCS if f != fn and not (f in fn or fn in f)]
    wr = [f for f in near.get(fn, []) if f in pool] or []
    while len(wr) < 3:
        x = R.choice(pool)
        if x not in wr:
            wr.append(x)
    return item("What does the underlined modal express? %s" % sent, fn, wr[:3], "‘%s’ here shows %s." % (a, fn))


# ------------------------------------------------------------------ reported speech (commands, requests, statements, questions)
CMD = [  # (speaker, listener, words, kind, reported action)
    ("The teacher", "the students", "Please keep quiet.", "requested", "to keep quiet"),
    ("The teacher", "the students", "Open your books to page 20.", "told", "to open their books to page 20"),
    ("Mother", "me", "Don’t play in the sun.", "told", "not to play in the sun"),
    ("The doctor", "the patient", "Take this medicine twice a day.", "advised", "to take that medicine twice a day"),
    ("The coach", "the players", "Run around the ground five times.", "ordered", "to run around the ground five times"),
    ("{n}", "her friend", "Please lend me your notes.", "requested", "to lend her her notes"),
    ("The officer", "the soldiers", "Stand in a line.", "ordered", "to stand in a line"),
    ("The principal", "the students", "Do not litter the school campus.", "told", "not to litter the school campus"),
    ("Father", "me", "Switch off the fan before you leave.", "told", "to switch off the fan before I left"),
    ("The librarian", "us", "Please return the books on time.", "requested", "to return the books on time"),
    ("The guide", "the tourists", "Don’t touch the paintings.", "warned", "not to touch the paintings"),
    ("Grandmother", "{n}", "Drink a glass of milk every night.", "advised", "to drink a glass of milk every night"),
    ("The traffic policeman", "the driver", "Show me your licence.", "ordered", "to show him his licence"),
    ("{n}", "the shopkeeper", "Please give me a kilo of sugar.", "requested", "to give her a kilo of sugar"),
    ("The teacher", "{n}", "Don’t be late again.", "warned", "not to be late again"),
    ("The captain", "the team", "Let’s practise after school.", "suggested", "that they should practise after school"),
]


def rep_cmd(R, lv):
    sp, li, w, kind, act = R.choice(CMD)
    n = _nm(R)
    sp, li = sp.replace("{n}", n), li.replace("{n}", n)
    if kind == "suggested":
        good = "%s suggested %s." % (sp, act)
        ws = ["%s suggested %s to practise after school." % (sp, li), "%s told %s let’s practise after school." % (sp, li), "%s suggested that let them practise after school." % sp]
    else:
        good = "%s %s %s %s." % (sp, kind, li, act)
        other = {"requested": "ordered", "told": "requested", "advised": "ordered", "ordered": "requested", "warned": "requested"}[kind]
        ws = ["%s said to %s %s." % (sp, li, w.rstrip(".").lower() if not w.startswith("Don’t") else "don’t " + w[6:].rstrip(".")),
              "%s %s %s that %s." % (sp, kind, li, act[3:] if act.startswith("to ") else act),
              "%s %s %s %s." % (sp, kind, li, act.replace("not to ", "to not ") if "not to" in act else act.replace("to ", "", 1))]
    return item("Report the following: %s said to %s, “%s”" % (sp, li, w), good, ws,
                "A command or request is reported with told/ordered/requested/advised/warned + person + to + base form (not to for a negative)." if kind != "suggested"
                else "‘Let’s …’ is reported with suggested that … should …")


STAT = [  # direct, reported clause (she), tense rule
    ("I am busy today.", "she was busy that day", "am → was; today → that day"),
    ("I will help you tomorrow.", "she would help me the next day", "will → would; tomorrow → the next day"),
    ("I have finished my homework.", "she had finished her homework", "has/have → had + past participle"),
    ("I saw a tiger yesterday.", "she had seen a tiger the day before", "simple past → past perfect; yesterday → the day before"),
    ("I can speak three languages.", "she could speak three languages", "can → could"),
    ("We are going to Shimla next week.", "they were going to Shimla the following week", "are going → were going; next week → the following week"),
    ("I am reading a novel now.", "she was reading a novel then", "present continuous → past continuous; now → then"),
    ("I may visit Goa this summer.", "she might visit Goa that summer", "may → might; this → that"),
    ("I live here with my parents.", "she lived there with her parents", "simple present → simple past; here → there"),
    ("I must leave early.", "she had to leave early", "must → had to"),
    ("I bought this dress last week.", "she had bought that dress the previous week", "past → past perfect; this → that; last week → the previous week"),
    ("I have been waiting for an hour.", "she had been waiting for an hour", "present perfect continuous → past perfect continuous"),
    ("I am not feeling well today.", "she was not feeling well that day", "am → was; today → that day"),
    ("I will call you tonight.", "she would call me that night", "will → would; tonight → that night"),
    ("I don’t like loud music.", "she didn’t like loud music", "don’t → didn’t"),
    ("I was reading when you called.", "she had been reading when I called", "past continuous → past perfect continuous"),
    ("I can’t find my glasses.", "she couldn’t find her glasses", "can’t → couldn’t; my → her"),
    ("I have lost my ticket.", "she had lost her ticket", "have lost → had lost; my → her"),
    ("We shall start the work now.", "they would start the work then", "shall → would; now → then"),
    ("I met your brother at the market.", "she had met my brother at the market", "met → had met; your → my"),
]


def rep_stat(R, lv):
    d, r, rule = R.choice(STAT)
    n = R.choice(GIRLS)
    good = "%s said that %s." % (n, r)
    nob = d.rstrip(".").replace("I am", "she is").replace("I ", "she ").replace("We ", "they ").replace("my ", "her ")
    wrongs = []
    for w in ("%s said that %s." % (n, nob), "%s said that %s." % (n, d.rstrip(".") if d.startswith("I ") else d.rstrip(".")[0].lower() + d.rstrip(".")[1:]),
              "%s said that %s." % (n, r.replace("she ", "I ", 1).replace("they ", "we ", 1)), "%s said that %s." % (n, nob.replace("she ", "I ", 1))):
        if w != good and w not in wrongs:
            wrongs.append(w)
    if len(wrongs) < 3:
        return None
    wrongs = wrongs[:3]
    return item("%s said, “%s” Choose the correct reported form." % (n, d), good, wrongs, "Backshift and change pronouns and time words: %s." % rule)


QS = [  # direct question, reported, reported with question word order (wrong)
    ("Where do you live?", "where I lived", "where did I live"), ("Are you coming to the party?", "if I was coming to the party", "if was I coming to the party"),
    ("What time is it?", "what time it was", "what time was it"), ("Have you seen my keys?", "if I had seen her keys", "if had I seen her keys"),
    ("Why are you crying?", "why I was crying", "why was I crying"), ("Can you help me with this sum?", "if I could help her with that sum", "if could I help her with that sum"),
    ("Did you watch the match yesterday?", "if I had watched the match the day before", "did I watch the match the day before"),
    ("When will the results be declared?", "when the results would be declared", "when would the results be declared"),
    ("Who broke the window?", "who had broken the window", "who has broken the window"), ("How did you solve this problem?", "how I had solved that problem", "how had I solved that problem"),
    ("Do you like mangoes?", "if I liked mangoes", "do I like mangoes"), ("Which book are you reading?", "which book I was reading", "which book was I reading"),
    ("Where is the post office?", "where the post office was", "where was the post office"), ("How old is your brother?", "how old my brother was", "how old was my brother"),
    ("What are you doing?", "what I was doing", "what was I doing"), ("Will you come with me?", "if I would go with her", "if would I go with her"),
    ("Why did you miss the bus?", "why I had missed the bus", "why had I missed the bus"), ("Is this your bag?", "if that was my bag", "if was that my bag"),
    ("How much does this book cost?", "how much that book cost", "how much did that book cost"), ("Where have you kept my phone?", "where I had kept her phone", "where had I kept her phone"),
]


def rep_q(R, lv):
    d, r, inv = R.choice(QS)
    n = R.choice(GIRLS)
    good = "%s asked me %s." % (n, r)
    wrongs = ["%s asked me %s." % (n, inv), "%s asked me that %s." % (n, r.replace("if ", "", 1)), "%s asked me %s" % (n, d[0].lower() + d[1:])]
    return item("%s said to me, “%s” Choose the correct reported form." % (n, d), good, wrongs,
                "In a reported question the word order is like a statement (subject before verb); a yes/no question uses ‘if’ or ‘whether’; the tense goes back.")


# ================================================================== tenses (own engine)
from en_core import s3, ing, past, pp, subjects, BE, WAS, HAVE, cap

TV = [("play", "cricket"), ("write", "a letter"), ("read", "the newspaper"), ("cook", "dinner"), ("watch", "a film"), ("clean", "the room"),
      ("paint", "the gate"), ("learn", "the poem by heart"), ("practise", "the song"), ("build", "a model of a bridge"), ("water", "the plants"),
      ("finish", "the project"), ("make", "tea"), ("buy", "vegetables"), ("teach", "the younger children"), ("fly", "kites"), ("draw", "a map of India"),
      ("repair", "the bicycle"), ("plant", "trees"), ("bake", "a cake"), ("wash", "the dishes"), ("sing", "a folk song"), ("solve", "the puzzle"),
      ("wear", "a raincoat"), ("feed", "the stray dogs"), ("pack", "the bags"), ("decorate", "the classroom"), ("visit", "the museum"), ("prepare", "the notes"),
      ("ride", "a scooter"), ("speak", "Tamil"), ("collect", "old newspapers"), ("type", "the report"), ("fix", "the tap"), ("sweep", "the floor")]
TN = {"spr": "simple present", "prc": "present continuous", "prp": "present perfect", "ppc": "present perfect continuous",
      "spa": "simple past", "pac": "past continuous", "pap": "past perfect", "pfc": "past perfect continuous",
      "sfu": "simple future", "fuc": "future continuous", "fup": "future perfect"}
# time markers: (tense, text, position) position: e = end, f = front, m = after the first auxiliary (adverb)
TM = [("spr", "every day", "e"), ("spr", "on Sundays", "e"), ("spr", "twice a week", "e"), ("spr", "every evening", "e"), ("spr", "usually", "a"), ("spr", "often", "a"),
      ("prc", "now", "e"), ("prc", "at the moment", "e"), ("prc", "right now", "e"), ("prc", "Look!", "x"),
      ("prp", "already", "m"), ("prp", "just", "m"), ("prp", "so far", "e"), ("prp", "recently", "e"), ("prp", "this week", "e"),
      ("ppc", "for two hours", "e"), ("ppc", "since morning", "e"), ("ppc", "since nine o’clock", "e"), ("ppc", "for the last forty minutes", "e"),
      ("spa", "yesterday", "e"), ("spa", "last week", "e"), ("spa", "two days ago", "e"), ("spa", "in 2019", "e"), ("spa", "last night", "e"),
      ("pac", "when the lights went out", "e"), ("pac", "at eight o’clock last night", "e"), ("pac", "when the guests arrived", "e"), ("pac", "while it was raining", "e"),
      ("pap", "before the guests arrived", "e"), ("pap", "before the bell rang", "e"), ("pap", "by the time we reached home", "e"),
      ("pfc", "for an hour when the power failed", "e"), ("pfc", "for two hours when it started to rain", "e"),
      ("sfu", "tomorrow", "e"), ("sfu", "next week", "e"), ("sfu", "next Sunday", "e"),
      ("fuc", "at this time tomorrow", "e"), ("fuc", "at ten o’clock tomorrow morning", "e"),
      ("fup", "by next Monday", "e"), ("fup", "by the end of this month", "e"), ("fup", "by the time you come back", "e")]
CLUE = {"spr": "a habit or routine", "prc": "an action happening now", "prp": "a finished action with a result now (no past time)",
        "ppc": "an action that started in the past and is still going on", "spa": "a finished action at a stated past time",
        "pac": "an action in progress at a past moment", "pap": "the earlier of two past actions", "pfc": "an action that went on up to a past moment",
        "sfu": "a future action", "fuc": "an action in progress at a future moment", "fup": "an action finished before a future time"}


def tform(t, v, p):
    pa = "were" if p in ("2", "P") else "was"
    if t == "spr":
        return s3(v) if p == "3" else v
    if t == "prc":
        return BE[p] + " " + ing(v)
    if t == "prp":
        return HAVE[p] + " " + pp(v)
    if t == "ppc":
        return HAVE[p] + " been " + ing(v)
    if t == "spa":
        return past(v)
    if t == "pac":
        return pa + " " + ing(v)
    if t == "pap":
        return "had " + pp(v)
    if t == "pfc":
        return "had been " + ing(v)
    if t == "sfu":
        return "will " + v
    if t == "fuc":
        return "will be " + ing(v)
    if t == "fup":
        return "will have " + pp(v)


def _tsent(R):
    t, mark, pos = R.choice(TM)
    v, obj = R.choice(TV)
    if t in ("pac", "pap", "pfc") and "when the lights" not in mark and v in ("speak",):
        return None
    subj, p = R.choice(subjects(R))
    if p == "2" and R.random() < 0.7:
        return None
    return t, mark, pos, v, obj, subj, p


def _build(subj, verb, obj, mark, pos):
    if pos == "e":
        return "%s %s %s %s." % (cap(subj), verb, obj, mark)
    if pos == "x":
        return "%s %s %s %s." % (mark, cap(subj), verb, obj)
    if pos == "a":
        if " " in verb and not verb.startswith("<") and "(" not in verb:
            a, b = verb.split(" ", 1)
            return "%s %s %s %s %s." % (cap(subj), a, mark, b, obj)
        return "%s %s %s %s." % (cap(subj), mark, verb, obj)
    a, b = verb.split(" ", 1)
    return "%s %s %s %s %s." % (cap(subj), a, mark, b, obj)


def tense_fill(R, lv):
    x = _tsent(R)
    if not x:
        return None
    t, mark, pos, v, obj, subj, p = x
    good = tform(t, v, p)
    if pos == "m":
        s = "%s %s %s %s." % (cap(subj), BL, obj, "") if False else None
        sent = "%s ____ (%s) %s %s." % (cap(subj), v, obj, mark if mark in ("so far",) else "") if False else None
    alt = {"spr": ["prc", "spa", "prp"], "prc": ["spr", "prp", "pac"], "prp": ["spa", "prc", "pap"], "ppc": ["prc", "prp", "pfc"], "spa": ["prp", "pap", "pac"],
           "pac": ["spa", "prc", "pap"], "pap": ["spa", "prp", "pac"], "pfc": ["pap", "ppc", "pac"], "sfu": ["spr", "fuc", "fup"], "fuc": ["sfu", "prc", "fup"],
           "fup": ["sfu", "prp", "fuc"]}[t]
    wr = [tform(a, v, p) for a in alt]
    if pos == "m":  # already / just: the adverb goes inside, so ask with the whole verb group
        gap = "%s %s %s %s." % (cap(subj), BL, obj, "")
        a, b = good.split(" ", 1)
        good2 = "%s %s %s" % (a, mark, b)
        wr2 = []
        for w in wr:
            ws = w.split(" ", 1)
            wr2.append("%s %s %s" % (ws[0], mark, ws[1]) if len(ws) == 2 else "%s %s" % (mark, w))
        q = "Fill in the blank with the correct verb form: %s %s %s. (%s)" % (cap(subj), BL, obj, v)
        e = "‘%s’ shows %s, so we use the %s: %s" % (mark, CLUE[t], TN[t], _build(subj, good, obj, mark, pos))
        return item(q, good2, wr2, e)
    sent = _build(subj, BL + " (" + v + ")", obj, mark, pos)
    e = "‘%s’ shows %s, so we use the %s: %s" % (mark.rstrip("!"), CLUE[t], TN[t], _build(subj, good, obj, mark, pos))
    return item("Fill in the blank with the correct form of the verb: " + sent, good, wr, e)


def tense_name(R, lv):
    x = _tsent(R)
    if not x:
        return None
    t, mark, pos, v, obj, subj, p = x
    vb = tform(t, v, p)
    if pos == "m":
        a, b = vb.split(" ", 1)
        s = "%s <u>%s</u> %s <u>%s</u> %s." % (cap(subj), a, mark, b, obj)
    else:
        s = _build(subj, "<u>%s</u>" % vb, obj, mark, pos)
    near = {"spr": ["prc", "spa", "prp"], "prc": ["spr", "ppc", "pac"], "prp": ["ppc", "spa", "pap"], "ppc": ["prp", "prc", "pfc"], "spa": ["prp", "pac", "pap"],
            "pac": ["prc", "spa", "pfc"], "pap": ["spa", "prp", "pfc"], "pfc": ["pap", "ppc", "pac"], "sfu": ["fuc", "fup", "spr"], "fuc": ["sfu", "prc", "fup"],
            "fup": ["sfu", "prp", "fuc"]}[t]
    return item("Name the tense of the underlined verb: " + s, TN[t], [TN[a] for a in near], "The verb ‘%s’ is in the %s: it shows %s." % (vb, TN[t], CLUE[t]))


def tense_error(R, lv):
    x = _tsent(R)
    if not x or x[2] in ("m",):
        return None
    t, mark, pos, v, obj, subj, p = x
    good = tform(t, v, p)
    wrongs = {"spr": "prc", "prc": "spr", "prp": "spa", "ppc": "prp", "spa": "prp", "pac": "spa", "pap": "spa", "pfc": "ppc", "sfu": "spr", "fuc": "sfu", "fup": "sfu"}
    bad = tform(wrongs[t], v, p)
    if bad == good:
        return None
    s = _build(subj, bad, obj, mark, pos)
    others = [tform(o, v, p) for o in TN if o not in (t, wrongs[t])]
    R.shuffle(others)
    ws = ["%s → %s" % (bad, o) for o in others if o != bad][:3]
    return item("The verb in this sentence is wrong. Choose the correction: “%s”" % s, "%s → %s" % (bad, good), ws,
                "‘%s’ shows %s, so the %s is needed: %s" % (mark.rstrip("!"), CLUE[t], TN[t], _build(subj, good, obj, mark, pos)))


# ================================================================== modal forms
MV = [("finish", "the work today"), ("go", "to the bank"), ("help", "your mother"), ("bring", "your own lunch"), ("call", "the doctor"), ("pay", "the fee by Friday"),
      ("leave", "before dark"), ("carry", "an umbrella"), ("join", "the dance club"), ("read", "this chapter again"), ("wear", "a helmet"), ("drink", "more water"),
      ("speak", "softly in the hospital"), ("switch", "off the lights"), ("wait", "for the next bus"), ("study", "harder"), ("take", "the early train")]
MD = ["must", "should", "can", "may", "might", "could", "will", "would"]


def modal_form(R, lv):
    subj, p = R.choice(subjects(R))
    if p == "2":
        return None
    m = R.choice(MD)
    v, obj = R.choice(MV)
    good = "%s %s %s %s." % (cap(subj), m, v, obj)
    ws = ["%s %s to %s %s." % (cap(subj), m, v, obj), "%s %s %s %s." % (cap(subj), m, s3(v), obj) if s3(v) != v else "%s %s %s %s." % (cap(subj), m, ing(v), obj),
          "%s %s %s %s." % (cap(subj), m, past(v), obj)]
    if len(set(ws + [good])) < 4:
        ws[2] = "%s %s %s %s." % (cap(subj), m, ing(v), obj)
    return item("Which sentence is grammatically correct?", good, ws, "A modal is followed by the base form of the verb, without ‘to’, -s, -ed or -ing: " + good)


# ================================================================== determiners
PL = ["mangoes", "books", "pencils", "chairs", "students", "buses", "apples", "notebooks", "stamps", "coins", "toys", "bananas", "eggs", "tickets", "photos", "plants"]
UNC = ["milk", "sugar", "water", "rice", "money", "oil", "salt", "flour", "juice", "paint", "bread", "furniture", "advice", "information", "luggage", "homework"]
DET = [
    ("There isn’t ____ {u} left in the jar.", "much", ["many", "a few", "few"], "‘much’ is used with uncountable nouns, often in negatives", "u"),
    ("How ____ {p} did you buy?", "many", ["much", "little", "a little"], "‘many’ is used with plural countable nouns", "p"),
    ("How ____ {u} do you need?", "much", ["many", "few", "a few"], "‘much’ is used with uncountable nouns", "u"),
    ("{n} has ____ friends in the new school, so she feels lonely.", "few", ["a few", "little", "a little"], "‘few’ (= not many) has a negative sense", ""),
    ("I have ____ friends in Pune; I can stay with one of them.", "a few", ["few", "a little", "little"], "‘a few’ (= some) has a positive sense", ""),
    ("We have ____ {u}, so we must buy more before the guests come.", "little", ["a little", "few", "a few"], "‘little’ (= hardly any) with an uncountable noun has a negative sense", "u"),
    ("There is ____ {u} in the kitchen; we can use it for now.", "a little", ["little", "a few", "few"], "‘a little’ (= some) with an uncountable noun has a positive sense", "u"),
    ("Would you like ____ {u}?", "some", ["any", "many", "few"], "‘some’ is used in offers and requests", "u"),
    ("I didn’t buy ____ {p} at the fair.", "any", ["some", "much", "a little"], "‘any’ is used in negative sentences", "p"),
    ("Are there ____ {p} in the box?", "any", ["some", "much", "a little"], "‘any’ is used in ordinary questions", "p"),
    ("____ student must carry an identity card.", "Every", ["All", "Both", "Many"], "‘every’ is followed by a singular noun and means all members of a group", ""),
    ("____ of the two roads leads to the temple; take either one.", "Either", ["Neither", "Both", "All"], "‘either’ means one or the other of two", ""),
    ("____ of the two answers is correct; both are wrong.", "Neither", ["Either", "Both", "Each"], "‘neither’ means not one and not the other of two", ""),
    ("____ my parents are doctors.", "Both", ["Either", "Each", "Every"], "‘both’ refers to two people or things together and takes a plural verb", ""),
    ("____ of the three sisters has a different hobby.", "Each", ["Every", "Both", "Either"], "‘each of’ looks at the members one by one; ‘every’ cannot be followed by ‘of’", ""),
    ("We don’t have ____ chairs for all the guests.", "enough", ["many of", "much", "little"], "‘enough’ means as many as are needed", ""),
    ("There were ____ {p} on the table, so everybody got one.", "plenty of", ["much", "a little", "little"], "‘plenty of’ means more than enough", "p"),
    ("He gave me ____ useful advice.", "some", ["a", "many", "few"], "‘advice’ is uncountable, so it cannot take ‘a’ or ‘many’", ""),
    ("{n} is ____ honest girl.", "an", ["a", "the", "no article"], "‘honest’ begins with a vowel sound (the h is silent), so we use ‘an’", ""),
    ("My uncle is ____ MLA.", "an", ["a", "the", "no article"], "‘MLA’ begins with a vowel sound (em), so we use ‘an’", ""),
    ("She wants to study at ____ university in Delhi.", "a", ["an", "the", "no article"], "‘university’ begins with a consonant sound (yoo), so we use ‘a’", ""),
    ("I waited for ____ hour at the station.", "an", ["a", "the", "no article"], "‘hour’ begins with a vowel sound (the h is silent), so we use ‘an’", ""),
    ("He bought ____ one-rupee stamp.", "a", ["an", "the", "no article"], "‘one’ begins with a consonant sound (w), so we use ‘a’", ""),
    ("____ sun rises in the east.", "The", ["A", "An", "No article"], "‘the’ is used with unique things such as the sun, the moon and the earth", ""),
    ("____ Ganga flows through Varanasi.", "The", ["A", "An", "No article"], "‘the’ is used with the names of rivers", ""),
    ("Mount Everest is ____ highest peak in the world.", "the", ["a", "an", "no article"], "‘the’ is used before a superlative", ""),
    ("{n} plays ____ flute beautifully.", "the", ["a", "an", "no article"], "‘the’ is used with musical instruments after ‘play’", ""),
    ("We had ____ breakfast at seven.", "no article", ["the", "a", "an"], "no article is used before the names of meals", ""),
    ("My grandmother speaks ____ Marathi.", "no article", ["the", "a", "an"], "no article is used before the names of languages", ""),
    ("The children go to ____ school by bus.", "no article", ["the", "a", "an"], "no article is used with ‘go to school’ when we mean going there to study", ""),
    ("____ Taj Mahal is in Agra.", "The", ["A", "An", "No article"], "‘the’ is used with the names of famous buildings", ""),
    ("____ Indian Ocean lies to the south of India.", "The", ["An", "A", "No article"], "‘the’ is used with the names of oceans and seas", ""),
    ("I saw ____ owl on the branch last night.", "an", ["a", "the", "no article"], "‘owl’ begins with a vowel sound, so we use ‘an’", ""),
    ("She wore ____ uniform to the function.", "a", ["an", "the", "no article"], "‘uniform’ begins with a consonant sound (yoo), so we use ‘a’", ""),
    ("____ {p} you gave me were very good.", "The", ["A", "An", "Much"], "‘the’ is used for things already known to the listener", "p"),
    ("Please pass me ____ {p} on that shelf.", "those", ["that", "this", "these"], "‘those’ is used for plural things that are far away", "p"),
    ("Look at ____ {p} in my hand.", "these", ["those", "this", "that"], "‘these’ is used for plural things that are near", "p"),
    ("____ {u} in this bottle has gone bad.", "The", ["A", "Many", "Few"], "‘the’ is used for a particular thing already known", "u"),
    ("I have spent ____ my money on books.", "all", ["every", "each", "many"], "‘all’ is used with uncountable nouns (all my money)", ""),
    ("There is ____ {u} in the tank; it is completely empty.", "no", ["any", "some", "a little"], "‘no’ means not any", "u"),
    ("____ students in our class passed; not one failed.", "All the", ["Every", "Each", "Either"], "‘all the’ with a plural noun means the whole group", ""),
    ("He has ____ more marks than his brother.", "a few", ["a little", "much", "little"], "‘marks’ is countable, so ‘a few more marks’", ""),
    ("We need ____ more time to finish the project.", "a little", ["a few", "many", "few"], "‘time’ is uncountable, so ‘a little more time’", ""),
    ("____ people came to the meeting; the hall was almost empty.", "Few", ["A few", "Little", "Much"], "‘few’ means hardly any", ""),
    ("I have ____ idea where she lives.", "no", ["any", "some", "a"], "‘no idea’ means not any idea", ""),
    ("Is there ____ post office near here?", "a", ["an", "some", "much"], "‘post office’ is a singular countable noun mentioned for the first time", ""),
]


def det_fill(R, lv):
    s, a, ws, why, k = R.choice(DET)
    if "{u}" in s:
        if "jar" in s:
            noun = R.choice(["sugar", "salt", "flour", "rice", "oil"])
        elif "bottle" in s:
            noun = R.choice(["milk", "oil", "water", "juice"])
        elif "tank" in s:
            noun = R.choice(["water", "oil"])
        elif "kitchen" in s or "buy more" in s or "like" in s:
            noun = R.choice(["milk", "sugar", "rice", "flour", "oil", "salt", "bread", "juice"])
        else:
            noun = R.choice(UNC)
        s = s.replace("{u}", noun)
    if "{p}" in s:
        s = s.replace("{p}", R.choice(PL))
    n = R.choice(GIRLS)
    s = s.replace("{n}", n)
    full = s.replace("____", a if a != "no article" else "").replace("  ", " ")
    full = full[0].upper() + full[1:]
    return item("Choose the correct determiner: " + s, a, ws, "%s: %s" % (why[0].upper() + why[1:], full))


# ================================================================== editing, omission, jumbled words
def _clean_sent(R):
    x = _tsent(R)
    if not x or x[2] == "m":
        return None
    t, mark, pos, v, obj, subj, p = x
    return x, _build(subj, tform(t, v, p), obj, mark, pos)


def omission(R, lv):
    """a word is missing (auxiliary or article)"""
    r = _clean_sent(R)
    if not r:
        return None
    (t, mark, pos, v, obj, subj, p), s = r
    vb = tform(t, v, p)
    parts = vb.split(" ")
    if len(parts) < 2:
        return None
    k = R.randrange(len(parts) - 1)
    miss = parts[k]
    after = parts[k + 1]
    bad = s.replace(vb, " ".join(parts[:k] + parts[k + 1:]), 1)
    good = "‘%s’ before ‘%s’" % (miss, after)
    pool = ["is", "are", "has", "have", "had", "been", "was", "were", "will", "being", "the", "did"]
    ws = []
    words = [w.strip(".!") for w in bad.split(" ")]
    for _ in range(30):
        w = R.choice(pool)
        nxt = R.choice(words[1:])
        o = "‘%s’ before ‘%s’" % (w, nxt)
        if w != miss and o not in ws and nxt:
            ws.append(o)
        if len(ws) == 3:
            break
    if len(ws) < 3:
        return None
    return item("One word is missing in this sentence. Which word is missing, and where? “%s”" % bad, good, ws,
                "The %s needs ‘%s’: %s" % (TN[t], vb, s))


def edit_err(R, lv):
    """mixed editing: tense, concord or determiner error"""
    k = R.random()
    if k < 0.45:
        return tense_error(R, lv)
    if k < 0.8:
        return sva_error(R, lv)
    s, a, ws, why, kk = R.choice(DET)
    if "{" in s or a == "no article":
        return None
    bad = ws[0]
    sent = s.replace("____", bad)
    sent = sent[0].upper() + sent[1:]
    opts = ["%s → %s" % (bad, a)]
    for w in ws[1:]:
        opts.append("%s → %s" % (bad, w))
    opts.append("no error")
    return item("Identify the error and choose the correction: “%s”" % sent, opts[0], opts[1:4], "%s, so ‘%s’ is correct." % (why[0].upper() + why[1:], a))


ROM = ["(a)", "(b)", "(c)", "(d)"]


def jumbled(R, lv):
    r = _clean_sent(R)
    if not r:
        return None
    (t, mark, pos, v, obj, subj, p), s = r
    if pos != "e":
        return None
    chunks = [cap(subj) if R.random() < 0.0 else subj, tform(t, v, p), obj, mark]
    order = list(range(4))
    R.shuffle(order)
    if order == [0, 1, 2, 3]:
        return None
    shown = [chunks[i] for i in order]
    lab = {order[j]: ROM[j] for j in range(4)}
    good = ", ".join(lab[i] for i in range(4))
    wr = set()
    alts = [[0, 2, 1, 3], [1, 0, 2, 3], [3, 1, 0, 2], [0, 3, 1, 2], [2, 1, 0, 3], [1, 2, 0, 3], [0, 1, 3, 2]]
    R.shuffle(alts)
    for a in alts:
        g = ", ".join(lab[i] for i in a)
        if g != good:
            wr.add(g)
        if len(wr) == 3:
            break
    q = "Rearrange the words to make a meaningful sentence: " + " &nbsp; ".join("%s %s" % (ROM[j], shown[j]) for j in range(4))
    return item(q, good, sorted(wr), "The correct sentence is: " + s)


# ================================================================== reading: case-based factual passages
CITIES = ["Pune", "Jaipur", "Lucknow", "Bhopal", "Kochi", "Indore", "Nagpur", "Patna", "Mysuru", "Dehradun", "Surat", "Guwahati", "Ranchi", "Vadodara", "Coimbatore", "Shimla"]
SURVEYS = [
    ("how they travel to school", "travel to school", [("by school bus", "come by school bus"), ("on bicycle", "ride a bicycle"), ("on foot", "walk"),
                                                       ("by auto-rickshaw", "come by auto-rickshaw"), ("by car", "are dropped by car"), ("by metro", "take the metro")]),
    ("how they spend their free time", "spend free time", [("reading", "read books"), ("playing outdoor games", "play outdoor games"), ("watching TV", "watch TV"),
                                                           ("playing video games", "play video games"), ("learning music", "learn music"), ("drawing and painting", "draw or paint")]),
    ("which subject they enjoy most", "enjoy most", [("Mathematics", "enjoy Mathematics most"), ("Science", "enjoy Science most"), ("English", "enjoy English most"),
                                                     ("Social Science", "enjoy Social Science most"), ("Hindi", "enjoy Hindi most"), ("Computer Science", "enjoy Computer Science most")]),
    ("what they usually eat for breakfast", "eat for breakfast", [("poha", "eat poha"), ("idli or dosa", "eat idli or dosa"), ("paratha", "eat paratha"),
                                                                 ("bread and eggs", "eat bread and eggs"), ("cornflakes with milk", "eat cornflakes with milk"), ("upma", "eat upma")]),
    ("how many hours they sleep on school nights", "sleep", [("less than six hours", "sleep less than six hours"), ("six to seven hours", "sleep six to seven hours"),
                                                            ("seven to eight hours", "sleep seven to eight hours"), ("more than eight hours", "sleep more than eight hours"),
                                                            ("about eight hours", "sleep about eight hours"), ("about nine hours", "sleep about nine hours")]),
    ("which sport they play most often", "play", [("cricket", "play cricket"), ("badminton", "play badminton"), ("football", "play football"), ("kabaddi", "play kabaddi"),
                                                  ("chess", "play chess"), ("table tennis", "play table tennis")]),
]


def _split(R, k):
    while True:
        cuts = sorted(R.sample(range(1, 20), k - 1))
        parts = [b - a for a, b in zip([0] + cuts, cuts + [20])]
        if len(set(parts)) == k and min(parts) >= 1:
            return [p * 5 for p in parts]


def survey(R, lv):
    topic, short, opts = R.choice(SURVEYS)
    k = 4 if lv < 0.5 else 5
    chosen = R.sample(opts, k)
    pct = _split(R, k)
    n = R.choice([200, 240, 300, 360, 400, 480, 500, 600, 720, 800, 1000, 1200])
    city = R.choice(CITIES)
    order = sorted(zip(pct, chosen), key=lambda x: -x[0])
    lines = ["A survey was carried out among %d students of Classes 9 and 10 in a school in %s to find out %s." % (n, city, topic)]
    lines += ["%d%% of the students said that they %s." % (p, c[1]) for p, c in zip(pct, chosen)]
    lines.append("The school plans to share the results with parents at the next meeting.")
    pas = "<span class='pas'>%s</span>" % " ".join(lines)
    kind = R.choice(["most", "least", "num", "diff", "true", "second"])
    names = [c[0] for c in chosen]
    if kind == "most":
        return item(pas + " According to the survey, which choice was the most common?", order[0][1][0], [x[1][0] for x in order[1:4]],
                    "%d%% is the largest share, so ‘%s’ was the most common answer." % (order[0][0], order[0][1][0]))
    if kind == "least":
        return item(pas + " According to the survey, which choice was the least common?", order[-1][1][0], [x[1][0] for x in order[:3]],
                    "%d%% is the smallest share, so ‘%s’ was the least common answer." % (order[-1][0], order[-1][1][0]))
    if kind == "second":
        return item(pas + " Which choice was the second most common?", order[1][1][0], [order[0][1][0]] + [x[1][0] for x in order[2:4]],
                    "The shares in order are %s; the second largest is %d%% (%s)." % (", ".join("%d%%" % p for p, _ in order), order[1][0], order[1][1][0]))
    if kind == "num":
        i = R.randrange(k)
        good = n * pct[i] // 100
        ws = {n * pct[j] // 100 for j in range(k) if j != i} | {good + n // 20, abs(good - n // 20), pct[i]}
        ws = [w for w in ws if w != good and w > 0]
        R.shuffle(ws)
        return item(pas + " How many students said that they %s?" % chosen[i][1], str(good), [str(w) for w in ws[:3]],
                    "%d%% of %d = %d × %d ÷ 100 = %d." % (pct[i], n, n, pct[i], good))
    if kind == "diff":
        i, j = R.sample(range(k), 2)
        if pct[i] < pct[j]:
            i, j = j, i
        good = n * (pct[i] - pct[j]) // 100
        ws = {pct[i] - pct[j], n * pct[i] // 100, n * pct[j] // 100, good * 2}
        ws = [w for w in ws if w != good and w > 0]
        if len(ws) < 3:
            return None
        return item(pas + " How many more students %s than %s?" % (chosen[i][1], chosen[j][1].split(" ", 1)[1] if False else "those who " + chosen[j][1]),
                    str(good), [str(w) for w in ws[:3]], "(%d%% − %d%%) of %d = %d students." % (pct[i], pct[j], n, good))
    # true statement
    i, j = R.sample(range(k), 2)
    big, small = (i, j) if pct[i] > pct[j] else (j, i)
    good = "More students chose %s than %s." % (names[big], names[small])
    ws = ["More students chose %s than %s." % (names[small], names[big]),
          "Exactly half of the students chose %s." % names[R.randrange(k)] if 50 not in pct else "None of the students chose %s." % names[small],
          "The survey was carried out among %d students." % (n + R.choice([-100, 100, 50]))]
    return item(pas + " Which statement is true according to the passage?", good, ws, "%s got %d%% and %s got %d%%." % (names[big], pct[big], names[small], pct[small]))


EVENTS = [("an inter-house quiz", "Literary Club", "a notebook and a pen"), ("a science exhibition", "Science Club", "their working models"),
          ("a cleanliness drive", "Eco Club", "a pair of gloves"), ("a blood donation camp for parents", "Social Service Club", "a consent form signed by a parent"),
          ("a poster-making competition", "Art Club", "drawing sheets and colours"), ("a debate on saving water", "Debating Society", "a written outline of their speech"),
          ("a tree plantation drive", "Eco Club", "a water bottle and a cap"), ("a chess tournament", "Sports Club", "their own chess clock if they have one"),
          ("a story-writing contest", "Literary Club", "a notebook and a pen"), ("a heritage walk", "Heritage Club", "a water bottle and a cap"),
          ("a robotics workshop", "Computer Club", "their school identity card"), ("a yoga session", "Health Club", "a yoga mat")]
VENUES = ["school auditorium", "main hall", "school playground", "library", "computer lab", "activity room", "school garden", "multipurpose hall"]
MONTHS = ["January", "February", "July", "August", "September", "October", "November", "December"]
TIMES = ["9:00 a.m.", "9:30 a.m.", "10:00 a.m.", "11:00 a.m.", "2:00 p.m.", "2:30 p.m.", "3:00 p.m.", "8:30 a.m."]
BRING = sorted({"a notebook and a pen", "their working models", "a pair of gloves", "a consent form signed by a parent", "drawing sheets and colours", "a written outline of their speech",
                "a water bottle and a cap", "their own chess clock if they have one", "their school identity card", "a yoga mat", "a packed lunch"})
TEACH = ["Ms Kavita Rao", "Mr Anil Mehta", "Mrs Farida Khan", "Mr Joseph Thomas", "Ms Preeti Nair", "Mr Harpreet Singh", "Mrs Sunita Joshi", "Mr Ravi Iyer"]


def notice(R, lv):
    ev, club, br = R.choice(EVENTS)
    ven, tm, tc = R.choice(VENUES), R.choice(TIMES), R.choice(TEACH)
    mo = R.choice(MONTHS)
    d = R.randrange(8, 27)
    dl = d - R.randrange(2, 6)
    lo = R.choice([6, 7, 8, 9])
    hi = lo + R.choice([2, 3])
    sec = R.choice(["Secretary", "President"])
    pas = ("<span class='pas'>NOTICE — The %s is organising %s on %d %s at %s in the %s. Students of Classes %d to %d may take part. "
           "Those interested should give their names to %s by %d %s. Participants must bring %s. — %s, %s</span>"
           % (club, ev, d, mo, tm, ven, lo, hi, tc, dl, mo, br, sec, club))
    kind = R.choice(["date", "time", "venue", "who", "deadline", "bring", "teacher", "club"])
    if kind == "date":
        return item(pas + " On which date will the event take place?", "%d %s" % (d, mo), ["%d %s" % (dl, mo), "%d %s" % (d + 1, mo), "%d %s" % (d, R.choice([m for m in MONTHS if m != mo]))],
                    "The notice says the event is on %d %s; %d %s is the last date for giving names." % (d, mo, dl, mo))
    if kind == "time":
        return item(pas + " At what time will the event begin?", tm, R.sample([t for t in TIMES if t != tm], 3), "The notice gives the time as %s." % tm)
    if kind == "venue":
        return item(pas + " Where will the event be held?", "in the " + ven, ["in the " + v for v in R.sample([v for v in VENUES if v != ven], 3)], "The venue is the %s." % ven)
    if kind == "who":
        return item(pas + " Who may take part in the event?", "students of Classes %d to %d" % (lo, hi),
                    ["students of Classes %d to %d" % (lo + 1, hi + 1), "students of Classes %d to %d" % (lo - 1, hi), "students of all classes"],
                    "The notice says students of Classes %d to %d may take part." % (lo, hi))
    if kind == "deadline":
        return item(pas + " By when must students give their names?", "%d %s" % (dl, mo), ["%d %s" % (d, mo), "%d %s" % (dl - 1, mo), "%d %s" % (d + 2, mo)],
                    "Names must be given by %d %s, before the event on %d %s." % (dl, mo, d, mo))
    if kind == "bring":
        ws = sorted([b for b in BRING if b != br], key=lambda b: abs(len(b) - len(br)))[:5]
        return item(pas + " What must the participants bring?", br, R.sample(ws, 3), "The notice asks participants to bring %s." % br)
    if kind == "teacher":
        return item(pas + " To whom should the students give their names?", tc, R.sample([t for t in TEACH if t != tc], 3), "Names are to be given to %s." % tc)
    clubs = sorted({c for _, c, _b in EVENTS if c != club})
    return item(pas + " Which club has issued this notice?", "the " + club, ["the " + c for c in R.sample(clubs, 3)], "The notice is signed by the %s of the %s." % (sec, club))


# narrative passages: (event, place, problem, solution, feeling before, feeling after)
STORY = [
    ("the inter-school painting competition", "the town hall", "she had left her box of colours at home", "a girl from another school shared her colours with her"),
    ("the annual sports day", "the stadium", "it started to rain heavily just before the race", "the race was held an hour later when the rain stopped"),
    ("her first train journey alone to her grandmother’s village", "the railway station", "the train was running three hours late", "she read a book and chatted with a kind family on the platform"),
    ("the school science fair", "the exhibition hall", "her working model of a windmill stopped turning", "her younger brother helped her fix a loose wire"),
    ("the music competition", "the auditorium", "she had a sore throat on the morning of the event", "she drank warm water with honey and sang softly but well"),
    ("the visit to the zoo with her class", "the zoo gate", "she lost her group near the bird enclosure", "a guard helped her call her teacher, who came to find her"),
    ("the district chess tournament", "the community centre", "she lost her first game in only ten moves", "she stayed calm and won the next four games"),
    ("her cousin’s wedding", "the wedding hall", "the dress she wanted to wear was torn", "her aunt quickly stitched it, and no one could tell"),
    ("the school trip to the hills", "the bus stop", "she missed the school bus by a few minutes", "her father drove her to the next stop, where the bus was waiting"),
    ("the dance performance on Annual Day", "the school stage", "the music stopped in the middle of the dance", "the girls kept dancing by clapping out the beat"),
]
FEEL = [("excited", ["bored", "angry", "jealous"]), ("worried", ["proud", "amused", "bored"]), ("relieved", ["guilty", "jealous", "bored"])]
TITLES_W = ["A Day of Bad Luck Only", "How to Win Every Competition", "The Lost Pet"]


def narrative(R, lv):
    ev, place, prob, sol = R.choice(STORY)
    n = R.choice(GIRLS)
    wk = R.choice(["two weeks", "a month", "many days", "three weeks"])
    pas = ("<span class='pas'>%s had been looking forward to %s for %s. On the day, she reached %s early, smiling from ear to ear. "
           "But then she realised that %s. For a moment her heart sank. Luckily, %s. "
           "That evening, %s told her mother that the day had taught her not to give up when things go wrong.</span>" % (n, ev, wk, place, prob, sol, n))
    kind = R.choice(["start", "prob", "sol", "lesson", "sank", "title", "ear"])
    others = [s for s in STORY if s[0] != ev]
    if kind == "start":
        return item(pas + " How did %s feel when she reached %s?" % (n, place), "excited", ["bored", "angry", "jealous"],
                    "She had been looking forward to the day and was ‘smiling from ear to ear’, so she was excited.")
    if kind == "sank":
        return item(pas + " What does ‘her heart sank’ show about %s?" % n, "She suddenly felt worried.", ["She felt very proud.", "She was very tired.", "She felt sleepy."],
                    "‘Her heart sank’ means she suddenly felt upset and worried about the problem.")
    if kind == "ear":
        return item(pas + " The phrase ‘smiling from ear to ear’ means", "smiling very widely", ["smiling politely", "hiding a smile", "smiling sadly"],
                    "Smiling from ear to ear means having a very big, happy smile.")
    if kind == "prob":
        return item(pas + " What problem did %s face?" % n, cap(prob) + ".", [cap(s[2]) + "." for s in R.sample(others, 3)], "The passage says that %s." % prob)
    if kind == "sol":
        return item(pas + " How was the problem solved?", cap(sol) + ".", [cap(s[3]) + "." for s in R.sample(others, 3)], "The passage says: Luckily, %s." % sol)
    if kind == "lesson":
        return item(pas + " What did %s learn from the day?" % n, "not to give up when things go wrong", ["to always arrive late", "never to take part again", "to depend only on luck"],
                    "She told her mother that the day had taught her not to give up when things go wrong.")
    good = R.choice(["Not Giving Up", "A Problem Solved", "A Day to Remember"])
    return item(pas + " Which is the most suitable title for the passage?", good, TITLES_W, "The passage is about a problem that was solved because %s did not give up." % n)


VOC = [  # word, sentence, meaning, wrong meanings
    ("reluctant", "Rohan was reluctant to leave the party early.", "unwilling", ["eager", "proud", "careless"]),
    ("vivid", "The book gives a vivid picture of village life.", "clear and lively", ["dull and dark", "short and simple", "old and faded"]),
    ("scarce", "Water becomes scarce in the village every summer.", "not enough", ["plentiful", "dirty", "expensive"]),
    ("diligent", "Meera is a diligent student who never misses her homework.", "hard-working", ["lazy", "talkative", "careless"]),
    ("abandon", "The sailors had to abandon the sinking ship.", "leave behind", ["repair", "paint", "steer"]),
    ("fragile", "Handle the glass vase carefully; it is fragile.", "easily broken", ["very heavy", "very old", "brightly coloured"]),
    ("gloomy", "The sky looked gloomy before the storm.", "dark and sad", ["bright and cheerful", "clear and blue", "warm and sunny"]),
    ("astonished", "We were astonished to see snow in March.", "very surprised", ["very bored", "slightly angry", "deeply sorry"]),
    ("frugal", "My grandfather is frugal and never wastes money.", "careful with money", ["generous with money", "careless with money", "rich"]),
    ("hostile", "The new student was nervous, but nobody was hostile to her.", "unfriendly", ["helpful", "polite", "curious"]),
    ("vacant", "There were no vacant seats on the bus.", "empty", ["broken", "reserved", "comfortable"]),
    ("swift", "The fielder made a swift throw to the wicket-keeper.", "quick", ["weak", "careless", "late"]),
    ("humble", "Despite her success, the athlete remained humble.", "modest", ["proud", "rude", "angry"]),
    ("ancient", "We visited an ancient temple near Hampi.", "very old", ["newly built", "very small", "very crowded"]),
    ("anxious", "The parents were anxious about the exam results.", "worried", ["calm", "careless", "happy"]),
    ("generous", "The generous shopkeeper gave the children free sweets.", "kind and giving", ["mean", "strict", "busy"]),
    ("obstacle", "Lack of money was the main obstacle to his studies.", "something that blocks progress", ["a helpful friend", "a reward", "a goal"]),
    ("courteous", "The courteous guard showed us the way.", "polite", ["rude", "sleepy", "strict"]),
    ("tranquil", "The lake looked tranquil in the early morning.", "calm and peaceful", ["noisy and busy", "dark and deep", "dirty"]),
    ("hazardous", "Burning plastic is hazardous to health.", "dangerous", ["useful", "cheap", "pleasant"]),
    ("collapse", "The old bridge might collapse in the heavy rain.", "fall down", ["shine", "grow", "move away"]),
    ("perplexed", "The difficult question left everyone perplexed.", "confused", ["delighted", "bored", "sleepy"]),
    ("emerge", "The sun began to emerge from behind the clouds.", "come out", ["hide", "fall", "melt"]),
    ("feeble", "The old dog gave a feeble bark.", "weak", ["loud", "angry", "happy"]),
    ("trivial", "Don’t quarrel over trivial matters.", "unimportant", ["serious", "secret", "difficult"]),
    ("abundant", "Kerala gets abundant rainfall every year.", "plentiful", ["very little", "late", "harmful"]),
    ("cautious", "Be cautious while crossing the busy road.", "careful", ["quick", "noisy", "happy"]),
    ("weary", "After the long trek the hikers were weary.", "very tired", ["very hungry", "very cheerful", "very angry"]),
    ("sincere", "Please accept my sincere thanks.", "honest and real", ["false", "short", "careless"]),
    ("conceal", "The thief tried to conceal the bag under his coat.", "hide", ["show", "throw", "sell"]),
]


def vocab(R, lv):
    w, s, m, ws = R.choice(VOC)
    n = R.choice(GIRLS + BOYS)
    s = re.sub(r"^(Rohan|Meera)\b", n, s)
    return item("In the sentence “%s”, the word ‘%s’ means" % (s.replace(w, "<b>%s</b>" % w, 1), w), m, ws, "‘%s’ means %s here." % (w, m))


def vocab_opp(R, lv):
    w, s, m, ws = R.choice(VOC)
    return item("Choose the word closest in meaning to ‘%s’ as used in: “%s”" % (w, s), m, ws, "In this sentence ‘%s’ means %s." % (w, m))


# ------------------------------------------------------------------ reporting verbs
RV = [  # direct speech, reporting verb, wrong verbs
    ("“What a beautiful painting!”", "exclaimed", ["requested", "ordered", "enquired"]), ("“How tall the tower is!”", "exclaimed", ["advised", "ordered", "begged"]),
    ("“Please help me with my bags.”", "requested", ["exclaimed", "ordered", "replied"]), ("“Could you lend me your notes, please?”", "requested", ["warned", "exclaimed", "boasted"]),
    ("“Stand up and be quiet!”", "ordered", ["requested", "wished", "enquired"]), ("“Close the door at once!”", "ordered", ["begged", "wished", "exclaimed"]),
    ("“Where is the nearest bank?”", "enquired", ["ordered", "exclaimed", "advised"]), ("“When does the train leave?”", "asked", ["ordered", "wished", "warned"]),
    ("“You should drink more water.”", "advised", ["ordered", "exclaimed", "enquired"]), ("“Don’t touch the wire; it is live.”", "warned", ["requested", "thanked", "wished"]),
    ("“Let’s go for a walk.”", "suggested", ["ordered", "enquired", "thanked"]), ("“Thank you for the lovely gift.”", "thanked", ["warned", "ordered", "enquired"]),
    ("“I’m sorry I broke your pen.”", "apologised", ["thanked", "ordered", "exclaimed"]), ("“Good morning, children.”", "wished", ["ordered", "warned", "enquired"]),
    ("“Happy birthday, Riya!”", "wished", ["requested", "warned", "advised"]), ("“I will certainly come to your party.”", "promised", ["ordered", "enquired", "warned"]),
    ("“Yes, I took the book.”", "admitted", ["denied", "ordered", "wished"]), ("“No, I did not take the book.”", "denied", ["admitted", "thanked", "wished"]),
    ("“Please, please forgive me!”", "begged", ["ordered", "warned", "enquired"]), ("“I can lift this box with one hand.”", "boasted", ["apologised", "requested", "thanked"]),
    ("“Will you join us for dinner?”", "invited", ["ordered", "warned", "admitted"]), ("“Well done! You played very well.”", "praised", ["warned", "denied", "ordered"]),
]


def rep_verb(R, lv):
    d, v, ws = R.choice(RV)
    n = R.choice(GIRLS + BOYS)
    return item("%s said, %s Which reporting verb suits this sentence best in reported speech?" % (n, d), v, ws,
                "The words are %s, so the best reporting verb is ‘%s’." % ({"exclaimed": "an exclamation", "requested": "a polite request", "ordered": "a command",
                "enquired": "a question", "asked": "a question", "advised": "advice", "warned": "a warning", "suggested": "a suggestion", "thanked": "thanks",
                "apologised": "an apology", "wished": "a greeting or wish", "promised": "a promise", "admitted": "an admission", "denied": "a denial",
                "begged": "an urgent request", "boasted": "a boast", "invited": "an invitation", "praised": "praise"}[v], v))


def rep_reverse(R, lv):
    """reported → direct"""
    d, r, rule = R.choice(STAT)
    n = R.choice(GIRLS)
    rep = "%s said that %s." % (n, r)
    good = "%s said, “%s”" % (n, d)
    nob = d.rstrip(".").replace("I am", "she is").replace("I ", "she ").replace("We ", "they ").replace("my ", "her ")
    ws = ["%s said, “%s.”" % (n, r[0].upper() + r[1:]), "%s said, “%s.”" % (n, nob[0].upper() + nob[1:]), "%s said that “%s”" % (n, d)]
    if len(set(ws + [good])) < 4:
        return None
    return item("Change into direct speech: %s" % rep, good, ws, "Going back to direct speech, the tense and the words move forward again: %s." % rule)


# ------------------------------------------------------------------ modals: same meaning, error correction
MSAME = [("It is not necessary for you to come early.", "You need not come early.", ["You must not come early.", "You should not come early.", "You cannot come early."]),
         ("You are not allowed to use your phone in the exam.", "You must not use your phone in the exam.", ["You need not use your phone in the exam.", "You might not use your phone in the exam.", "You would not use your phone in the exam."]),
         ("It is a good idea for you to see a doctor.", "You should see a doctor.", ["You must see a doctor.", "You can see a doctor.", "You may see a doctor."]),
         ("I am sure he is at home; his car is outside.", "He must be at home; his car is outside.", ["He should be at home; his car is outside.", "He can be at home; his car is outside.", "He need be at home; his car is outside."]),
         ("Perhaps it will rain this evening.", "It may rain this evening.", ["It must rain this evening.", "It should rain this evening.", "It need rain this evening."]),
         ("She was able to swim when she was five.", "She could swim when she was five.", ["She can swim when she was five.", "She might swim when she was five.", "She should swim when she was five."]),
         ("Do you want me to carry your bag?", "Shall I carry your bag?", ["Must I carry your bag?", "Need I carry your bag?", "Might I carry your bag?"]),
         ("It was a mistake that you did not tell me.", "You should have told me.", ["You must tell me.", "You could tell me.", "You would tell me."]),
         ("I am sure she did not take the money.", "She cannot have taken the money.", ["She must have taken the money.", "She should not take the money.", "She need not take the money."]),
         ("Please open the window.", "Would you open the window, please?", ["Must you open the window, please?", "Should you open the window, please?", "Need you open the window, please?"]),
         ("Students have a duty to wear the school uniform.", "Students must wear the school uniform.", ["Students may wear the school uniform.", "Students could wear the school uniform.", "Students might wear the school uniform."]),
         ("It is possible that the train is late.", "The train might be late.", ["The train must be late.", "The train should be late.", "The train needs be late."]),
         ("You have permission to leave now.", "You may leave now.", ["You must leave now.", "You should leave now.", "You need leave now."]),
         ("It was not necessary for him to buy a ticket, but he bought one.", "He need not have bought a ticket.", ["He must not have bought a ticket.", "He could not buy a ticket.", "He should not buy a ticket."]),
         ("I think it would be right for us to help the old man.", "We ought to help the old man.", ["We must not help the old man.", "We need not help the old man.", "We might help the old man."]),
         ("He has the ability to speak four languages.", "He can speak four languages.", ["He must speak four languages.", "He may speak four languages.", "He should speak four languages."])]


def modal_same(R, lv):
    a, good, wr = R.choice(MSAME)
    return item("Choose the sentence that has the same meaning: “%s”" % a, good, wr, "The modal that matches the meaning is used in: %s" % good)


def modal_err(R, lv):
    subj, p = R.choice(subjects(R))
    if p == "2":
        return None
    m = R.choice(MD)
    v, obj = R.choice(MV)
    bad_v = R.choice(["to " + v, s3(v) if s3(v) != v else ing(v), past(v), ing(v)])
    sent = "%s %s <u>%s</u> %s." % (cap(subj), m, bad_v, obj)
    opts = [v, "to " + v, s3(v) if s3(v) != v else past(v), ing(v), past(v)]
    good = "%s → %s" % (bad_v, v)
    ws = ["%s → %s" % (bad_v, o) for o in opts if o not in (v, bad_v)]
    if len(set(ws)) < 3:
        return None
    return item("Choose the correction for the underlined part: %s" % sent, good, list(dict.fromkeys(ws))[:3],
                "After the modal ‘%s’ we use the base form: %s %s %s." % (m, cap(subj), m, v + " " + obj))
