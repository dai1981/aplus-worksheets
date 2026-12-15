# -*- coding: utf-8 -*-
"""ACT Reading: longer passages built from the study records (us_sat_rw_bank) with ACT-style questions,
plus makers shared with the SAT Reading and Writing generators."""
from sci_common import lesson
from us_sat_h import TIER, mcq, pick
import us_sat_rw as S
import us_sat_rw2 as W
from us_sat_rw import setup, cap, other
from us_sat_rw_bank import REC

KID, CS, IKI = "Key Ideas and Details", "Craft and Structure", "Integration of Knowledge and Ideas"
OPEN = ["For a long time, many people assumed that %s.", "Until recently, the common view was that %s.", "Most earlier accounts held that %s.",
        "It was once widely believed that %s."]
FN = {"old": "It describes a view that the study later challenges.",
      "bg": "It introduces the topic of the passage.",
      "hyp": "It states the idea that the researchers set out to test.",
      "meth": "It explains how the researchers tested their idea.",
      "find": "It reports what the researchers found.",
      "impl": "It explains what the results suggest."}


def build_passage(R, r, p):
    s = {"bg": r["bg"], "old": R.choice(OPEN) % r["old"],
         "hyp": "However, %s suspected that %s." % (p["team"][0].lower() + p["team"][1:], r["hyp"]),
         "meth": "To find out, %s %s." % (p["they"], r["meth"]),
         "find": "%s found that %s." % (cap(p["they"]), r["find"]),
         "impl": "According to %s, these results suggest that %s." % (p["last"] if p["solo"] else "the team", r["impl"])}
    order = ["bg", "old", "hyp", "meth", "find", "impl"]
    return s, order


def show(s, order, mark=None):
    out = []
    for k in order:
        t = s[k]
        if k == mark:
            t = "<u>%s</u>" % t
        out.append(t)
    return "<span class='pas'>%s</span>" % " ".join(out)


def longq(kinds):
    def mk(R, lv):
        r = R.choice(REC)
        p = setup(R, r)
        s, order = build_passage(R, r, p)
        k = R.choice(kinds)
        they = "the researcher" if p["solo"] else "the researchers"
        if k == "main":
            return mcq("%s<br><br>The main idea of the passage is that:" % show(s, order), r["main"],
                       ["A study found that %s." % r["weak"], "Research has now proved that %s." % r["over"], "Researchers confirmed that %s." % r["old"]],
                       "The passage moves from an old view to a study and its result. The main idea is the study and what it found: <b>%s</b>" % r["main"])
        if k == "detail":
            ans = cap(r["find"]) + "."
            return mcq("%s<br><br>According to the passage, what did %s find?" % (show(s, order), they), ans, [cap(r["contra"]) + ".", cap(r["weak"]) + ".", cap(r["over"]) + "."],
                       "The fifth sentence gives the result: <b>%s</b>" % ans)
        if k == "old":
            ans = cap(r["old"]) + "."
            return mcq("%s<br><br>According to the passage, what was the earlier view of the topic?" % show(s, order), ans, [cap(r["find"]) + ".", cap(r["over"]) + ".", cap(other(R, r, "old")) + "."],
                       "The second sentence describes the earlier view: <b>%s</b>" % ans)
        if k == "method":
            ans = "They %s." % r["meth"] if not p["solo"] else "%s %s." % (cap(p["they"]), r["meth"])
            subj = "They" if not p["solo"] else cap(p["they"])
            ws = ["%s %s." % (subj, other(R, r, "meth")) for _ in range(5)]
            return mcq("%s<br><br>How did %s test the idea described in the passage?" % (show(s, order), they), ans, ws,
                       "The fourth sentence explains the method: <b>%s</b>" % ans)
        if k == "cause":
            ans = "To test whether %s" % r["hyp"]
            return mcq("%s<br><br>According to the passage, why did %s carry out the study?" % (show(s, order), they),
                       ans, ["To show that %s" % r["old"], "To prove that %s" % r["over"], "To find out whether %s" % other(R, r, "hyp")],
                       "The researchers did this to test their idea: <b>%s</b>." % (ans[0].lower() + ans[1:]))
        if k == "agree":
            ans = cap(r["impl"]) + "."
            return mcq("%s<br><br>Based on the passage, %s would most likely agree with which statement?" % (show(s, order), "the author"), ans,
                       [cap(r["old"]) + ".", cap(r["over"]) + ".", cap(other(R, r, "impl")) + "."],
                       "The last sentence states the conclusion the passage supports: <b>%s</b> The other choices repeat the old view, go too far or change the topic." % ans)
        if k == "inf":
            ans = cap(r["inf"]) + "."
            return mcq("%s<br><br>It can most reasonably be inferred from the passage that:" % show(s, order), ans, [cap(max(r["infw"], key=len)) + ".", cap(r["old"]) + ".", cap(r["over"]) + "."],
                       "This follows directly from the finding: <b>%s</b> The other choices repeat the earlier view the passage challenges, go further than the evidence, or are not supported by the passage." % ans)
        if k == "func":
            m = R.choice(order)
            return mcq("%s<br><br>The underlined sentence mainly serves to:" % show(s, order, m), FN[m][3].lower() + FN[m][4:-1] if FN[m].startswith("It ") else FN[m],
                       [FN[x][3].lower() + FN[x][4:-1] for x in order if x != m], "Look at what the sentence does: it %s." % FN[m][3:-1])
        if k == "struct":
            ans = "It presents an earlier view, then describes a study that challenges it."
            return mcq("%s<br><br>Which choice best describes the structure of the passage?" % show(s, order), ans,
                       ["It lists several unrelated studies about the topic.", "It compares two researchers who disagree about the method.", "It describes a problem and then argues that it cannot be solved."],
                       "The passage moves from the old view to a study and its result: <b>%s</b>" % ans)
        if k == "word":
            w = R.choice(("suspected", "assumed", "found", "suggest"))
            mean = {"suspected": ("thought it likely", ["distrusted", "accused", "doubted"]), "assumed": ("believed without proof", ["took on", "pretended", "seized"]),
                    "found": ("discovered", ["established a company", "located by searching", "set up"]), "suggest": ("indicate", ["recommend", "propose as a plan", "hint at politely"])}[w]
            if w not in " ".join(s[k2] for k2 in order):
                return None
            ss = dict(s)
            for k2 in order:
                if w in ss[k2]:
                    ss[k2] = ss[k2].replace(" %s " % w, " <b>%s</b> " % w, 1)
                    break
            return mcq("%s<br><br>As it is used in the passage, the word <b>%s</b> most nearly means:" % (show(ss, order), w), mean[0], mean[1],
                       "In this sentence, %s means <b>%s</b>." % (w, mean[0]))
        return None
    return mk


def key_ideas(G):
    sets = G.sets([(3, longq(("main", "detail", "old", "method", "cause"))), (1, S.central)])
    body = lesson(
        "<p>ACT Reading has passages of about 600–800 words with 9 questions each (36 questions in 40 minutes on the enhanced ACT). "
        "Key Ideas and Details questions ask what the passage says: its main idea, specific details, the order of events and causes and effects.</p>"
        "<p>Read for the structure (what each paragraph does) and go back to the text for details. The right answer can be found in the passage; "
        "wrong answers are often true-sounding but off-topic, too strong or the opposite of the text.</p>",
        [("What did the researchers find?", ["Find the sentence that reports the result."], "the result stated in the passage"),
         ("Main idea", ["Old view → study → result"], "the study and its finding")],
        ["Answering from memory or general knowledge instead of the passage.",
         "Choosing an answer that is true but not the main idea.",
         "Choosing a statement with extreme words (proved, always) that the passage does not use."])
    return dict(short="Key Ideas and Details", title="ACT Reading: Key Ideas and Details",
                meta="ACT Reading practice: 1000 questions on main ideas, details, sequence and cause and effect in science and social-science passages, with explanations.",
                kb="The answer is always in the passage", ks="Find the main idea from the passage's structure, and go back to the text for every detail question.",
                std="Determine central ideas and themes, summarize key details, and understand sequence and cause-and-effect relationships",
                body=body, sets=sets,
                faq=[("How long are ACT Reading passages?", "Usually 600–800 words. Some sections have two shorter paired passages."),
                     ("Should I read the questions first?", "Many students skim the passage first for its structure, then answer the questions going back to the text."),
                     ("How many passages are there?", "Four sets of questions on the enhanced ACT, from literary narrative, social science, humanities and natural science.")])


def inferences(G):
    sets = G.sets([(3, longq(("inf", "agree"))), (1, S.infer)])
    body = lesson(
        "<p>An inference is a conclusion that <b>must</b> follow from the passage, even though it is not stated word for word. "
        "It is close to the text: a small step, not a leap.</p>"
        "<p>For author's view questions, look at the conclusion and the words the author uses to describe the evidence.</p>",
        [("Inference from the finding", ["Stay close to the evidence."], "what the result most directly shows"),
         ("Wrong: 'proves that every …'", ["Too strong."], "overstatement")],
        ["Choosing an answer that could be true but is not supported.",
         "Choosing the earlier view that the passage challenges.",
         "Taking a bigger step than the evidence allows."])
    return dict(short="Inferences and Author’s View", title="ACT Reading: Inferences and the Author's View",
                meta="ACT Reading practice: 1000 inference and author's-view questions on science and social-science passages, with every answer explained.",
                kb="An inference is a small step from the text", ks="Choose the conclusion that the evidence supports directly. Reject answers that repeat the old view or go too far.",
                std="Make logical inferences and determine an author's point of view from a passage",
                body=body, sets=sets,
                faq=[("What is the difference between an inference and a detail?", "A detail is stated; an inference follows from what is stated."),
                     ("How do I find the author's view?", "Look at the conclusion and at opinion words."),
                     ("Why is a reasonable answer wrong?", "Because it needs information that is not in the passage.")])


def craft(G):
    sets = G.sets([(2, longq(("func", "struct", "word"))), (1, S.struct), (1, W.wic)])
    body = lesson(
        "<p>Craft and Structure questions ask how the passage is built: the purpose of a sentence or paragraph, the structure of the whole passage, "
        "and the meaning of words in context.</p>"
        "<ul><li>For a function question, ask what the sentence does: give background, state an idea, describe a method, report a result or draw a conclusion.</li>"
        "<li>For a word in context, put each choice in place of the word and keep the one that fits the sentence.</li></ul>",
        [("Sentence that begins 'For a long time, many people assumed …'", ["It sets up a view to challenge."], "describes an earlier view"),
         ("found in 'They found that …'", ["Not 'set up a company'."], "discovered")],
        ["Choosing the most common meaning of a word instead of its meaning in context.",
         "Describing what a sentence says instead of what it does.",
         "Ignoring a word such as however that shows a change in direction."])
    return dict(short="Craft and Structure", title="ACT Reading: Craft and Structure",
                meta="ACT Reading practice: 1000 questions on the function of sentences, the structure of passages and words in context, with explanations.",
                kb="Ask what the sentence does, not only what it says", ks="Name the job of each sentence (background, idea, method, result, conclusion) and test word meanings in the sentence.",
                std="Determine word meanings in context, analyze text structure and the purpose of parts of a passage, and understand point of view",
                body=body, sets=sets,
                faq=[("How do I answer a word-in-context question?", "Replace the word with each choice and keep the one that keeps the meaning."),
                     ("What does 'mainly serves to' mean?", "It asks for the purpose of a sentence in the passage."),
                     ("Why does however matter?", "It signals that the next idea contrasts with the previous one.")])


def integration(G):
    sets = G.sets([(2, S.evid), (1, S.quant), (2, S.cross)])
    body = lesson(
        "<p>Integration of Knowledge and Ideas questions ask you to evaluate evidence, compare two related passages and use information from a table or graph.</p>"
        "<ul><li>For evidence questions, find the claim first and choose the finding that proves exactly that claim.</li>"
        "<li>For paired passages, note what each author thinks before you compare them.</li>"
        "<li>For data, read the labels and check that the choice matches the right group and year.</li></ul>",
        [("Which finding supports the hypothesis?", ["Match the hypothesis exactly."], "the finding that shows it directly"),
         ("How would the author of Passage B respond?", ["Use Passage B's evidence."], "with the new evidence")],
        ["Choosing evidence that is true but about something else.",
         "Mixing up which passage says what.",
         "Reading the wrong row or column of a table."])
    return dict(short="Integration of Knowledge and Ideas", title="ACT Reading: Evidence, Paired Passages and Data",
                meta="ACT Reading practice: 1000 questions on evaluating evidence, comparing two passages and using data in tables, with explanations.",
                kb="Match the evidence to the exact claim", ks="Find the claim first, keep the two passages apart, and read data labels carefully.",
                std="Analyze arguments and evidence, compare multiple texts, and integrate information from tables and graphs",
                body=body, sets=sets,
                faq=[("Are there paired passages on the ACT?", "Yes, one set of questions is usually based on two shorter related passages."),
                     ("Does ACT Reading have graphs?", "Occasionally; more data questions appear on the Science test."),
                     ("What makes evidence relevant?", "It directly supports or challenges the specific claim.")])


UNITS = [("key-ideas-and-details", 1, key_ideas, KID, "Key ideas and details"),
         ("inferences-and-authors-view", 2, inferences, KID, "Inferences and author's view"),
         ("craft-and-structure", 3, craft, CS, "Craft and structure"),
         ("integration-of-knowledge-and-ideas", 4, integration, IKI, "Integration of knowledge and ideas")]
