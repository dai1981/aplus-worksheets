# -*- coding: utf-8 -*-
"""Makers for AP U.S. Government and Politics (us_ap.py): terms from us_ap_gov_data, required documents and cases,
case scenarios and quantitative analysis (polls, turnout, the Electoral College, budgets)."""
from us_ap_own import item
import us_ap_psych as P
import us_ap_gov_data as D


def shuf(R, w):
    w = list(w)
    R.shuffle(w)
    return w


def docs_maker(u):
    rows = D.DOCS.get(u, []) + D.CASES.get(u, [])
    allrows = [r for k in (1, 2, 3, 5) for r in D.DOCS.get(k, []) + D.CASES.get(k, [])]

    def mk(R, lv):
        i = R.randrange(len(rows))
        n, w = rows[i]
        oth = [r for r in allrows if r[0] != n and r[1] != w]
        R.shuffle(oth)
        wn = []
        for r in oth:
            if r[0] not in wn:
                wn.append(r[0])
        ww = []
        for r in oth:
            if r[1] not in ww:
                ww.append(r[1])
        if R.random() < .5:
            return item("Which document or Supreme Court case is known for %s?" % w, n[0].upper() + n[1:], [x[0].upper() + x[1:] for x in wn],
                        "%s is known for %s." % (n[0].upper() + n[1:], w))
        return item("%s is best known for" % (n[0].upper() + n[1:]), w, ww, "%s is known for %s." % (n[0].upper() + n[1:], w))
    return mk


def scen_maker(u):
    sc = [s for s in D.SCEN if s[0] == u]
    allc = sorted({c[0] for k in D.CASES for c in D.CASES[k]})
    ctx = ["A lawyer is preparing an argument. ", "A student is writing an essay. ", "A judge is reviewing a lower court ruling. ",
           "A newspaper reports on a lawsuit. ", ""]

    def mk(R, lv):
        u_, s, c = R.choice(sc)
        w = [x for x in allc if x != c]
        R.shuffle(w)
        lead = R.choice(ctx)
        return item(lead + s + " Which required Supreme Court case is the most relevant precedent?", c, w,
                    "The situation matches %s." % c)
    return mk


NAMES = ["Garcia", "Johnson", "Patel", "Nguyen", "Brooks", "Kim", "Lopez", "Wright", "Okafor", "Bennett", "Rivera", "Chen"]
OFF = ["governor", "senator", "mayor", "president", "state attorney general"]


def poll(R, lv):
    a, b = R.sample(NAMES, 2)
    off = R.choice(OFF)
    moe = R.choice([2, 3, 4, 5])
    gap = R.choice([1, 2, 3, 4, 6, 8, 10, 12])
    pa = R.randint(38, min(56, (98 + gap) // 2))
    pb = pa - gap
    n = R.choice([400, 600, 800, 1000, 1200, 1500])
    k = R.randrange(3)
    q = "A poll of %d likely voters in a race for %s shows %s with %d%% and %s with %d%%. The margin of error is ±%d points. " % (n, off, a, pa, b, pb, moe)
    tied = gap <= 2 * moe
    if k == 0:
        ans = ("The race is within the margin of error, so neither candidate has a clear lead" if tied
               else "%s leads by more than the combined margin of error" % a)
        w = ["%s will certainly win the election by %d points" % (a, gap),
             ("%s leads by more than the combined margin of error" % a) if tied else "The race is within the margin of error, so neither candidate has a clear lead",
             "%s is ahead because the poll used fewer than 2,000 people" % b]
        return item(q + "Which conclusion is best supported?", ans, w,
                    "Each figure can be off by %d points, so a gap of %d points is %s." % (moe, gap, "not a clear lead" if tied else "a clear lead"))
    if k == 1:
        lo, hi = pa - moe, pa + moe
        return item(q + "Within what range is %s’s true support most likely to fall?" % a, "%d%% to %d%%" % (lo, hi),
                    ["%d%% to %d%%" % (pa - 2 * moe, pa), "%d%% to %d%%" % (pb - moe, pb + moe), "%d%% to %d%%" % (pa, pa + 2 * moe)],
                    "%d%% ± %d points gives %d%% to %d%%." % (pa, moe, lo, hi))
    return item(q + "Which change would most likely reduce the margin of error?", "Surveying a larger random sample of likely voters",
                ["Asking only voters who attend campaign events", "Wording the question to favor one candidate", "Surveying only voters who answer online"],
                "Larger random samples reduce sampling error; biased samples or wording add error.")


def turnout(R, lv):
    grp = R.choice([("age group", ["18–29", "30–44", "45–64", "65 and older"]),
                    ("education", ["no high school diploma", "high school diploma", "some college", "college degree"]),
                    ("income", ["under $30,000", "$30,000–$74,999", "$75,000–$149,999", "$150,000 or more"])])
    yr = R.choice([2012, 2014, 2016, 2018, 2020, 2022, 2024])
    pres = yr % 4 == 0
    base = R.randint(40, 50) if pres else R.randint(25, 35)
    vals = []
    v = base
    for _ in range(4):
        vals.append(v)
        v += R.randint(5, 12)
    tbl = "<table class='sn-table'><tr><th>%s</th><th>Turnout in %d (%%)</th></tr>" % (grp[0][0].upper() + grp[0][1:], yr) + "".join(
        "<tr><td>%s</td><td>%d</td></tr>" % (g, x) for g, x in zip(grp[1], vals)) + "</table>"
    k = R.randrange(3)
    if k == 0:
        return item("Based on the table, which group voted at the highest rate?" + tbl, grp[1][3], grp[1][:3],
                    "%s had the highest turnout, %d%%." % (grp[1][3], vals[3]))
    if k == 1:
        d = vals[3] - vals[0]
        return item("How many percentage points higher was turnout for the top group than for the bottom group?" + tbl, "%d points" % d,
                    ["%d points" % (d + 5), "%d points" % (vals[3] - vals[1]), "%d points" % (vals[2] - vals[0])],
                    "%d − %d = %d points." % (vals[3], vals[0], d))
    if grp[0] == "age group":
        ans = "Older citizens vote at higher rates, so candidates focus on issues like Social Security"
    else:
        ans = "Citizens with more %s vote at higher rates, so their concerns may get more attention" % ("education" if grp[0] == "education" else "income")
    return item("Which implication of the data in the table is most accurate?" + tbl, ans,
                ["Turnout is the same across groups, so campaigns treat them all alike", "The lowest group votes at higher rates than the top group",
                 "The table shows that %d was a %s election with no change" % (yr, "presidential" if pres else "midterm")],
                "Turnout rises across the table, and officials respond to groups that vote.")


EV = [("California", 54), ("Texas", 40), ("Florida", 30), ("New York", 28), ("Pennsylvania", 19), ("Illinois", 19), ("Ohio", 17), ("Georgia", 16),
      ("North Carolina", 16), ("Michigan", 15), ("Arizona", 11), ("Wisconsin", 10), ("Minnesota", 10), ("Nevada", 6), ("Iowa", 6), ("New Hampshire", 4)]


def electoral(R, lv):
    k = R.randrange(3)
    if k == 0:
        st = R.sample(EV, 4)
        tot = sum(e for _, e in st)
        return item("A candidate wins %s. How many electoral votes is that?" % ", ".join("%s (%d)" % s for s in st), str(tot),
                    [str(tot - st[0][1]), str(tot + R.choice([3, 4, 6])), str(sum(e for _, e in st[:2]))],
                    "%s = %d." % (" + ".join(str(e) for _, e in st), tot))
    if k == 1:
        have = R.randint(200, 265)
        need = 270 - have
        return item("A candidate has %d electoral votes. How many more are needed to win the presidency?" % have, str(need),
                    [str(269 - have), str(538 - have), str(need + 10)], "270 of 538 is a majority: 270 − %d = %d." % (have, need))
    s, e = R.choice(EV)
    pct = R.randint(46, 52)
    return item("A candidate wins %d%% of the popular vote in %s, and the other two candidates split the rest. How many of the state’s %d electoral votes does the winner receive?"
                % (pct, s, e), str(e), [str(round(e * pct / 100)), str(e // 2), "0"],
                "Under winner-take-all, the candidate with the most votes in %s receives all %d electoral votes." % (s, e))


def budget(R, lv):
    m = R.randint(58, 72)
    d = R.randint(20, 30)
    i = 100 - m - d
    yr = R.choice([2019, 2021, 2023, 2025])
    tbl = ("<table class='sn-table'><tr><th>Federal spending, %d</th><th>%%</th></tr><tr><td>Mandatory spending (Social Security, Medicare, Medicaid…)</td><td>%d</td></tr>"
           "<tr><td>Discretionary spending (defense, education…)</td><td>%d</td></tr><tr><td>Interest on the debt</td><td>%d</td></tr></table>") % (yr, m, d, i)
    k = R.randrange(2)
    if k == 0:
        return item("What share of federal spending did Congress have to approve in annual appropriations?" + tbl, "%d%%" % d,
                    ["%d%%" % m, "%d%%" % i, "%d%%" % (100 - d)], "Only discretionary spending (%d%%) is set by annual appropriations." % d)
    return item("Which conclusion about the budget is best supported by the table?" + tbl,
                "Most spending is mandatory, so Congress controls a small part of the budget each year",
                ["Most spending is discretionary, so Congress sets most of it each year", "Interest on the debt is the largest category of spending",
                 "Defense alone is more than half of all federal spending"],
                "Mandatory spending (%d%%) is the largest share; it continues under existing law." % m)


MAKERS = {}
for _u in range(1, 6):
    MAKERS["gov_terms%d" % _u] = P.term_maker(_u, D.ROWS[_u], (lambda g: D.GN[g]), D.REL)
for _u in (1, 2, 3, 5):
    MAKERS["gov_docs%d" % _u] = docs_maker(_u)
    MAKERS["gov_scen%d" % _u] = scen_maker(_u)
MAKERS.update({"gov_poll": poll, "gov_turnout": turnout, "gov_ec": electoral, "gov_budget": budget})


# ------------------------------------------------------------------ lesson text
from us_ap_econ import _body, _f

TEXT = {
    "g1": (_body(["American government rests on <b>natural rights</b>, <b>popular sovereignty</b>, the social contract, republicanism and <b>limited government</b>.",
                  "The weak <b>Articles of Confederation</b> led to the Constitution, which divides power among three branches (<b>separation of powers</b>) and lets each limit the others (<b>checks and balances</b>).",
                  "<b>Federalism</b> splits power between the nation and the states. Grants, mandates and court rulings such as McCulloch v. Maryland and United States v. Lopez move the balance back and forth."],
                 [("Congress gives states highway money only if they set the drinking age at 21. What is this?", ["Money comes with a requirement", "States can refuse the money"], "Conditions of aid")],
                 ["Confusing Federalist No. 10 (factions in a large republic) with Federalist No. 51 (checks and balances).",
                  "Calling every federal requirement an unfunded mandate; conditions of aid come with money states may refuse.",
                  "Thinking Brutus No. 1 supported the Constitution; it was an Anti-Federalist essay."]),
           _f(("What topics are in Foundations of American Democracy?", "Democratic ideals and models, the Articles of Confederation, ratification, constitutional principles and federalism."),
              ("Which required documents and cases belong to this unit?", "The Declaration of Independence, the Articles of Confederation, the Constitution, Federalist No. 10 and 51, Brutus No. 1, McCulloch v. Maryland and United States v. Lopez."))),
    "g2": (_body(["Congress is bicameral. House rules favor the majority, while Senate rules such as the <b>filibuster</b> protect the minority. Committees do most of the work.",
                  "Presidents use formal powers (veto, appointments, commander in chief) and informal powers (executive orders, the bully pulpit, signing statements).",
                  "Courts use <b>judicial review</b> (Marbury v. Madison) and precedent. The bureaucracy carries out laws through rule-making, overseen by Congress and the president."],
                 [("Sixty senators vote to end a long speech blocking a bill. What did they use?", ["Extended debate is a filibuster", "Ending it needs 60 votes"], "Cloture")],
                 ["Mixing up redistricting (drawing lines) and reapportionment (dividing seats among states).",
                  "Saying executive agreements need Senate approval; treaties do.", "Treating a pocket veto as one Congress can override."]),
           _f(("What topics are in Interactions Among Branches of Government?", "Congress, the presidency, the courts, the bureaucracy and how each branch checks the others."),
              ("Which required documents and cases belong to this unit?", "Federalist No. 70 and 78, Marbury v. Madison, Baker v. Carr and Shaw v. Reno."))),
    "g3": (_body(["<b>Civil liberties</b> protect individuals from government; <b>civil rights</b> protect groups from discrimination.",
                  "Through <b>selective incorporation</b>, the Fourteenth Amendment’s Due Process Clause applies most of the Bill of Rights to the states, case by case.",
                  "The Equal Protection Clause, social movements and laws such as the Civil Rights Act of 1964 expanded civil rights. Courts balance liberty against order and safety."],
                 [("A state refuses to give a lawyer to a poor man accused of a felony. Which case applies?", ["The Sixth Amendment right to counsel", "Applied to the states"], "Gideon v. Wainwright")],
                 ["Confusing the Establishment Clause (no official religion) with the Free Exercise Clause (freedom to practice).",
                  "Thinking free speech is absolute; time, place and manner limits and clear dangers can be regulated.",
                  "Calling every school segregation case Plessy; Brown v. Board overturned ‘separate but equal’ in public schools."]),
           _f(("What topics are in Civil Liberties and Civil Rights?", "The Bill of Rights, the First and Second Amendments, selective incorporation, the rights of the accused, privacy and equal protection."),
              ("Which required cases belong to this unit?", "Engel v. Vitale, Wisconsin v. Yoder, Tinker v. Des Moines, Schenck v. United States, New York Times Co. v. United States, Gideon v. Wainwright, McDonald v. Chicago and Brown v. Board of Education."))),
    "g4": (_body(["People form political views through <b>political socialization</b>: family, school, peers, media and major events.",
                  "Pollsters use <b>random, representative samples</b>; the margin of error, question wording and nonresponse affect accuracy.",
                  "Liberal, conservative and libertarian <b>ideologies</b> lead to different views on the role of government in the economy (fiscal and monetary policy) and in social life."],
                 [("A poll shows 48% to 45% with a margin of error of ±3. Who is ahead?", ["Each number can be off by 3", "The ranges overlap"], "It is a statistical tie")],
                 ["Confusing fiscal policy (Congress and the president tax and spend) with monetary policy (the Federal Reserve).",
                  "Trusting a large but self-selected online poll; size does not fix a biased sample.", "Mixing up generational and lifecycle effects."]),
           _f(("What topics are in American Political Ideologies and Beliefs?", "American values, political socialization, public opinion polling, ideologies and their effect on economic and social policy."),
              ("What is the difference between liberal and libertarian views?", "Liberals favor more government role in the economy but less in personal life; libertarians favor less government in both."))),
    "g5": (_body(["Voting rights expanded through amendments and laws. Voters choose by party, past performance (retrospective), future promises (prospective) or self-interest (rational choice).",
                  "<b>Linkage institutions</b> — parties, interest groups, elections and the media — connect citizens to government.",
                  "Campaigns run through primaries, conventions and the <b>Electoral College</b>. After <b>Citizens United v. FEC</b>, super PACs may spend unlimited sums independently."],
                 [("A candidate wins 49% of a state’s popular vote in a three-way race. How many of its electoral votes does she get?", ["Most states are winner-take-all", "Most votes wins the state"], "All of them")],
                 ["Saying super PACs may give money directly to candidates; they spend independently.",
                  "Confusing open primaries (any voter) with closed primaries (party members only).", "Treating dealignment as realignment."]),
           _f(("What topics are in Political Participation?", "Voting and turnout, political parties, third parties, interest groups, elections and campaigns, campaign finance and the media."),
              ("Which required case belongs to this unit?", "Citizens United v. FEC (2010), on independent political spending by corporations and unions."))),
}


def quotes(R, lv):
    i = R.randrange(len(D.QUOTES))
    ex, src, idea = D.QUOTES[i]
    oth = [q for q in D.QUOTES if q[1] != src]
    R.shuffle(oth)
    if R.random() < .5:
        srcs = []
        for q in oth:
            if q[1] not in srcs:
                srcs.append(q[1])
        return item("This excerpt comes from which document? " + ex, src[0].upper() + src[1:], [s[0].upper() + s[1:] for s in srcs],
                    "The words come from %s, which argues that %s." % (src, idea))
    ideas = []
    for q in oth:
        if q[2] not in ideas:
            ideas.append(q[2])
    return item("Which idea does this excerpt from %s express? " % src + ex, idea, ideas, "%s argues here that %s." % (src[0].upper() + src[1:], idea))


def powers(R, lv):
    i = R.randrange(len(D.POWERS))
    p, who = D.POWERS[i]
    holders = sorted({w for _, w in D.POWERS if w != who})
    R.shuffle(holders)
    if R.random() < .5:
        return item("Under the Constitution and current practice, who has the power to %s?" % p, who[0].upper() + who[1:], [h[0].upper() + h[1:] for h in holders],
                    "The power to %s belongs to %s." % (p, who))
    others = [q for q, w in D.POWERS if w != who and not (who.startswith("the House") and w == "Congress") and not (who == "the Senate" and w == "Congress")
              and not (who == "Congress" and w in ("the House of Representatives", "the Senate")) and not ({who, w} == {"the federal courts", "the Supreme Court"})]
    R.shuffle(others)
    return item("Which of these is a power of %s?" % who, "To " + p, ["To " + q for q in others],
                "%s has the power to %s." % (who[0].upper() + who[1:], p))


MAKERS.update({"gov_quotes": quotes, "gov_powers": powers})
for _u in range(1, 6):
    MAKERS["gov_terms%d" % _u] = P.term_maker(_u, D.ROWS[_u], (lambda g: D.GN[g]), D.REL)
