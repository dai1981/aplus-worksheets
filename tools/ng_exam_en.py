# -*- coding: utf-8 -*-
"""WAEC English Language and JAMB Use of English: live makers (11+ English and verbal reasoning, the CBSE grammar engine
and en_core), with Nigerian names, towns and naira."""
import re
import cbse_e10 as C
import en_core
import ng_common as N
import cbse_en10 as E
import uk_11p_vr2 as VR2
import uk_11p_en as EN1
import uk_11p_en2 as EN2
import uk_11p_en3 as EN3
from sci_common import lesson

# Nigerian names and places instead of the Indian ones of the CBSE engine
TOWNS = ["Lagos", "Ibadan", "Enugu", "Kano", "Jos", "Abeokuta", "Owerri", "Calabar", "Benin City", "Ilorin", "Kaduna", "Onitsha", "Port Harcourt", "Akure", "Uyo", "Abuja"]
en_core.GIRLS[:] = N.GIRLS[:16]
en_core.BOYS[:] = N.BOYS[:16]
en_core.TOWNS[:] = TOWNS[:12]
C.GIRLS, C.BOYS = list(N.GIRLS), list(N.BOYS)
C.CITIES[:] = TOWNS
C._SWAP = {w: N.GIRLS[i % len(N.GIRLS)] for i, w in enumerate(C.WEST["g"])}
C._SWAP.update({w: N.BOYS[i % len(N.BOYS)] for i, w in enumerate(C.WEST["b"])})
C._SWAP_RE = re.compile(r"\b(%s)\b" % "|".join(sorted(C._SWAP, key=len, reverse=True)))
C._FIX[:] = [("£", "₦"), ("pounds", "naira"), ("in Year 7", "in JSS 1"), ("Year ", "SS "), ("the King", "the President"),
             ("Mr Smith", "Mr Okafor"), ("Mrs Brown", "Mrs Adeyemi"), ("Mr Sharma", "Mr Okafor"), ("Mrs Iyer", "Mrs Adeyemi")]


class _Stop(Exception):
    pass


def cap(unit_fn, rare=None, p=0.25):
    """the (weight, maker) pairs of an 11+ unit"""
    class G:
        def sets(self, makers):
            self.m = makers
            raise _Stop
    g = G()
    try:
        unit_fn(g)
    except _Stop:
        pass
    out = []
    for w, f in g.m:
        def mk(R, lv, f=f):
            it = f(R, lv)
            if it and rare and re.search(rare, it["q"]) and R.random() > p:
                return None
            if it:
                it = dict(it)
                it.pop("key", None)
            return it
        out.append((w, mk))
    return out


def scale(pairs, k):
    tot = sum(w for w, _ in pairs) or 1
    return [(k * w / tot, f) for w, f in pairs]


def own(f):
    return E.own(f)


def en(name):
    return E.en(name)


def T(think, ex, mist, faq):
    return {"body": lesson(think, ex, mist),
            "faq": [{"q": q, "a": a} for q, a in faq]}


def U(slug, dom, title, kb, ks, std, fn, text, short=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=[], fn=fn, fshare=1.0, text=text)


LEXIS, STR, ORAL, COMP = "Lexis", "Structure", "Spelling and Punctuation", "Comprehension"


def _syn():
    return [(6, lex_syn)] + scale(cap(VR2.synonyms, r"Find two words"), 3) + [(1.5, own(C.vocab))]


def _ant():
    return [(6, lex_ant)] + scale(cap(VR2.antonyms, r"Find two words"), 3) + [(1.5, own(C.vocab_opp))]


TX = {
    "syn": T("<p>In <b>nearest in meaning</b> questions, read the whole sentence, then put each option in place of the word. "
             "The option that keeps the meaning of the sentence is the answer. Examiners often put the <b>opposite</b> of the word among the options as a trap.</p>",
             [("Choose the option nearest in meaning to <b>brave</b>: timid, bold, kind, quick", ["‘The brave hunter’ → ‘the bold hunter’ keeps the meaning.", "Timid is the opposite – a trap."], "bold")],
             ["Choosing the opposite instead of the word with the same meaning.", "Choosing a word that is only linked to the word (rain and umbrella).",
              "Not reading the sentence, when the word has more than one meaning."],
             [("How do I answer ‘nearest in meaning’ questions?", "Replace the word with each option in the sentence; the one that keeps the meaning is correct."),
              ("How can I build my vocabulary for WAEC and JAMB?", "Read newspapers and novels, note new words with their meanings and opposites, and learn them in pairs.")]),
    "ant": T("<p>In <b>opposite in meaning</b> questions, first decide what the word means in the sentence, then look for the option that means the reverse. "
             "A word with the <b>same</b> meaning is usually among the options as a trap.</p>",
             [("Choose the option opposite in meaning to <b>generous</b>: kind, mean, rich, wealthy", ["Generous means willing to give.", "The reverse is unwilling to give: mean."], "mean")],
             ["Choosing a synonym instead of the opposite.", "Choosing a word with a negative prefix that does not exist or does not fit.",
              "Ignoring the meaning of the word in the sentence."],
             [("What is the quickest way to find an opposite?", "Say what the word means in a short phrase, then look for the option that means the reverse of that phrase."),
              ("Are words with un- or dis- always the answer?", "No. Check that the word with the prefix is a real word and gives the opposite meaning in the sentence.")]),
    "concord": T("<p><b>Concord</b> means agreement. A singular subject takes a singular verb (<i>The boy plays</i>); a plural subject takes a plural verb (<i>The boys play</i>). "
                 "Find the real subject first: phrases such as <i>along with, as well as, together with</i> do not change it. <i>Each, every, either, neither</i> take singular verbs.</p>",
                 [("The principal, together with the teachers, ____ arrived. (has / have)", ["The subject is ‘the principal’ (singular).", "‘together with the teachers’ does not change the subject."], "has")],
                 ["Making the verb agree with the nearest noun instead of the subject.", "Using a plural verb after each, every, either or neither.",
                  "Treating an amount of money or time as plural: ‘Ten thousand naira is enough.’"],
                 [("What is concord in English?", "Agreement between parts of a sentence, mostly between the subject and the verb, and between a pronoun and the noun it stands for."),
                  ("Do collective nouns take singular or plural verbs?", "Usually singular when the group acts as one (The team is strong); plural when the members act separately.")]),
    "tense": T("<p>Every tense question has a <b>time clue</b>: <i>every day, now, already, since, for, yesterday, ago, by the time, tomorrow</i>. "
               "Match the clue to the tense, then check the subject for singular or plural.</p>",
               [("By the time we arrived, the meeting ____ (start).", ["Two past actions: the meeting started first.", "The earlier action takes the past perfect."], "had started")],
               ["Using the present perfect with a finished past time: ‘I have seen him yesterday’ ✗.", "Mixing up since (point of time) and for (period of time).",
                "Using the simple present for an action happening now."],
               [("How do I choose the right tense quickly?", "Find the time clue in the sentence and match it to the tense."),
                ("When is the past perfect used?", "For the earlier of two past actions: had + past participle.")]),
    "speech": T("<p>In <b>reported speech</b>, the tense usually moves one step back (<i>is → was, will → would, has → had</i>), pronouns change to fit the speaker, "
                "and words of time and place change (<i>today → that day, here → there</i>). Questions become statements: <i>He asked where I lived</i>.</p>",
                [("She said, “I am tired.” → She said that she ____ tired.", ["Reporting verb in the past: move the tense back.", "am → was."], "was")],
                ["Keeping the question order in a reported question: ‘He asked where did I live’ ✗.", "Forgetting to change the pronouns.",
                 "Using ‘that’ with a reported question."],
                [("Does the tense always change in reported speech?", "Not when the statement is still true or the reporting verb is in the present, but in exams the usual answer moves the tense back."),
                 ("How are commands reported?", "With told/asked/ordered + object + to + verb: He told me to sit down.")]),
    "spell": T("<p>WAEC and JAMB test words that are <b>often misspelt</b>: double letters (<i>accommodation, committee</i>), ie/ei (<i>receive, believe</i>), "
               "silent letters and endings (<i>-ance/-ence, -able/-ible</i>). They also test punctuation: capital letters, commas, apostrophes and quotation marks.</p>",
               [("Choose the correctly spelt word: accomodation, accommodation, acommodation, accommadation", ["Two c’s and two m’s.", "accommodation."], "accommodation")],
               ["Writing one letter where two are needed (ocasion ✗ → occasion).", "Mixing up its (belonging to it) and it’s (it is).", "Using an apostrophe in plural nouns."],
               [("How can I improve my spelling?", "Learn the commonly misspelt words in groups by their pattern and write them out often."),
                ("When is an apostrophe used?", "To show possession (the boy’s bag) or a missing letter (it’s = it is), not to make a plural.")]),
    "struct": T("<p>In <b>lexis and structure</b> questions, choose the option that best completes the sentence. Check the <b>part of speech</b> the gap needs "
                "(noun, verb, adjective, adverb, preposition), then the grammar: tense, number and word order.</p>",
                [("He spoke so ____ that everyone heard him. (loud / loudly)", ["The gap describes how he spoke – a verb.", "An adverb describes a verb."], "loudly")],
                ["Choosing an adjective where an adverb is needed.", "Ignoring the word order of the sentence.", "Choosing an option that sounds right but has the wrong part of speech."],
                [("What does lexis and structure test?", "Vocabulary (lexis) and grammar (structure): choosing words and forms that fit the sentence correctly."),
                 ("How do I know which part of speech is needed?", "Look at the words around the gap: after an article you need a noun or adjective; after a verb, often an adverb.")]),
    "fig": T("<p><b>Figures of speech</b> and <b>idioms</b> do not mean exactly what the words say. A <i>simile</i> compares with like or as, a <i>metaphor</i> says one thing is another, "
             "<i>personification</i> gives human qualities to things. For an idiom, choose the meaning that fits the whole sentence, not the literal words.</p>",
             [("‘He let the cat out of the bag.’ What does this mean?", ["It is an idiom; there is no real cat.", "It means he told a secret."], "He revealed a secret.")],
             ["Taking an idiom literally.", "Mixing up simile (like/as) and metaphor.", "Mixing up homophones such as their, there and they’re."],
             [("What is the difference between a simile and a metaphor?", "A simile uses like or as (as brave as a lion); a metaphor says one thing is another (he is a lion)."),
              ("How do I learn idioms?", "Learn them in sentences with their meanings, and notice them when you read.")]),
    "comp": T("<p>For <b>comprehension</b>, read the passage once for the main idea, then read each question and find the part of the passage that answers it. "
              "The answer must come from the passage, not from what you already know. For vocabulary questions, use the words around the word.</p>",
              [("“The hall was packed, so latecomers stood at the back.” Why did latecomers stand?", ["Find the sentence about latecomers.", "‘packed’ means full."], "The hall was full.")],
              ["Answering from your own knowledge instead of the passage.", "Choosing an option that is true but does not answer the question.",
               "Ignoring words such as not, except and only in the question."],
              [("How should I read a comprehension passage in the exam?", "Skim it for the main idea, then scan for the part that answers each question."),
               ("What if two options look correct?", "Go back to the passage and choose the one the passage actually states or clearly implies.")]),
}


def lexis_structure():
    return (scale(cap(EN1.grammar), 4) + scale(cap(EN1.word_classes), 3) + [(1.5, en("adj_or_adv")), (1, en("relative")), (1, en("collocation")),
            (1, en("phrasal")), (1, en("word_form")), (1, en("prep_time")), (1, en("prep_place")), (1, own(C.det_fill)), (1, en("articles")),
            (0.8, own(C.modal_fill)), (0.8, own(C.modal_func)), (0.6, en("much_many")), (0.6, en("few_little")), (0.6, en("comp_sent"))])


def units(exam, sect):
    vr = [
        U("vocabulary-nearest-in-meaning", LEXIS, "Vocabulary: Nearest in Meaning", "Put each option into the sentence", "Replace the word with each option; the one that keeps the meaning is the answer. The opposite is often a trap.",
          "Lexis: words and expressions nearest in meaning to a given word.", _syn(), TX["syn"]),
        U("vocabulary-opposite-in-meaning", LEXIS, "Vocabulary: Opposite in Meaning", "Say the meaning, then reverse it", "Decide what the word means, then choose the option that means the reverse. A synonym is often a trap.",
          "Lexis: words and expressions opposite in meaning to a given word.", _ant(), TX["ant"]),
        U("concord", STR, "Concord", "Find the real subject first", "Singular subject, singular verb; plural subject, plural verb. Watch each, either, neither, along with and amounts.",
          "Structure: subject–verb concord, pronoun agreement and determiners.", [(4, own(C.sva)), (3, own(C.sva_error)), (1.5, own(C.det_fill)), (1, en("ps_3sg")), (1, en("was_were")), (1, en("poss_det"))], TX["concord"]),
        U("tenses-and-verb-forms", STR, "Tenses and Verb Forms", "The time clue decides the tense", "Find the time clue (every day, now, since, yesterday, by then) and choose the matching verb form.",
          "Structure: tenses, verb forms and conditional sentences.", [(3, own(C.tense_fill)), (1.5, own(C.tense_name)), (1.5, own(C.tense_error)), (1, en("simple_or_prog")), (1, en("past_prog")),
          (1, en("pp_or_past")), (0.6, en("since_for")), (0.6, en("past_perfect")), (0.8, en("if_type")), (0.6, en("if1")), (0.6, en("if2")), (0.6, en("if3")), (0.6, en("past_form"))], TX["tense"]),
        U("reported-speech-and-the-passive", STR, "Reported Speech and the Passive", "Move the tense one step back", "In reported speech move the tense back and change pronouns and time words; in the passive use be + past participle.",
          "Structure: direct and reported speech, active and passive voice.", [(2, own(C.rep_stat)), (2, own(C.rep_q)), (1.5, own(C.rep_cmd)), (1, own(C.rep_verb)), (1, own(C.rep_reverse)),
          (1, en("reported")), (1, en("reported_q")), (1, en("reported_cmd")), (1.5, en("passive_simple")), (1.5, en("passive_tenses")), (1.5, en("active_to_passive"))], TX["speech"]),
        U("lexis-and-structure", STR, "Lexis and Structure", "Check the part of speech the gap needs", "Choose the option that fits the sentence in meaning and grammar: part of speech, tense, number and word order.",
          "Lexis and structure: choosing the word or form that best completes a sentence.", lexis_structure(), TX["struct"]),
        U("spelling-and-punctuation", ORAL, "Spelling and Punctuation", "Learn misspelt words by pattern", "Watch double letters, ie/ei, silent letters and endings; use capital letters, commas and apostrophes correctly.",
          "Spelling of commonly misspelt words and punctuation.", scale(cap(EN1.spelling), 6) + scale(cap(EN1.punctuation), 4) + [(1, en("ing_spell")), (0.6, en("plural"))], TX["spell"]),
        U("idioms-and-figures-of-speech", LEXIS, "Idioms and Figures of Speech", "Idioms do not mean what the words say", "Choose the meaning that fits the whole sentence; know simile, metaphor, personification and homophones.",
          "Lexis: idioms, figures of speech, homophones and word formation.", scale(cap(EN2.figurative_language), 5) + scale(cap(EN2.homophones), 3) + scale(cap(EN2.prefixes_and_suffixes), 2) + [(0.8, en("phrasal"))], TX["fig"]),
        U("comprehension", COMP, "Comprehension", "The answer comes from the passage", "Skim for the main idea, then find the part of the passage that answers each question. Watch not, except and only.",
          "Comprehension of short passages: facts, inference, vocabulary in context and the writer’s purpose.",
          scale(cap(EN3.comprehension_fiction), 4) + scale(cap(EN3.comprehension_non_fiction), 4) + [(1.5, own(C.survey)), (1.5, own(C.notice)), (1.5, own(C.narrative))], TX["comp"]),
    ]
    if exam == "jamb":
        order = ["comprehension", "lexis-and-structure", "vocabulary-nearest-in-meaning", "vocabulary-opposite-in-meaning", "concord", "tenses-and-verb-forms",
                 "reported-speech-and-the-passive", "idioms-and-figures-of-speech", "spelling-and-punctuation"]
        vr = sorted(vr, key=lambda u: order.index(u["slug"]))
    return vr


# ------------------------------------------------------------------ WAEC-style lexis from WordNet (tools/ng_lex.json)
import json as _json
import os as _os
LEX = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "ng_lex.json")))
WPOS = LEX.pop("_pos")


def _ex(w):
    out = []
    for e in LEX.get(w, {}).get("ex", []):
        if re.search(r"[A-Z]", e) or "--" in e or "..." in e or re.search(r"\b(bloody|damn|hell|kill\w*|sex\w*|drunk|whore|bitch)\b", e) or not re.search(r"\b%s\b" % w, e):
            continue
        out.append(e[0].upper() + e[1:].rstrip(".") + ".")
    return out


def _pairs(kind):
    ps = []
    for x, v in sorted(LEX.items()):
        for y in v[kind]:
            if kind == "ant" and (y == "mis" + x or x == "mis" + y):
                continue
            ps.append((x, y, v["p"]))
            if kind == "ant":
                ps.append((y, x, v["p"]))
    seen, out = set(), []
    for p in ps:
        if p[:2] not in seen:
            seen.add(p[:2])
            out.append(p)
    return out


SYNP, ANTP = _pairs("syn"), _pairs("ant")
POOL = {}
for _x, _v in LEX.items():
    for _w in [_x] + _v["syn"] + _v["ant"]:
        if WPOS.get(_w) == _v["p"]:
            POOL.setdefault(_v["p"], set()).add(_w)
NEG = ("in", "un", "dis", "im", "il", "ir", "non", "mis")
POOL = {k: sorted(v) for k, v in POOL.items()}
from wordfreq import zipf_frequency as _z
_ZF = {}


def zf(w):
    if w not in _ZF:
        _ZF[w] = _z(w, "en")
    return _ZF[w]


INFORMAL = {"kinda", "gonna", "wanna", "sorta", "lite", "okay", "ok", "yeah", "funky", "wacky", "crazy", "bloody", "sexy", "teeny", "heady", "uncle", "niece", "dumb"}


def _rel(w):
    return set(LEX.get(w, {}).get("rel", [])) | {w}


def _neg(x, y):
    for p in NEG:
        if y == p + x or x == p + y:
            return p
    return None


def _dist(R, x, y, pos, n=3):
    bad = _rel(x) | _rel(y)
    p = _neg(x, y)
    src = POOL[pos]
    if p:     # the answer is the word with or without a prefix: the wrong options look the same way
        src = [d for d in src if d.startswith(p)] if y.startswith(p) else [d for d in src if not any(d.startswith(q) for q in NEG)]
        if len(src) < 8:
            return []
    c = [d for d in R.sample(src, min(80, len(src))) if d not in bad and d not in INFORMAL and x not in _rel(d) and y not in _rel(d)
         and abs(zf(d) - zf(y)) < 0.9 and d[:4] not in (x[:4], y[:4])]
    return c[:n]


def _lexq(kind, R, lv):
    P = SYNP if kind == "syn" else ANTP
    # easier (more familiar) head words first
    cand = [R.choice(P) for _ in range(6)]
    cand.sort(key=lambda p: -zf(p[0]))
    x, y, pos = cand[min(5, int(lv * 6))]
    if not re.fullmatch(r"[a-z]+", y):
        return None
    trap = (LEX.get(x, {}).get("ant" if kind == "syn" else "syn") or [])[:1]
    trap = [t for t in trap if t != y and lv > 0.25]
    wr = trap + _dist(R, x, y, pos, 3 - len(trap))
    if len(wr) < 3:
        return None
    what = "nearest in meaning to" if kind == "syn" else "opposite in meaning to"
    exs = _ex(x)
    if exs and R.random() < 0.7:
        sent = re.sub(r"\b%s\b" % x, "<b><u>%s</u></b>" % x, R.choice(exs), count=1)
        q = "Choose the option %s the underlined word.<br><i>%s</i>" % (what, sent)
    else:
        q = R.choice(["Choose the option %s <b>%s</b>.", "Which word is %s <b>%s</b>?"]) % (what, x)
    e = "<b>%s</b> %s <b>%s</b>." % (x, "means nearly the same as" if kind == "syn" else "is the opposite of", y)
    if trap:
        e += " <b>%s</b> is a trap: it is %s." % (trap[0], "the opposite" if kind == "syn" else "a word with the same meaning")
    return C.item(q, y, wr, e)


def lex_syn(R, lv):
    return _lexq("syn", R, lv)


def lex_ant(R, lv):
    return _lexq("ant", R, lv)
