# -*- coding: utf-8 -*-
"""CBSE Class 10 English (184): units of the board exam (Section B grammar and Section A reading)."""
import cbse_e10 as C
from cbse_e10 import epost
from en_en import P

_EC = {}


def en(name):
    """an en_core maker bound to the generator's R"""
    def f(R, lv):
        e = _EC.get(id(R))
        if not e or e[0] is not R:
            from en_core import En
            e = _EC[id(R)] = (R, En(R, P), {})
        if name not in e[2]:
            e[2][name] = getattr(e[1], name)()
        try:
            return epost(e[2][name]())
        except (KeyError, IndexError, ValueError):
            return None
    f.__name__ = "en_" + name
    return f


def own(fn):
    def f(R, lv):
        return epost(fn(R, lv))
    f.__name__ = fn.__name__
    return f


def W(*pairs):
    return [(w, own(f) if callable(f) else en(f)) for w, f in pairs]


def T(think, ex, mist, faq):
    return {"think": think, "ex": ex, "mist": mist, "faq": faq}


UNITS = [
    dict(slug="tenses", dom="Grammar", title="Tenses", short="tenses",
         kb="The time word decides the tense", ks="Find the time clue (every day, now, since, yesterday, by then) and choose the matching verb form.",
         std="Tenses: present, past and future forms, simple, continuous, perfect and perfect continuous, used correctly in context.",
         src=W((3, C.tense_fill), (1.5, C.tense_name), (1.5, C.tense_error), (0.6, C.jumbled), (1, "simple_or_prog"), (1, "past_prog"), (1, "presperf_form"),
               (1, "pp_or_past"), (0.4, "since_for"), (0.5, "going_to"), (0.5, "pp_progressive"), (0.2, "past_perfect"), (0.2, "will")),
         data={"AR": [("“She has finished her work yesterday” is incorrect.", "“She has finished her work yesterday” is correct.",
                       "The present perfect is not used with a finished past time such as yesterday.", "The present perfect is always used with yesterday."),
                      ("“I have been living in Pune since 2018” is correct.", "“I am living in Pune since 2018” is correct.",
                       "An action that began in the past and is still going on takes the present perfect continuous.", "‘since’ is always used with the simple present."),
                      ("“The train had left before we reached the station” is correct.", "“The train left before we had reached the station” shows the right order.",
                       "The past perfect shows the earlier of two past actions.", "The past perfect shows the later of two past actions."),
                      ("“Look! The baby is sleeping” is correct.", "“Look! The baby sleeps” is correct.", "The present continuous shows an action happening now.",
                       "The simple present shows an action happening now."),
                      ("“By next June, I will have completed the course” is correct.", "“By next June, I will complete the course” is the best form.",
                       "The future perfect shows an action that will be finished before a future time.", "The future perfect shows a habit."),
                      ("“Water boils at 100 °C” is in the simple present.", "“Water boils at 100 °C” is in the present continuous.",
                       "General truths are written in the simple present.", "General truths are written in the past perfect.")],
               "TF": [("The present perfect is formed with has/have + past participle.", "The present perfect is formed with had + past participle."),
                      ("‘since’ is used with a point of time and ‘for’ with a period of time.", "‘since’ is used with a period of time and ‘for’ with a point of time."),
                      ("The past continuous is formed with was/were + -ing.", "The past continuous is formed with has/have + -ing."),
                      ("Verbs such as know, like and believe are not normally used in continuous tenses.", "Verbs such as know and like are usually used in continuous tenses."),
                      ("‘yesterday’ and ‘last week’ go with the simple past.", "‘yesterday’ and ‘last week’ go with the present perfect."),
                      ("‘at this time tomorrow’ suggests the future continuous.", "‘at this time tomorrow’ suggests the present perfect."),
                      ("‘will have + past participle’ is the future perfect.", "‘will have + past participle’ is the future continuous.")],
               "SHARE": 0.12},
         text=T("<p>Every tense question hides a <b>time clue</b>. Read the whole sentence first and underline words such as <i>every day, usually, now, Look!, already, just, "
                "since, for, yesterday, ago, when, before, by the time, tomorrow, by next week</i>.</p><ul><li>Habit or general truth → simple present.</li>"
                "<li>Happening now → present continuous.</li><li>Finished, but no past time given, result now → present perfect.</li>"
                "<li>Started in the past and still going on (since / for) → present perfect continuous.</li><li>Finished at a stated past time → simple past.</li>"
                "<li>In progress at a past moment → past continuous. The earlier of two past actions → past perfect.</li>"
                "<li>Finished before a future time (by …) → future perfect.</li></ul>",
                [("Fill in the blank: She ____ (live) in Kochi since 2015.", ["‘since 2015’: the action started in the past and is still going on.",
                  "Use has/have been + -ing."], "has been living"),
                 ("Fill in the blank: When I reached the station, the train ____ (leave).", ["Two past actions: the train left first.", "The earlier action takes the past perfect."], "had left")],
                ["Using the present perfect with a past time: ‘I have seen him yesterday’ ✗ → ‘I saw him yesterday’.",
                 "Mixing up since and for: ‘since three years’ ✗ → ‘for three years’.",
                 "Using the simple present for an action going on now after ‘Look!’ or ‘now’.",
                 "Forgetting -s with he/she/it in the simple present."],
                [("How do I choose a tense quickly in the board exam?", "Look for the time clue in the sentence and match it to the tense; then check the subject for singular or plural."),
                 ("When do I use the past perfect?", "When two actions happened in the past and you want to show which one happened first; the earlier one takes had + past participle."),
                 ("What is the difference between ‘has gone’ and ‘has been’?", "‘He has gone to Delhi’ means he is still there; ‘He has been to Delhi’ means he went and came back.")])),
    dict(slug="modals", dom="Grammar", title="Modals", short="modals",
         kb="Modal + base form, no ‘to’", ks="Choose the modal by its meaning: must (duty), should (advice), can (ability), may (permission or possibility), need not (no need).",
         std="Modals: can, could, may, might, must, should, ought to, will, would, shall, need and dare used for ability, permission, obligation, advice and possibility.",
         src=W((2.5, C.modal_fill), (2, C.modal_func), (1, C.modal_form), (1.2, C.modal_same), (0.7, C.modal_err), (1.5, "modal_fill"), (0.3, "modal_perfect"), (0.2, "wish")),
         data={"AR": [("“You must not smoke in the hospital” expresses prohibition.", "“You must not smoke in the hospital” expresses permission.",
                       "‘must not’ is used to say that something is not allowed.", "‘must not’ is used to say that something is not necessary."),
                      ("“You need not bring a pen” means a pen is not necessary.", "“You need not bring a pen” means bringing a pen is not allowed.",
                       "‘need not’ shows that there is no necessity.", "‘need not’ shows a strict prohibition."),
                      ("“He must be at home; his car is outside” is a deduction.", "“He must be at home; his car is outside” is an order.",
                       "‘must’ can show a strong belief based on evidence.", "‘must’ can only show duty."),
                      ("“May I come in?” is a polite request for permission.", "“May I come in?” shows ability.", "‘may’ is used to ask for permission formally.",
                       "‘may’ is used to talk about past ability."),
                      ("“She could swim at five” shows past ability.", "“She could swim at five” shows a future plan.", "‘could’ is the past form of ‘can’ for ability.",
                       "‘could’ is the future form of ‘will’."),
                      ("“You should have told me” expresses regret.", "“You should have told me” expresses a future plan.",
                       "‘should have + past participle’ talks about something that was right but did not happen.", "‘should have’ is used for actions that will happen.")],
               "TF": [("A modal is followed by the base form of the verb.", "A modal is followed by ‘to’ and the base form of the verb."),
                      ("Modals do not take -s with he, she or it.", "Modals take -s with he, she or it."),
                      ("‘ought to’ is followed by the base form, like ‘should’.", "‘ought’ is followed directly by the base form without ‘to’."),
                      ("‘had to’ is the past form of ‘must’ for obligation.", "‘musted’ is the past form of ‘must’."),
                      ("‘might’ shows a weaker possibility than ‘may’.", "‘might’ shows a stronger certainty than ‘must’."),
                      ("‘Shall we …?’ is used to make a suggestion.", "‘Shall we …?’ is used to give an order.")],
               "SHARE": 0.14},
         text=T("<p>A modal adds meaning to the main verb. It is always followed by the <b>base form</b> (no <i>to</i>, no <i>-s</i>, no <i>-ed</i>): "
                "<i>She can sing</i>, not <i>She can sings</i>.</p><ul><li><b>must</b> – duty or strong deduction; <b>must not</b> – not allowed.</li>"
                "<li><b>should / ought to</b> – advice, moral duty.</li><li><b>can / could</b> – ability; <b>could</b> also polite request.</li>"
                "<li><b>may / might</b> – permission or possibility (might = less sure).</li><li><b>need not</b> – not necessary.</li>"
                "<li><b>would</b> – past habit, polite request, imagined result.</li></ul>",
                [("Fill in the blank: You ____ wear a seat belt while driving. (It is the law.)", ["It is a rule, so it is an obligation.", "Obligation → must."], "must"),
                 ("Fill in the blank: It is a holiday, so you ____ come to school.", ["Coming is not necessary.", "No necessity → need not."], "need not")],
                ["Writing ‘to’ after a modal: ‘must to go’ ✗ → ‘must go’.", "Confusing ‘must not’ (not allowed) with ‘need not’ (not necessary).",
                 "Adding -s to the verb after a modal: ‘he can sings’ ✗.", "Using ‘can’ for formal permission where ‘may’ is better."],
                [("Which modal is used for advice?", "‘should’ or ‘ought to’: You should rest."),
                 ("What is the difference between may and might?", "Both show possibility; ‘might’ shows that the speaker is less sure."),
                 ("How do I talk about obligation in the past?", "Use ‘had to’: I had to wake up early yesterday.")])),
    dict(slug="subject-verb-agreement", dom="Grammar", title="Subject–Verb Agreement", short="subject–verb agreement",
         kb="Find the real subject first", ks="Singular subject → singular verb; plural subject → plural verb. Watch each, one of, either … or, along with and amounts.",
         std="Subject–verb concord: agreement of the verb with singular, plural, collective and indefinite subjects, and with subjects joined by and, or, either … or and neither … nor.",
         src=W((4, C.sva), (3, C.sva_error)),
         data={"AR": [("“One of my friends lives in Delhi” is correct.", "“One of my friends live in Delhi” is correct.", "The subject is ‘one’, which is singular.",
                       "The verb agrees with ‘friends’, which is plural."),
                      ("“Neither the teacher nor the students were present” is correct.", "“Neither the teacher nor the students was present” is correct.",
                       "With ‘neither … nor’ the verb agrees with the nearer subject.", "With ‘neither … nor’ the verb agrees with the first subject."),
                      ("“The news is good” is correct.", "“The news are good” is correct.", "‘news’ is an uncountable noun and takes a singular verb.", "‘news’ is a plural noun."),
                      ("“A number of boys were absent” is correct.", "“A number of boys was absent” is correct.", "‘a number of’ means ‘many’ and takes a plural verb.",
                       "‘a number of’ always takes a singular verb."),
                      ("“The teacher, along with her students, is going to the museum” is correct.", "“The teacher, along with her students, are going to the museum” is correct.",
                       "With ‘along with’ the verb agrees with the first subject.", "With ‘along with’ the verb agrees with the second subject."),
                      ("“Ten kilometres is a long distance” is correct.", "“Ten kilometres are a long distance” is correct.",
                       "An amount taken as one unit takes a singular verb.", "Every plural noun takes a plural verb.")],
               "TF": [("Each and every take a singular verb.", "Each and every take a plural verb."),
                      ("Two subjects joined by ‘and’ usually take a plural verb.", "Two subjects joined by ‘and’ always take a singular verb."),
                      ("‘Mathematics’ takes a singular verb.", "‘Mathematics’ takes a plural verb because it ends in -s."),
                      ("‘The police’ takes a plural verb.", "‘The police’ takes a singular verb."),
                      ("‘Everyone’ takes a singular verb.", "‘Everyone’ takes a plural verb."),
                      ("‘The number of’ takes a singular verb.", "‘The number of’ takes a plural verb.")],
               "SHARE": 0.12},
         text=T("<p>The verb must agree with the <b>real subject</b>, not with the noun just before it. Cross out phrases such as <i>of the boys, along with his friends, "
                "as well as</i> and look at what is left.</p><ul><li><b>each, every, everyone, nobody, one of …</b> → singular.</li>"
                "<li><b>A and B</b> → plural; <b>either A or B / neither A nor B</b> → agree with B (the nearer one).</li>"
                "<li><b>a number of</b> → plural; <b>the number of</b> → singular.</li><li>news, mathematics, furniture, information → singular; police, cattle, people → plural.</li>"
                "<li>Amounts of time, money and distance → singular: <i>Five hundred rupees is enough.</i></li></ul>",
                [("Fill in the blank: The quality of these mangoes ____ (be) excellent.", ["Cross out ‘of these mangoes’.", "The subject is ‘quality’ → singular."], "is"),
                 ("Fill in the blank: Either Riya or her friends ____ (have) the key.", ["With either … or, look at the nearer subject.", "‘her friends’ is plural."], "have")],
                ["Agreeing with the noun next to the verb: ‘The box of pencils are …’ ✗.", "Using a plural verb after ‘one of’.",
                 "Treating ‘news’ or ‘mathematics’ as plural.", "Using a plural verb after ‘along with’ when the first subject is singular."],
                [("Why does ‘one of the students’ take a singular verb?", "Because the subject is ‘one’; ‘of the students’ only tells us which group."),
                 ("Does ‘the police’ take is or are?", "‘are’: The police are on their way."),
                 ("What about ‘bread and butter’?", "Two nouns that form one idea take a singular verb: Bread and butter is my breakfast.")])),
    dict(slug="reported-speech", dom="Grammar", title="Reported Speech", short="reported speech",
         kb="Tense back, pronoun and time word change", ks="Statements: said that; questions: asked if/wh- with statement order; commands: told/ordered + to.",
         std="Reported speech: commands and requests, statements and questions, with changes in tense, pronouns, time and place words, and suitable reporting verbs.",
         src=W((2, C.rep_cmd), (2, C.rep_stat), (2, C.rep_q), (1.3, C.rep_verb), (1, C.rep_reverse), (1.2, "reported"), (1.2, "reported_q"),
               (0.5, "reported_cmd"), (0.2, "rs_time")),
         data={"AR": [("“She asked me where I lived” is correct.", "“She asked me where did I live” is correct.",
                       "A reported question uses the word order of a statement.", "A reported question keeps the word order of a question."),
                      ("“He told me not to go out” is correct.", "“He told me to not going out” is correct.", "A negative command is reported with ‘not to’ + base form.",
                       "A negative command is reported with ‘to not’ + -ing."),
                      ("‘tomorrow’ changes to ‘the next day’ in reported speech.", "‘tomorrow’ stays ‘tomorrow’ when the reporting verb is in the past.",
                       "Time words change because the report is made later.", "Time words never change in reported speech."),
                      ("“She asked if I was ready” is correct.", "“She asked that was I ready” is correct.", "Yes/no questions are reported with ‘if’ or ‘whether’.",
                       "Yes/no questions are reported with ‘that’."),
                      ("“The teacher said that the earth goes round the sun” is correct.", "“The teacher said that the earth went round the sun” is the only correct form.",
                       "A universal truth does not change its tense.", "Every verb must go back one tense."),
                      ("‘Let’s go’ is reported with ‘suggested that we should go’.", "‘Let’s go’ is reported with ‘ordered us to go’.",
                       "‘Let’s …’ is a suggestion.", "‘Let’s …’ is a command.")],
               "TF": [("‘will’ changes to ‘would’ in reported speech.", "‘will’ changes to ‘shall’ in reported speech."),
                      ("‘can’ changes to ‘could’.", "‘can’ changes to ‘may’."),
                      ("‘here’ changes to ‘there’.", "‘here’ changes to ‘where’."),
                      ("A command is reported with an infinitive (to + base form).", "A command is reported with ‘that’ + an -ing form."),
                      ("‘yesterday’ changes to ‘the day before’ or ‘the previous day’.", "‘yesterday’ changes to ‘the next day’."),
                      ("‘said to’ changes to ‘told’ when a person is mentioned.", "‘said to’ changes to ‘asked’ in every statement.")],
               "SHARE": 0.12},
         text=T("<p>When we report what someone said earlier, three things usually change: the <b>tense</b> goes one step back, the <b>pronouns</b> change to fit the reporter, "
                "and <b>time and place words</b> change (now → then, today → that day, tomorrow → the next day, here → there).</p>"
                "<ul><li>Statement: <i>said that / told me that</i>.</li><li>Question: <i>asked (me) if / whether</i> for yes/no, or the wh-word; put the subject before the verb.</li>"
                "<li>Command or request: <i>told / ordered / requested / advised + person + to</i> (negative: <i>not to</i>).</li></ul>",
                [("Report: He said to me, “Where are you going?”", ["It is a wh-question: keep ‘where’.", "Statement order and tense back: you are going → I was going."],
                  "He asked me where I was going."),
                 ("Report: The doctor said to me, “Don’t eat junk food.”", ["Advice/command → advised + not to.", "Base form after ‘not to’."],
                  "The doctor advised me not to eat junk food.")],
                ["Keeping question order: ‘asked where was I going’ ✗.", "Writing ‘that’ before a reported question.",
                 "Forgetting to change ‘tomorrow’ or ‘here’.", "Writing ‘told to me’ instead of ‘told me’."],
                [("Does the tense always change?", "When the reporting verb is in the past, usually yes; but universal truths and facts that are still true need not change."),
                 ("How do I report an exclamation?", "Use exclaimed with joy/sorrow/surprise and change it into a statement: She exclaimed that the painting was very beautiful."),
                 ("Which verb do I use for a request?", "‘requested’ (or ‘asked’ + person + to): She requested me to help her.")])),
    dict(slug="determiners", dom="Grammar", title="Determiners", short="determiners",
         kb="Countable or uncountable decides it", ks="Many/few/a few with countable nouns; much/little/a little with uncountable; a/an by sound; the for known or unique things.",
         std="Determiners: articles, demonstratives, possessives and quantifiers (some, any, much, many, few, a few, little, a little, each, every, either, neither, both, enough).",
         src=W((4, C.det_fill), (0.3, "articles"), (0.3, "some_any"), (0.8, "much_many"), (0.5, "few_little"), (1, "demonstr"), (1, "poss_det"), (0.4, "a_an")),
         data={"AR": [("“an honest man” is correct.", "“a honest man” is correct.", "‘a’ or ‘an’ depends on the first sound, and the h in ‘honest’ is silent.",
                       "‘a’ or ‘an’ depends on the first letter of the word."),
                      ("“a university” is correct.", "“an university” is correct.", "‘university’ begins with a ‘yoo’ sound, a consonant sound.", "‘university’ begins with a vowel sound."),
                      ("“I have little money, so I can’t buy it” is correct.", "“I have a few money, so I can’t buy it” is correct.",
                       "‘little’ is used with uncountable nouns and has a negative sense.", "‘few’ is used with uncountable nouns."),
                      ("“Each of the boys has a bag” is correct.", "“Each of the boys have a bag” is correct.", "‘each’ takes a singular verb.", "‘each’ takes a plural verb."),
                      ("“The Ganga is a holy river” is correct.", "“Ganga is the holy river” is the only correct form.", "‘the’ is used before the names of rivers.",
                       "‘the’ is never used with proper nouns."),
                      ("“How much sugar do you need?” is correct.", "“How many sugar do you need?” is correct.", "‘sugar’ is uncountable, so we use ‘much’.",
                       "‘many’ is used with uncountable nouns.")],
               "TF": [("‘a few’ means some; ‘few’ means hardly any.", "‘a few’ means hardly any; ‘few’ means some."),
                      ("‘either’ and ‘neither’ refer to two people or things.", "‘either’ and ‘neither’ refer to more than two."),
                      ("‘some’ is used in offers: Would you like some tea?", "‘any’ is used in offers: Would you like any tea?"),
                      ("‘the’ is used before superlatives.", "‘a’ is used before superlatives."),
                      ("No article is used before names of meals such as breakfast.", "‘the’ is always used before names of meals."),
                      ("‘these’ and ‘those’ go with plural nouns.", "‘this’ and ‘that’ go with plural nouns.")],
               "SHARE": 0.12},
         text=T("<p>A determiner comes before a noun and tells us <b>which one</b> or <b>how much / how many</b>. First decide whether the noun is countable or uncountable.</p>"
                "<ul><li>Countable plural: many, few, a few, several, these, those.</li><li>Uncountable: much, little, a little.</li>"
                "<li>Both: some (positive, offers), any (negatives, questions), enough, plenty of, all, no.</li>"
                "<li>a / an depends on the first <b>sound</b>: an hour, a university.</li><li>the: unique things, rivers, oceans, superlatives, things already known.</li></ul>",
                [("Fill in the blank: There is ____ milk in the jug; we can make tea.", ["milk is uncountable.", "‘we can make tea’ is positive → a little."], "a little"),
                 ("Fill in the blank: ____ of the two shirts fits me; both are too small.", ["Two shirts, and not one fits.", "not one of two → neither."], "Neither")],
                ["Using many with uncountable nouns: ‘many money’ ✗.", "Choosing a/an by spelling instead of sound: ‘a hour’ ✗.",
                 "Confusing few (negative) and a few (positive).", "Using ‘every of’ instead of ‘each of’."],
                [("When do I use ‘any’?", "In negatives and ordinary questions: I don’t have any pencils. Have you got any?"),
                 ("Is it ‘an MLA’ or ‘a MLA’?", "‘an MLA’, because ‘M’ is pronounced ‘em’, which begins with a vowel sound."),
                 ("What is the difference between each and every?", "Both take a singular noun; ‘each’ looks at members one by one and can be used with ‘of’.")])),
    dict(slug="editing-and-omission", dom="Grammar", title="Editing and Omission", short="editing and omission",
         kb="Spot the error, supply the word", ks="Check the verb, subject–verb agreement, determiners and missing helping verbs or articles in each sentence.",
         std="Editing and omission: identifying and correcting errors in tense, concord and determiners, finding missing words, and rearranging jumbled words into sentences.",
         src=W((3, C.edit_err), (2.5, C.omission), (2, C.jumbled), (0.6, "errors"), (0.6, "linking"), (0.5, "tags")),
         data={"AR": [("“He don’t like tea” has an error.", "“He don’t like tea” is correct.", "With he, she and it the negative is ‘doesn’t’.", "With he, she and it the negative is ‘don’t’."),
                      ("“She is playing since morning” has an error.", "“She is playing since morning” is correct.",
                       "An action going on since a past point needs the present perfect continuous.", "‘since’ always goes with the present continuous."),
                      ("“I am going to market” has a missing word.", "“I am going to market” is complete.", "The article ‘the’ is needed before ‘market’ here.",
                       "Articles are never used before places."),
                      ("“He has went home” has an error.", "“He has went home” is correct.", "has/have is followed by the past participle (gone).",
                       "has/have is followed by the simple past."),
                      ("“The children was playing” has an error.", "“The children was playing” is correct.", "‘children’ is plural and needs ‘were’.", "‘children’ is singular.")],
               "TF": [("In an editing task each line usually has one error.", "In an editing task the errors are always in spelling."),
                      ("A missing helping verb is a common omission.", "Omission questions never involve helping verbs."),
                      ("Reading the whole sentence helps to find the time clue.", "The error is always in the first word."),
                      ("Jumbled words usually start with the subject.", "Jumbled words always start with the time phrase."),
                      ("After ‘has’ we need the past participle.", "After ‘has’ we need the simple past.")],
               "SHARE": 0.1},
         text=T("<p>In the board exam, editing and omission test the same grammar as the other units, but inside real sentences. Check in this order:</p>"
                "<ol><li><b>Verb</b>: does the tense match the time clue? Is the right form used after has/had/will/modals?</li>"
                "<li><b>Agreement</b>: singular subject with singular verb.</li><li><b>Determiners</b>: a/an/the, much/many, few/little.</li>"
                "<li><b>Missing word</b>: a helping verb (is, has, been, had), an article or a preposition.</li></ol>"
                "<p>For jumbled words, find the subject and the verb first, then the object, then place and time.</p>",
                [("Correct the error: “The players has been practising since morning.”", ["‘players’ is plural.", "has → have."], "has → have"),
                 ("Which word is missing? “She going to the library.”", ["A continuous form needs a form of ‘be’.", "‘is’ before ‘going’."], "‘is’ before ‘going’")],
                ["Correcting a word that is already right because it ‘sounds odd’.", "Missing the subject of a long sentence.",
                 "Putting the time phrase before the verb in jumbled sentences.", "Ignoring articles in omission questions."],
                [("How many errors are there in a line?", "Usually one; read the whole line before choosing."),
                 ("What is an omission?", "A word that has been left out, usually a helping verb, an article or a preposition."),
                 ("How do I solve jumbled sentences?", "Subject → verb → object → place → time; then read the sentence aloud in your head.")])),
    dict(slug="integrated-grammar", dom="Grammar", title="Integrated Grammar Practice", short="integrated grammar",
         kb="Mixed grammar for the board exam", ks="Connectors, conditionals, passive voice, relative pronouns, gerunds and infinitives, question tags and word forms in one practice set.",
         std="Integrated grammar: linkers, conditionals, active and passive voice, relative clauses, gerunds and infinitives, question tags, prepositions and word formation.",
         src=W((1, "linking"), (1.5, "if_type"), (0.6, "if1"), (0.6, "if2"), (0.6, "if3"), (0.5, "relative"), (0.5, "passive_simple"), (0.5, "passive_tenses"),
               (0.3, "active_to_passive"), (0.9, "ger_inf"), (0.5, "tags"), (0.2, "formal"), (0.7, "word_form"), (0.5, "collocation"), (0.3, "adj_or_adv"),
               (0.5, "prep_time"), (0.6, "comp_sent"), (0.3, "participle"), (0.1, "word_order"), (1.5, C.tense_fill), (1, C.det_fill), (1, C.sva)),
         data={"AR": [("“If I were you, I would apologise” is correct.", "“If I was you, I will apologise” is correct.", "An imaginary condition takes the second conditional.",
                       "An imaginary condition takes the first conditional."),
                      ("“The letter was written by Riya” is in the passive voice.", "“The letter was written by Riya” is in the active voice.",
                       "The passive is formed with be + past participle.", "The passive is formed with have + -ing."),
                      ("“I look forward to meeting you” is correct.", "“I look forward to meet you” is correct.", "In ‘look forward to’, ‘to’ is a preposition and takes -ing.",
                       "‘to’ is always followed by the base form."),
                      ("“The boy who won the prize is my cousin” is correct.", "“The boy which won the prize is my cousin” is correct.", "‘who’ is used for people.",
                       "‘which’ is used for people."),
                      ("“It’s a nice day, isn’t it?” has the right tag.", "“It’s a nice day, is it?” has the right tag.", "A positive sentence takes a negative tag.",
                       "A positive sentence takes a positive tag.")],
               "TF": [("‘However’ shows contrast between two sentences.", "‘However’ shows a result."),
                      ("‘Although’ joins two contrasting clauses.", "‘Although’ is followed by ‘but’ in the same sentence."),
                      ("The passive of ‘They built the bridge’ is ‘The bridge was built by them’.", "The passive of ‘They built the bridge’ is ‘The bridge built them’."),
                      ("‘enjoy’ is followed by an -ing form.", "‘enjoy’ is followed by ‘to’ + base form."),
                      ("‘whose’ shows possession.", "‘whose’ is used for places."),
                      ("The third conditional talks about the past.", "The third conditional talks about the future.")],
               "SHARE": 0.12},
         text=T("<p>This unit mixes the grammar that appears in the board exam so that you practise choosing the right rule quickly.</p>"
                "<ul><li><b>Conditionals</b>: real future (if + present, will), imaginary present (if + past, would), past regret (if + had done, would have done).</li>"
                "<li><b>Passive</b>: be + past participle; the object of the active sentence becomes the subject.</li>"
                "<li><b>Relative pronouns</b>: who (people), which (things), whose (possession), where (places).</li>"
                "<li><b>Gerund or infinitive</b>: enjoy/avoid/finish + -ing; want/decide/hope + to.</li><li><b>Connectors</b>: although/but (contrast), so/therefore (result), because (reason).</li></ul>",
                [("Fill in the blank: If it rains tomorrow, we ____ (cancel) the trip.", ["Real future condition.", "if + present, will + base form."], "will cancel"),
                 ("Change into the passive: They are painting the house.", ["Present continuous active → is/are being + past participle.", "The house becomes the subject."],
                  "The house is being painted (by them).")],
                ["Using ‘will’ in the if-clause: ‘If it will rain’ ✗.", "Using ‘which’ for people.", "Writing ‘although … but’ together.",
                 "Using the base form after ‘look forward to’."],
                [("How do I know which conditional to use?", "Ask whether the situation is real and possible (first), imaginary now (second) or about the past (third)."),
                 ("Is the ‘by’ phrase always needed in the passive?", "No, leave it out when the doer is unknown or not important."),
                 ("What is a question tag?", "A short question at the end of a sentence, such as isn’t it?; a positive sentence takes a negative tag.")])),
    dict(slug="reading-comprehension", dom="Reading", title="Reading Comprehension", short="reading comprehension",
         kb="Find the answer in the passage", ks="Case-based factual passages, notices and short stories: locate details, calculate from data, infer feelings and find word meanings.",
         std="Reading skills: discursive and case-based factual passages – locating information, interpreting data, drawing inferences and understanding vocabulary in context.",
         src=W((4, C.survey), (3, C.notice), (2, C.narrative), (0.8, C.vocab), (0.5, C.vocab_opp)),
         data={"TF": [("The answer to a factual question must be supported by the passage.", "Factual questions should be answered from general knowledge only."),
                      ("A word’s meaning should be judged from the sentence it is in.", "A word always has only one meaning in every sentence."),
                      ("Percentages in a survey can be turned into numbers of students.", "Percentages in a survey can never be turned into numbers."),
                      ("A notice gives the date, time and venue of an event.", "A notice never mentions the venue."),
                      ("An inference is a conclusion drawn from clues in the text.", "An inference is a sentence copied directly from the text."),
                      ("The title of a passage should reflect its main idea.", "The title of a passage should name a minor detail.")],
               "SHARE": 0.05},
         text=T("<p>Read the questions first, then read the passage with a purpose. For each question, find the line that gives the answer.</p>"
                "<ul><li><b>Factual</b>: the answer is stated in the passage — match the words carefully.</li>"
                "<li><b>Data</b>: percent of a total = total × percent ÷ 100.</li><li><b>Inference</b>: use clues (smiling, heart sank) to work out feelings and reasons.</li>"
                "<li><b>Vocabulary</b>: replace the word with each option and see which keeps the meaning of the sentence.</li></ul>",
                [("A survey of 400 students found that 30% walk to school. How many students walk?", ["30% of 400 = 400 × 30 ÷ 100.", "= 120."], "120"),
                 ("“Her heart sank when she saw the long queue.” How did she feel?", ["‘Heart sank’ shows sudden disappointment.", "So she felt worried or upset."], "worried")],
                ["Choosing an option that is true in real life but not stated in the passage.", "Mixing up the date of the event and the last date in a notice.",
                 "Using the percentage instead of the number of students.", "Taking the most common meaning of a word instead of its meaning in context."],
                [("How should I approach a case-based factual passage?", "Read the questions first, then look for numbers and key words; calculate carefully when data is given."),
                 ("What is the best way to answer vocabulary questions?", "Put each option in place of the word and keep the one that fits the sentence."),
                 ("How long should I spend on a reading passage in the exam?", "Aim for about 10–12 minutes per passage, including checking your answers.")])),
]


def units():
    return UNITS
