# -*- coding: utf-8 -*-
"""Makers for AP Psychology (us_ap.py): term, example and researcher questions from us_ap_psych_data,
research-methods questions built from unit-specific study scenarios, and descriptive statistics."""
import statistics
from us_ap_own import item, num
import us_ap_psych_data as D

UNITS = {1: D.U1, 2: D.U2, 3: D.U3, 4: D.U4, 5: D.U5}


def shuf(R, w):
    w = list(w)
    R.shuffle(w)
    return w


def cap(s):
    return s[0].upper() + s[1:]


def _others(R, rows, i, idx, same_first=True):
    g = rows[i][0]
    same = [r for j, r in enumerate(rows) if j != i and r[0] == g]
    diff = [r for j, r in enumerate(rows) if j != i and r[0] != g]
    R.shuffle(same)
    R.shuffle(diff)
    pool = (same + diff) if same_first else (diff + same)
    out = []
    for r in pool:
        v = r[idx] if idx != 3 else r[3][0]
        if v not in out:
            out.append(v)
    return out


GN = {"gen": "heredity and environment", "neu": "neurons", "nt": "neurotransmitters and drugs", "sys": "the nervous and endocrine systems", "br": "the brain",
      "slp": "sleep", "sen": "sensation", "per": "perception", "thk": "thinking and problem solving", "mem": "memory", "int": "intelligence and testing",
      "dev": "development", "cc": "classical conditioning", "op": "operant conditioning", "sl": "social learning", "att": "social psychology",
      "mot": "motivation and emotion", "hlth": "health and stress", "dx": "psychological disorders", "tx": "treatment"}
PERS = "personality"
REL = {"sen": ("per",), "neu": ("nt", "br", "sys"), "nt": ("neu",), "br": ("sys", "neu"), "sys": ("br", "neu"), "hlth": ("dx", "tx", "mot"), "dx": ("tx",), "mot": ("hlth",), "thk": ("int", "mem"), "mem": ("thk",), "int": ("thk",)}


def gname(u, g):
    return PERS if (u == 4 and g == "per") else GN[g]


def term_maker(u, rows=None, gn=None, rel=None):
    rows = rows if rows is not None else UNITS[u]
    GNF = gn or (lambda g: gname(u, g))
    RELD = REL if rel is None else rel

    def mk(R, lv):
        i = R.randrange(len(rows))
        g, t, d, ex = rows[i]
        k = R.randrange(8)
        if k == 6:
            same = [r for j, r in enumerate(rows) if j != i and r[0] == g]
            R.shuffle(same)
            if len(same) < 3:
                return None
            w = ["%s → %s" % (same[0][3][0], same[1][1]), "%s → %s" % (same[1][3][0], same[2][1]), "%s → %s" % (same[2][3][0], same[0][1])]
            return item("In %s, which example is correctly paired with the concept it illustrates?" % GNF(g), "%s → %s" % (R.choice(ex), t), w,
                        "This is an example of %s: %s." % (t, d))
        if k == 7:
            out = [r for r in rows if r[0] != g and r[0] not in RELD.get(g, ()) and g not in RELD.get(r[0], ())]
            same = [r for j, r in enumerate(rows) if j != i and r[0] == g]
            if len(out) < 1 or len(same) < 2:
                return None
            o = R.choice(out)
            R.shuffle(same)
            return item("Three of these terms are concepts in %s. Which one is not?" % GNF(g), o[1], [t, same[0][1], same[1][1]],
                        "%s belongs to %s: %s." % (cap(o[1]), GNF(o[0]), o[2]))
        if k == 5:
            same = [r for j, r in enumerate(rows) if j != i and r[0] == g]
            R.shuffle(same)
            if len(same) < 3:
                return None
            w = ["%s: %s" % (cap(same[0][1]), same[1][2]), "%s: %s" % (cap(same[1][1]), same[2][2]), "%s: %s" % (cap(same[2][1]), same[0][2])]
            return item("In %s, which term is matched with its correct meaning?" % GNF(g), "%s: %s" % (cap(t), d), w, "%s is %s." % (cap(t), d))
        if k == 0:
            return item("Which term describes %s?" % d, t, _others(R, rows, i, 1), "%s is %s." % (cap(t), d))
        if k == 1:
            return item("Which best describes %s?" % t, cap(d), [cap(x) for x in _others(R, rows, i, 2)], "%s: %s." % (cap(t), d))
        if k == 2:
            e = R.choice(ex)
            return item("%s Which concept does this best illustrate?" % e, t, _others(R, rows, i, 1), "This is an example of %s: %s." % (t, d))
        if k == 3:
            return item("Which is the best example of %s?" % t, ex[0], _others(R, rows, i, 3), "%s is %s." % (cap(t), d))
        # accurate statement
        w = _others(R, rows, i, 2)[:3]
        return item("Which statement about %s is accurate?" % GNF(g), "%s is %s." % (cap(t), d), ["%s is %s." % (cap(t), x) for x in w],
                    "%s is %s." % (cap(t), d))
    return mk


def researcher_maker(u, rows=None, q1="Which psychologist is best known for %s?"):
    rows = rows if rows is not None else D.RESEARCHERS[u]

    def mk(R, lv):
        i = R.randrange(len(rows))
        n, w = rows[i]
        others = shuf(R, [r for j, r in enumerate(rows) if j != i])
        if R.random() < .5:
            return item(q1 % w, n, [r[0] for r in others if r[0] != n], "%s is known for %s." % (n, w))
        return item("%s is best known for" % n, w, [r[1] for r in others if r[0] != n], "%s is known for %s." % (n, w))
    return mk


# ------------------------------------------------------------------ research methods with unit-specific studies
STUDIES = {
    1: [("hours of sleep the night before (4 or 8 hours)", "number of words recalled on a memory test", "college students"),
        ("whether participants drink a caffeinated or a decaffeinated drink", "reaction time on a computer task", "adult volunteers"),
        ("whether a loud tone or a soft tone is played", "how often participants detect a faint light", "high school students"),
        ("the amount of time spent in a dark room (1, 5 or 20 minutes)", "the dimmest light participants can see", "adult volunteers"),
        ("whether participants chew gum during a lecture", "scores on a quiz about the lecture", "college students"),
        ("the brightness of a screen used before bed", "time taken to fall asleep", "teenagers"),
        ("whether a drug that blocks dopamine is given", "the number of lever presses for a reward", "laboratory rats")],
    2: [("whether students study by rereading or by self-testing", "scores on a test one week later", "college students"),
        ("whether a word list is studied in a quiet room or a noisy cafeteria", "number of words recalled", "high school students"),
        ("whether witnesses are asked how fast cars ‘hit’ or ‘smashed’ into each other", "estimated speed of the cars", "college students"),
        ("whether a problem is framed as ‘lives saved’ or ‘lives lost’", "percentage choosing the risky option", "adult volunteers"),
        ("whether students hear a growth-mindset message", "number of practice problems attempted", "middle school students"),
        ("the length of a list of digits (5, 7 or 9 digits)", "accuracy of immediate recall", "adult volunteers"),
        ("whether students study in one long session or three short sessions", "scores on a test a month later", "college students")],
    3: [("whether children watch an adult hit a Bobo doll or play quietly", "number of aggressive acts toward the doll", "preschool children"),
        ("whether a rat is rewarded on a fixed-ratio or a variable-ratio schedule", "rate of lever pressing", "laboratory rats"),
        ("whether parents use time-outs or verbal warnings", "number of tantrums per week", "toddlers"),
        ("whether students receive praise for effort or for intelligence", "willingness to try a harder puzzle", "fifth-grade students"),
        ("whether infants see a toy hidden under a blanket", "how long they search for the toy", "8-month-old infants"),
        ("whether a tone is paired with a puff of air", "number of eye blinks to the tone alone", "adult volunteers"),
        ("whether teenagers are told their peers are watching", "number of risky choices in a driving game", "teenagers")],
    4: [("whether confederates give a wrong answer before the participant", "percentage of trials on which participants conform", "college students"),
        ("whether one or five other people are present when someone appears to need help", "time taken to offer help", "adult volunteers"),
        ("whether participants write an essay that agrees or disagrees with their own view", "change in their attitude afterward", "college students"),
        ("whether an authority figure wears a lab coat or casual clothes", "percentage of participants who obey", "adult volunteers"),
        ("whether participants work alone or in a group of six", "amount of effort put into pulling a rope", "college students"),
        ("whether participants hold a pen in their teeth or in their lips", "ratings of how funny cartoons are", "college students"),
        ("whether participants are told the task is a test of ability", "test performance of the participants", "high school students")],
    5: [("whether patients receive cognitive-behavioral therapy or are put on a waiting list", "scores on a depression scale after 12 weeks", "adults with depression"),
        ("whether participants practice mindfulness for 10 minutes a day", "reported stress levels", "college students"),
        ("whether patients receive a new antidepressant or a placebo pill", "scores on a depression scale", "adults with depression"),
        ("whether participants write about things they are grateful for", "ratings of life satisfaction", "adult volunteers"),
        ("whether people with spider phobia receive exposure therapy", "how close they are willing to stand to a spider", "adults with a phobia"),
        ("whether students exercise for 30 minutes before an exam", "anxiety ratings before the exam", "college students"),
        ("whether patients join a weekly support group", "number of days missed from work", "adults with chronic illness")],
}
CORR = {1: [("hours of sleep", "reaction time"), ("caffeine intake", "anxiety ratings"), ("age", "hearing sensitivity to high pitches")],
        2: [("hours spent studying", "exam scores"), ("hours of sleep", "number of words recalled"), ("IQ scores", "school grades")],
        3: [("hours of violent video games played", "aggressive behavior"), ("parental warmth", "children’s self-esteem"), ("number of books at home", "reading scores")],
        4: [("time spent with a group", "liking for the group"), ("self-esteem", "conformity"), ("crowd size", "likelihood of helping")],
        5: [("daily stress", "number of colds per year"), ("exercise", "depression scores"), ("social support", "recovery time after surgery")]}


def methods_maker(u):
    studies = STUDIES[u]
    corrs = CORR[u]

    def mk(R, lv):
        k = R.randrange(9)
        iv, dv, who = R.choice(studies)
        study = "Researchers randomly assign %s to groups that differ in %s, and then measure %s." % (who, iv, dv)
        if k == 0:
            other = [x[1] for x in studies if x[1] != dv]
            return item(study + " What is the independent variable?", cap(iv), [cap(dv)] + shuf(R, [cap(x[0]) for x in studies if x[0] != iv])[:2],
                        "The independent variable is the factor the researchers manipulate: %s." % iv)
        if k == 1:
            return item(study + " What is the dependent variable?", cap(dv), [cap(iv)] + shuf(R, [cap(x[1]) for x in studies if x[1] != dv])[:2],
                        "The dependent variable is what is measured: %s." % dv)
        if k == 2:
            return item(study + " Why do the researchers use random assignment?", "To make the groups similar before the treatment, so differences can be linked to the independent variable",
                        ["To make sure the sample represents the whole population, so results can be generalized to everyone", "To keep participants from knowing which group they are in, so they cannot guess the hypothesis", "To make the dependent variable easier to measure, so the results contain less error"],
                        "Random assignment controls for participant differences; random sampling is about generalizing to a population.")
        if k == 3:
            return item(study + " Which conclusion is possible if the groups differ significantly?", "The difference in %s caused a difference in %s" % (iv.split(" (")[0], dv),
                        ["The two variables are only correlated, so no conclusion about cause can be drawn", "The results apply to every population, whoever was in the sample", "The difference in %s caused a difference in %s" % (dv, iv.split(" (")[0])],
                        "A true experiment with random assignment allows a cause-and-effect conclusion.")
        a, b = R.choice(corrs)
        r = R.choice([-0.82, -0.65, -0.41, -0.15, 0.12, 0.38, 0.57, 0.79, 0.91, -0.93])
        if k == 4:
            ans = ("a strong" if abs(r) >= .7 else "a moderate" if abs(r) >= .35 else "a weak") + (" positive" if r > 0 else " negative") + " correlation"
            opts = ["a strong positive correlation", "a strong negative correlation", "a moderate positive correlation", "a moderate negative correlation",
                    "a weak positive correlation", "a weak negative correlation"]
            return item("A study finds r = %s between %s and %s. This is" % (num(r).replace("−", "−"), a, b), ans,
                        shuf(R, [o for o in opts if o != ans and (o.split()[1] == ans.split()[1] or o.split()[2] == ans.split()[2])])[:3],
                        "The sign shows the direction; the closer r is to ±1, the stronger the relationship.")
        if k == 5:
            return item("A study finds a correlation of %s between %s and %s. What can the researchers conclude?" % (num(r), a, b),
                        "The two variables are related, but this alone does not show that one causes the other",
                        ["%s causes changes in %s, because the correlation is statistically significant" % (cap(a), b), "%s causes changes in %s, so changing one will change the other" % (cap(b), a), "There is no relationship at all between the variables, because correlation is not causation"],
                        "Correlation does not prove causation; a third variable could explain the link.")
        if k == 6:
            opts = [("Researchers watch children on a playground without interfering.", "naturalistic observation"),
                    ("A psychologist studies one patient with a rare brain injury in great depth.", "case study"),
                    ("Thousands of people answer questions about their sleep habits.", "survey"),
                    ("Researchers measure two variables to see whether they are related, without manipulating either.", "correlational study"),
                    ("Researchers manipulate one variable and randomly assign participants to conditions.", "experiment"),
                    ("Researchers combine the results of many earlier studies on the same question.", "meta-analysis")]
            d, ans = R.choice(opts)
            return item(d + " Which research method is this?", ans, shuf(R, [o[1] for o in opts if o[1] != ans])[:3], "This describes a %s." % ans)
        if k == 7:
            rows = [("Participants are told the general nature of the study before agreeing to take part.", "informed consent"),
                    ("After the study, researchers explain its purpose and any deception used.", "debriefing"),
                    ("Neither the participants nor the researchers who measure the results know who received the real treatment.", "double-blind procedure"),
                    ("Participants who receive an inactive pill improve because they expect to.", "placebo effect"),
                    ("Researchers’ expectations influence the results without them meaning to.", "experimenter bias"),
                    ("Participants change their behavior because they know they are being watched.", "Hawthorne effect"),
                    ("A study is repeated with different participants to see whether the results hold.", "replication"),
                    ("Every member of the population has an equal chance of being chosen for the study.", "random sampling")]
            d, ans = R.choice(rows)
            return item(d + " Which term describes this?", ans, shuf(R, [o[1] for o in rows if o[1] != ans])[:3], "This describes %s." % ans)
        rows = [("number of hours slept", "the number of hours a fitness tracker records as asleep"), ("stress", "a score on a 10-item stress questionnaire"),
                ("aggression", "the number of times a child hits a doll in 10 minutes"), ("memory", "the number of words recalled from a list of 20"),
                ("happiness", "a self-rating on a 1–10 life satisfaction scale"), ("helping", "whether a participant picks up dropped papers within 30 seconds")]
        v, od = R.choice(rows)
        return item("Which is the best operational definition of %s?" % v, cap(od), ["How much %s each participant feels, in the participant’s own words" % v, "The general idea of %s as described in a psychology textbook" % v, "Whether the researcher believes that %s is important in daily life" % v],
                    "An operational definition states exactly how a variable is measured.")
    return mk


CTX = {1: ("reaction times in milliseconds", "ms"), 2: ("words recalled", "words"), 3: ("lever presses per minute", "presses"),
       4: ("seconds taken to help", "seconds"), 5: ("scores on a stress scale", "points")}


def stats_maker(u):
    lab, unit = CTX[u]

    def mk(R, lv):
        k = R.randrange(6)
        if k < 4:
            n = R.choice([5, 6, 7])
            xs = [R.randint(2, 30) for _ in range(n)]
            if u == 1:
                xs = [R.randint(18, 45) * 10 for _ in range(n)]
            xs.sort()
            data = ", ".join(map(str, xs))
            if k == 0:
                m = sum(xs) / n
                return item("A study records these %s: %s. What is the mean?" % (lab, data), num(m), [num(statistics.median(xs)), num(max(xs) - min(xs)), num(m + 1)],
                            "Mean = sum ÷ number of scores = %d ÷ %d = %s." % (sum(xs), n, num(m)))
            if k == 1:
                md = statistics.median(xs)
                return item("A study records these %s: %s. What is the median?" % (lab, data), num(md), [num(sum(xs) / n), num(max(xs) - min(xs)), num(xs[0])],
                            "Put the scores in order; the median is the middle score%s." % (" (the mean of the two middle scores)" if n % 2 == 0 else ""))
            if k == 2:
                return item("A study records these %s: %s. What is the range?" % (lab, data), num(max(xs) - min(xs)), [num(max(xs)), num(sum(xs) / n), num(max(xs) + min(xs))],
                            "Range = highest − lowest = %d − %d." % (max(xs), min(xs)))
            xs.append(R.choice([xs[0] * 6, 150, 400]) if u != 1 else 2500)
            data = ", ".join(map(str, xs))
            return item("A study records these %s: %s. Which measure of central tendency best describes the typical score?" % (lab, data), "The median, because the outlier pulls the mean up",
                        ["The mean, because it uses every score", "The range, because it shows the spread", "The mode, because every set has one"],
                        "An extreme score (outlier) distorts the mean but barely moves the median.")
        mean, sd = R.choice([(100, 15), (50, 10), (500, 100), (20, 4), (70, 5)])
        k2 = R.randrange(3)
        if k2 == 0:
            return item("Scores on a test are normally distributed with a mean of %d and a standard deviation of %d. About what percentage of scores fall between %d and %d?" % (mean, sd, mean - sd, mean + sd),
                        "68%", ["95%", "99.7%", "50%"], "About 68% of scores lie within 1 standard deviation of the mean.")
        if k2 == 1:
            return item("Scores are normally distributed with a mean of %d and a standard deviation of %d. About what percentage of scores fall between %d and %d?" % (mean, sd, mean - 2 * sd, mean + 2 * sd),
                        "95%", ["68%", "99.7%", "75%"], "About 95% of scores lie within 2 standard deviations of the mean.")
        z = R.choice([1, 2, -1, -2])
        x = mean + z * sd
        return item("Scores are normally distributed with a mean of %d and a standard deviation of %d. What is the z-score of a score of %d?" % (mean, sd, x), num(z),
                    [num(-z), num(z * 2), num(x / mean)] if num(x / mean) not in (num(z), num(-z), num(2 * z)) else [num(-z), num(z * 2), "0"],
                    "z = (%d − %d)/%d = %s." % (x, mean, sd, num(z)))
    return mk


MAKERS = {}
for _u in range(1, 6):
    MAKERS["psy_terms%d" % _u] = term_maker(_u)
    MAKERS["psy_res%d" % _u] = researcher_maker(_u)
    MAKERS["psy_meth%d" % _u] = methods_maker(_u)
    MAKERS["psy_stats%d" % _u] = stats_maker(_u)


# ------------------------------------------------------------------ lesson text
from us_ap_econ import _body, _f

TEXT = {
    "p1": (_body(["Behavior has <b>biological roots</b>: genes and environment interact, and twin and adoption studies help separate their effects.",
                  "Neurons fire in an <b>all-or-none</b> action potential; neurotransmitters cross the synapse and are either excitatory or inhibitory. Drugs act as agonists or antagonists.",
                  "Each brain region and lobe has typical jobs, but the brain is <b>plastic</b>. Sleep follows a circadian rhythm and NREM–REM cycles; sensation turns physical energy into neural signals."],
                 [("A drug blocks the reuptake of serotonin. What is the effect?", ["Reuptake removes serotonin from the synapse", "Blocking it leaves more serotonin in the synapse"], "It acts as an agonist")],
                 ["Mixing up sensation (detecting) and perception (interpreting).", "Thinking a stronger stimulus makes a stronger action potential; it makes neurons fire more often.",
                  "Placing language production in Wernicke’s area; Broca’s area produces speech, Wernicke’s area understands it."]),
           _f(("What topics are in Biological Bases of Behavior?", "It covers heredity and environment, the nervous and endocrine systems, neurons and neurotransmitters, psychoactive drugs, the brain, sleep and sensation."),
              ("How do I remember agonists and antagonists?", "An agonist mimics or increases a neurotransmitter’s effect; an antagonist blocks it."))),
    "p2": (_body(["Perception is shaped by <b>bottom-up</b> input and <b>top-down</b> expectations. Gestalt principles, depth cues and constancies organize what we see.",
                  "Memory follows encode → store → retrieve. <b>Deep processing</b>, spacing and retrieval practice make memories last; forgetting comes from encoding failure, decay and interference.",
                  "Thinking uses concepts, prototypes, algorithms and heuristics, which can lead to biases. Intelligence tests must be standardized, <b>reliable</b> and <b>valid</b>."],
                 [("You can’t recall a new password because the old one keeps coming to mind. What is this?", ["The old memory blocks the new one", "Old interferes with new"], "Proactive interference")],
                 ["Confusing proactive (old blocks new) and retroactive (new blocks old) interference.", "Treating reliability as validity: a test can be consistent and still measure the wrong thing.",
                  "Calling every quick judgment the availability heuristic; representativeness compares to a prototype."]),
           _f(("What topics are in Cognition?", "Perception, thinking and problem solving, memory and intelligence."),
              ("How do I tell retroactive from proactive interference?", "Ask which memory is blocked. If the new learning blocks the old one, it is retroactive; if the old blocks the new, it is proactive."))),
    "p3": (_body(["Development is studied across the lifespan with <b>cross-sectional</b> and <b>longitudinal</b> designs. Piaget’s stages, attachment, Erikson’s stages and Kohlberg’s moral levels describe change.",
                  "In <b>classical conditioning</b> a neutral stimulus comes to trigger a response after pairing with an unconditioned stimulus.",
                  "In <b>operant conditioning</b> consequences change behavior: reinforcement increases it, punishment decreases it. Schedules of reinforcement and observational learning complete the unit."],
                 [("A teacher removes a quiz when the class finishes homework, and homework rates rise. Which consequence is this?", ["Something unpleasant is removed", "The behavior increases"], "Negative reinforcement")],
                 ["Treating negative reinforcement as punishment; reinforcement always increases a behavior.", "Swapping the UCS and CS in a conditioning scenario.",
                  "Placing object permanence in the preoperational stage; it develops in the sensorimotor stage."]),
           _f(("What topics are in Development and Learning?", "Lifespan development (physical, cognitive, social and moral) and learning: classical conditioning, operant conditioning and social learning."),
              ("Which reinforcement schedule is most resistant to extinction?", "Variable-ratio schedules, such as slot machines, produce high, steady responding that is hardest to extinguish."))),
    "p4": (_body(["Social psychology studies how situations shape us: <b>attributions</b>, attitudes and persuasion, conformity, obedience and group behavior.",
                  "We overuse dispositional explanations for others (fundamental attribution error) and situational ones for ourselves. Cognitive dissonance changes attitudes to fit actions.",
                  "Personality is explained by psychodynamic, humanistic, social-cognitive and <b>trait</b> (Big Five) theories. Motivation and emotion theories explain why we act and feel."],
                 [("Most participants in Asch’s study gave a wrong answer that matched the group. What explains this?", ["They wanted to fit in", "Pressure from a group"], "Normative social influence (conformity)")],
                 ["Confusing conformity (going along with a group) and obedience (following a direct order).", "Calling any helping failure group polarization; the bystander effect is about the number of people present.",
                  "Mixing up the James–Lange theory (body first) and the Cannon–Bard theory (body and emotion at the same time)."]),
           _f(("What topics are in Social Psychology and Personality?", "Social psychology, personality, and motivation and emotion."),
              ("What are the Big Five traits?", "Openness, conscientiousness, extraversion, agreeableness and neuroticism (OCEAN)."))),
    "p5": (_body(["Health psychology looks at <b>stress</b> and coping, the general adaptation syndrome and positive psychology.",
                  "Psychological disorders are diagnosed with the <b>DSM-5-TR</b> and explained by the biopsychosocial model: anxiety, mood, schizophrenia spectrum, trauma, dissociative, personality and other disorders.",
                  "Treatment includes psychodynamic, humanistic, behavioral, cognitive and group therapies, and biomedical therapies such as medication and ECT. Research supports matching treatment to the disorder."],
                 [("A therapist helps a client spot and challenge the thought ‘I always fail’. Which approach is this?", ["Focus is on thought patterns", "Changing thoughts changes feelings"], "Cognitive therapy")],
                 ["Calling schizophrenia a ‘split personality’; that is dissociative identity disorder.", "Treating exposure therapy as cognitive therapy; it is a behavioral therapy based on conditioning.",
                  "Confusing problem-focused coping (change the situation) with emotion-focused coping (change the reaction)."]),
           _f(("What topics are in Mental and Physical Health?", "Mental and physical health: stress and health, positive psychology, psychological disorders and their treatment."),
              ("What are the three stages of the general adaptation syndrome?", "Alarm reaction, resistance and exhaustion (Hans Selye)."))),
}
