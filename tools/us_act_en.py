# -*- coding: utf-8 -*-
"""ACT English: an underlined part of a sentence and four choices, the first being NO CHANGE (as on the ACT).
Conventions of Standard English, Knowledge of Language and Production of Writing.
Several sentence banks and makers come from the SAT generators (us_sat_rw2, us_sat_rw_bank)."""
from sci_common import lesson
from us_sat_h import TIER, mcq, pick
import us_sat_rw2 as W
from us_sat_rw2 import FIRST, LAST, BL, cap
from us_sat_rw_bank import REC
from us_sat_rw import setup, passage

CSE, KLA, POW = "Conventions of Standard English", "Knowledge of Language", "Production of Writing"
NC = "NO CHANGE"
ASK = "Which choice is best? If the underlined portion is correct, choose NO CHANGE."
GIRLS = {"Ana", "Carmen", "Elena", "Farah", "Hana", "Jada", "Lucia", "Nadia", "Priya", "Rosa", "Tessa", "Uma", "Wen", "Ximena", "Zara", "Bianca", "Dina", "Fiona",
         "Isabel", "Keisha", "Mei", "Olga"}


def u(s):
    return "<u>%s</u>" % s


def act(q, ans, wrongs, e, R):
    """turn a fill-in-the-blank item into an ACT item: one choice is shown underlined; the choices are NO CHANGE and the other three"""
    w = [x for x in wrongs if x != ans][:3]
    if len(w) < 3 or BL not in q:
        return None
    shown = ans if R.random() < 0.3 else R.choice(w)
    text = q.split("<br><br>")
    body = "<br><br>".join(text[:-1]) if len(text) > 1 else q
    body = body.replace(BL, u(shown))
    qq = "%s<br><br>%s" % (body, ASK)
    if shown == ans:
        it = mcq(qq, NC, w, e + " The underlined text is already correct, so the answer is <b>NO CHANGE</b>.")
    else:
        it = mcq(qq, ans, [NC] + [x for x in w if x != shown], e)
    if it:
        it["key"] = shown
    return it


def nc(maker):
    """wrap an SAT-style maker (blank + 4 choices) as an ACT NO CHANGE maker"""
    def mk(R, lv):
        it = maker(R, lv)
        if not it:
            return None
        return act(it["q"], it["c"][0], it["c"][1:], it["e"], R)
    return mk


def name(R):
    f = pick(R, FIRST)
    return f, ("she" if f in GIRLS else "he"), ("her" if f in GIRLS else "his")


def bank_maker(rows, why):
    """rows: (sentence with {n} {p} {h} and ___ , answer, [wrong]) -> NO CHANGE item"""
    def mk(R, lv):
        row = R.choice(rows)
        f, p, h = name(R)

        def fill(x):
            return x.replace("{n}", f).replace("{p}", p).replace("{P}", cap(p)).replace("{h}", h)
        t = fill(row[0]).replace("___", BL)
        e = fill(row[3]) if len(row) > 3 else why
        return act(t, fill(row[1]), [fill(w) for w in row[2]], e, R)
    return mk


# ============================================================ banks
APOS = [("The {x} mural was repainted last spring.", "school's", ["schools", "schools'", "school"], "One school owns the mural, so use the singular possessive <b>school's</b>."),
        ("Both {x} uniforms were washed before the final game.", "teams'", ["team's", "teams", "teams's"], "Both teams own the uniforms, so use the plural possessive <b>teams'</b>."),
        ("The {x} first exhibit opened in 1923.", "museum's", ["museums", "museums'", "museum"], "One museum owns the exhibit: <b>museum's</b>."),
        ("The {x} locker room was painted blue.", "girls'", ["girl's", "girls", "girls's"], "The locker room belongs to many girls: <b>girls'</b>."),
        ("The {x} costumes were sewn by volunteers.", "children's", ["childrens'", "childrens", "children"], "Children is already plural, so add 's: <b>children's</b>."),
        ("The {x} roots reached deep into the hillside.", "tree's", ["trees", "tree", "tree's'"], "One tree owns the roots: <b>tree's</b>."),
        ("All of the {x} songs were recorded in one week.", "band's", ["bands", "bands's", "band"], "One band owns the songs: <b>band's</b>."),
        ("The {x} schedule changed twice in one month.", "company's", ["companies", "companys'", "company"], "One company owns the schedule: <b>company's</b>."),
        ("Several {x} nests were found on the cliff.", "eagles'", ["eagle's", "eagles", "eagles's"], "Several eagles own the nests: <b>eagles'</b>."),
        ("The {x} votes were counted twice.", "members'", ["member's", "members", "members's"], "Many members cast the votes: <b>members'</b>."),
        ("The {x} report was finished early.", "committee's", ["committees", "committees'", "committee"], "One committee owns the report: <b>committee's</b>."),
        ("The city repaired the {x} sidewalks after the storm.", "neighborhood's", ["neighborhoods", "neighborhoods'", "neighborhood"], "One neighborhood owns the sidewalks: <b>neighborhood's</b>."),
        ("The {x} coats hung by the door.", "women's", ["womens'", "womens", "women"], "Women is already plural, so add 's: <b>women's</b>."),
        ("The two {x} findings were published together.", "scientists'", ["scientist's", "scientists", "scientists's"], "Two scientists own the findings: <b>scientists'</b>."),
        ("The {x} wings beat more than fifty times a second.", "hummingbird's", ["hummingbirds", "hummingbirds'", "hummingbird"], "One hummingbird owns the wings: <b>hummingbird's</b>.")]
NONESS = [("My grandmother's farm{a} which has been in the family for a century{b} grows apples and pears.", ", ", ",", "The which clause adds extra information, so it is set off by commas on both sides."),
          ("The bridge{a} which was finished in 1937{b} is painted bright orange.", ", ", ",", "The which clause is extra information, so it is set off by commas on both sides."),
          ("Mount Rainier{a} the tallest peak in Washington{b} is an active volcano.", ", ", ",", "The phrase renames the mountain and is extra information, so it needs commas on both sides."),
          ("The novel{a} written in only six weeks{b} became a best seller.", ", ", ",", "The phrase is extra information about the novel, so it is set off by commas on both sides."),
          ("Our coach{a} a former Olympic swimmer{b} trains with us every morning.", ", ", ",", "The phrase renames the coach and is extra information: commas on both sides."),
          ("The library{a} which opened last fall{b} has a room for making music.", ", ", ",", "The which clause is extra information: commas on both sides."),
          ("The Amazon River{a} the largest river by volume{b} carries a fifth of the world's river water.", ", ", ",", "The phrase is extra information: commas on both sides."),
          ("The violin{a} made in Italy in 1715{b} sold for millions of dollars.", ", ", ",", "The phrase adds information about the violin: commas on both sides.")]
PARAL = [("On weekends {n} likes hiking, reading, and ___.", "painting", ["to paint", "{p} paints", "paints"], "Items in a list must match: hiking, reading and <b>painting</b>."),
         ("The new park will offer trails for walking, biking, and ___.", "skating", ["to skate", "people can skate", "skates"], "Match the -ing forms in the list: <b>skating</b>."),
         ("{n} wanted to travel, to learn a new language, and ___.", "to meet new people", ["meeting new people", "new people", "{p} met new people"], "The list uses to + verb, so the last item is <b>to meet new people</b>."),
         ("The recipe tells you to chop the onions, stir the sauce, and ___.", "bake the dish for an hour", ["baking the dish for an hour", "the dish is baked for an hour", "to have baked the dish"], "The list uses plain verbs: chop, stir and <b>bake</b>."),
         ("The job requires patience, creativity, and ___.", "attention to detail", ["being detailed", "to pay attention to details", "{p} must pay attention"], "The list is made of nouns: patience, creativity and <b>attention to detail</b>."),
         ("The volunteers cleaned the beach, planted dune grass, and ___.", "painted new signs", ["were painting new signs", "new signs", "they painted new signs"], "The list uses past-tense verbs: cleaned, planted and <b>painted</b>."),
         ("{n} prefers writing by hand to ___.", "typing on a laptop", ["type on a laptop", "{p} types on a laptop", "have typed on a laptop"], "Compare matching forms: writing … to <b>typing</b>."),
         ("The guide explained how to read a map, how to use a compass, and ___.", "how to build a shelter", ["building a shelter", "a shelter", "to have built shelters"], "Each item starts with how to: <b>how to build a shelter</b>."),
         ("The festival was loud, crowded, and ___.", "exciting", ["it was exciting", "an exciting time", "excitement"], "The list is made of adjectives: loud, crowded and <b>exciting</b>."),
         ("{n} spent the summer swimming in the lake and ___.", "fishing from the dock", ["to fish from the dock", "{p} fished from the dock", "fish from the dock"], "Match swimming with <b>fishing</b>."),
         ("The essay should be clear, concise, and ___.", "convincing", ["it should convince", "having convinced", "a convincing one"], "The list is made of adjectives: <b>convincing</b>."),
         ("The museum lets visitors touch the exhibits, ask questions, and ___.", "take photographs", ["taking photographs", "photographs are allowed", "to have taken photographs"], "The list uses plain verbs after lets visitors: <b>take</b>."),
         ("Not only did the team win the game, but it also ___.", "broke the school record", ["breaking the school record", "the school record", "to break the school record"], "Not only … but also joins two matching verb phrases: <b>broke</b>."),
         ("Either you can take the train or ___.", "you can ride the bus", ["riding the bus", "the bus", "to ride a bus"], "Either … or joins two matching clauses: <b>you can ride the bus</b>."),
         ("The scientists collected samples, measured the water, and ___.", "recorded the results", ["the results were recorded", "recording the results", "had results recorded"], "The list uses past-tense verbs: <b>recorded</b>.")]
FRAG = [("The old lighthouse, which stands on a cliff above the bay, ___ open to visitors on weekends.", "is", ["being", "which is", "that is"], "The sentence needs a main verb for lighthouse: <b>is</b>."),
        ("{n}, who trained for months before the race, ___ the course in record time.", "finished", ["finishing", "who finished", "having finished"], "The sentence needs a main verb for {n}: <b>finished</b>."),
        ("The town's first library, built with money raised by the students, ___ still in use today.", "is", ["being", "that is", "which it is"], "Without a main verb the sentence is a fragment: <b>is</b>."),
        ("The rain fell all night___ the river rose above its banks.", ", and", [",", " the", " and,"], "Two complete sentences can be joined with a comma plus and: <b>, and</b>. A comma alone is a comma splice."),
        ("The bakery closed early___ it had run out of bread.", " because", [", it", ". Because", " being that"], "Because joins the reason to the sentence; a period would leave a fragment: <b>because</b>."),
        ("{n} missed the bus___ {p} walked to school.", ", so", [",", " so,", ". So, because"], "Two complete sentences need a comma plus a conjunction: <b>, so</b>."),
        ("The concert was postponed___ the singer was sick.", " because", [", the", "; because", ". Because"], "Because introduces the reason: <b>because</b>. A semicolon before because leaves a fragment."),
        ("Although the hike was long___ the view from the top was worth it.", ",", [";", ". The", ":"], "An introductory although clause is followed by a comma: <b>,</b>."),
        ("The new phone is lighter than the old one___ its battery lasts longer.", ", and", [",", " and,", ". And, so"], "Two complete sentences need a comma plus and: <b>, and</b>."),
        ("When the bell rang___ the students left the room.", ",", [";", ". The", " and"], "An introductory when clause is followed by a comma: <b>,</b>."),
        ("The garden, planted by volunteers in the spring, ___ dozens of kinds of vegetables.", "produces", ["producing", "which produces", "that produces"], "The garden needs a main verb: <b>produces</b>."),
        ("The museum's newest painting, a portrait of a sailor, ___ from a private collection.", "came", ["coming", "which came", "having come"], "The sentence needs a main verb for painting: <b>came</b>.")]
USAGE = [("{n}'s essay was longer ___ mine.", "than", ["then", "as", "from"], "Comparisons use <b>than</b>; then refers to time."),
         ("There were ___ people at the meeting than last year.", "fewer", ["less", "lesser", "lower"], "People can be counted, so use <b>fewer</b>."),
         ("This bottle holds ___ water than that one.", "less", ["fewer", "lesser", "least"], "Water cannot be counted, so use <b>less</b>."),
         ("The prize was divided ___ the two winners.", "between", ["among", "within", "beside"], "Use <b>between</b> for two."),
         ("The snacks were shared ___ the twenty campers.", "among", ["between", "within", "along"], "Use <b>among</b> for more than two."),
         ("The new rule will not ___ the price of tickets.", "affect", ["effect", "effecting", "affection"], "Affect is the verb: <b>affect</b>."),
         ("The storm had a large ___ on the harvest.", "effect", ["affect", "affects", "effective"], "Effect is the noun: <b>effect</b>."),
         ("{n} is the player ___ scored the winning goal.", "who", ["whom", "which", "whose"], "Who is the subject of scored: <b>who</b>."),
         ("To ___ should the letter be sent?", "whom", ["who", "which", "whose"], "After a preposition, use the object form <b>whom</b>."),
         ("{n}'s plan is different ___ mine.", "from", ["than", "then", "to"], "The standard idiom is different <b>from</b>."),
         ("The team is capable ___ winning the title.", "of", ["to", "for", "in"], "The idiom is capable <b>of</b>."),
         ("The students must comply ___ the new dress code.", "with", ["to", "by", "for"], "The idiom is comply <b>with</b>."),
         ("{n} prefers soccer ___ basketball.", "to", ["than", "over than", "then"], "The idiom is prefer X <b>to</b> Y."),
         ("Of the two routes, this one is the ___.", "shorter", ["shortest", "more short", "most short"], "For two things use the comparative: <b>shorter</b>."),
         ("Of all the students in the class, {n} is the ___.", "tallest", ["taller", "most tall", "more taller"], "For more than two use the superlative: <b>tallest</b>."),
         ("{n} did ___ on the final exam.", "well", ["good", "goodly", "best of"], "Use the adverb <b>well</b> to describe how {p} did."),
         ("The soup smells ___.", "good", ["well", "goodly", "best"], "After a linking verb like smells, use the adjective <b>good</b>."),
         ("Neither the coach nor the players ___ ready for the rain.", "were", ["was", "is", "has been"], "With neither … nor, the verb agrees with the nearer subject, players: <b>were</b>."),
         ("Each of the paintings ___ a small label.", "has", ["have", "are having", "were having"], "Each is singular: <b>has</b>."),
         ("The list of winners ___ posted on the door.", "was", ["were", "are", "have been"], "The subject is list (singular): <b>was</b>."),
         ("If I ___ the captain, I would change the practice schedule.", "were", ["was", "am", "be"], "For an imaginary situation use <b>were</b>."),
         ("By the time we arrived, the movie ___ already started.", "had", ["has", "have", "was"], "An action finished before another past action takes the past perfect: <b>had</b>."),
         ("{n} and I ___ to the museum last weekend.", "went", ["gone", "goes", "have went"], "The simple past is <b>went</b>; gone needs a helping verb."),
         ("The award was given to {n} and ___.", "me", ["I", "myself", "mine"], "After a preposition use the object pronoun: to {n} and <b>me</b>."),
         ("Between you and ___, the test was easy.", "me", ["I", "myself", "mine"], "After between use the object pronoun <b>me</b>."),
         ("The team lost ___ first game of the season.", "its", ["it's", "their's", "its'"], "Team is singular and owns the game: <b>its</b>."),
         ("___ going to be a long winter.", "It's", ["Its", "Its'", "It is'"], "It is → <b>It's</b>."),
         ("The students left ___ backpacks in the hall.", "their", ["there", "they're", "they"], "Possessive plural pronoun: <b>their</b>."),
         ("___ are three reasons to visit the park.", "There", ["Their", "They're", "Theirs"], "There introduces the sentence: <b>There</b>."),
         ("The scientists said ___ ready to begin the test.", "they're", ["their", "there", "they"], "They are → <b>they're</b>."),
         ("{n} could ___ finished the project sooner.", "have", ["of", "has", "had"], "Could <b>have</b>, never could of."),
         ("The results were ___ than we expected.", "better", ["more better", "best", "gooder"], "The comparative of good is <b>better</b>."),
         ("The bus ___ every morning at seven.", "arrives", ["arrive", "arriving", "have arrived"], "Bus is singular and the action repeats: <b>arrives</b>."),
         ("When {n} was young, {p} ___ to the beach every summer.", "went", ["goes", "has gone", "will go"], "The time is the past: <b>went</b>."),
         ("The movie was so long that ___ fell asleep twice.", "I", ["me", "myself", "mine"], "The subject of fell is <b>I</b>.")]
REDUND = [("{n} decided to ___ the main idea in the last paragraph.", "repeat", ["repeat again", "repeat once more again", "repeat and say again"], "Repeat already means say again, so <b>repeat</b> is enough."),
          ("After the storm, the birds began to ___ to their nests.", "return", ["return back", "go back and return", "return back again"], "Return means go back: <b>return</b>."),
          ("The two clubs decided to ___ for the fundraiser.", "join", ["join together", "join and unite together", "join together as one"], "Join already means come together: <b>join</b>."),
          ("The ___ of the vote surprised everyone.", "outcome", ["final outcome", "end outcome result", "final end result"], "An outcome is already final: <b>outcome</b>."),
          ("Visitors received a ___ at the door.", "gift", ["free gift", "free complimentary gift", "gift that was free of charge"], "A gift is free by definition: <b>gift</b>."),
          ("The team needs ___ for the trip.", "a plan", ["advance planning in advance", "a plan made beforehand ahead of time", "advance plans beforehand"], "Plans are always made in advance: <b>a plan</b>."),
          ("The project was ___ by Friday.", "finished", ["completely finished", "totally and completely finished", "finished to completion"], "Finished needs no extra words: <b>finished</b>."),
          ("The school's ___ shows that it was founded by farmers.", "history", ["past history", "historical past history", "history of the past"], "History is already about the past: <b>history</b>."),
          ("{n} described the town's ___ for a new library.", "plans", ["future plans", "plans for the future ahead", "upcoming future plans"], "Plans are about the future: <b>plans</b>."),
          ("The party was ___ for the coach.", "a surprise", ["an unexpected surprise", "a surprise that was unexpected", "a sudden unexpected surprise"], "A surprise is always unexpected: <b>a surprise</b>."),
          ("The store sits ___ the train station.", "near", ["in close proximity near", "nearby close to", "in near proximity to"], "Near says it simply: <b>near</b>."),
          ("The company is known for ___.", "innovation", ["new innovation", "innovative new innovations", "new and novel innovation"], "An innovation is new by definition: <b>innovation</b>."),
          ("The bus ___ in 1950.", "began running", ["first began running", "first began to start running", "began running for the first time initially"], "Began already means first: <b>began running</b>."),
          ("The lesson covered the ___ of chemistry.", "basics", ["basic fundamentals", "fundamental basics", "basic fundamental basics"], "Basics and fundamentals mean the same: <b>basics</b>."),
          ("Mix the flour and the sugar ___.", "in a bowl", ["together in a bowl together", "together, combining them, in a bowl", "in a bowl at the same time together"], "Mixing already means combining, so <b>in a bowl</b> is enough."),
          ("The hawk circled ___ the field.", "over", ["around in a circle over", "in circles around and over", "round and round in a circle above"], "Circled already describes the motion: <b>over</b>."),
          ("The guide told us ___ we would see bears.", "that", ["the fact that", "about the fact that", "that, as a matter of fact,"], "The fact that adds nothing: <b>that</b>."),
          ("{n} was late ___ the train was delayed.", "because", ["due to the fact that", "owing to the fact that", "for the reason that because"], "Because is shorter and clearer: <b>because</b>."),
          ("The meeting will start ___.", "at noon", ["at 12 noon in the middle of the day", "at noon at midday", "at twelve o'clock noon midday"], "At noon is enough: <b>at noon</b>."),
          ("The two teams ___ on the project.", "cooperated", ["cooperated together", "cooperated together jointly", "worked cooperatively together"], "Cooperate means work together: <b>cooperated</b>."),
          ("The report lists ___ the species found in the park.", "all", ["each and every one of", "every single one and all of", "each and all of every"], "All says it in one word: <b>all</b>."),
          ("The town is ___ the river.", "beside", ["beside and next to", "alongside next to the side of", "right next beside"], "Beside is enough: <b>beside</b>."),
          ("{n} will ___ the rules to the new players.", "explain", ["explain and make clear", "explain in an explanation", "explain and clarify by explaining"], "Explain is enough: <b>explain</b>."),
          ("At this ___, the club has forty members.", "time", ["point in time", "present moment in time", "current point in time now"], "At this time (or now) is clearest: <b>time</b>."),
          ("The ___ show that the bridge is safe.", "facts", ["true facts", "actual true facts", "real and true facts"], "Facts are already true: <b>facts</b>.")]
TONE = [("In {h} report on the city budget, {n} argued that the new parking fees were ___.", "unfair to small businesses", ["a total rip-off for small businesses", "super lame for small businesses", "kind of a raw deal for shops"], "A report needs a formal tone: <b>unfair to small businesses</b>."),
        ("The study's results were ___.", "surprising", ["totally crazy", "kind of wild", "a real shocker, honestly"], "The essay is formal, so <b>surprising</b> fits."),
        ("The museum's new exhibit ___ visitors of all ages.", "appeals to", ["is a big hit with", "is awesome for", "totally wows"], "The formal choice is <b>appeals to</b>."),
        ("The senator ___ the proposal during the debate.", "criticized", ["trashed", "ripped into", "dissed"], "Formal writing uses <b>criticized</b>."),
        ("Researchers ___ the data for several months.", "analyzed", ["messed around with", "crunched on", "poked at"], "The precise, formal word is <b>analyzed</b>."),
        ("The author ___ that reading aloud helps children learn new words.", "argues", ["thinks, like,", "is all about saying", "goes on and on"], "<b>argues</b> is formal and precise."),
        ("The bridge was closed because it was ___.", "unsafe", ["sketchy", "totally busted", "kind of janky"], "The formal word is <b>unsafe</b>."),
        ("The new law will ___ the number of plastic bags used in stores.", "reduce", ["cut way down on", "slash big-time", "chop"], "The formal, precise verb is <b>reduce</b>."),
        ("{n}'s presentation ___ the main causes of the war.", "explained", ["went over a bunch of", "got into", "talked about some stuff like"], "The formal verb is <b>explained</b>."),
        ("The experiment ___ the hypothesis.", "supported", ["was cool with", "backed up big time", "gave a thumbs-up to"], "The formal, precise verb is <b>supported</b>."),
        ("Early settlers ___ the river for transport.", "relied on", ["were super into", "leaned on big-time", "were all about"], "The formal phrase is <b>relied on</b>."),
        ("The company ___ a new product in May.", "released", ["dropped", "put out there", "threw out"], "Formal writing uses <b>released</b>."),
        ("The scientist was ___ by the unexpected result.", "puzzled", ["weirded out", "totally floored, like", "freaked"], "The formal word is <b>puzzled</b>."),
        ("The novel ___ the life of a small fishing town.", "portrays", ["is about, you know,", "shows off the vibe of", "gets into"], "The precise word is <b>portrays</b>."),
        ("Many experts ___ the plan.", "doubt", ["aren't buying", "think it's sketchy,", "side-eye"], "The formal verb is <b>doubt</b>.")]


def apos(R, lv):
    s, ans, wr, e = R.choice(APOS)
    t = s.replace("{x}", BL)
    lead = R.choice(("", "", "According to %s, " % pick(R, FIRST), "As the newsletter reported, "))
    if lead:
        t = lead + t[0].lower() + t[1:]
    return act(t, ans, wr, e, R)


def noness(R, lv):
    s, _, _, e = R.choice(NONESS)
    pre, rest = s.split("{a}")
    mid, post = rest.split("{b}")
    if R.random() < 0.5:
        head, word = pre.rsplit(" ", 1)
        t = "%s %s%s,%s" % (head, BL, mid, post)
        ans, wr = word + ",", [word, word + ";", word + ":"]
    else:
        head, word = mid.rsplit(" ", 1)
        t = "%s,%s %s%s" % (pre, head, BL, post)
        ans, wr = word + ",", [word, word + ";", word + ":"]
    return act(t, ans, wr, e, R)


# ============================================================ units
def punctuation(G):
    sets = G.sets([(4, nc(W.bound)), (1, apos), (1, noness)])
    body = lesson(
        "<p>On the ACT a part of the sentence is underlined. The first choice, <b>NO CHANGE</b>, keeps it as it is. It is the right answer about a quarter of the time, so do not avoid it.</p>"
        "<ul><li>Two complete sentences: a period, a semicolon, or a comma plus and, but or so. A comma alone is a comma splice.</li>"
        "<li>A colon comes after a complete sentence that introduces a list or an explanation.</li>"
        "<li>Extra (nonessential) information is set off by two commas or two dashes.</li>"
        "<li>No comma between a subject and its verb. Apostrophes: one owner 's, more than one owner s'.</li></ul>",
        [("The drought lasted three <u>summers, the</u> reservoir fell.", ["Two complete sentences."], "summers; the"),
         ("The bridge, which was finished in <u>1937 is</u> painted orange.", ["Close the extra information."], "1937, is"),
         ("Both <u>team's</u> uniforms were washed.", ["Two teams own the uniforms."], "teams'")],
        ["Joining two sentences with only a comma.",
         "Opening extra information with a comma and forgetting the closing comma.",
         "Never choosing NO CHANGE even when the sentence is already correct."])
    return dict(short="Punctuation", title="ACT English: Punctuation",
                meta="ACT English practice: 1000 punctuation questions in the ACT format with NO CHANGE: commas, semicolons, colons, dashes, apostrophes, comma splices and run-ons.",
                kb="NO CHANGE is right about a quarter of the time", ks="Check whether each side is a complete sentence, close extra information with a matching mark, and use 's for one owner and s' for several.",
                std="Use punctuation correctly: end-of-sentence and internal punctuation, commas with nonessential elements, apostrophes for possession",
                body=body, sets=sets,
                faq=[("How many English questions are on the enhanced ACT?", "50 questions in 35 minutes, many of them about punctuation and grammar."),
                     ("Should I avoid NO CHANGE?", "No. It is correct about as often as any other letter."),
                     ("What is a comma splice?", "Two complete sentences joined only by a comma.")])


def usage(G):
    sets = G.sets([(3, nc(W.form)), (3, bank_maker(USAGE, ""))])
    body = lesson(
        "<p>Usage questions test agreement, verb forms, pronouns, comparisons and idioms.</p>"
        "<ul><li>Find the true subject and match the verb. Each, every and neither are singular.</li>"
        "<li>Pronouns: who is a subject, whom an object; after a preposition use me, him, her, us, them. its = belonging to it, it's = it is.</li>"
        "<li>Comparisons: than (not then); fewer for things you count, less for amounts; between for two, among for more; -er for two, -est for three or more.</li>"
        "<li>Idioms: different from, capable of, comply with, prefer X to Y, could have (never could of).</li></ul>",
        [("Each of the paintings <u>have</u> a label.", ["Each is singular."], "has"),
         ("The award was given to Maya and <u>I</u>.", ["After to, use the object pronoun."], "me"),
         ("There were <u>less</u> people than last year.", ["People can be counted."], "fewer")],
        ["Matching the verb to the nearest noun instead of the subject.",
         "Using I after a preposition (between you and I).",
         "Writing could of instead of could have."])
    return dict(short="Usage", title="ACT English: Usage, Agreement and Verb Forms",
                meta="ACT English practice: 1000 usage questions in the ACT format: subject-verb agreement, verb tense, pronouns, possessives, comparisons and idioms, with explanations.",
                kb="Find the real subject, then match the verb", ks="Skip the words between subject and verb, pick the right pronoun case, and learn the common idioms and comparisons.",
                std="Recognize and correct errors in verb forms, agreement, pronoun case and reference, comparatives and idioms",
                body=body, sets=sets,
                faq=[("Is who or whom tested on the ACT?", "Yes, occasionally. Use who for a subject (who scored) and whom after a preposition (to whom)."),
                     ("What are idioms on the ACT?", "Fixed word pairs such as different from, capable of and comply with."),
                     ("How do I find the subject?", "Cross out prepositional phrases and extra information between commas.")])


def structure(G):
    sets = G.sets([(2, bank_maker(PARAL, "")), (2, bank_maker(FRAG, "")), (1, nc(W.bound)), (1, nc(W.form))])
    body = lesson(
        "<p>Sentence-structure questions check that every sentence is complete and that its parts fit together.</p>"
        "<ul><li>A sentence needs a subject and a main verb. A clause starting with which, who or because cannot stand alone.</li>"
        "<li>Join two complete sentences with a period, a semicolon or a comma plus and, but, so.</li>"
        "<li>Parallel structure: items in a list or a comparison take the same form (hiking, reading and painting).</li>"
        "<li>A modifier at the start of a sentence describes the noun right after the comma.</li></ul>",
        [("The lighthouse, which stands on a cliff, <u>being</u> open on weekends.", ["No main verb."], "is"),
         ("I like hiking, reading, and <u>to paint</u>.", ["Match the -ing forms."], "painting")],
        ["Leaving a sentence without a main verb.",
         "Mixing forms in a list (to swim, running, and bikes).",
         "Starting a sentence with a modifier that describes the wrong noun."])
    return dict(short="Sentence Structure", title="ACT English: Sentence Structure",
                meta="ACT English practice: 1000 sentence-structure questions in the ACT format: fragments, run-ons, comma splices, parallel structure and modifiers, with explanations.",
                kb="Every sentence needs a subject and a main verb", ks="Fix fragments and run-ons, keep lists parallel, and place modifiers next to the words they describe.",
                std="Recognize and correct sentence fragments, run-on sentences, faulty parallelism and misplaced modifiers",
                body=body, sets=sets,
                faq=[("What is a fragment?", "A group of words without a subject or main verb, or a dependent clause on its own."),
                     ("What is parallel structure?", "Using the same grammatical form for items in a list or in a comparison."),
                     ("Are modifiers tested?", "Yes: an opening phrase must describe the noun that comes right after the comma.")])


def transitions_u(G):
    sets = G.sets([(1, nc(W.trans))])
    body = lesson(
        "<p>A transition shows how two ideas connect. Name the relationship before you read the choices: contrast (however), result (therefore), addition (moreover), "
        "example (for example), sequence (then) or similarity (likewise).</p>"
        "<p>On the ACT, two or three choices often mean the same thing. If two choices mean the same, neither can be the only right answer.</p>",
        [("The bridge was built to last fifty years. <u>Therefore</u>, it is still in use a century later.", ["The second idea is unexpected."], "However"),
         ("The road was closed. <u>For example</u>, drivers took a longer route.", ["The second idea is a consequence."], "As a result")],
        ["Choosing a transition because it sounds formal, not because of its meaning.",
         "Using a result word for a new, unrelated fact.",
         "Picking one of two choices that mean the same thing."])
    return dict(short="Transitions", title="ACT English: Transitions",
                meta="ACT English practice: 1000 transition questions in the ACT format: contrast, result, addition, example, sequence and similarity, with explanations.",
                kb="Name the relationship first", ks="Contrast: however. Result: therefore. Addition: moreover. Example: for example. Sequence: then. Similarity: likewise.",
                std="Use transition words and phrases to connect ideas logically within and between sentences",
                body=body, sets=sets,
                faq=[("How can NO CHANGE be right for a transition?", "When the underlined word already shows the correct relationship."),
                     ("Can I delete a transition?", "On the ACT, sometimes the best choice removes the transition when the ideas do not need one."),
                     ("What if two choices mean the same thing?", "Neither of them is the answer.")])


def concision(G):
    sets = G.sets([(2, bank_maker(REDUND, "")), (2, bank_maker(TONE, "")), (2, nc(W.wic))])
    body = lesson(
        "<p>Knowledge of Language questions ask for the clearest, most precise and most fitting words.</p>"
        "<ul><li><b>Concision</b>: if two choices say the same thing, the shorter one is usually right. Remove words that repeat an idea (return back, free gift, past history).</li>"
        "<li><b>Tone</b>: an essay or report needs formal words (criticized, not trashed).</li>"
        "<li><b>Precision</b>: choose the word that says exactly what the context means.</li></ul>",
        [("The birds began to <u>return back</u> to their nests.", ["Return means go back."], "return"),
         ("The senator <u>trashed</u> the proposal.", ["A formal essay."], "criticized")],
        ["Choosing a longer answer because it sounds more impressive.",
         "Keeping slang or casual words in a formal essay.",
         "Choosing a word that is close in meaning but not exact."])
    return dict(short="Concision and Word Choice", title="ACT English: Concision, Tone and Word Choice",
                meta="ACT English practice: 1000 questions in the ACT format on wordiness, redundancy, formal tone and precise word choice, with explanations.",
                kb="Shorter is usually better", ks="Cut words that repeat an idea, keep the tone formal, and choose the word that is exactly right for the context.",
                std="Revise for concision, consistency in style and tone, and precise word choice",
                body=body, sets=sets,
                faq=[("Is the shortest answer always right?", "Often, but only if it is grammatical and keeps the meaning."),
                     ("What is redundancy?", "Saying the same idea twice, as in return back or final outcome."),
                     ("How formal should the writing be?", "As formal as the rest of the passage. Avoid slang in essays and reports.")])


# ------------------------------------------------------------ production of writing (paragraphs built from the study records)
SITEM = ["first", "second", "third", "fourth"]


def para(R):
    r = R.choice(REC)
    p = setup(R, r)
    return r, p, passage(R, r, p, ("bg", "hyp", "meth", "find"))


def organize(R, lv):
    k = pick(R, TIER(lv, ("conclude", "purpose"), ("order", "conclude", "add"), ("order", "add", "purpose", "place"), ("place", "order", "add", "conclude")))
    r, p, s = para(R)
    if k == "order":
        idx = list(range(4))
        R.shuffle(idx)
        if idx == [0, 1, 2, 3]:
            return None
        shown = "".join("<p>[%d] %s</p>" % (i + 1, s[j]) for i, j in enumerate(idx))
        right = [idx.index(j) + 1 for j in range(4)]
        ans = ", ".join(str(x) for x in right)
        ws = []
        for _ in range(20):
            o = right[:]
            R.shuffle(o)
            t = ", ".join(str(x) for x in o)
            if t != ans and t not in ws:
                ws.append(t)
        if "1, 2, 3, 4" != ans and "1, 2, 3, 4" not in ws[:2]:
            ws.insert(0, "1, 2, 3, 4")
        return mcq("%s<br>Which order of the sentences makes the paragraph most logical?" % shown, ans, ws,
                   "Background first, then the hypothesis, then how it was tested, then the result: <b>%s</b>." % ans)
    if k == "place":
        miss = R.choice((1, 2))
        rest = [x for i, x in enumerate(s) if i != miss]
        shown = "".join("<p>[%d] %s</p>" % (i + 1, x) for i, x in enumerate(rest))
        opts = ["after Sentence 1", "after Sentence 2", "after Sentence 3", "before Sentence 1"]
        ans = opts[miss - 1]
        return mcq("%s<br>The writer wants to add this sentence: &quot;%s&quot; Where should it be placed?" % (shown, s[miss]), ans, [o for o in opts if o != ans],
                   "The paragraph moves from background to hypothesis to method to result, so the sentence belongs <b>%s</b>." % ans)
    text = " ".join(s)
    if k == "conclude":
        own = "These results suggest that %s." % r["impl"]
        ws = ["These results suggest that %s." % o["impl"] for o in R.sample([x for x in REC if x is not r], 2)] + ["%s" % r["bg"]]
        return mcq("%s<br><br>Which choice provides the most effective conclusion to the paragraph?" % text, own, ws,
                   "A conclusion should state what this study's finding means: <b>%s</b> The other choices are about other topics or repeat the opening." % own)
    if k == "add":
        if R.random() < 0.5:
            cand = "A follow-up study found that %s." % r["sup"]
            ans = "Yes, because it gives additional evidence for the hypothesis."
            ws = ["No, because it introduces a topic unrelated to the paragraph.", "No, because it repeats the hypothesis without adding anything.", "Yes, because it explains how the study was designed."]
            why = "The sentence reports another finding that supports the hypothesis, so it strengthens the paragraph."
        else:
            o = R.choice([x for x in REC if x is not r and x["sub"] != r["sub"]])
            cand = cap(o["weak"]) + "."
            ans = "No, because it introduces a topic unrelated to the paragraph."
            ws = ["Yes, because it gives additional evidence for the hypothesis.", "Yes, because it explains how the study was designed.", "No, because it contradicts the study's finding."]
            why = "The sentence is about %s, not about %s, so it would distract from the paragraph." % (o["sub"], r["sub"])
        return mcq("%s<br><br>The writer is considering adding this sentence at the end: &quot;%s&quot; Should the writer make this addition?" % (text, cand), ans, ws, why)
    goal = R.choice((("explain how the idea was tested", 2), ("state what the researchers expected to find", 1), ("report what the researchers found", 3), ("give background for the study", 0)))
    labels = ["Sentence 1", "Sentence 2", "Sentence 3", "Sentence 4"]
    shown = "".join("<p>[%d] %s</p>" % (i + 1, x) for i, x in enumerate(s))
    return mcq("%s<br>Which sentence best helps the writer %s?" % (shown, goal[0]), labels[goal[1]], [x for i, x in enumerate(labels) if i != goal[1]],
               "Sentence %d does this: &quot;%s&quot;" % (goal[1] + 1, s[goal[1]]))


def development(G):
    sets = G.sets([(1, organize)])
    body = lesson(
        "<p>Production of Writing questions ask about the whole paragraph: its order, its focus and its purpose.</p>"
        "<ul><li><b>Order</b>: a research paragraph usually moves from background to idea to method to result.</li>"
        "<li><b>Add or delete</b>: keep a sentence only if it supports the paragraph's main focus. Read the reasons in the choices, not just yes or no.</li>"
        "<li><b>Conclusion</b>: the best last sentence explains what the paragraph's own information means.</li></ul>",
        [("Should the writer add a sentence about another species?", ["The paragraph is about one study."], "No, it is unrelated"),
         ("Best concluding sentence", ["It must fit this study's finding."], "These results suggest that …")],
        ["Choosing yes because the new sentence is interesting, even though it is off topic.",
         "Picking a conclusion that repeats the first sentence.",
         "Ignoring the reason given in each choice."])
    return dict(short="Organization and Development", title="ACT English: Organization, Unity and Topic Development",
                meta="ACT English practice: 1000 questions on sentence order, adding and deleting sentences, writer's purpose and conclusions, with explanations.",
                kb="Keep every sentence on topic", ks="Order ideas logically, add a sentence only if it supports the focus, and end with what the information means.",
                std="Organize ideas logically, judge whether sentences support the topic and purpose of a text, and choose effective introductions and conclusions",
                body=body, sets=sets,
                faq=[("How do I answer add-or-delete questions?", "Decide whether the sentence fits the paragraph's focus, then pick the choice with the right reason."),
                     ("Where do transitions between paragraphs come in?", "Look at the end of the previous paragraph and the start of the next one."),
                     ("How many of these questions are there?", "Production of Writing is about a third of the ACT English test.")])


UNITS = [("punctuation", 1, punctuation, CSE, "Punctuation"),
         ("usage", 2, usage, CSE, "Usage"),
         ("sentence-structure", 3, structure, CSE, "Sentence structure and formation"),
         ("transitions", 4, transitions_u, POW, "Organization, unity and cohesion: transitions"),
         ("concision-and-word-choice", 5, concision, KLA, "Knowledge of language"),
         ("organization-and-development", 6, development, POW, "Topic development, organization and unity")]
