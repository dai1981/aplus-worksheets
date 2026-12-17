# -*- coding: utf-8 -*-
"""Makers for AP English Language and Composition (us_ap.py): rhetoric terms (us_ap_psych.term_maker),
scenario-built questions on the rhetorical situation, claims, evidence, reasoning and fallacies,
and short public-domain excerpts (speeches and essays) with questions on purpose, appeals and devices."""
from us_ap_own import item, body
import us_ap_psych as P

# (group, term, definition, [examples])
ROWS = [
    # rhetorical situation
    ("sit", "exigence", "the problem, event or need that prompts a writer to speak", ["A factory closing leads the mayor to address the town the next morning."]),
    ("sit", "audience", "the people a writer or speaker is trying to reach and persuade", ["A doctor writing for parents avoids medical jargon and explains each term."]),
    ("sit", "purpose", "what the writer wants the text to accomplish", ["A letter to the school board is written to get the board to keep the art program."]),
    ("sit", "context", "the time, place and circumstances in which a text is written", ["A wartime speech refers to rationing because the country is short of food."]),
    ("sit", "rhetor", "the writer or speaker who makes rhetorical choices", ["A scientist who studied the river for twenty years writes an op-ed about it."]),
    ("sit", "message", "the main idea or claim the writer communicates", ["The editorial argues, above all, that the city must fix its bridges now."]),
    ("sit", "persona", "the character or role a writer adopts in a text", ["The columnist writes as a worried grandparent rather than as an economist."]),
    ("sit", "rhetorical choice", "a decision about content, structure or style made to suit the audience and purpose", ["A speaker opens with a story because the audience is tired of statistics."]),
    # appeals
    ("app", "ethos", "an appeal based on the speaker’s credibility and character", ["“As a nurse for thirty years, I have seen what this illness does.”"]),
    ("app", "pathos", "an appeal to the audience’s emotions, values or fears", ["“Picture a child waiting alone at a cold bus stop every winter morning.”"]),
    ("app", "logos", "an appeal to logic through reasons, facts and evidence", ["“The program costs $2 a resident and saves $9 in emergency care.”"]),
    ("app", "kairos", "the timeliness of an argument, speaking at the right moment", ["Days after a flood, a senator calls for stronger levees."]),
    # claims and argument
    ("clm", "claim", "an arguable statement that a writer supports with reasons", ["Schools should start no earlier than 8:30 a.m."]),
    ("clm", "thesis", "the overall claim that controls an entire argument", ["The essay’s central claim, stated at the end of the introduction."]),
    ("clm", "commentary", "the writer’s explanation of how evidence supports a claim", ["“This statistic matters because it shows the problem is getting worse each year.”"]),
    ("clm", "warrant", "the often unstated assumption that links evidence to a claim", ["Arguing for a bike lane from crash data assumes that safety should come first."]),
    ("clm", "qualifier", "a word or phrase that limits the scope of a claim", ["“In most cases, homework helps older students more than younger ones.”"]),
    ("clm", "counterargument", "an opposing view that a writer acknowledges", ["“Some argue that a longer school day would exhaust students.”"]),
    ("clm", "concession", "admitting that part of an opposing view is valid", ["“It is true that the stadium will bring some jobs to the city.”"]),
    ("clm", "rebuttal", "a response that shows why an opposing view is weak", ["“But those jobs are seasonal and pay far less than the city claims.”"]),
    ("clm", "line of reasoning", "the sequence of claims and evidence that leads to the thesis", ["Each body paragraph adds one reason, building toward the final proposal."]),
    ("clm", "claim of policy", "a claim that something should be done", ["The state should fund free school lunches for every student."]),
    ("clm", "claim of value", "a claim that something is good, bad, better or worse", ["Public libraries are the most valuable institutions in a town."]),
    ("clm", "claim of fact", "a claim about what is or was true that can be checked", ["Sea levels along this coast have risen since 1950."]),
    # evidence
    ("evi", "anecdote", "a brief personal story used as evidence", ["“When my brother lost his job, our family learned what a food bank is.”"]),
    ("evi", "statistic", "numerical data used as evidence", ["“Forty percent of the city’s bridges are rated as structurally deficient.”"]),
    ("evi", "expert testimony", "the opinion of a qualified authority used as evidence", ["“The state’s chief engineer warned that the dam needs repairs.”"]),
    ("evi", "analogy", "a comparison that explains an issue through a similar case", ["“Skipping maintenance on a bridge is like ignoring a crack in a windshield.”"]),
    ("evi", "hypothetical example", "an imagined situation used to illustrate a point", ["“Suppose every family in town planted one tree this spring.”"]),
    ("evi", "historical example", "an event from the past used as evidence", ["“The 1927 flood showed what happens when levees are neglected.”"]),
    ("evi", "personal observation", "evidence from what the writer has directly seen", ["“Each morning I count more empty storefronts on Main Street.”"]),
    ("evi", "survey data", "evidence drawn from responses to a set of questions", ["“In a poll of 800 parents, most favored a later start time.”"]),
    # organization and modes
    ("org", "cause and effect", "a structure that explains why something happens or what follows from it", ["A paragraph traces how cheap phones led to a rise in online learning."]),
    ("org", "comparison and contrast", "a structure that shows how two subjects are alike and different", ["An essay sets city life beside country life point by point."]),
    ("org", "definition", "a structure that explains what a term means and does not mean", ["An essay explains what “courage” means, then what it does not include."]),
    ("org", "narration", "a structure that tells a sequence of events as a story", ["An essay recounts the day a town’s only factory closed."]),
    ("org", "classification", "a structure that sorts a subject into categories", ["An essay divides voters into three groups by what they want."]),
    ("org", "problem and solution", "a structure that describes a problem and then proposes a fix", ["An op-ed describes traffic deaths and then proposes lower speed limits."]),
    ("org", "inductive reasoning", "reasoning from specific cases to a general conclusion", ["Three towns that added parks saw less crime, so parks may reduce crime."]),
    ("org", "deductive reasoning", "reasoning from a general principle to a specific conclusion", ["All public buildings must be accessible; the library is public, so it must be accessible."]),
    ("org", "chronological order", "a structure that presents events in the order they happened", ["The history of the canal is told from 1820 to the present."]),
    ("org", "transition", "a word or phrase that shows the relationship between ideas", ["“As a result,” “however,” and “for example” signal how ideas connect."]),
    # style: devices
    ("dev", "anaphora", "repeating the same words at the start of successive clauses", ["“We will not tire, we will not falter, and we will not fail.”"]),
    ("dev", "epistrophe", "repeating the same words at the end of successive clauses", ["“Of the people, by the people, for the people.”"]),
    ("dev", "antithesis", "setting contrasting ideas side by side in parallel form", ["“It was the best of times, it was the worst of times.”"]),
    ("dev", "chiasmus", "repeating ideas in reverse order (ABBA)", ["“We do not eat to live; we live to eat.”"]),
    ("dev", "asyndeton", "leaving out conjunctions between items in a series", ["“I came, I saw, I conquered.”"]),
    ("dev", "polysyndeton", "using many conjunctions between items in a series", ["“We ran and we fell and we rose and we ran again.”"]),
    ("dev", "rhetorical question", "a question asked for effect, not for an answer", ["“Who among us would trade our children’s future for a lower tax bill?”"]),
    ("dev", "parallelism", "using the same grammatical structure for related ideas", ["“She likes reading, hiking and cooking.”"]),
    ("dev", "juxtaposition", "placing two different things close together to highlight a contrast", ["A mansion is described right beside a shelter with a long line."]),
    ("dev", "hyperbole", "deliberate exaggeration for emphasis", ["“I have told you a million times to close the gate.”"]),
    ("dev", "understatement", "making something seem smaller or less important than it is", ["Calling a hurricane that flattened a town “a bit of weather.”"]),
    ("dev", "allusion", "a brief reference to a well-known person, event or text", ["“This budget is the city’s Achilles’ heel.”"]),
    ("dev", "metaphor", "a direct comparison that does not use like or as", ["“The city council is a ship without a rudder.”"]),
    ("dev", "simile", "a comparison that uses like or as", ["“The new law spread like wildfire through the state.”"]),
    ("dev", "tricolon", "a series of three parallel words, phrases or clauses", ["“Government of the people, by the people, for the people.”"]),
    ("dev", "zeugma", "one word applied to two others in different senses", ["“He lost his coat and his temper.”"]),
    ("dev", "verbal irony", "saying the opposite of what is meant", ["“What lovely weather,” she said as the rain soaked her shoes."]),
    # style: diction and syntax
    ("syn", "diction", "a writer’s choice of words", ["Choosing “thrifty” instead of “cheap” to describe a careful shopper."]),
    ("syn", "connotation", "the feelings and associations a word carries", ["“Home” suggests warmth and safety; “house” only names a building."]),
    ("syn", "denotation", "the literal dictionary meaning of a word", ["“Snake” means a legless reptile, whatever feelings it stirs."]),
    ("syn", "syntax", "the arrangement of words and sentences", ["A writer follows three long sentences with a two-word fragment."]),
    ("syn", "periodic sentence", "a sentence that delays its main clause until the end", ["“After the storms, the floods and the long, silent winter, the town rebuilt.”"]),
    ("syn", "cumulative sentence", "a sentence that states its main clause first and then adds details", ["“The town rebuilt, street by street, house by house, through the long winter.”"]),
    ("syn", "tone", "the writer’s attitude toward the subject or audience", ["An essay about a lost election sounds bitter and sarcastic."]),
    ("syn", "shift", "a change in tone, focus or speaker within a text", ["An essay turns from praise of the past to alarm about the present."]),
    ("syn", "formal diction", "careful, elevated word choice suited to serious occasions", ["“We are gathered to honor those who served.”"]),
    ("syn", "colloquial diction", "informal, conversational word choice", ["“Folks around here just want a fair shake.”"]),
    ("syn", "jargon", "specialized language of a profession or group", ["“The patient presents with acute dyspnea.”"]),
    ("syn", "euphemism", "a mild word used in place of a harsh one", ["Saying a worker was “let go” instead of “fired.”"]),
    # fallacies
    ("fal", "ad hominem", "attacking the person instead of the argument", ["“Ignore her plan for the park; she cannot even keep her own yard neat.”"]),
    ("fal", "straw man", "misrepresenting an opponent’s view to make it easier to attack", ["“They want a bike lane, so they must want to ban cars.”"]),
    ("fal", "false dilemma", "presenting only two options when more exist", ["“Either we build the mall or the town dies.”"]),
    ("fal", "slippery slope", "claiming one step will lead to a chain of extreme results", ["“If we allow phones at lunch, soon students will use them during every test.”"]),
    ("fal", "hasty generalization", "drawing a broad conclusion from too few cases", ["“My two cousins hated the new phone, so it must be a failure.”"]),
    ("fal", "bandwagon", "arguing that something is right because many people accept it", ["“Everyone in town is voting yes, so you should too.”"]),
    ("fal", "false authority", "relying on someone who is not an expert on the topic", ["“A famous singer says this diet works, so it must be healthy.”"]),
    ("fal", "post hoc", "assuming that because B followed A, A caused B", ["“The team won after I wore this hat, so the hat brings luck.”"]),
    ("fal", "circular reasoning", "using the claim itself as the evidence", ["“The rule is fair because it is a fair rule.”"]),
    ("fal", "red herring", "bringing in an irrelevant issue to distract", ["“Why worry about the budget when the team just won the championship?”"]),
]
GN = {"sit": "the rhetorical situation", "app": "rhetorical appeals", "clm": "argument and claims", "evi": "types of evidence",
      "org": "organization and modes of development", "dev": "rhetorical devices", "syn": "diction, syntax and tone", "fal": "logical fallacies"}
REL = {"sit": ("app",), "app": ("sit",), "clm": ("evi",), "evi": ("clm",), "dev": ("syn",), "syn": ("dev",), "org": ("clm",)}


def rows(*gs):
    return [r for r in ROWS if r[0] in gs]


# ------------------------------------------------------------------ scenario generators
SPEAKERS = [("a city council member", "residents at a town meeting"), ("a high school principal", "parents at an evening meeting"),
            ("a hospital director", "the state legislature"), ("a student body president", "the school board"),
            ("a union leader", "factory workers"), ("a park ranger", "visitors at a national park"), ("a scientist", "readers of a newspaper"),
            ("a small-business owner", "the chamber of commerce"), ("a librarian", "the county budget committee"), ("a coach", "the team before a final game"),
            ("a farmer", "a state agriculture panel"), ("a nurse", "readers of a medical blog"), ("a fire chief", "homeowners in a dry county"),
            ("a museum curator", "donors at a fundraising dinner"), ("a bus driver", "the city transit board")]
ISSUES = [("a plan to close the public pool", "keep the pool open", "budget cuts announced last week"),
          ("a proposal to start school later", "move the start time to 8:30 a.m.", "a new study on teen sleep"),
          ("a shortage of nurses", "raise nurses’ pay", "long waits in the emergency room this winter"),
          ("a vote on a new bike lane", "build the bike lane", "a crash that injured a cyclist on Main Street"),
          ("rising wildfire risk", "clear brush around homes", "the driest summer in decades"),
          ("a plan to cut library hours", "restore the library’s weekend hours", "the closing of a nearby branch"),
          ("a proposed ban on phones in class", "adopt the phone ban", "falling test scores this year"),
          ("plans for a new highway", "reroute the highway around the wetland", "the discovery of a rare bird in the marsh"),
          ("a drop in museum visitors", "fund free admission days", "the museum’s fiftieth anniversary"),
          ("an aging water system", "replace the old lead pipes", "a report on unsafe water in a nearby town"),
          ("a decline in local farms", "create a weekly farmers’ market", "the closing of the last dairy in the county"),
          ("crowded city buses", "add more buses at rush hour", "a new office park opening downtown")]
ROLE_Q = {"exigence": "What is the exigence for the speech?", "audience": "Who is the intended audience?", "purpose": "What is the speaker’s main purpose?"}


FIT = {0: (0, 3, 1), 1: (1, 3, 6), 2: (2, 11), 3: (0, 7, 14), 4: (12, 5, 0), 5: (8, 0, 3), 6: (1, 3), 7: (5, 6, 0), 8: (13, 7), 9: (6, 0, 2),
       10: (10, 7, 0), 11: (14, 0, 7)}


def situation(R, lv):
    j = R.randrange(len(ISSUES))
    i = R.choice(FIT[j])
    sp, au = SPEAKERS[i]
    topic, goal, trig = ISSUES[j]
    o_sp = [s for k, s in enumerate(SPEAKERS) if k != i]
    o_is = [s for k, s in enumerate(ISSUES) if k != j]
    R.shuffle(o_sp)
    R.shuffle(o_is)
    lead = "After %s, %s addresses %s about %s and urges them to %s." % (trig, sp, au, topic, goal)
    k = R.randrange(4)
    if k == 0:
        return item(lead + " " + ROLE_Q["exigence"], trig[0].upper() + trig[1:], [o[2][0].upper() + o[2][1:] for o in o_is[:3]],
                    "The exigence is the event that prompts the speech: %s." % trig)
    if k == 1:
        return item(lead + " " + ROLE_Q["audience"], au[0].upper() + au[1:], [o[1][0].upper() + o[1][1:] for o in o_sp[:3]],
                    "The speaker addresses %s." % au)
    if k == 2:
        return item(lead + " " + ROLE_Q["purpose"], "To persuade the audience to %s" % goal, ["To persuade the audience to %s" % o[1] for o in o_is[:3]],
                    "The speaker’s purpose is to get the audience to %s." % goal)
    ch = ["Explaining the speaker’s own experience with %s" % topic, "A long list of technical terms with no explanation",
          "A joke unrelated to %s" % topic, "Criticism of the audience for not caring"]
    return item(lead + " Which choice would most likely build the speaker’s credibility (ethos) with this audience?", ch[0], ch[1:],
                "Ethos grows when a speaker shows relevant experience and knowledge; insulting or confusing the audience weakens it.")


CLAIMS = {
    "policy": ["The city should add more buses at rush hour.", "Schools should start no earlier than 8:30 a.m.", "Congress ought to fund repairs to rural bridges.",
               "The county must replace its lead water pipes.", "Our school should ban phones during class.", "The state should require recess for all elementary students.",
               "Museums should offer free admission one day a week.", "Every new apartment building should include bike storage.",
               "Restaurants should be required to post calorie counts.", "The park district ought to keep the pool open all summer."],
    "value": ["Public libraries are the most important buildings in a town.", "Team sports teach better lessons than individual sports.",
              "Handwritten letters are more meaningful than e-mails.", "The new stadium is an ugly addition to the skyline.",
              "Volunteering is the most rewarding way to spend a weekend.", "Reading novels is more valuable than watching films.",
              "The old courthouse is the town’s most beautiful building.", "Local farms are better neighbors than large factories."],
    "fact": ["The town’s population has fallen by a third since 1990.", "Most of the state’s rainfall arrives between November and March.",
             "The bridge on Route 9 was built in 1958.", "Average commute times in the city rose last year.",
             "The river carries more sediment after heavy storms.", "Fewer students walk to school today than in 1970.",
             "The library lends more e-books than printed books.", "Teenagers need more sleep than most adults."],
}
CLAIM_E = {"policy": "a claim of policy, because it says something should be done",
           "value": "a claim of value, because it judges something as good, bad, better or worse",
           "fact": "a claim of fact, because it states something that can be checked as true or false"}


def claim_type(R, lv):
    t = R.choice(list(CLAIMS))
    s = R.choice(CLAIMS[t])
    opts = ["A claim of policy", "A claim of value", "A claim of fact", "A counterargument"]
    ans = "A claim of %s" % t
    return item("“%s” What kind of claim is this?" % s, ans, [o for o in opts if o != ans], "This is %s." % CLAIM_E[t])


EVID = {
    "a statistic": ["Thirty-one percent of the county’s roads need repaving, according to the state report.", "Bus ridership rose 14 percent after fares were cut.",
                    "Two of every three local stores closed between 2010 and 2020.", "The average student sleeps 6.8 hours on school nights."],
    "an anecdote": ["When my grandmother’s pharmacy closed, she had to ride two buses to fill a prescription.", "Last spring my younger sister waited forty minutes for a bus that never came.",
                    "I still remember the night the river crept up our street and into our kitchen.", "My first job taught me more about patience than any class did."],
    "expert testimony": ["The state’s chief water engineer said the pipes have outlived their design life.", "A pediatric sleep researcher at the university called early start times harmful.",
                         "The fire chief warned that dry brush near homes is the greatest local risk.", "An economist who studies small towns said markets keep money in the community."],
    "an analogy": ["Skipping bridge repairs is like ignoring a cavity until the tooth breaks.", "A library is a town’s memory, much as a diary is a person’s.",
                   "Cutting the bus line is like closing every door but one in a crowded theater.", "Ignoring the levee is like driving on bald tires before a storm."],
    "a historical example": ["In 1927 the Mississippi flood showed the cost of neglected levees.", "The town’s 1938 library drive raised money from nearly every family.",
                             "When the canal opened in 1825, river towns grew almost overnight.", "During the 1930s, public works projects built many of the parks we still use."],
    "a hypothetical example": ["Imagine a student who must choose between dinner and a bus pass.", "Suppose every household planted a single tree this spring.",
                               "Picture the town in ten years if the last grocery store closes.", "Consider a family that loses power for a week in winter."],
}


def evidence_type(R, lv):
    t = R.choice(list(EVID))
    s = R.choice(EVID[t])
    w = [x for x in EVID if x != t]
    R.shuffle(w)
    cap = lambda x: x[0].upper() + x[1:]
    return item("A writer arguing about a local issue includes this sentence: “%s” What type of evidence is it?" % s, cap(t), [cap(x) for x in w[:3]],
                "It is %s." % t)


FALL = {
    "Ad hominem": ["Do not trust Ms. Ruiz’s plan for the budget; she failed algebra in high school.", "Why listen to his views on the park? He does not even live in our ward.",
                   "The senator’s energy plan is worthless because she drives an expensive car."],
    "Straw man": ["My opponent wants to fix the potholes, so apparently he wants to raise every tax in the state.", "Supporters of recess just want children to play all day and never learn.",
                  "They say we should study the dam, which means they want the town to flood."],
    "False dilemma": ["Either we build the new mall or our town will become a ghost town.", "You are either with the coach or against the whole team.",
                      "We must cut the art program or we will have to close the school."],
    "Slippery slope": ["If we let students choose one elective, soon they will design the whole curriculum.", "If the city allows one food truck downtown, every restaurant will close within a year.",
                       "Raising the fee by a dollar today will lead to a hundred-dollar fee before long."],
    "Hasty generalization": ["Two of my friends disliked the new principal, so the whole school must dislike her.", "The first bus I took was late, so the city’s buses are never on time.",
                             "One study found a benefit, so the policy will work everywhere."],
    "Bandwagon": ["Most of the town already supports the stadium, so you should too.", "Millions of people use this app, so it must be safe.",
                  "Everyone in my class is joining the protest, so it must be the right cause."],
    "Post hoc": ["Crime fell the year the new mayor took office, so the mayor reduced crime.", "I drank the new sports drink and then won my race, so the drink made me faster.",
                 "Test scores rose after the school painted the halls, so the paint raised the scores."],
    "Circular reasoning": ["The policy is effective because it works.", "We know the book is trustworthy because it says it is accurate.",
                           "She is the best candidate because no one is better than she is."],
    "Red herring": ["Why worry about the leaking roof when our team just won the championship?", "Maybe the bridge needs repair, but have you seen how high gas prices are?",
                    "Instead of the budget, let us talk about how hard the council works."],
}
FALL_D = {k: r[2] for r in ROWS if r[0] == "fal" for k in [r[1][0].upper() + r[1][1:]]}


def fallacy(R, lv):
    t = R.choice(list(FALL))
    s = R.choice(FALL[t])
    w = [x for x in FALL if x != t]
    R.shuffle(w)
    return item("“%s” Which logical fallacy does this statement commit?" % s, t, w[:3], "%s: %s." % (t, FALL_D.get(t, "")))


MODES = {
    "Cause and effect": ["explains how the closing of the mill led to job losses, then to empty storefronts, then to a smaller school",
                         "traces how a dry winter lowered the reservoir and forced water limits in summer"],
    "Comparison and contrast": ["sets two plans for the riverfront side by side and weighs their costs and benefits",
                                "examines how city schools and rural schools differ in class size and travel time"],
    "Definition": ["explains what the writer means by “a good neighbor” and what the term does not include",
                   "clarifies what counts as “affordable housing” before arguing for more of it"],
    "Narration": ["tells the story of one family’s first week after the flood, hour by hour",
                  "recounts the night the town’s last newspaper printed its final edition"],
    "Classification": ["sorts the town’s voters into three groups according to what they want from the park",
                       "divides local businesses into those that serve tourists, residents and both"],
    "Problem and solution": ["describes the danger of the crossing near the school and then proposes a crossing guard",
                             "explains why the library is overcrowded and suggests longer evening hours"],
}


def mode(R, lv):
    t = R.choice(list(MODES))
    s = R.choice(MODES[t])
    w = [x for x in MODES if x != t]
    R.shuffle(w)
    return item("A paragraph %s. Which method of development does it mainly use?" % s, t, w[:3], "It mainly uses %s." % t.lower())


TRANS = [("contrast", ["However", "Nevertheless", "On the other hand", "Still"]), ("addition", ["Moreover", "In addition", "Furthermore", "Also"]),
         ("cause and effect", ["As a result", "Therefore", "Consequently", "Thus"]), ("example", ["For example", "For instance", "Specifically", "To illustrate"]),
         ("concession", ["Admittedly", "Granted", "Of course", "To be sure"])]
PAIRS = {
    "contrast": [("The new library is beautiful.", "it is open only three days a week."), ("Many residents welcome the stadium.", "the traffic it brings worries others."),
                 ("The plan saves money in the short run.", "it will cost more within a decade."), ("The river looks clean.", "tests show high levels of runoff.")],
    "addition": [("The bike lane makes the street safer.", "it gives shops more customers on foot."), ("Later start times improve sleep.", "they raise attendance in first period."),
                 ("The market supports local farmers.", "it brings fresh food to the neighborhood."), ("Trees cool the streets in summer.", "they reduce flooding after storms.")],
    "cause and effect": [("The factory closed in March.", "hundreds of workers lost their jobs."), ("The reservoir fell to record lows.", "the city limited lawn watering."),
                         ("Bus fares were cut in half.", "ridership nearly doubled."), ("The road was repaved last fall.", "commutes are faster this year.")],
    "example": [("Small changes can save water.", "a shorter shower saves several gallons."), ("Many local landmarks need repair.", "the courthouse clock has stopped."),
                ("The town offers free programs.", "the library teaches coding on Saturdays."), ("Some crops need very little water.", "sorghum grows well in dry years.")],
}


def transition(R, lv):
    rel = R.choice(list(PAIRS))
    a, b = R.choice(PAIRS[rel])
    good = R.choice(dict(TRANS)[rel])
    bad = []
    for r, ws in TRANS:
        if r != rel and r != "concession" and not (rel == "addition" and r == "example"):
            bad.append(R.choice(ws))
    R.shuffle(bad)
    return item("Which choice completes the text with the most logical transition? %s ______, %s" % (a, b), good, bad[:3],
                "The second sentence shows %s, so “%s” fits." % ({"contrast": "a contrast", "addition": "an additional point", "cause and effect": "a result",
                                                                    "example": "an example"}[rel], good))


# ------------------------------------------------------------------ public-domain excerpts
# (excerpt, source, purpose / main idea, device, appeal)
EXC = [
    ("“Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal.”",
     "Abraham Lincoln, Gettysburg Address (1863)", "to honor the fallen by recalling the nation’s founding ideal of equality", "allusion", "pathos"),
    ("“With malice toward none, with charity for all, with firmness in the right as God gives us to see the right, let us strive on to finish the work we are in.”",
     "Abraham Lincoln, Second Inaugural Address (1865)", "to call for reconciliation and healing after the war", "parallelism", "pathos"),
    ("“A house divided against itself cannot stand.”", "Abraham Lincoln, House Divided speech (1858)", "to warn that the nation cannot remain half slave and half free", "metaphor", "logos"),
    ("“The only thing we have to fear is fear itself.”", "Franklin D. Roosevelt, First Inaugural Address (1933)", "to calm a frightened nation during the Depression", "antithesis", "pathos"),
    ("“Ask not what your country can do for you—ask what you can do for your country.”", "John F. Kennedy, Inaugural Address (1961)", "to call citizens to public service", "chiasmus", "pathos"),
    ("“Let every nation know, whether it wishes us well or ill, that we shall pay any price, bear any burden, meet any hardship, support any friend, oppose any foe.”",
     "John F. Kennedy, Inaugural Address (1961)", "to show the nation’s resolve to defend liberty abroad", "asyndeton", "pathos"),
    ("“We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights.”",
     "Declaration of Independence (1776)", "to state the principles that justify independence", "parallelism", "logos"),
    ("“I know not what course others may take; but as for me, give me liberty or give me death!”", "Patrick Henry, speech to the Virginia Convention (1775)",
     "to urge the colony to arm against Britain", "antithesis", "pathos"),
    ("“These are the times that try men’s souls. The summer soldier and the sunshine patriot will, in this crisis, shrink from the service of their country.”",
     "Thomas Paine, The American Crisis (1776)", "to shame waverers and rally support for the Revolution", "metaphor", "pathos"),
    ("“What, to the American slave, is your 4th of July? I answer: a day that reveals to him, more than all other days in the year, the gross injustice and cruelty to which he is the constant victim.”",
     "Frederick Douglass, What to the Slave Is the Fourth of July? (1852)", "to expose the hypocrisy of celebrating liberty while allowing slavery", "rhetorical question", "pathos"),
    ("“That government is best which governs least.”", "Henry David Thoreau, Civil Disobedience (1849)", "to argue for limited government and individual conscience", "aphorism", "logos"),
    ("“Trust thyself: every heart vibrates to that iron string.”", "Ralph Waldo Emerson, Self-Reliance (1841)", "to urge readers to trust their own judgment", "metaphor", "pathos"),
    ("“A foolish consistency is the hobgoblin of little minds.”", "Ralph Waldo Emerson, Self-Reliance (1841)", "to argue that people may change their views as they learn", "metaphor", "logos"),
    ("“It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness.”", "Charles Dickens, A Tale of Two Cities (1859)",
     "to show an age full of contradictions", "antithesis", "pathos"),
    ("“I have been told by a very knowing American of my acquaintance in London, that a young healthy child well nursed is, at a year old, a most delicious nourishing and wholesome food.”",
     "Jonathan Swift, A Modest Proposal (1729)", "to attack the cruel treatment of the Irish poor through satire", "verbal irony", "pathos"),
    ("“Observe good faith and justice toward all nations. Cultivate peace and harmony with all.”", "George Washington, Farewell Address (1796)",
     "to advise the young nation to avoid foreign entanglements", "parallelism", "ethos"),
    ("“Government of the people, by the people, for the people, shall not perish from the earth.”", "Abraham Lincoln, Gettysburg Address (1863)",
     "to commit the nation to preserving democracy", "tricolon", "pathos"),
    ("“It was we, the people; not we, the white male citizens; nor yet we, the male citizens; but we, the whole people, who formed the Union.”",
     "Susan B. Anthony, speech on women’s right to vote (1873)", "to argue that the Constitution includes women as citizens", "anaphora", "logos"),
    ("“If the first woman God ever made was strong enough to turn the world upside down all alone, these women together ought to be able to turn it back.”",
     "Sojourner Truth, Ain’t I a Woman? (1851)", "to argue that women deserve equal rights", "allusion", "logos"),
    ("“We hold these truths to be self-evident: that all men and women are created equal.”", "Declaration of Sentiments, Seneca Falls (1848)",
     "to claim equal rights for women by echoing the nation’s founding document", "allusion", "logos"),
    ("“Mr. Gorbachev, tear down this wall!”", "Ronald Reagan, speech at the Brandenburg Gate (1987)", "to challenge the Soviet leader to allow freedom in Eastern Europe", "apostrophe", "pathos"),
    ("“We choose to go to the moon in this decade and do the other things, not because they are easy, but because they are hard.”", "John F. Kennedy, Rice University speech (1962)",
     "to rally public support for the space program", "antithesis", "pathos"),
    ("“Yesterday, December 7, 1941—a date which will live in infamy—the United States of America was suddenly and deliberately attacked.”",
     "Franklin D. Roosevelt, Day of Infamy speech (1941)", "to ask Congress to declare war on Japan", "diction", "pathos"),
    ("“Society everywhere is in conspiracy against the manhood of every one of its members.”", "Ralph Waldo Emerson, Self-Reliance (1841)",
     "to argue that social pressure discourages independent thought", "personification", "logos"),
    ("“I went to the woods because I wished to live deliberately, to front only the essential facts of life.”", "Henry David Thoreau, Walden (1854)",
     "to explain why he chose a simple life in nature", "diction", "logos"),
    ("“Strength of mind must be acquired by exercise, not by sitting still.”", "Mary Wollstonecraft, A Vindication of the Rights of Woman (1792)",
     "to argue that women need real education", "antithesis", "logos"),
]
DEV_ALL = ["allusion", "parallelism", "metaphor", "antithesis", "chiasmus", "asyndeton", "rhetorical question", "aphorism", "verbal irony",
           "tricolon", "anaphora", "apostrophe", "diction", "personification", "hyperbole", "understatement"]


def excerpt(R, lv):
    i = R.randrange(len(EXC))
    ex, src, purp, dev, app = EXC[i]
    oth = [e for j, e in enumerate(EXC) if j != i]
    R.shuffle(oth)
    k = R.randrange(4)
    if k == 0:
        ps = []
        for o in oth:
            if o[2] not in ps:
                ps.append(o[2])
        return item("In this excerpt from %s, what is the speaker’s main purpose? %s" % (src, ex), "To " + purp[3:], ["To " + p[3:] for p in ps[:3]],
                    "In context, the speaker’s aim is %s." % purp)
    if k == 1:
        w = [d for d in DEV_ALL if d != dev]
        R.shuffle(w)
        return item("Which rhetorical device is most prominent in this excerpt? %s" % ex, dev, w[:3], "The excerpt from %s relies on %s." % (src, dev))
    if k == 2:
        w = [a for a in ("ethos", "pathos", "logos", "kairos") if a != app]
        return item("Which appeal does this excerpt mainly use? %s" % ex, app, w, "The excerpt from %s mainly uses %s." % (src, app))
    srcs = []
    for o in oth:
        if o[1] != src and o[1] not in srcs:
            srcs.append(o[1])
    return item("Which work is this excerpt from? %s" % ex, src, srcs[:3], "The words come from %s; its purpose is %s." % (src, purp))


TERMS = {"lang_sit": P.term_maker(0, rows("sit", "app"), lambda g: GN[g], REL), "lang_clm": P.term_maker(0, rows("clm", "evi"), lambda g: GN[g], REL),
         "lang_org": P.term_maker(0, rows("org", "fal"), lambda g: GN[g], REL), "lang_dev": P.term_maker(0, rows("dev", "syn"), lambda g: GN[g], REL),
         "lang_all": P.term_maker(0, ROWS, lambda g: GN[g], REL)}
MAKERS = dict(TERMS, lang_situation=situation, lang_claimtype=claim_type, lang_evidence=evidence_type, lang_fallacy=fallacy,
              lang_mode=mode, lang_transition=transition, lang_excerpt=excerpt)


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "l1": (body(["Every text answers a <b>rhetorical situation</b>: a speaker with a <b>purpose</b> responds to an <b>exigence</b> for a particular <b>audience</b> in a <b>context</b>.",
                 "Speakers build <b>ethos</b> (credibility), stir <b>pathos</b> (emotion) and offer <b>logos</b> (reasons and evidence), and they choose the right moment (<b>kairos</b>).",
                 "When you read, ask: who is speaking, to whom, why now, and what do they want the audience to do or believe?"],
                [("After a flood, a mayor urges residents to approve a levee bond. What is the exigence?", ["The event that prompts the speech", "The flood"], "The recent flood")],
                ["Confusing the audience (who is addressed) with the subject (what the text is about).", "Treating any emotional word as pathos; ask what effect it has on the audience.",
                 "Naming the topic when the question asks for the purpose (what the writer wants)."]),
           _f(("What is the rhetorical situation?", "The circumstances of a text: the speaker, audience, purpose, exigence, context and message, which together shape the writer’s choices."),
              ("How is exigence different from purpose?", "Exigence is what prompts the text (a problem or event); purpose is what the writer hopes the text will achieve."))),
    "l2": (body(["A <b>claim</b> is an arguable position. Claims can be about facts, values or policies. The <b>thesis</b> is the claim that controls the whole argument.",
                 "Writers support claims with <b>evidence</b> — statistics, anecdotes, expert testimony, examples and analogies — and explain it with <b>commentary</b>.",
                 "Strong arguments acknowledge a <b>counterargument</b>, may make a <b>concession</b> and then offer a <b>rebuttal</b>. Qualifiers (most, often) make claims more defensible."],
                [("“The state should require recess for every elementary student.” What kind of claim?", ["It says something should be done"], "A claim of policy")],
                ["Choosing evidence that is related to the topic but does not support the specific claim.", "Mistaking a concession (granting a point) for a change of position.",
                 "Summarizing evidence instead of explaining how it supports the claim."]),
           _f(("What makes evidence relevant?", "It supports the specific claim being made, not just the general topic, and the writer explains the connection."),
              ("Why include a counterargument?", "Addressing opposing views shows fairness, builds ethos and lets the writer show why the claim still holds."))),
    "l3": (body(["The <b>line of reasoning</b> is the logical order of claims and evidence that leads to the thesis.",
                 "Writers develop ideas by <b>cause and effect</b>, <b>comparison</b>, <b>definition</b>, <b>narration</b>, <b>classification</b> or <b>problem and solution</b>; transitions signal each move.",
                 "Watch for <b>fallacies</b> — flaws in reasoning such as ad hominem, straw man, false dilemma, slippery slope and post hoc — which weaken an argument."],
                [("“Crime fell the year the new mayor took office, so the mayor reduced crime.” Which fallacy?", ["One event followed another", "Assumed to be the cause"], "Post hoc")],
                ["Choosing a transition by its sound rather than by the relationship between the two ideas.", "Calling any personal criticism ad hominem; it is a fallacy only when it replaces the argument.",
                 "Mixing up inductive (specific → general) and deductive (general → specific) reasoning."]),
           _f(("How do I choose the right transition?", "Decide how the second idea relates to the first — contrast, addition, cause, example or concession — and pick the word that names that relationship."),
              ("What is a straw man?", "Distorting an opponent’s view into a weaker or more extreme version so it is easier to attack."))),
    "l4": (body(["<b>Style</b> is the sum of a writer’s choices of <b>diction</b> (words) and <b>syntax</b> (sentence structure). These choices create <b>tone</b>.",
                 "Devices of repetition and balance — <b>anaphora</b>, <b>parallelism</b>, <b>antithesis</b>, <b>chiasmus</b> — make ideas memorable; <b>asyndeton</b> and <b>polysyndeton</b> change the pace.",
                 "Always connect a device to its <b>effect</b> on the audience and to the writer’s purpose."],
                [("“Ask not what your country can do for you—ask what you can do for your country.” Device?", ["The words repeat in reverse order"], "Chiasmus")],
                ["Naming a device without explaining how it supports the purpose.", "Confusing anaphora (repetition at the start) with epistrophe (repetition at the end).",
                 "Describing tone with vague words such as “good” or “bad” instead of precise ones such as “wry” or “urgent.”"]),
           _f(("What is the difference between diction and syntax?", "Diction is word choice; syntax is how words and sentences are arranged, including length, order and punctuation."),
              ("How do I describe tone?", "Use precise adjectives for the writer’s attitude — for example, admiring, skeptical, indignant or nostalgic — and point to the words that create it."))),
    "l5": (body(["The exam asks how a writer could <b>revise</b> a draft: which sentence best supports a claim, which transition fits, or whether to add or delete a sentence.",
                 "Choose revisions that keep the <b>line of reasoning</b> clear, fit the <b>audience</b> and purpose, and follow the conventions of Standard English.",
                 "Prefer concise, precise wording. Punctuation should mark sentence boundaries: a semicolon joins two complete sentences; a colon introduces an explanation or list."],
                [("Should the writer add a sentence about the history of the town to a paragraph about bus fares?", ["It does not support the paragraph’s claim"], "No, it is off-topic")],
                ["Keeping a sentence because it is interesting even though it is irrelevant to the paragraph’s claim.", "Joining two complete sentences with only a comma.",
                 "Choosing the longest answer because it sounds formal."]),
           _f(("How do I decide whether to add a sentence?", "Add it only if it supports the paragraph’s specific claim or clarifies the line of reasoning; otherwise it distracts."),
              ("When do I use a semicolon?", "Between two closely related complete sentences, or between items in a list that already contain commas."))),
}
