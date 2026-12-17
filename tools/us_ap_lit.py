# -*- coding: utf-8 -*-
"""Makers for AP English Literature and Composition (us_ap.py): literary terms (us_ap_psych.term_maker),
meter and rhyme-scheme questions on public-domain poems, and public-domain excerpts with questions on
devices, speaker, tone and source."""
from us_ap_own import item, body
import us_ap_psych as P

ROWS = [
    ("char", "protagonist", "the central character whose goals drive the plot", ["The young orphan whose search for her father carries the whole novel."]),
    ("char", "antagonist", "the character or force that opposes the protagonist", ["The jealous cousin who keeps sabotaging the heroine’s plans."]),
    ("char", "foil", "a character whose contrasting traits highlight another character’s", ["A reckless brother whose rashness makes the cautious hero seem wiser."]),
    ("char", "round character", "a complex character with many, sometimes conflicting, traits", ["A soldier who is brave yet cruel, loyal yet secretly doubtful."]),
    ("char", "flat character", "a simple character with one or two traits", ["A shopkeeper who appears only to be grumpy in two short scenes."]),
    ("char", "dynamic character", "a character who changes in an important way", ["A selfish heir who learns generosity after losing his fortune."]),
    ("char", "static character", "a character who stays essentially the same", ["A loyal servant who is just as faithful in the last chapter as the first."]),
    ("char", "direct characterization", "the narrator telling readers what a character is like", ["“Mrs. Hale was a stern and impatient woman.”"]),
    ("char", "indirect characterization", "revealing a character through actions, speech and thoughts", ["She counted every coin twice before handing it to the waiter."]),
    ("char", "motivation", "the reasons behind a character’s actions", ["He lies to the court because he fears losing his family’s farm."]),
    ("char", "archetype", "a character type or pattern that recurs across many stories", ["The wise old mentor who guides a young hero on a quest."]),
    ("set", "setting", "the time, place and social world in which a story happens", ["A fishing village on a stormy coast in the winter of 1890."]),
    ("set", "atmosphere", "the mood or feeling that a setting creates", ["Fog, creaking floorboards and a single candle make the house feel menacing."]),
    ("set", "pathetic fallacy", "giving human feelings to nature to reflect a character’s mood", ["The sky wept as the family buried their father."]),
    ("plot", "exposition", "the opening that introduces characters, setting and situation", ["The first chapter introduces the family and their failing farm."]),
    ("plot", "rising action", "the events that build tension toward the climax", ["Each new debt pushes the family closer to losing the farm."]),
    ("plot", "climax", "the turning point of greatest tension", ["The night the brothers finally confront the banker."]),
    ("plot", "resolution", "the ending that settles the main conflict", ["The farm is sold, and the family moves to the city together."]),
    ("plot", "internal conflict", "a struggle within a character’s mind", ["She cannot decide between duty to her father and her own dreams."]),
    ("plot", "external conflict", "a struggle between a character and an outside force", ["A sailor battles a storm that threatens to sink his boat."]),
    ("plot", "foreshadowing", "hints of events that will happen later", ["Early on, a character notices the frayed rope that later snaps."]),
    ("plot", "flashback", "a scene that interrupts the story to show earlier events", ["In the middle of the trial, the novel returns to the night of the fire."]),
    ("plot", "in medias res", "beginning a story in the middle of the action", ["The novel opens as the ship is already sinking."]),
    ("plot", "frame narrative", "a story told within another story", ["A traveler at an inn listens as an old sailor tells his tale."]),
    ("narr", "first-person point of view", "narration by a character using “I”", ["“I never meant to stay in that town longer than a week.”"]),
    ("narr", "third-person limited point of view", "an outside narrator who follows one character’s thoughts", ["The narrator reveals only what Elena thinks and notices."]),
    ("narr", "third-person omniscient point of view", "an outside narrator who knows every character’s thoughts", ["The narrator moves from the mother’s fears to the son’s secret plans."]),
    ("narr", "second-person point of view", "narration that addresses the reader as “you”", ["“You open the door and smell smoke.”"]),
    ("narr", "unreliable narrator", "a narrator whose account cannot be fully trusted", ["A narrator insists he is calm while describing his frantic, violent acts."]),
    ("narr", "stream of consciousness", "narration that follows a character’s flowing, unordered thoughts", ["Thoughts drift from the flowers to a childhood summer to a half-remembered song."]),
    ("narr", "free indirect discourse", "third-person narration that takes on a character’s own voice and thoughts", ["Clara looked at the rain. How could he forget, today of all days?"]),
    ("narr", "narrative distance", "how close the narrator stands to a character’s inner life", ["A cool, detached narrator reports a death without describing anyone’s feelings."]),
    ("fig", "metaphor", "an implied comparison between unlike things", ["“Hope is the thing with feathers.”"]),
    ("fig", "simile", "a comparison using like or as", ["“I wandered lonely as a cloud.”"]),
    ("fig", "personification", "giving human qualities to something nonhuman", ["“Because I could not stop for Death – / He kindly stopped for me.”"]),
    ("fig", "symbol", "an object, person or event that stands for a larger idea", ["A road that splits in two stands for a life-changing choice."]),
    ("fig", "imagery", "language that appeals to the senses", ["“The cold, wet grass soaked through her thin shoes.”"]),
    ("fig", "conceit", "an elaborate, surprising extended comparison", ["Comparing two parted lovers to the legs of a drawing compass."]),
    ("fig", "extended metaphor", "a comparison developed over several lines or a whole work", ["“All the world’s a stage” developed through the seven ages of a man’s life."]),
    ("fig", "apostrophe", "addressing someone absent or something nonhuman as if it could reply", ["“Death, be not proud.”"]),
    ("fig", "synecdoche", "using a part to stand for the whole", ["“All hands on deck,” meaning all sailors."]),
    ("fig", "metonymy", "naming something by a closely associated thing", ["“The crown” used to mean the monarch."]),
    ("fig", "oxymoron", "two contradictory words placed together", ["“Parting is such sweet sorrow.”"]),
    ("fig", "paradox", "a statement that seems contradictory but reveals a truth", ["“The child is father of the man.”"]),
    ("fig", "allusion", "a reference to a well-known person, place, event or text", ["Calling a tempting offer “an apple from the serpent.”"]),
    ("snd", "alliteration", "repetition of initial consonant sounds", ["“Season of mists and mellow fruitfulness.”"]),
    ("snd", "assonance", "repetition of vowel sounds in nearby words", ["“Hear the mellow wedding bells.”"]),
    ("snd", "consonance", "repetition of consonant sounds within or at the ends of words", ["“Pitter-patter of the rain on the shutter.”"]),
    ("snd", "onomatopoeia", "a word that imitates a sound", ["“The bees buzzed and the door creaked.”"]),
    ("snd", "internal rhyme", "a rhyme within a single line", ["“Once upon a midnight dreary, while I pondered, weak and weary.”"]),
    ("snd", "slant rhyme", "a near rhyme with similar but not identical sounds", ["Pairing “soul” with “all.”"]),
    ("snd", "enjambment", "a sentence running past the end of a line without a pause", ["“I think that I shall never see / A poem lovely as a tree.”"]),
    ("snd", "caesura", "a strong pause within a line of poetry", ["“To err is human; to forgive, divine.”"]),
    ("snd", "refrain", "a line or phrase repeated at intervals in a poem", ["“And miles to go before I sleep” repeated at the end of a poem."]),
    ("frm", "Shakespearean sonnet", "fourteen lines in three quatrains and a couplet, rhymed ABAB CDCD EFEF GG", ["“Shall I compare thee to a summer’s day?”"]),
    ("frm", "Petrarchan sonnet", "fourteen lines divided into an octave and a sestet, with a turn between them", ["Milton’s “When I consider how my light is spent.”"]),
    ("frm", "villanelle", "nineteen lines with two refrains and only two rhymes", ["A poem of five tercets and a quatrain that keeps repeating two key lines."]),
    ("frm", "ode", "a formal poem of praise addressed to a person or thing", ["Keats’s poem addressed to a nightingale."]),
    ("frm", "elegy", "a poem that mourns someone who has died", ["Gray’s poem written in a country churchyard."]),
    ("frm", "ballad", "a narrative poem in short stanzas, often with a refrain", ["The Rime of the Ancient Mariner."]),
    ("frm", "free verse", "poetry without regular meter or rhyme", ["Whitman’s long, rolling lines in Leaves of Grass."]),
    ("frm", "blank verse", "unrhymed iambic pentameter", ["Most of the dialogue in Shakespeare’s plays."]),
    ("frm", "heroic couplet", "a pair of rhymed lines in iambic pentameter", ["“True wit is nature to advantage dressed, / What oft was thought, but ne’er so well expressed.”"]),
    ("frm", "dramatic monologue", "a poem spoken by one character to a silent listener, revealing the speaker", ["Browning’s “My Last Duchess.”"]),
    ("frm", "haiku", "a short Japanese form often of three lines with 5, 7 and 5 syllables", ["A three-line poem on a frog leaping into an old pond."]),
    ("drm", "soliloquy", "a speech in which a character alone on stage reveals thoughts", ["Hamlet’s “To be, or not to be” speech."]),
    ("drm", "aside", "a brief remark to the audience that other characters do not hear", ["A villain whispers his true plan to the audience during a party."]),
    ("drm", "tragic hero", "a noble character brought down by a flaw or error", ["Macbeth, a brave general ruined by his ambition."]),
    ("drm", "hamartia", "the tragic flaw or error that leads to a hero’s downfall", ["Othello’s jealousy."]),
    ("drm", "catharsis", "the emotional release an audience feels at the end of a tragedy", ["Viewers leave the theater drained but relieved after the hero’s death."]),
    ("drm", "dramatic irony", "when the audience knows something a character does not", ["The audience knows Juliet is only drugged, but Romeo believes she is dead."]),
    ("drm", "situational irony", "an outcome opposite to what was expected", ["A fire station burns down."]),
    ("drm", "comic relief", "a humorous scene that eases tension in a serious work", ["The porter’s drunken joking right after the murder in Macbeth."]),
    ("drm", "stage directions", "the playwright’s notes on action, setting and delivery", ["[She crosses to the window, trembling.]"]),
]
GN = {"char": "characterization", "set": "setting", "plot": "plot and structure", "narr": "narration and point of view", "fig": "figurative language",
      "snd": "sound devices", "frm": "poetic forms", "drm": "drama and irony"}
REL = {"plot": ("drm",), "drm": ("plot",), "fig": ("snd",), "snd": ("fig", "frm"), "frm": ("snd",), "char": ("narr",), "narr": ("char",), "set": ("fig",)}


def rows(*gs):
    return [r for r in ROWS if r[0] in gs]


# meter: (line, source, meter, foot, feet)
METER = [
    ("Shall I compare thee to a summer’s day?", "William Shakespeare, Sonnet 18", "iambic pentameter"),
    ("That time of year thou mayst in me behold", "William Shakespeare, Sonnet 73", "iambic pentameter"),
    ("Let me not to the marriage of true minds", "William Shakespeare, Sonnet 116", "iambic pentameter"),
    ("When I consider how my light is spent", "John Milton, “When I consider how my light is spent”", "iambic pentameter"),
    ("But soft, what light through yonder window breaks?", "William Shakespeare, Romeo and Juliet", "iambic pentameter"),
    ("The curfew tolls the knell of parting day", "Thomas Gray, Elegy Written in a Country Churchyard", "iambic pentameter"),
    ("Whose woods these are I think I know.", "Robert Frost, Stopping by Woods on a Snowy Evening", "iambic tetrameter"),
    ("I wandered lonely as a cloud", "William Wordsworth, “I Wandered Lonely as a Cloud”", "iambic tetrameter"),
    ("Had we but world enough and time", "Andrew Marvell, To His Coy Mistress", "iambic tetrameter"),
    ("Because I could not stop for Death", "Emily Dickinson, “Because I could not stop for Death”", "iambic tetrameter"),
    ("He kindly stopped for me", "Emily Dickinson, “Because I could not stop for Death”", "iambic trimeter"),
    ("Tyger Tyger, burning bright", "William Blake, The Tyger", "trochaic tetrameter"),
    ("Double, double toil and trouble", "William Shakespeare, Macbeth", "trochaic tetrameter"),
    ("By the shores of Gitche Gumee", "Henry Wadsworth Longfellow, The Song of Hiawatha", "trochaic tetrameter"),
    ("Once upon a midnight dreary, while I pondered, weak and weary", "Edgar Allan Poe, The Raven", "trochaic octameter"),
    ("The Assyrian came down like the wolf on the fold", "Lord Byron, The Destruction of Sennacherib", "anapestic tetrameter"),
    ("’Twas the night before Christmas, when all through the house", "Clement Clarke Moore, A Visit from St. Nicholas", "anapestic tetrameter"),
    ("This is the forest primeval. The murmuring pines and the hemlocks", "Henry Wadsworth Longfellow, Evangeline", "dactylic hexameter"),
    ("Half a league, half a league", "Alfred, Lord Tennyson, The Charge of the Light Brigade", "dactylic dimeter"),
    ("I celebrate myself, and sing myself", "Walt Whitman, Song of Myself", "free verse"),
]
FOOT = {"iambic": "iamb (unstressed–stressed)", "trochaic": "trochee (stressed–unstressed)", "anapestic": "anapest (unstressed–unstressed–stressed)",
        "dactylic": "dactyl (stressed–unstressed–unstressed)"}
NFEET = {"dimeter": 2, "trimeter": 3, "tetrameter": 4, "pentameter": 5, "hexameter": 6, "octameter": 8}
ALL_M = sorted({m for _, _, m in METER} | {"iambic hexameter", "trochaic pentameter", "anapestic trimeter", "spondaic dimeter"})


def meter(R, lv):
    ln, src, m = R.choice(METER)
    k = R.randrange(3)
    if m == "free verse" or k == 0:
        w = [x for x in ALL_M if x != m and x.split()[0] != m.split()[0]] + [x for x in ALL_M if x != m and x.split()[0] == m.split()[0]]
        R.shuffle(w)
        w = sorted(w[:6], key=lambda x: x.split()[0] == m.split()[0], reverse=True)[:3]
        return item("What is the meter of this line from %s? “%s”" % (src, ln), m, w, "The line is in %s." % m)
    ft, n = m.split()
    if k == 1:
        return item("Which metrical foot is the basic unit of this line from %s? “%s”" % (src, ln), FOOT[ft], [v for x, v in FOOT.items() if x != ft],
                    "The line is %s, built on the %s." % (m, FOOT[ft]))
    c = NFEET[n]
    return item("How many metrical feet are in this line from %s? “%s”" % (src, ln), "%d (%s)" % (c, n),
                ["%d (%s)" % (v, x) for x, v in sorted(NFEET.items(), key=lambda t: abs(t[1] - c)) if v != c][:3], "The line is %s: %d feet." % (m, c))


# rhyme schemes: (lines, source, scheme)
RHYME = [
    (["Shall I compare thee to a summer’s day?", "Thou art more lovely and more temperate:", "Rough winds do shake the darling buds of May,", "And summer’s lease hath all too short a date;"],
     "William Shakespeare, Sonnet 18", "ABAB"),
    (["Whose woods these are I think I know.", "His house is in the village though;", "He will not see me stopping here", "To watch his woods fill up with snow."],
     "Robert Frost, Stopping by Woods on a Snowy Evening", "AABA"),
    (["I wandered lonely as a cloud", "That floats on high o’er vales and hills,", "When all at once I saw a crowd,", "A host, of golden daffodils;",
      "Beside the lake, beneath the trees,", "Fluttering and dancing in the breeze."], "William Wordsworth, “I Wandered Lonely as a Cloud”", "ABABCC"),
    (["Because I could not stop for Death –", "He kindly stopped for me –", "The Carriage held but just Ourselves –", "And Immortality."],
     "Emily Dickinson, “Because I could not stop for Death”", "ABCB"),
    (["Water, water, every where,", "And all the boards did shrink;", "Water, water, every where,", "Nor any drop to drink."],
     "Samuel Taylor Coleridge, The Rime of the Ancient Mariner", "ABAB"),
    (["Nature’s first green is gold,", "Her hardest hue to hold.", "Her early leaf’s a flower;", "But only so an hour."], "Robert Frost, Nothing Gold Can Stay", "AABB"),
    (["Gather ye rosebuds while ye may,", "Old Time is still a-flying;", "And this same flower that smiles today", "Tomorrow will be dying."],
     "Robert Herrick, To the Virgins, to Make Much of Time", "ABAB"),
    (["So long as men can breathe or eyes can see,", "So long lives this, and this gives life to thee."], "William Shakespeare, Sonnet 18", "AA"),
    (["Tyger Tyger, burning bright,", "In the forests of the night;", "What immortal hand or eye,", "Could frame thy fearful symmetry?"], "William Blake, The Tyger", "AABB"),
    (["Two roads diverged in a yellow wood,", "And sorry I could not travel both", "And be one traveler, long I stood", "And looked down one as far as I could",
      "To where it bent in the undergrowth;"], "Robert Frost, The Road Not Taken", "ABAAB"),
]
SCH = ["ABAB", "AABB", "ABBA", "AABA", "ABCB", "ABABCC", "ABAAB", "AA", "ABCA", "AAAA", "ABBAB"]


def rhyme(R, lv):
    ls, src, s = R.choice(RHYME)
    w = [x for x in SCH if x != s and len(x) == len(s)] or [x for x in SCH if x != s]
    if len(w) < 3:
        w += [x for x in SCH if x != s and x not in w]
    R.shuffle(w)
    return item("What is the rhyme scheme of these lines from %s?<br>%s" % (src, "<br>".join(ls)), s, w[:3],
                "Label each new end sound with a new letter: the scheme is %s." % s)


# excerpts: (text, source, device, speaker / meaning, tone)
EXC = [
    ("“Hope” is the thing with feathers – / That perches in the soul –", "Emily Dickinson, “Hope” is the thing with feathers", "extended metaphor", "hope is a small, persistent bird that lives within us", "gentle and reassuring"),
    ("Because I could not stop for Death – / He kindly stopped for me –", "Emily Dickinson, “Because I could not stop for Death”", "personification", "death is a courteous companion rather than a terror", "calm and composed"),
    ("Death, be not proud, though some have called thee / Mighty and dreadful, for thou art not so;", "John Donne, Holy Sonnet 10", "apostrophe", "death has no real power over the faithful", "defiant"),
    ("Two roads diverged in a yellow wood, / And sorry I could not travel both", "Robert Frost, The Road Not Taken", "symbol", "life forces choices that close off other paths", "reflective"),
    ("My mistress’ eyes are nothing like the sun; / Coral is far more red than her lips’ red;", "William Shakespeare, Sonnet 130", "parody of conventional comparisons", "real love does not need exaggerated praise", "playful"),
    ("“My name is Ozymandias, King of Kings; / Look on my Works, ye Mighty, and despair!” / Nothing beside remains.", "Percy Bysshe Shelley, Ozymandias", "situational irony", "human power and pride do not last", "ironic"),
    ("The woods are lovely, dark and deep, / But I have promises to keep,", "Robert Frost, Stopping by Woods on a Snowy Evening", "symbol", "duty pulls the speaker away from a tempting rest", "quiet and wistful"),
    ("I wandered lonely as a cloud / That floats on high o’er vales and hills,", "William Wordsworth, “I Wandered Lonely as a Cloud”", "simile", "memory of nature can comfort a lonely mind", "joyful"),
    ("O Captain! my Captain! our fearful trip is done, / The ship has weather’d every rack, the prize we sought is won,", "Walt Whitman, O Captain! My Captain!", "extended metaphor", "mourning Lincoln as the captain of the ship of state", "grieving"),
    ("All the world’s a stage, / And all the men and women merely players;", "William Shakespeare, As You Like It", "extended metaphor", "life is a performance with set roles", "worldly and detached"),
    ("It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.", "Jane Austen, Pride and Prejudice", "verbal irony", "society assumes rich men must marry", "ironic"),
    ("Call me Ishmael.", "Herman Melville, Moby-Dick", "first-person narration", "a narrator introduces himself directly to the reader", "casual and direct"),
    ("Happy families are all alike; every unhappy family is unhappy in its own way.", "Leo Tolstoy, Anna Karenina (translated by Constance Garnett)", "antithesis", "unhappiness has many causes", "aphoristic"),
    ("Once upon a midnight dreary, while I pondered, weak and weary,", "Edgar Allan Poe, The Raven", "internal rhyme", "a tired, grieving speaker sits alone at night", "gloomy"),
    ("The fog comes / on little cat feet.", "Carl Sandburg, Fog", "metaphor", "fog moves silently and softly like a cat", "quiet"),
    ("So we beat on, boats against the current, borne back ceaselessly into the past.", "F. Scott Fitzgerald, The Great Gatsby", "metaphor", "people strive forward but are pulled back by the past", "melancholy"),
    ("Out, out, brief candle! / Life’s but a walking shadow,", "William Shakespeare, Macbeth", "metaphor", "life is short and empty of meaning", "despairing"),
    ("To be, or not to be: that is the question:", "William Shakespeare, Hamlet", "soliloquy", "a character debates whether life is worth enduring", "anguished"),
    ("Season of mists and mellow fruitfulness, / Close bosom-friend of the maturing sun;", "John Keats, To Autumn", "personification", "autumn is a generous companion of the sun", "rich and admiring"),
    ("Tyger Tyger, burning bright, / In the forests of the night;", "William Blake, The Tyger", "apostrophe", "the speaker questions what creator could make such a fierce beast", "awed"),
    ("I have measured out my life with coffee spoons;", "T. S. Eliot, The Love Song of J. Alfred Prufrock", "metaphor", "a timid speaker’s life has been small and routine", "weary"),
    ("April is the cruellest month, breeding / Lilacs out of the dead land,", "T. S. Eliot, The Waste Land", "paradox", "spring’s renewal is painful for a broken world", "bleak"),
    ("The child is father of the Man;", "William Wordsworth, “My Heart Leaps Up”", "paradox", "childhood experiences shape the adult", "earnest"),
    ("Water, water, every where, / Nor any drop to drink.", "Samuel Taylor Coleridge, The Rime of the Ancient Mariner", "situational irony", "sailors die of thirst surrounded by the sea", "desperate"),
    ("And miles to go before I sleep, / And miles to go before I sleep.", "Robert Frost, Stopping by Woods on a Snowy Evening", "repetition", "the speaker’s journey and life’s duties are not yet done", "solemn"),
    ("Parting is such sweet sorrow", "William Shakespeare, Romeo and Juliet", "oxymoron", "saying goodbye to a beloved is both painful and pleasant", "tender"),
    ("Knowing that Mrs. Mallard was afflicted with a heart trouble, great care was taken to break to her as gently as possible the news of her husband’s death.",
     "Kate Chopin, The Story of an Hour", "exposition", "the story opens by explaining the heroine’s weak heart", "restrained"),
]
DEV = ["extended metaphor", "personification", "apostrophe", "symbol", "situational irony", "simile", "verbal irony", "first-person narration", "antithesis",
       "internal rhyme", "metaphor", "soliloquy", "paradox", "repetition", "oxymoron", "exposition", "foreshadowing", "alliteration", "hyperbole", "enjambment"]


def excerpt(R, lv):
    i = R.randrange(len(EXC))
    tx, src, dev, mean, tone = EXC[i]
    oth = [e for j, e in enumerate(EXC) if j != i]
    R.shuffle(oth)
    k = R.randrange(4)
    if k == 0:
        w = [d for d in DEV if d != dev and not (dev in ("metaphor", "extended metaphor") and d in ("metaphor", "extended metaphor"))
             and not (dev == "situational irony" and d == "verbal irony")]
        R.shuffle(w)
        return item("Which literary device is most important in this passage from %s? %s" % (src, tx), dev, w[:3], "The passage relies on %s." % dev)
    if k == 1:
        ms = []
        for o in oth:
            if o[3] not in ms:
                ms.append(o[3])
        return item("Which interpretation best fits this passage from %s? %s" % (src, tx), mean[0].upper() + mean[1:], [m[0].upper() + m[1:] for m in ms[:3]],
                    "In context, the lines suggest that %s." % mean)
    if k == 2:
        ts = []
        for o in oth:
            if o[4] not in ts and o[4] != tone:
                ts.append(o[4])
        return item("Which word best describes the tone of this passage from %s? %s" % (src, tx), tone, ts[:3], "The tone is %s: %s." % (tone, mean))
    ss = []
    for o in oth:
        if o[1] != src and o[1] not in ss:
            ss.append(o[1])
    return item("Which work is this passage from? %s" % tx, src, ss[:3], "The lines are from %s." % src)


# scenario-based narration questions
NARR = {
    "first person": ["“I told no one about the letter, not even my sister, and I still regret it.”", "“We moved to the coast the summer I turned twelve, and I hated every minute of it.”",
                     "“I suppose I should have known the bridge would not hold.”", "“My father never spoke of the war, so I learned about it from his letters.”"],
    "third-person limited": ["Nora watched the door. She was sure her brother had lied, though she could not say why.", "Theo felt the floor tilt; he could not tell whether it was the ship or his fear.",
                             "Mara wondered whether the stranger knew her secret. She kept her eyes on her plate."],
    "third-person omniscient": ["The mother feared the storm; the son, upstairs, secretly hoped it would cancel school; the father thought only of the harvest.",
                                "Neither sister knew that the other had read the letter, and each believed she alone carried the secret.",
                                "The judge was tired and wanted lunch, while the defendant, trembling, prayed the morning would never end."],
    "second person": ["You open the door, and the smell of smoke fills the hall.", "You never meant to stay, but the town has a way of keeping you.",
                      "You count the coins twice, as if they might multiply."],
}


def narration(R, lv):
    t = R.choice(list(NARR))
    s = R.choice(NARR[t])
    w = [x for x in NARR if x != t]
    R.shuffle(w)
    return item("From what point of view is this passage told? %s" % s, t[0].upper() + t[1:] + " point of view", [x[0].upper() + x[1:] + " point of view" for x in w[:3]],
                "It uses the %s point of view." % t)


TERMS = {"lit_char": P.term_maker(0, rows("char", "set"), lambda g: GN[g], REL), "lit_poem": P.term_maker(0, rows("snd", "frm"), lambda g: GN[g], REL),
         "lit_fig": P.term_maker(0, rows("fig"), lambda g: GN[g], REL), "lit_narr": P.term_maker(0, rows("narr", "char"), lambda g: GN[g], REL),
         "lit_plot": P.term_maker(0, rows("plot", "drm"), lambda g: GN[g], REL), "lit_all": P.term_maker(0, ROWS, lambda g: GN[g], REL)}
MAKERS = dict(TERMS, lit_meter=meter, lit_rhyme=rhyme, lit_excerpt=excerpt, lit_narration=narration)


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "t1": (body(["Writers reveal character <b>directly</b> (telling us) and <b>indirectly</b> (through actions, speech, thoughts and other characters’ reactions).",
                 "Ask what a character <b>wants</b>, what stands in the way and whether the character <b>changes</b>. A <b>foil</b> sharpens our view of the main character by contrast.",
                 "<b>Setting</b> is more than a backdrop: time, place and social world shape characters’ choices and create <b>atmosphere</b>."],
                [("“She counted every coin twice before paying.” What kind of characterization is this?", ["An action reveals a trait", "Carefulness or stinginess"], "Indirect characterization")],
                ["Confusing a flat character (one trait) with a static one (does not change).", "Naming a trait without pointing to the detail that shows it.",
                 "Treating setting as decoration instead of asking how it affects the characters."]),
           _f(("What is the difference between round and dynamic characters?", "Round describes complexity (many traits); dynamic describes change over the story. A character can be round but static."),
              ("What does a foil do?", "A foil’s contrasting traits make another character’s qualities stand out more clearly."))),
    "t2": (body(["Poems are built from <b>lines</b> and <b>stanzas</b>. Meter is the pattern of stressed and unstressed syllables: an <b>iamb</b> is da-DUM, a <b>trochee</b> DUM-da.",
                 "Name meter by foot and number of feet: five iambs make <b>iambic pentameter</b>. Rhyme schemes are labeled with letters (ABAB, AABB).",
                 "Know the forms: Shakespearean sonnet (three quatrains and a couplet), Petrarchan sonnet (octave and sestet), villanelle, ode, elegy, ballad, blank verse and free verse."],
                [("“Shall I compare thee to a summer’s day?” Meter?", ["Five da-DUM feet"], "Iambic pentameter")],
                ["Counting syllables instead of feet (ten syllables of iambs make five feet).", "Calling unrhymed iambic pentameter free verse; it is blank verse.",
                 "Forgetting that the turn (volta) of a Petrarchan sonnet comes after line 8."]),
           _f(("What is the difference between blank verse and free verse?", "Blank verse has a regular meter (iambic pentameter) but no rhyme; free verse has neither regular meter nor rhyme."),
              ("What is enjambment?", "When a sentence runs on from one line to the next without a pause, creating momentum or surprise."))),
    "t3": (body(["Figurative language compares or transforms: <b>metaphor</b> and <b>simile</b> compare, <b>personification</b> gives human traits, <b>symbol</b> stands for a larger idea.",
                 "Look for patterns: an <b>extended metaphor</b> or <b>conceit</b> develops one comparison across many lines.",
                 "Always explain the <b>effect</b>: what does the comparison suggest about the subject, and how does it shape the poem’s meaning?"],
                [("“The fog comes / on little cat feet.” Device?", ["Fog is compared to a cat without “like” or “as”"], "Metaphor")],
                ["Calling every comparison a simile; a simile must use like or as.", "Naming a symbol without saying what it stands for.",
                 "Confusing paradox (seems contradictory but true) with oxymoron (two opposite words side by side)."]),
           _f(("What is the difference between metonymy and synecdoche?", "Synecdoche uses a part for the whole (“hands” for workers); metonymy uses an associated thing (“the crown” for the monarch)."),
              ("How do I write about imagery?", "Identify the sense it appeals to and explain the mood or idea the images create together."))),
    "t4": (body(["The <b>narrator</b> is the voice telling the story, not the author. Point of view can be first person, second person, third-person limited or third-person omniscient.",
                 "Ask how much the narrator knows and whether we can trust it: an <b>unreliable narrator</b> misleads through ignorance, bias or self-deception.",
                 "Techniques such as <b>free indirect discourse</b> and <b>stream of consciousness</b> bring readers inside a character’s mind."],
                [("“The mother feared the storm; the son hoped it would cancel school.” Point of view?", ["Two characters’ thoughts are shown"], "Third-person omniscient")],
                ["Confusing the narrator with the author.", "Calling third-person limited omniscient because the narrator uses “she.”", "Assuming a first-person narrator is reliable."]),
           _f(("How can I tell if a narrator is unreliable?", "Look for contradictions, other characters who see events differently, or a narrator whose claims clash with what the details show."),
              ("Why does point of view matter?", "It controls what readers know and feel, shaping sympathy, suspense and irony."))),
    "t5": (body(["Plot structure moves from <b>exposition</b> through <b>rising action</b> to the <b>climax</b> and <b>resolution</b>; writers rearrange it with flashbacks, foreshadowing and frame stories.",
                 "Drama adds its own tools: <b>soliloquies</b> and <b>asides</b> reveal private thoughts, and <b>dramatic irony</b> lets the audience know more than the characters.",
                 "In tragedy a noble <b>tragic hero</b> falls because of a <b>hamartia</b>, and the audience feels <b>catharsis</b>."],
                [("The audience knows Juliet is only drugged; Romeo thinks she is dead. What is this?", ["The audience knows more than a character"], "Dramatic irony")],
                ["Confusing a soliloquy (alone, thinking aloud) with a monologue (a long speech to other characters).", "Calling any surprise situational irony; the outcome must contradict expectations.",
                 "Treating the climax as the ending; it is the turning point."]),
           _f(("What is the difference between an aside and a soliloquy?", "An aside is a brief remark to the audience while others are on stage; a soliloquy is a longer speech made alone."),
              ("Why do writers use flashbacks?", "To reveal background or motives at the moment they matter most, often adding suspense or irony."))),
    "t6": (body(["A <b>theme</b> is a claim about life that a work suggests, not a single word. “Love” is a topic; “love can blind people to danger” is a theme.",
                 "<b>Tone</b> is the speaker’s or narrator’s attitude, created by diction, imagery and syntax. Watch for <b>shifts</b> in tone, often at a volta or a turn in the story.",
                 "A strong interpretation makes a defensible claim and supports it with specific details from the text."],
                [("“Out, out, brief candle! / Life’s but a walking shadow.” Tone?", ["Life is short and empty"], "Despairing")],
                ["Stating a topic instead of a theme.", "Choosing an interpretation that is interesting but not supported by the words of the passage.",
                 "Confusing tone (the writer’s attitude) with mood (the reader’s feeling)."]),
           _f(("How do I state a theme?", "Write a complete sentence that makes a claim about people or life, such as “pride blinds people to their own faults.”"),
              ("What is the difference between tone and mood?", "Tone is the writer’s or speaker’s attitude; mood is the atmosphere or feeling the reader experiences."))),
}
