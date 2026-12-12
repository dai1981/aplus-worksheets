# -*- coding: utf-8 -*-
"""KS2 SATs Grammar, Punctuation and Spelling, part 2: vocabulary and spelling (Paper 2 style)."""
from sci_common import lesson
from uk_11p_en import mcq
from uk_11p_ma import TIER
from uk_sats_gps import H, P11, U, run, q
import uk_11p_en as E1
import uk_11p_en2 as E2
import uk_11p_vr2data as D

SYN = [list(g) for g in D.SYN]
ANT = [tuple(p) for p in D.ANT]
GROUP = {}
for g in SYN:
    for w in g:
        GROUP.setdefault(w, set()).update(g)
SENT_SYN = [("The <b>{w}</b> elephant could not fit through the gate.", "big"), ("Grandma gave a <b>{w}</b> smile when she saw us.", "happy"),
            ("The <b>{w}</b> mouse hid behind the skirting board.", "small"), ("Dad was <b>{w}</b> when the window was broken.", "angry")]


def vocab_new(R, lv):
    k = R.choice(TIER(lv, ("syn", "ant"), ("syn", "ant", "odd"), ("syn", "ant", "odd", "pair")))
    if k == "syn":
        g = R.choice([g for g in SYN if len(g) >= 3])
        w, a = R.sample(g, 2)
        others = [x for x in sorted({y for h in SYN for y in h}) if x not in GROUP.get(w, set()) and x not in GROUP.get(a, set())]
        R.shuffle(others)
        return mcq("Which word is closest in meaning to <b>%s</b>?" % w, a, others[:3], "<b>%s</b> and <b>%s</b> are synonyms: they mean almost the same." % (w, a))
    if k == "ant":
        a, b = R.choice(ANT)
        if R.random() < 0.5:
            a, b = b, a
        syn = sorted(x for x in GROUP.get(a, set()) if x != a)
        others = [x for x in sorted({y for h in SYN for y in h}) if x not in GROUP.get(a, set()) and x not in GROUP.get(b, set()) and (x, b) not in ANT and (b, x) not in ANT]
        R.shuffle(others)
        R.shuffle(syn)
        wr = syn[:1] + others[:3]
        return mcq("Which word is an antonym (opposite) of <b>%s</b>?" % a, b, wr, "An antonym means the opposite: <b>%s</b> is the opposite of %s." % (b, a))
    if k == "odd":
        g = R.choice([g for g in SYN if len(g) >= 4])
        ws = R.sample(g, 3)
        other = R.choice([x for x in sorted({y for h in SYN for y in h}) if x not in GROUP.get(ws[0], set())])
        opts = ws + [other]
        return mcq("Which word is <b>not</b> a synonym of the others? %s" % ", ".join(sorted(opts)), other, ws,
                   "%s all mean much the same. <b>%s</b> does not." % (", ".join(ws), other))
    if k == "pair":
        a, b = R.choice(ANT)
        g = R.choice([g for g in SYN if len(g) >= 2 and a not in g and b not in g])
        c, d = R.sample(g, 2)
        e2 = R.choice([x for x in sorted({y for h in SYN for y in h}) if x not in GROUP.get(a, set())])
        return mcq("Which pair of words are antonyms?", "%s and %s" % (a, b), ["%s and %s" % (c, d), "%s and %s" % (a, e2) if e2 != b else "%s and %s" % (c, b), "%s and %s" % (b, d)],
                   "Antonyms have opposite meanings: <b>%s</b> and <b>%s</b>. %s and %s are synonyms." % (a, b, c, d))
    return None


def u_affixes(G):
    sets = run(G, H("uk_eng_y3a", "u_word_families", 2), H("uk_eng_y4b", "u_prefixes", 1.5), H("uk_eng_y4b", "u_suffixes4", 1.5), H("uk_eng_y5a", "u_verb_suffixes", 1.5),
               H("uk_eng_y5a", "u_verb_prefixes", 1.5), H("uk_eng_y6b", "u_suffixes", 2), H("uk_eng_y3b", "u_prefixes3", 1, hi=0.5),
               P11(E2.prefixes_and_suffixes, ["neg", "meaning", "suffix", "wclass", "root"], 3))
    return dict(short="Prefixes, Suffixes and Word Families", title="KS2 SATs GPS: Prefixes, Suffixes and Word Families",
                meta="KS2 SATs vocabulary practice: 1000 questions on prefixes, suffixes, word families and how suffixes change word classes, with explanations.",
                kb="Prefix at the start, suffix at the end",
                ks="A prefix changes the meaning (un-, dis-, mis-, re-). A suffix often changes the word class (-ness, -ment, -ify, -ly).",
                std="Use and understand prefixes and suffixes and how they change the meaning and class of words; recognise word families",
                body=lesson("<p>A <b>prefix</b> goes at the start of a word and changes its meaning: un + kind = unkind, dis + agree = disagree. A <b>suffix</b> goes at the end and often changes the word class: "
                            "kind → kindness (noun), real → realise (verb), care → careful (adjective). Words that share a root are a <b>word family</b>: sign, signal, signature.</p>",
                            [("Which prefix makes the opposite of 'possible'?", ["im- before p."], "impossible"), ("Make a verb from 'pure'.", ["Add -ify."], "purify")],
                            ["Choosing the wrong negative prefix (unpossible).", "Forgetting to change y to i (happy → happiness).", "Doubling letters when you should not (benefit → benefited)."]),
                faq=[("Which negative prefixes are there?", "un-, dis-, mis-, in-, im-, il-, ir- and non-."),
                     ("Which suffixes make verbs?", "-ate, -ise, -ify and -en: activate, apologise, simplify, sharpen."),
                     ("What is a root word?", "The main part of a word that prefixes and suffixes are added to.")],
                sets=sets)


def u_synonyms(G):
    sets = run(G, U(vocab_new, 6), H("uk_eng_y6b", "u_vocab", 2), P11(E2.prefixes_and_suffixes, ["meaning"], 1))
    return dict(short="Synonyms and Antonyms", title="KS2 SATs GPS: Synonyms and Antonyms",
                meta="KS2 SATs vocabulary practice: 1000 questions on synonyms (words with similar meanings) and antonyms (opposites), with explanations.",
                kb="Synonym: same. Antonym: opposite",
                ks="Synonyms mean the same or nearly the same (big, large). Antonyms mean the opposite (big, small).",
                std="Identify and use synonyms and antonyms",
                body=lesson("<p><b>Synonyms</b> are words with the same or nearly the same meaning: angry, cross, furious. <b>Antonyms</b> are words with opposite meanings: ancient and modern.</p>"
                            "<p>Check your answer by putting it into a sentence: it should keep (synonym) or reverse (antonym) the meaning.</p>",
                            [("Synonym of 'brave'", ["Which word means nearly the same?"], "courageous"), ("Antonym of 'ancient'", ["Which word means the opposite?"], "modern")],
                            ["Choosing a word from the same topic that does not mean the same.", "Mixing up synonym and antonym.", "Choosing a word with the wrong word class."]),
                faq=[("How do I remember which is which?", "SYNonym = Same; ANTonym = Against (opposite)."),
                     ("Can a word have many synonyms?", "Yes: big, large, huge, enormous and vast are all synonyms."),
                     ("Why do writers use synonyms?", "To avoid repeating the same word and to choose the most precise word.")],
                sets=sets)


def u_spelling(G):
    sets = run(G, H("uk_eng_y5b", "u_word_list", 2.5), H("uk_eng_y4b", "u_word_list4", 2), H("uk_eng_y3b", "u_word_list3", 1, hi=0.5), H("uk_eng_y5b", "u_silent", 1.5),
               H("uk_eng_y5b", "u_ie_ough", 1.5), H("uk_eng_y4b", "u_patterns", 1), H("uk_eng_y3b", "u_sure_ture", 1, hi=0.6), H("uk_eng_y3b", "u_suffix_longer", 1),
               P11(E1.spelling, ["correct", "fix", "odd_wrong", "odd_right", "sent"], 4))
    return dict(short="Spelling", title="KS2 SATs GPS: Spelling (Paper 2 Practice)",
                meta="KS2 SATs spelling practice: 1000 questions on the Year 3–6 statutory spelling words, silent letters, ie and ei, -ough, -cious, -tial, -ture and suffixes.",
                kb="Say it, split it, check it",
                ks="Break long words into syllables and look for the tricky part: double letters, silent letters, ie or ei, and the right ending.",
                std="Spell words from the Year 3–6 statutory word lists and words with common patterns, prefixes and suffixes",
                body=lesson("<p>The spelling paper has 20 words read aloud in sentences. Learn the statutory word lists for Years 3–6 and the common patterns: <b>double letters</b> (accommodate, necessary), "
                            "<b>ie/ei</b> (believe, receive), <b>silent letters</b> (knight, doubt, island), and endings such as <b>-cious/-tious</b>, <b>-cial/-tial</b>, <b>-ance/-ence</b> and <b>-able/-ible</b>.</p>",
                            [("necessary", ["One collar (c), two sleeves (s)."], "necessary"), ("receive", ["i before e except after c."], "receive")],
                            ["Spelling words the way they sound (sez for says).", "Missing double letters (ocasion for occasion).", "Forgetting silent letters (nife for knife)."]),
                faq=[("How many words are in the spelling test?", "20 words, each read in a sentence. Each is worth 1 mark."),
                     ("Which words should I learn?", "The Year 3–4 and Year 5–6 statutory word lists in the National Curriculum, and the spelling patterns."),
                     ("Does a capital letter matter?", "Write the word as it would appear in the sentence.")],
                sets=sets)


def u_homophones(G):
    sets = run(G, H("uk_eng_y6b", "u_homophones", 2.5), H("uk_eng_y4b", "u_homophones4", 2), H("uk_eng_y2", "u_homophones2", 1, hi=0.4),
               P11(E2.homophones, ["gap", "which", "mean", "spot"], 5))
    return dict(short="Homophones and Confused Words", title="KS2 SATs GPS: Homophones and Easily Confused Words",
                meta="KS2 SATs spelling practice: 1000 questions on homophones and near-homophones such as there/their/they're, affect/effect, practice/practise and who's/whose.",
                kb="Same sound, different spelling and meaning",
                ks="Check the meaning in the sentence. Nouns often end -ce (advice, practice) and verbs -se (advise, practise).",
                std="Distinguish between homophones and other words which are often confused",
                body=lesson("<p><b>Homophones</b> sound the same but have different spellings and meanings: there/their/they're, to/too/two, stationary/stationery. "
                            "Some pairs are only nearly the same: affect/effect, accept/except. In British English, advice and practice are nouns; advise and practise are verbs.</p>",
                            [("We ____ our instruments every day. (practice/practise)", ["It is a verb here."], "practise"),
                             ("The bus was ____ in the traffic. (stationary/stationery)", ["It means not moving."], "stationary")],
                            ["Choosing by sound instead of meaning.", "Mixing up who's (who is) and whose (belonging).", "Using effect as a verb (it is usually affect)."]),
                faq=[("How can I remember stationary and stationery?", "stationEry is for Envelopes."),
                     ("Affect or effect?", "Usually affect is the verb and effect is the noun: the rain affected the match; the effect was huge."),
                     ("Are homophones in the spelling test?", "Yes. The sentence tells you which spelling is needed.")],
                sets=sets)


UNITS = [("prefixes-suffixes-and-word-families", 12, u_affixes, "Vocabulary"),
         ("synonyms-and-antonyms", 13, u_synonyms, "Vocabulary"),
         ("spelling", 14, u_spelling, "Spelling"),
         ("homophones-and-confused-words", 15, u_homophones, "Spelling")]
