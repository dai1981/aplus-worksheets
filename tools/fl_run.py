# -*- coding: utf-8 -*-
"""
Foreign-language units for English speakers.
  python3 tools/fl_run.py es us [grade [slug|n …]] [--dry]
US: subject spanish, grades spanish-1 … spanish-3 (ACTFL World-Readiness Standards).
UK: subject spanish, grades year-7 … year-9 (KS3 languages programme of study) and year-10, year-11 (GCSE subject content).
seed: 3000000 + 100000 × language + 10000 × country + 1000 × grade + sort.
"""
import os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fl_core as F
import fl_vary as FV

LANGS = {"es": ("spanish", "Spanish", 0), "fr": ("french", "French", 1), "de": ("german", "German", 2)}
ACTFL = "https://www.actfl.org/educator-resources/world-readiness-standards-for-learning-languages"
KS3 = "https://www.gov.uk/government/publications/national-curriculum-in-england-languages-progammes-of-study"
GCSE = "https://www.gov.uk/government/publications/gcse-french-german-and-spanish"

COURSES = {
 ("es", "us"): [
  ("spanish-1", "Spanish 1", ["greetings-and-introductions", "numbers-0-to-100", "days-months-and-dates", "telling-the-time", "nouns-gender-and-articles",
                              "plurals-and-adjective-agreement", "subject-pronouns-and-ser", "regular-ar-verbs-present", "regular-er-and-ir-verbs-present",
                              "tener-and-tener-expressions", "ser-and-estar", "gustar-and-similar-verbs", "question-words", "ir-and-ir-a-infinitive",
                              "family-and-descriptions", "school-and-subjects", "food-and-drink", "weather-and-seasons", "free-time-and-sports"]),
  ("spanish-2", "Spanish 2", ["stem-changing-verbs", "irregular-yo-verbs", "possessive-adjectives", "demonstratives", "reflexive-verbs-and-daily-routine",
                              "present-progressive", "direct-object-pronouns", "indirect-object-pronouns", "comparatives-and-superlatives",
                              "preterite-regular-verbs", "preterite-irregular-verbs", "the-imperfect", "preterite-or-imperfect", "affirmative-commands",
                              "negative-commands", "por-and-para", "saber-and-conocer", "numbers-100-and-above", "house-and-home", "town-and-directions",
                              "clothes-and-shopping", "the-body-and-health", "holidays-and-travel"]),
  ("spanish-3", "Spanish 3", ["the-future-tense", "the-conditional", "the-present-perfect", "the-pluperfect", "present-subjunctive-forms",
                              "subjunctive-wishes-and-emotions", "double-object-pronouns", "si-clauses", "the-imperfect-subjunctive", "false-friends",
                              "jobs-and-future-plans", "the-environment", "technology-and-media", "reading-comprehension", "translation-practice"]),
 ],
 ("es", "uk"): [
  ("year-7", "Year 7", ["greetings-and-introductions", "numbers-0-to-100", "days-months-and-dates", "telling-the-time", "nouns-gender-and-articles",
                        "plurals-and-adjective-agreement", "subject-pronouns-and-ser", "regular-ar-verbs-present", "tener-and-tener-expressions",
                        "family-and-descriptions", "school-and-subjects"]),
  ("year-8", "Year 8", ["regular-er-and-ir-verbs-present", "ser-and-estar", "gustar-and-similar-verbs", "question-words", "ir-and-ir-a-infinitive",
                        "possessive-adjectives", "demonstratives", "food-and-drink", "weather-and-seasons", "free-time-and-sports", "house-and-home",
                        "town-and-directions"]),
  ("year-9", "Year 9", ["stem-changing-verbs", "irregular-yo-verbs", "reflexive-verbs-and-daily-routine", "present-progressive",
                        "comparatives-and-superlatives", "preterite-regular-verbs", "preterite-irregular-verbs", "clothes-and-shopping",
                        "the-body-and-health", "holidays-and-travel"]),
  ("year-10", "Year 10", ["the-imperfect", "preterite-or-imperfect", "direct-object-pronouns", "indirect-object-pronouns", "affirmative-commands",
                          "negative-commands", "por-and-para", "saber-and-conocer", "numbers-100-and-above", "the-future-tense", "the-conditional",
                          "jobs-and-future-plans"]),
  ("year-11", "Year 11", ["the-present-perfect", "the-pluperfect", "present-subjunctive-forms", "subjunctive-wishes-and-emotions",
                          "double-object-pronouns", "si-clauses", "false-friends", "the-environment", "technology-and-media", "reading-comprehension",
                          "translation-practice"]),
 ],
}
COURSES[("fr", "us")] = [
  ("french-1", "French 1", ["greetings-and-introductions", "numbers-0-to-100", "days-months-and-dates", "telling-the-time", "nouns-gender-and-articles",
                            "plurals-and-adjective-agreement", "subject-pronouns-and-etre", "avoir-and-avoir-expressions", "regular-er-verbs-present",
                            "aller-and-the-near-future", "faire-and-common-irregular-verbs", "negation", "question-words-and-questions", "likes-and-opinions",
                            "family-and-descriptions", "school-and-subjects", "food-and-drink", "weather-and-seasons", "free-time-and-sports"]),
  ("french-2", "French 2", ["regular-ir-and-re-verbs-present", "spelling-change-er-verbs", "modal-verbs", "possessive-adjectives", "demonstratives",
                            "partitive-articles", "prepositions-with-places", "reflexive-verbs-and-daily-routine", "passe-compose-with-avoir",
                            "passe-compose-with-etre", "the-imperfect", "passe-compose-or-imperfect", "direct-object-pronouns", "indirect-object-pronouns",
                            "comparatives-and-superlatives", "the-imperative", "venir-de-and-depuis", "numbers-100-and-above", "house-and-home",
                            "town-and-directions", "clothes-and-shopping", "the-body-and-health", "holidays-and-travel"]),
  ("french-3", "French 3", ["the-future-tense", "the-conditional", "the-pluperfect", "y-and-en", "object-pronouns-in-compound-tenses", "relative-pronouns",
                            "savoir-and-connaitre", "present-subjunctive-forms", "subjunctive-triggers", "si-clauses", "false-friends", "jobs-and-future-plans",
                            "the-environment", "technology-and-media", "reading-comprehension", "translation-practice"]),
]
COURSES[("fr", "uk")] = [
  ("year-7", "Year 7", ["greetings-and-introductions", "numbers-0-to-100", "days-months-and-dates", "telling-the-time", "nouns-gender-and-articles",
                        "plurals-and-adjective-agreement", "subject-pronouns-and-etre", "avoir-and-avoir-expressions", "regular-er-verbs-present",
                        "family-and-descriptions", "school-and-subjects"]),
  ("year-8", "Year 8", ["regular-ir-and-re-verbs-present", "aller-and-the-near-future", "faire-and-common-irregular-verbs", "negation",
                        "question-words-and-questions", "likes-and-opinions", "possessive-adjectives", "partitive-articles", "food-and-drink",
                        "weather-and-seasons", "free-time-and-sports", "house-and-home"]),
  ("year-9", "Year 9", ["spelling-change-er-verbs", "modal-verbs", "demonstratives", "prepositions-with-places", "reflexive-verbs-and-daily-routine",
                        "passe-compose-with-avoir", "passe-compose-with-etre", "town-and-directions", "clothes-and-shopping", "the-body-and-health",
                        "holidays-and-travel"]),
  ("year-10", "Year 10", ["the-imperfect", "passe-compose-or-imperfect", "direct-object-pronouns", "indirect-object-pronouns", "comparatives-and-superlatives",
                          "the-imperative", "venir-de-and-depuis", "numbers-100-and-above", "the-future-tense", "the-conditional", "savoir-and-connaitre",
                          "jobs-and-future-plans"]),
  ("year-11", "Year 11", ["the-pluperfect", "y-and-en", "object-pronouns-in-compound-tenses", "relative-pronouns", "present-subjunctive-forms",
                          "subjunctive-triggers", "si-clauses", "false-friends", "the-environment", "technology-and-media", "reading-comprehension",
                          "translation-practice"]),
]

COURSES[("de", "us")] = [('german-1', 'German 1', ['greetings-and-introductions', 'numbers-0-to-100', 'days-months-and-dates', 'telling-the-time', 'nouns-gender-and-articles', 'plurals', 'personal-pronouns-and-sein', 'haben-and-haben-expressions', 'regular-verbs-present', 'stem-changing-verbs', 'word-order-verb-second', 'negation-nicht-and-kein', 'question-words-and-questions', 'likes-with-gern-and-mogen', 'the-accusative-case', 'family-and-descriptions', 'school-and-subjects', 'food-and-drink', 'free-time-and-sports']), ('german-2', 'German 2', ['separable-verbs', 'modal-verbs', 'possessive-determiners', 'accusative-prepositions', 'dative-case', 'dative-prepositions', 'two-way-prepositions', 'personal-pronouns-accusative-and-dative', 'reflexive-verbs-and-daily-routine', 'the-imperative', 'the-perfect-tense-with-haben', 'the-perfect-tense-with-sein', 'simple-past-of-sein-haben-and-modals', 'comparatives-and-superlatives', 'numbers-100-and-above', 'subordinate-clauses-weil-dass-wenn', 'weather-and-seasons', 'house-and-home', 'town-and-directions', 'clothes-and-shopping', 'the-body-and-health', 'holidays-and-travel']), ('german-3', 'German 3', ['the-simple-past', 'the-pluperfect', 'the-future-tense', 'adjective-endings', 'the-genitive-case', 'relative-pronouns', 'konjunktiv-ii-and-wenn-clauses', 'the-passive-voice', 'infinitive-with-zu', 'wenn-als-and-wann', 'verbs-with-prepositions-and-da-compounds', 'false-friends', 'jobs-and-future-plans', 'the-environment', 'technology-and-media', 'reading-comprehension', 'translation-practice'])]
COURSES[("de", "uk")] = [('year-7', 'Year 7', ['greetings-and-introductions', 'numbers-0-to-100', 'days-months-and-dates', 'telling-the-time', 'nouns-gender-and-articles', 'plurals', 'personal-pronouns-and-sein', 'haben-and-haben-expressions', 'regular-verbs-present', 'family-and-descriptions', 'school-and-subjects']), ('year-8', 'Year 8', ['stem-changing-verbs', 'word-order-verb-second', 'negation-nicht-and-kein', 'question-words-and-questions', 'likes-with-gern-and-mogen', 'the-accusative-case', 'possessive-determiners', 'food-and-drink', 'weather-and-seasons', 'free-time-and-sports', 'house-and-home', 'separable-verbs']), ('year-9', 'Year 9', ['modal-verbs', 'accusative-prepositions', 'dative-case', 'dative-prepositions', 'reflexive-verbs-and-daily-routine', 'the-perfect-tense-with-haben', 'the-perfect-tense-with-sein', 'town-and-directions', 'clothes-and-shopping', 'the-body-and-health', 'holidays-and-travel', 'subordinate-clauses-weil-dass-wenn']), ('year-10', 'Year 10', ['two-way-prepositions', 'personal-pronouns-accusative-and-dative', 'the-imperative', 'simple-past-of-sein-haben-and-modals', 'the-simple-past', 'comparatives-and-superlatives', 'numbers-100-and-above', 'adjective-endings', 'the-future-tense', 'konjunktiv-ii-and-wenn-clauses', 'infinitive-with-zu', 'jobs-and-future-plans']), ('year-11', 'Year 11', ['the-pluperfect', 'the-genitive-case', 'relative-pronouns', 'the-passive-voice', 'wenn-als-and-wann', 'verbs-with-prepositions-and-da-compounds', 'false-friends', 'the-environment', 'technology-and-media', 'reading-comprehension', 'translation-practice'])]


def std(lang, country, grade, gname, u):
    L = LANGS[lang][1]
    if country == "us":
        code = "World-Readiness Standards · %s %s · %s" % (L, gname[-1], u["dom"])
        text = "Students %s in %s (aligned with the ACTFL World-Readiness Standards for Learning Languages: Communication and Comparisons)." % (u["std"], L)
        return code, ACTFL, text
    if grade in ("year-10", "year-11"):
        code = "GCSE %s (DfE subject content) · %s" % (L, u["dom"])
        text = "Pupils %s in %s (summary of the DfE GCSE %s subject content: grammar and vocabulary, Foundation and Higher tiers)." % (u["std"], L, L)
        return code, GCSE, text
    code = "KS3 languages · %s · %s" % (L, u["dom"])
    text = "Pupils %s in %s (summary of the national curriculum in England: languages programme of study, key stage 3)." % (u["std"], L)
    return code, KS3, text


def run(lang, country, want_grade=None, want=(), dry=False):
    subj, L, li = LANGS[lang]
    mod = __import__("fl_%s" % lang)
    mod.setup("es" if country == "uk" else "la")
    units = __import__("fl_%s_units" % lang).UNITS
    for gi, (grade, gname, slugs) in enumerate(COURSES[(lang, country)], 1):
        if want_grade and grade != want_grade:
            continue
        for sort, slug in enumerate(slugs, 1):
            if want and slug not in want and str(sort) not in want:
                continue
            u = units[slug]
            seed = 3000000 + 100000 * li + 10000 * (1 if country == "uk" else 0) + 1000 * gi + sort
            R = random.Random(seed)
            try:
                sets = F.build_sets(FV.vary(u["sets"](), lang, mod), R)
            except SystemExit as e:
                print("FAIL", grade, slug, e)
                if dry:
                    continue
                raise
            code, url, text = std(lang, country, grade, gname, u)
            lvl = gname if country == "us" else gname + (" (GCSE)" if grade in ("year-10", "year-11") else " (KS3)")
            seo = "%s – %s %s Worksheets and Quiz with Answers" % (u["title"], lvl, L) if country == "us" else "%s – %s %s Worksheets with Answers" % (u["title"], lvl, L)
            meta = "Free %s %s practice: %s 100 questions with answers and short explanations." % (gname, L, u["ks"][0].lower() + u["ks"][1:])
            F.finish(u, sets, country, subj, grade, sort, code, url, text, seo, meta, R, dry=dry)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--dry"]
    run(a[0], a[1], a[2] if len(a) > 2 else None, a[3:], "--dry" in sys.argv)
