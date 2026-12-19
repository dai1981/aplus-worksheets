# -*- coding: utf-8 -*-
"""Units shared by the MAP Growth (tools/us_map.py) and i-Ready (tools/us_iready.py) practice: Math and Reading, Kindergarten–Grade 8.
Grades 3–8 are the CAASPP units (us_caaspp_units); Kindergarten–Grade 2 are made here from the US and Texas units of the same grade.
Each test names its own reporting areas (DOM)."""
import us_caaspp_units as C
from us_caaspp_units import _d
from tx_staar_units import _x, L

GRADES = ["kindergarten"] + ["grade-%d" % g for g in range(1, 9)]
GNAME = {"kindergarten": "Kindergarten"}
GNAME.update({"grade-%d" % g: "Grade %d" % g for g in range(1, 9)})


def US(g, *s):
    return _x("us/math/" + g, *s)


def TX(g, *s):
    return _x("us-tx/math/" + g, *s)


def EL(g, *s):
    return L(g, *s)


def U(slug, area, title, kb, ks, std, src):
    return dict(slug=slug, dom=area, title=title, short=title, kb=kb, ks=ks, std=std, src=src)


# ---------------- Math, Kindergarten–Grade 2 (area keys: NO number, OA operations, MD measurement and data, G geometry) ----------------
def math_k2(g):
    if g == "kindergarten":
        return [
            U("counting-and-cardinality", "NO", "Counting and Cardinality", "The last number you say tells how many.",
              "Count to 20 and to 100 by ones and tens, read and write numbers to 20, and see small groups at a glance.",
              "count to 100 by ones and tens, read and write numerals 0–20 and count objects to tell how many",
              US(g, "counting-to-20", "counting-to-100", "writing-numbers-0-to-20") + TX(g, "counting-to-20", "reading-and-writing-numbers-0-to-20", "counting-to-100-by-ones-and-tens", "subitizing")
              + _x("au/maths/foundation", "numbers-to-20", "subitising-to-5") + _x("ca-bc/math/kindergarten", "numbers-to-10")),
            U("comparing-numbers", "NO", "Comparing Numbers", "More, fewer or the same: match them up.",
              "Compare groups and numbers to 20, and find one more and one less.",
              "compare groups of objects and written numerals between 1 and 20 and name one more and one less",
              US(g, "comparing-numbers") + TX(g, "comparing-numbers-to-20", "one-more-and-one-less")
              + _x("au/maths/foundation", "counting-and-comparing-collections") + _x("ca-bc/math/kindergarten", "comparing-quantities-to-10")),
            U("addition-and-subtraction", "OA", "Addition and Subtraction", "Put together to add. Take away to subtract.",
              "Add and subtract within 10 with pictures, fingers and number sentences, and solve short story problems.",
              "add and subtract within 10, and solve addition and subtraction word problems with objects and drawings",
              US(g, "addition-within-10", "subtraction-within-10", "add-and-subtract-within-5") + TX(g, "addition-within-10", "subtraction-within-10", "addition-and-subtraction-strategies")
              + _x("au/maths/foundation", "adding-and-taking-away") + _x("ca-bc/math/kindergarten", "change-in-quantity-to-10")),
            U("composing-and-decomposing-numbers", "OA", "Making and Breaking Numbers", "5 is 2 and 3, and 4 and 1.",
              "Find the ways to make a number to 10, make 10 from any number, and see teen numbers as ten and some ones.",
              "decompose numbers less than or equal to 10, find the number that makes 10, and compose and decompose numbers 11–19 into ten ones and some more ones",
              US(g, "make-10", "decompose-numbers-to-10", "teen-numbers-tens-and-ones") + TX(g, "composing-and-decomposing-numbers-to-10")
              + _x("au/maths/foundation", "part-part-whole-to-10") + _x("ca-bc/math/kindergarten", "decomposing-numbers-to-10", "ways-to-make-5")
              + TX("grade-1", "making-10")),
            U("measurement-and-data", "MD", "Measurement and Data", "Line things up at one end to compare length.",
              "Compare length, weight and capacity, sort and count objects, read picture graphs and name coins.",
              "describe and compare measurable attributes, classify objects into categories and count them, and identify coins",
              US(g, "compare-length-and-weight", "sort-and-count") + TX(g, "comparing-length-capacity-and-weight", "sorting-and-picture-graphs", "naming-coins")),
            U("shapes-and-positions", "G", "Shapes and Positions", "A shape keeps its name when you turn it.",
              "Name flat and solid shapes, describe where things are, and put shapes together to make new ones.",
              "identify and describe two- and three-dimensional shapes, describe relative positions and compose simple shapes",
              US(g, "2d-and-3d-shapes", "positions", "build-and-compose-shapes") + TX(g, "2d-shapes", "3d-solids")),
        ]
    if g == "grade-1":
        return [
            U("numbers-to-120", "NO", "Numbers to 120", "In 47 there are 4 tens and 7 ones.",
              "Count, read and write numbers to 120, and show two-digit numbers as tens and ones.",
              "count to 120 starting at any number, read and write numerals, and understand two-digit numbers as tens and ones",
              US(g, "count-to-120", "place-value-tens-ones") + TX(g, "numbers-to-120", "counting-to-120")),
            U("comparing-numbers-and-patterns", "NO", "Comparing Numbers and Counting Patterns", "Compare the tens first, then the ones.",
              "Compare two-digit numbers with greater than, less than and equal to, find 10 more and 10 less, and skip count by 2s, 5s and 10s.",
              "compare two two-digit numbers using the symbols for greater than, equal to and less than, mentally find 10 more or 10 less, and skip count",
              US(g, "compare-two-digit-numbers", "ten-more-ten-less") + TX(g, "comparing-and-ordering-numbers", "10-more-and-10-less", "skip-counting-by-2s-5s-and-10s")),
            U("addition-and-subtraction-within-20", "OA", "Addition and Subtraction Within 20", "Make a 10 to add 8 + 5: 8 + 2 + 3.",
              "Add and subtract within 20 with strategies such as making 10, doubles and counting on, and add three numbers.",
              "add and subtract within 20 using strategies such as counting on, making ten and doubles, and add three whole numbers",
              US(g, "addition-subtraction-within-20", "addition-subtraction-strategies", "add-three-numbers") + TX(g, "addition-and-subtraction-facts-to-20", "addition-and-subtraction-strategies", "adding-three-numbers", "making-10")),
            U("word-problems-and-equations", "OA", "Word Problems and the Equal Sign", "The equal sign means both sides are the same.",
              "Solve story problems within 20 and find the missing number in an equation such as 8 + ? = 11.",
              "solve addition and subtraction word problems within 20, understand the equal sign and find the unknown number in an equation",
              US(g, "word-problems-within-20", "equal-sign-missing-numbers") + TX(g, "word-problems-within-20", "equal-sign-and-missing-numbers")),
            U("adding-within-100", "NO", "Adding and Subtracting Tens", "Add tens to tens and ones to ones.",
              "Add within 100 using tens and ones, and subtract multiples of 10.",
              "add within 100, including a two-digit number and a one-digit number or a multiple of 10, and subtract multiples of 10",
              US(g, "add-within-100", "subtract-multiples-of-10") + TX(g, "adding-tens-and-ones")),
            U("measurement-time-and-money", "MD", "Length, Time and Money", "Leave no gaps when you measure.",
              "Measure length with units, tell time to the hour and half hour, and count coins.",
              "order and measure lengths with units, tell and write time in hours and half-hours, and count coins",
              US(g, "measuring-length", "telling-time-hour-half-hour") + TX(g, "measuring-length", "telling-time-to-the-hour-and-half-hour", "counting-coins")),
            U("data", "MD", "Data and Graphs", "Count the marks in each group, then compare.",
              "Sort and count data, read tally charts, picture graphs and bar graphs, and answer questions about them.",
              "organize, represent and interpret data with up to three categories",
              US(g, "organize-data") + TX(g, "tally-marks-and-graphs")),
            U("shapes-and-equal-parts", "G", "Shapes and Equal Parts", "Halves are 2 equal parts. Fourths are 4.",
              "Name shapes by their sides and corners, and split circles and rectangles into halves and fourths.",
              "distinguish defining attributes of shapes and partition circles and rectangles into two and four equal shares",
              US(g, "shapes-and-attributes", "halves-and-fourths") + TX(g, "2d-shapes", "3d-solids", "halves-and-fourths")
              + _x("au/maths/year-1", "shapes-and-objects") + _x("ca-on/math/grade-1", "2d-shapes-and-3d-objects", "equal-groups-and-fair-shares")
              + _x("ca-bc/math/grade-1", "2d-shapes-and-3d-objects")),
        ]
    if g == "grade-2":
        return [
            U("place-value-to-1000", "NO", "Place Value to 1000", "In 352 the 3 means 3 hundreds.",
              "Read, write and compare numbers to 1000, find 10 or 100 more and less, skip count and use number lines.",
              "understand three-digit numbers as hundreds, tens and ones, compare them, and skip count by 5s, 10s and 100s",
              US(g, "place-value", "compare-three-digit-numbers", "skip-counting") + TX(g, "place-value-to-1200", "comparing-and-ordering-numbers", "number-lines", "10-more-10-less-100-more-100-less")),
            U("addition-and-subtraction-facts", "OA", "Addition and Subtraction Facts", "Know the facts to 20 by heart.",
              "Add and subtract within 20 quickly, and tell whether a group has an odd or even number of objects.",
              "fluently add and subtract within 20 using mental strategies and determine whether a group of objects has an odd or even number",
              US(g, "addition-subtraction-facts", "odd-and-even") + TX(g, "addition-and-subtraction-facts-to-20", "odd-and-even-numbers")
              + _x("ca-on/math/grade-2", "addition-and-subtraction-facts-to-20", "odd-and-even-numbers") + _x("au/maths/year-2", "addition-and-subtraction-facts-to-20")),
            U("adding-and-subtracting-within-1000", "NO", "Adding and Subtracting Within 1000", "Line up the places before you add.",
              "Add and subtract two-digit numbers and numbers within 1000, with and without regrouping.",
              "fluently add and subtract within 100 and add and subtract within 1000 using place value",
              US(g, "add-subtract-within-100", "add-subtract-within-1000") + TX(g, "adding-and-subtracting-two-digit-numbers", "adding-and-subtracting-within-1000")),
            U("word-problems-and-equal-groups", "OA", "Word Problems and Equal Groups", "3 rows of 4 is 4 + 4 + 4.",
              "Solve one- and two-step story problems within 100, and find totals of equal groups and arrays.",
              "solve one- and two-step word problems within 100 and use addition to find the total in rectangular arrays",
              US(g, "word-problems-within-100", "arrays-repeated-addition") + TX(g, "word-problems-and-number-sentences", "equal-groups-multiplication-and-division")),
            U("measuring-length", "MD", "Measuring Length", "Start the ruler at 0.",
              "Measure in inches, feet, centimeters and meters, estimate, and solve length story problems.",
              "measure and estimate lengths in standard units and solve word problems involving lengths",
              US(g, "measuring-length", "length-word-problems") + TX(g, "measuring-length", "length-word-problems")),
            U("time-money-and-data", "MD", "Time, Money and Data", "The short hand shows the hour.",
              "Tell time to 5 minutes, count money, and read picture graphs, bar graphs and line plots.",
              "tell time to the nearest five minutes, solve problems with coins and bills, and draw and read graphs and line plots",
              US(g, "telling-time-5-minutes", "counting-money", "graphs-and-line-plots") + TX(g, "telling-time-to-the-minute", "counting-coins", "pictographs-and-bar-graphs")),
            U("shapes-and-fractions", "G", "Shapes, Area and Fractions", "Equal parts must be the same size.",
              "Name shapes by sides and angles, cover shapes with square units, and split shapes into halves, thirds and fourths.",
              "recognize and draw shapes with given attributes, partition rectangles into rows and columns of squares, and partition shapes into equal shares",
              US(g, "shapes-and-attributes", "halves-thirds-fourths") + TX(g, "2d-shapes-and-polygons", "3d-solids", "halves-fourths-and-eighths", "area-with-square-units")),
        ]


# ---------------- Reading, Kindergarten–Grade 2 (area keys: PA sounds, PH phonics, VO vocabulary, LI literature, IN informational, LW language) ----------------
def reading_k2(g):
    if g == "kindergarten":
        return [
            U("letters-sounds-and-sight-words", "PH", "Letters, Sounds and Sight Words", "Every letter stands for a sound.",
              "Match capital and small letters, hear first and last sounds, rhymes and syllables, read short-vowel words and sight words.",
              "recognize upper- and lowercase letters, demonstrate phonological awareness, know letter–sound correspondences and read high-frequency words",
              EL(g, "capital-and-small-letters", "short-vowel-sounds", "sight-words", "first-and-last-sounds", "rhyming-words", "syllables")),
            U("words-and-meanings", "VO", "Words and Meanings", "Opposites have very different meanings.",
              "Find opposites, sort words into groups and use position words such as above and below.",
              "sort common objects into categories, use opposites and understand position words",
              EL(g, "opposites", "sorting-into-groups", "position-words")),
            U("stories-and-sentences", "LI", "Stories, Questions and Sentences", "Who, where and what happened?",
              "Name the characters and setting of a story, answer question words, and start and end sentences the right way.",
              "identify characters, settings and major events, answer questions about key details, capitalize the first word of a sentence and form plurals",
              EL(g, "characters-and-setting", "question-words", "capitals-and-periods", "plural-nouns")),
        ]
    if g == "grade-1":
        return [
            U("phonics-and-word-endings", "PH", "Phonics and Word Endings", "A silent e makes the vowel say its name.",
              "Read short and long vowel words, consonant digraphs such as sh and th, and endings such as -s, -ed and -ing.",
              "know spelling–sound correspondences for consonant digraphs and long vowels and read words with inflectional endings",
              EL(g, "short-and-long-vowels", "consonant-digraphs", "word-endings")),
            U("vocabulary", "VO", "Vocabulary", "Group words that belong together.",
              "Sort words into categories, choose describing words and use position words.",
              "sort words into categories, define words by category and attributes, and use adjectives and prepositions",
              EL(g, "word-categories", "adjectives", "prepositions")),
            U("stories-and-information", "LI", "Stories and Informational Text", "Headings tell what a part is about.",
              "Describe characters, setting and events, and use text features such as headings and captions.",
              "describe characters, settings and major events in a story and use text features to locate key facts",
              EL(g, "characters-setting-and-events", "text-features")),
            U("nouns-pronouns-and-verbs", "LW", "Nouns, Pronouns and Verbs", "A pronoun takes the place of a noun.",
              "Use common and proper nouns, plurals, pronouns, verb tenses, articles and conjunctions.",
              "use common, proper and possessive nouns, personal pronouns, verbs to show past, present and future, determiners and conjunctions",
              EL(g, "common-and-proper-nouns", "singular-and-plural-nouns", "pronouns", "verb-tenses", "articles-and-determiners", "conjunctions")),
            U("sentences-and-capitals", "LW", "Sentences, Capitals and Commas", "A question ends with a question mark.",
              "Tell statements, questions, commands and exclamations apart, and use capitals and commas correctly.",
              "produce and expand simple and compound declarative, interrogative, imperative and exclamatory sentences and use capitals and commas",
              EL(g, "kinds-of-sentences", "capital-letters-and-commas")),
        ]
    if g == "grade-2":
        return [
            U("vocabulary", "VO", "Vocabulary", "Look for clues around a new word.",
              "Use context clues, prefixes and roots, compound words and shades of meaning.",
              "determine the meaning of words using context, prefixes, root words and compound words, and distinguish shades of meaning",
              EL(g, "context-clues", "prefixes-and-root-words", "compound-words", "shades-of-meaning") + EL("grade-3", "context-clues", "prefixes-and-suffixes")),
            U("stories-and-main-topic", "LI", "Fables, Lessons and Main Topic", "A fable ends with a lesson.",
              "Find the lesson of a fable and the main topic of an informational text.",
              "recount fables and determine their central message, and identify the main topic of a multiparagraph text",
              EL(g, "fables-and-lessons", "main-topic")),
            U("grammar", "LW", "Grammar", "One mouse, two mice.",
              "Use collective nouns, irregular plurals, reflexive pronouns, irregular past tense verbs, adjectives and adverbs.",
              "use collective nouns, irregular plural nouns, reflexive pronouns, irregular past tense verbs, and adjectives and adverbs",
              EL(g, "collective-nouns", "irregular-plural-nouns", "reflexive-pronouns", "irregular-past-tense-verbs", "adjectives-and-adverbs")),
            U("sentences-and-punctuation", "LW", "Sentences and Punctuation", "Use an apostrophe in can't and Sam's.",
              "Build compound sentences, capitalize names, use commas in letters, and write contractions and possessives.",
              "produce compound sentences, capitalize holidays and names, use commas in greetings and closings, and use apostrophes in contractions and possessives",
              EL(g, "compound-sentences", "capitalization", "commas-in-letters", "contractions-and-possessives")),
        ]


# ---------------- Grades 3–8: the CAASPP units, with the area keys of the CCSS domains and Smarter Balanced claims ----------------
MKEY = {C.OA: "OA", C.NBT: "NO", C.NF: "NO", C.MD: "MD", C.GEO: "G", C.RP: "RP", C.NS: "NS", C.EE: "EE", C.FN: "EE", C.SP: "SP"}
RKEY = {C.RL: "LI", C.RI: "IN", C.RV: "VO", C.WR: "LW", "Reading Literary and Informational Texts": "LI"}


def units(sect, DOM):
    g, subj = sect.rsplit("-", 1)
    if g in ("kindergarten", "grade-1", "grade-2"):
        us = math_k2(g) if subj == "math" else reading_k2(g)
    else:
        n = int(g.split("-")[1])
        if subj == "math":
            us = [dict(u, dom=MKEY[u["dom"]]) for u in C._math(n)]
        else:
            us = [dict(u, dom=RKEY[u["dom"]]) for u in C._ela(n)]
    out = []
    for u in us:
        d = DOM[subj][u["dom"]]
        out.append(_d(u, d(g) if callable(d) else d))
    return out
