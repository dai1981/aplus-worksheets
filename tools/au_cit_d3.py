# -*- coding: utf-8 -*-
"""Australian citizenship test practice, part 3: government and the law (drv.py au-cit government-and-the-law)."""
import drv
import uk_life_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("au-cit", *a, **k)


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


# ================================================================ 1. the Constitution and the three levels of government
G_LEVEL = {
    "a federal (Australian Government) responsibility": ["defence", "immigration and citizenship", "foreign affairs", "taxation", "currency",
        "postal services", "social security payments", "trade with other countries", "telecommunications"],
    "a state or territory responsibility": ["schools", "hospitals", "state police", "public transport", "main roads", "the environment and national parks",
        "fire and ambulance services", "prisons", "electricity and water supply"],
    "a local council responsibility": ["local roads and footpaths", "rubbish collection", "parks and playgrounds", "local libraries", "building permits",
        "pet registration", "street lighting", "community swimming pools", "local sporting grounds"],
}
CON_PAIRS = [
    ("the Australian Constitution", "the set of rules by which Australia is governed, which came into force on 1 January 1901"),
    ("a referendum", "a vote by all voters to change the Constitution"),
    ("a double majority", "a majority of voters across Australia and a majority of voters in a majority of states"),
    ("the High Court", "interprets the Constitution and decides disputes about it"),
    ("federation", "the joining of the six colonies into one nation in 1901"),
    ("the Commonwealth", "the name for the federal level of government"),
    ("a local council", "the level of government closest to the community"),
    ("the separation of powers", "the division of power between the legislature, the executive and the judiciary"),
]
CON_QA = [
    ("What is the Australian Constitution?", "The legal document that sets out the basic rules for the government of Australia", ["A list of public holidays",
     "The Prime Minister’s speech", "A law made by a local council"], "It came into force at Federation on 1 January 1901."),
    ("How can the Constitution be changed?", "Only by a referendum", ["By the Prime Minister alone", "By the High Court", "By a vote of the Senate only"],
     "A referendum must pass with a double majority."),
    ("What is needed for a referendum to pass?", "A double majority: most voters nationally and most voters in at least four of the six states",
     ["Just over half of the members of parliament", "The approval of the Governor-General only", "A majority in each local council"],
     "This makes the Constitution hard to change."),
    ("How many levels of government does Australia have?", "Three: federal, state or territory, and local", ["Two: federal and local", "One: federal",
     "Four: federal, state, city and town"], "Each level has its own responsibilities."),
    ("Which level of government is responsible for defence?", "The federal (Australian) Government", ["State governments", "Local councils", "The High Court"],
     "Defence, foreign affairs and immigration are federal."),
    ("Which level of government is responsible for public hospitals and schools?", "State and territory governments", ["Local councils", "The High Court",
     "The Australian Electoral Commission"], "The federal government also helps to fund them."),
    ("Which level of government collects rubbish and looks after local parks?", "Local councils", ["The federal government", "The High Court",
     "The Governor-General"], "Local councils are set up by state and territory governments."),
    ("Which court interprets the Constitution?", "The High Court of Australia", ["A magistrates court", "A local council", "The Senate"],
     "It is the highest court in Australia."),
    ("When did the Constitution come into force?", "On 1 January 1901", ["On 26 January 1788", "On 25 April 1915", "On 1 January 1949"],
     "That was the day of Federation."),
    ("What is a state?", "One of the six former colonies, with its own constitution and parliament", ["A local council area", "A federal electorate",
     "A court district"], "The territories have their own parliaments but less independence."),
]
CON_TF = [
    "the Constitution came into force on [1 January 1901|26 January 1788|25 April 1915|1 January 1949]",
    "the Constitution can only be changed by [a referendum|the Prime Minister|the High Court|the Senate alone]",
    "a referendum needs a majority of voters nationally and in at least [four|three|six|two] of the six states",
    "Australia has [three|two|four|one] levels of government",
    "defence is the responsibility of the [federal|state|local|territory] government",
    "rubbish collection is usually the responsibility of [local councils|the federal government|the High Court|the Senate]",
    "the Constitution is interpreted by [the High Court|the Prime Minister|the Governor-General|local councils]",
    ("Australia is a federation of six states and two major mainland territories.", "Australia is made up of ten provinces."),
    ("Each state has its own constitution and parliament.", "States in Australia do not have their own parliaments."),
    ("Local councils are created by state and territory governments.", "Local councils are created by the High Court."),
    ("Only 8 of the 45 referendums since 1901 have passed.", "Every referendum since 1901 has passed."),
]

# ================================================================ 2. Parliament and elections
G_PARL = {
    "a part of the federal Parliament": ["the King (represented by the Governor-General)", "the Senate", "the House of Representatives"],
    "a feature of federal elections": ["compulsory voting", "a secret ballot", "preferential voting", "independent electoral officials"],
    "something done by the House of Representatives": ["forming the government", "starting most money bills", "choosing the Prime Minister’s party", "electing one member per electorate"],
    "something done by the Senate": ["representing each state equally", "reviewing bills passed by the House", "holding committee inquiries", "electing 12 senators per state"],
}
PARL_PAIRS = [
    ("the House of Representatives", "the house where the government is formed; members represent electorates"),
    ("the Senate", "the house where each state has equal representation; also called the states’ house"),
    ("an electorate", "an area whose voters elect one member of the House of Representatives"),
    ("preferential voting", "voters number the candidates in order of preference"),
    ("a bill", "a proposed law that must pass both houses of Parliament"),
    ("royal assent", "the Governor-General’s signing of a bill so that it becomes law"),
    ("the Opposition", "the largest party or coalition that is not in government"),
    ("a coalition", "two or more parties that join together to form government"),
    ("an independent", "a member of parliament who does not belong to a political party"),
    ("the Australian Electoral Commission", "the independent body that runs federal elections"),
]
PARL_QA = [
    ("What are the two houses of the federal Parliament?", "The Senate and the House of Representatives", ["The Senate and the High Court",
     "The Cabinet and the Governor-General", "The House of Lords and the House of Commons"], "Together with the King, they make up the Parliament."),
    ("How many senators does each state elect?", "12", ["6", "2", "76"], "The two major mainland territories elect two senators each."),
    ("How many senators are there in total?", "76", ["150", "12", "120"], "12 for each of the six states and 2 for each of the two territories."),
    ("How is the government formed?", "By the party or coalition with a majority in the House of Representatives", ["By the party with most senators",
     "By the Governor-General’s choice of any party", "By the High Court"], "The leader becomes the Prime Minister."),
    ("Who becomes the Prime Minister?", "The leader of the party or coalition with a majority in the House of Representatives", ["The person with the most votes in Australia",
     "The oldest member of parliament", "The Governor-General"], "Australians do not vote directly for the Prime Minister."),
    ("How does a bill become a law?", "It must pass both houses of Parliament and receive royal assent", ["The Prime Minister signs it", "The High Court approves it",
     "It must win a referendum"], "Royal assent is given by the Governor-General."),
    ("What is the job of the Opposition?", "To question the government and offer other policies", ["To run the courts", "To choose the Governor-General",
     "To count the votes"], "It is the largest group in the House of Representatives that is not in government."),
    ("How do you vote for the House of Representatives?", "Number every box on the ballot paper in order of preference", ["Put a tick next to one name",
     "Write the name of the Prime Minister", "Vote by raising your hand"], "This is called preferential voting."),
    ("How often are federal elections usually held?", "About every three years", ["Every year", "Every ten years", "Only when the King decides"],
     "The House of Representatives has a term of up to three years."),
    ("How long is a senator’s term?", "Usually six years", ["Three years", "Ten years", "For life"], "Half the Senate is usually elected at each election."),
    ("Who can stand for federal Parliament?", "Australian citizens aged 18 and over who are enrolled to vote", ["Anyone living in Australia",
     "Only people born in Australia", "Only party members"], "Some people cannot stand, such as those who hold another citizenship."),
    ("What is question time?", "A time when members of parliament ask ministers questions", ["A school exam", "A citizenship test", "A court hearing"],
     "It helps keep the government accountable."),
]
PARL_TF = [
    "the Senate has [76|150|12|100] senators",
    "each state elects [12|6|2|10] senators",
    "each of the two major mainland territories elects [two|twelve|six|four] senators",
    "the government is formed in the [House of Representatives|Senate|High Court|Governor-General’s office]",
    "voters for the House of Representatives number candidates in order of [preference|age|name|party size]",
    "federal elections are run by [the Australian Electoral Commission|the High Court|the Prime Minister|the Senate]",
    "a bill becomes law after the Governor-General gives [royal assent|a veto|a referendum|a pardon]",
    "the House of Representatives has a term of up to [three|four|five|six] years",
    "senators usually serve for [six|three|four|ten] years",
    ("Australians vote for their local member, not directly for the Prime Minister.", "Australians vote directly for the Prime Minister on a separate ballot."),
    ("The Senate is sometimes called the states’ house.", "The Senate is the house where the government is formed."),
    ("A coalition is two or more parties that form government together.", "A coalition is a group of judges."),
]

# ================================================================ 3. the King, the Governor-General and the executive
ROLE = [
    ("the King", "is Australia’s head of state", "r"), ("the Governor-General", "represents the King in Australia", "r"),
    ("a state Governor", "represents the King in a state", "r"), ("the Prime Minister", "is the leader of the federal government", "r"),
    ("a Premier", "is the leader of a state government", "r"), ("a Chief Minister", "is the leader of a territory government", "r"),
    ("a mayor", "is the leader of a local council", "r"), ("a minister", "is responsible for an area of government, such as health or defence", "r"),
    ("the Treasurer", "is responsible for the federal budget and the economy", "r"), ("the Speaker", "keeps order in the House of Representatives", "r"),
    ("the President of the Senate", "keeps order in the Senate", "r"), ("the Leader of the Opposition", "leads the largest party that is not in government", "r"),
    ("a public servant", "works in a government department and gives advice that is not political", "r"),
]
G_EXEC = {
    "a power or job of the Governor-General": ["signing bills into law", "appointing ministers on the Prime Minister’s advice", "opening Parliament",
        "being Commander-in-Chief of the Defence Force", "calling elections on the Prime Minister’s advice", "attending citizenship and award ceremonies"],
    "something the Governor-General does not do": ["choose which party wins an election", "write the national budget", "act as a judge in court",
        "lead a political party", "run local councils"],
}
EXEC_QA = [
    ("Who is Australia’s head of state?", "The King", ["The Prime Minister", "The Governor-General", "The Chief Justice"], "Australia is a constitutional monarchy."),
    ("Who represents the King in Australia?", "The Governor-General", ["The Prime Minister", "A state Premier", "The Speaker"],
     "The Governor-General is appointed by the King on the advice of the Prime Minister."),
    ("Who represents the King in each state?", "A Governor", ["A Premier", "A mayor", "A senator"], "Each state has its own Governor."),
    ("Who is the leader of the federal government?", "The Prime Minister", ["The Governor-General", "The King", "The Chief Justice"],
     "The Prime Minister is the leader of the party or coalition with a majority in the House of Representatives."),
    ("What is the leader of a state government called?", "The Premier", ["The Governor", "The Chief Minister", "The Mayor"],
     "The leader of a territory government is called the Chief Minister."),
    ("What is the Cabinet?", "A group of senior ministers who make the main decisions of government", ["The Senate", "The High Court", "The King’s family"],
     "The Prime Minister leads the Cabinet."),
    ("What is a constitutional monarchy?", "A system with a monarch as head of state, whose powers are set by a constitution", ["A system with no parliament",
     "A system with an elected president", "A system run by judges"], "Australia’s monarch acts on the advice of elected ministers."),
    ("Who appoints the Governor-General?", "The King, on the advice of the Prime Minister", ["The voters", "The High Court", "The Senate"],
     "The appointment is usually for about five years."),
    ("Who is the Commander-in-Chief of the Australian Defence Force?", "The Governor-General", ["The Prime Minister", "The Chief of the Army", "The Treasurer"],
     "The Governor-General acts on the advice of the government."),
    ("Who keeps order in the House of Representatives?", "The Speaker", ["The Prime Minister", "The President of the Senate", "The Governor-General"],
     "The Senate has a President."),
    ("What does the executive do?", "Puts the laws into practice", ["Makes the laws", "Decides court cases", "Runs elections"],
     "The executive is made up of the Governor-General, the Prime Minister and ministers."),
    ("What do public servants do?", "Work in government departments and give advice that is not political", ["Make the laws", "Judge court cases", "Lead political parties"],
     "They serve whichever government is elected."),
]
EXEC_TF = [
    "Australia’s head of state is [the King|the Prime Minister|the Governor-General|the Chief Justice]",
    "the King is represented in Australia by [the Governor-General|the Prime Minister|the Speaker|a state Premier]",
    "the leader of a state government is called the [Premier|Governor|Chief Minister|Mayor]",
    "the leader of a territory government is called the [Chief Minister|Premier|Governor|Mayor]",
    "the Governor-General is appointed by the King on the advice of [the Prime Minister|the voters|the High Court|the Senate]",
    "the Senate is chaired by [the President of the Senate|the Speaker|the Prime Minister|the Governor-General]",
    "the federal budget is presented by [the Treasurer|the Governor-General|the Speaker|the Chief Justice]",
    "the King is represented in the Northern Territory by [the Administrator|the Governor|the Premier|the Speaker]",
    "the Governor-General is Commander-in-Chief of [the Australian Defence Force|the state police|the High Court|the Senate]",
    "the leader of the Opposition leads the largest party that is [not in government|in government|in the Senate only|in local councils]",
    "the Cabinet is made up of [senior ministers|judges|senators only|state Premiers]",
    "the executive [puts laws into practice|makes the laws|decides court cases|runs elections]",
    "ministers must be members of [Parliament|the High Court|a local council|the Defence Force]",
    ("The Prime Minister is not directly elected by all voters.", "All Australians vote for the Prime Minister on a separate ballot."),
    ("The King acts on the advice of Australia’s elected ministers.", "The King decides Australia’s laws without advice."),
    ("Each state has its own Governor.", "The states share one Governor."),
    ("Australia is a constitutional monarchy.", "Australia is a republic with an elected president."),
    ("The Governor-General signs bills to make them law.", "The Prime Minister signs bills to make them law."),
    ("Public servants must be politically neutral.", "Public servants must belong to the governing party."),
    ("The Cabinet is led by the Prime Minister.", "The Cabinet is led by the Governor-General."),
]

# ================================================================ 4. the law and the courts
G_LAW = {
    "a court in Australia": ["the High Court of Australia", "the Federal Court", "a state Supreme Court", "a District or County Court", "a Magistrates or Local Court",
                             "the Family Court", "a Children’s Court"],
    "a police force in Australia": ["the Australian Federal Police", "the New South Wales Police Force", "Victoria Police", "the Queensland Police Service",
                                    "Western Australia Police", "Tasmania Police"],
    "a principle of Australian justice": ["the presumption of innocence", "the right to a fair trial", "equality before the law", "the independence of judges",
                                          "the right to legal advice"],
}
LAW_PAIRS = [
    ("the High Court of Australia", "the highest court in Australia"),
    ("a jury", "a group of ordinary citizens who decide whether a person is guilty"),
    ("the presumption of innocence", "a person is innocent until proven guilty"),
    ("the Australian Federal Police", "investigates crimes against federal law"),
    ("state and territory police", "keep peace and order in each state and territory"),
    ("legal aid", "free or low-cost legal help for people who cannot afford a lawyer"),
    ("a magistrate", "a judicial officer who hears less serious cases"),
    ("the Ombudsman", "investigates complaints about government departments"),
    ("Triple Zero (000)", "the number to call in an emergency for police, fire or ambulance"),
    ("the Fair Work Ombudsman", "helps workers and employers understand their rights at work"),
]
LAW_SC = [
    ("Your house has been broken into. Who should you contact?", "The police", ["Your local council", "The Australian Electoral Commission", "The Governor-General"]),
    ("Someone is badly hurt in a car crash. What number should you call?", "000 (Triple Zero)", ["111", "999", "101"]),
    ("You need a lawyer but cannot afford one. What can you do?", "Ask for legal aid", ["Represent the police", "Ask the Governor-General", "Leave the court"]),
    ("You think a government department treated you unfairly. Who can investigate?", "The Ombudsman", ["The Speaker", "Your local mayor", "The Electoral Commission"]),
    ("Your employer is not paying you the minimum wage. Who can help?", "The Fair Work Ombudsman", ["The High Court", "The local council", "The Senate"]),
    ("You are summoned for jury service. What should you do?", "Attend unless you have a good reason", ["Ignore it", "Send a friend", "Pay a fee to skip it"]),
    ("A person is arrested for a crime. What are they presumed to be?", "Innocent until proven guilty", ["Guilty until proven innocent", "Guilty if the police say so",
     "Guilty if they are not citizens"]),
    ("A neighbour’s dog keeps escaping and the problem is not urgent. Who should you contact?", "Your local council", ["000 (Triple Zero)", "The High Court",
     "The Australian Federal Police"]),
]
LAW_QA = [
    ("What is the highest court in Australia?", "The High Court of Australia", ["The Federal Court", "A state Supreme Court", "The Family Court"],
     "It interprets the Constitution and hears the most important appeals."),
    ("What does a jury do?", "Decides whether a person accused of a serious crime is guilty", ["Makes new laws", "Chooses the judge", "Runs the prison"],
     "Juries are made up of ordinary citizens."),
    ("Who can serve on a jury?", "Australian citizens who are enrolled to vote", ["Anyone visiting Australia", "Only lawyers", "Only police officers"],
     "Jury service is a responsibility of citizenship."),
    ("What does ‘innocent until proven guilty’ mean?", "A person accused of a crime is treated as innocent unless a court finds them guilty", ["The police decide who is guilty",
     "Everyone accused is guilty", "Only citizens are innocent"], "This is called the presumption of innocence."),
    ("Are judges independent?", "Yes, they make decisions free from government control", ["No, they follow the Prime Minister’s orders", "Only in state courts",
     "Only in criminal cases"], "This protects the rule of law."),
    ("Which police force investigates crimes against federal law?", "The Australian Federal Police", ["Local councils", "State Governors", "The High Court"],
     "Each state and territory also has its own police force."),
    ("What number do you call in an emergency?", "000 (Triple Zero)", ["911", "999", "112 only from home phones"], "It connects you to police, fire or ambulance."),
    ("Is it acceptable to take the law into your own hands?", "No, report crimes to the police and let the courts decide", ["Yes, if the police are slow",
     "Yes, if you know the person is guilty", "Yes, in your own street"], "Australians support the rule of law."),
    ("Can the police arrest people without a reason?", "No, the police must act within the law", ["Yes, at any time", "Yes, if the person is not a citizen",
     "Yes, if they do not like the person"], "Police powers are set by law."),
    ("Who makes the laws that the courts apply?", "Parliaments", ["The police", "Religious leaders", "Juries"], "Courts apply and interpret the laws made by parliaments."),
]
LAW_TF = [
    "the highest court in Australia is [the High Court|the Federal Court|the Family Court|the Supreme Court of New South Wales]",
    "in an emergency, call [000|911|999|111]",
    "crimes against federal law are investigated by [the Australian Federal Police|local councils|the Governor-General|the Ombudsman]",
    "complaints about government departments can go to [the Ombudsman|the Speaker|the Electoral Commission|the Treasurer]",
    "workers who are underpaid can get help from [the Fair Work Ombudsman|the High Court|the Senate|the Governor-General]",
    "people who cannot afford a lawyer can ask for [legal aid|royal assent|a referendum|a pardon]",
    ("A person accused of a crime is innocent until proven guilty.", "A person accused of a crime is guilty until proven innocent."),
    ("Judges in Australia are independent of the government.", "Judges in Australia must follow the Prime Minister’s orders."),
    ("Everyone in Australia must obey the law.", "Visitors to Australia do not have to obey Australian law."),
    ("Juries are made up of ordinary citizens.", "Juries are made up of police officers."),
]


STATES = ["New South Wales", "Victoria", "Queensland", "Western Australia", "South Australia", "Tasmania"]
TERRS = ["the Australian Capital Territory", "the Northern Territory"]


def senate_maker(R, lv):
    if R.random() < 0.5:
        p = R.choice(STATES + TERRS)
        a = 2 if p in TERRS else 12
        w = [x for x in (2, 6, 12, 10, 4, 24) if x != a][:3]
        return item("How many senators does %s elect?" % p, str(a), [str(x) for x in w], "Each state elects 12 senators; each of the two major mainland territories elects 2.")
    pick = R.sample(STATES + TERRS, 2)
    a = sum(2 if p in TERRS else 12 for p in pick)
    w = sorted({x for x in (a + 10, a - 10, a + 2, a - 2, 24, 14, 4) if x > 0 and x != a})
    R.shuffle(w)
    return item("How many senators do %s and %s elect altogether?" % tuple(pick), str(a), [str(x) for x in w[:3]],
                "States elect 12 senators each and the two major mainland territories 2 each, so the answer is %d." % a)


def house_maker(R, lv):
    n = R.randrange(55, 100)
    q = "There are 150 seats in the House of Representatives. A party wins %d of them on its own. Can it form government on its own?" % n
    if n >= 76:
        return item(q, "Yes, it has a majority", ["No, it needs a majority in the Senate", "No, it needs the King’s approval", "No, it needs a referendum"],
                    "A majority is at least 76 of the 150 seats; %d is enough." % n)
    return item(q, "No, it needs the support of other members or a coalition", ["Yes, the biggest party always governs alone", "Yes, if the Governor-General agrees",
                "Yes, if it has most senators"], "A majority is at least 76 of the 150 seats; %d is not enough." % n)


TASK = [
    ("signs bills so that they become law", "the Governor-General"), ("is Commander-in-Chief of the Australian Defence Force", "the Governor-General"),
    ("presents the federal budget each year", "the Treasurer"), ("keeps order during debates in the House of Representatives", "the Speaker"),
    ("keeps order during debates in the Senate", "the President of the Senate"), ("leads the government of a state", "a Premier"),
    ("leads the government of a territory", "a Chief Minister"), ("represents the King in New South Wales", "the Governor of New South Wales"),
    ("represents the King in the Northern Territory", "the Administrator of the Northern Territory"), ("leads a local council", "a mayor"),
    ("leads the largest party that is not in government", "the Leader of the Opposition"), ("is Australia’s head of state", "the King"),
    ("decides whether a person accused of a serious crime is guilty", "a jury"), ("interprets the Australian Constitution", "the High Court"),
    ("runs federal elections", "the Australian Electoral Commission"), ("investigates complaints about government departments", "the Ombudsman"),
    ("leads the Cabinet", "the Prime Minister"), ("advises the King on who should be Governor-General", "the Prime Minister"),
    ("gives advice to ministers that is not political", "a public servant"), ("is responsible for one area of government, such as health", "a minister"),
]
JUR = [
    ("Australia", "the Prime Minister", "the Governor-General"), ("New South Wales", "the Premier", "the Governor"), ("Victoria", "the Premier", "the Governor"),
    ("Queensland", "the Premier", "the Governor"), ("Western Australia", "the Premier", "the Governor"), ("South Australia", "the Premier", "the Governor"),
    ("Tasmania", "the Premier", "the Governor"), ("the Northern Territory", "the Chief Minister", "the Administrator"),
    ("the Australian Capital Territory", "the Chief Minister", None),
]


def jur_maker(R, lv):
    j, lead, rep = R.choice(JUR)
    cp = lambda t: t[:1].upper() + t[1:]
    if rep is None or R.random() < 0.55:
        w = [x for x in ("the Prime Minister", "the Premier", "the Chief Minister", "the Governor", "the Mayor") if x != lead]
        R.shuffle(w)
        return item("What is the title of the leader of the government of %s?" % j, cp(lead), [cp(x) for x in w[:3]], "The government of %s is led by %s." % (j, lead))
    w = [x for x in ("the Governor-General", "the Governor", "the Administrator", "the Premier", "the Chief Justice") if x != rep]
    R.shuffle(w)
    return item("Who represents the King in %s?" % j, cp(rep), [cp(x) for x in w[:3]], "In %s the King is represented by %s." % (j, rep))


def scen(rows):
    def f(R, lv):
        t, a, w = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(t, a, w[:3], "%s %s." % (t, a))
    return f


def level_maker(R, lv):
    t, k = R.choice(LEVELCASE)
    names = {"f": "The federal (Australian) Government", "s": "The state or territory government", "l": "The local council"}
    a = names[k]
    w = [v for x, v in names.items() if x != k] + ["The High Court"]
    return item("Which level of government is mainly responsible for this? <i>%s</i>" % t, a, w, "%s is mainly the responsibility of %s." % (t[:1].upper() + t[1:], a[:1].lower() + a[1:]))


LEVELCASE = [
    ("issuing passports", "f"), ("deciding who can migrate to Australia", "f"), ("the army, navy and air force", "f"), ("printing money", "f"),
    ("collecting income tax", "f"), ("pensions and other social security payments", "f"), ("making agreements with other countries", "f"), ("the postal service", "f"),
    ("running public hospitals", "s"), ("running public schools", "s"), ("the police force in a state", "s"), ("trains and buses in a city", "s"),
    ("driver licences", "s"), ("national parks in a state", "s"), ("ambulance services", "s"),
    ("collecting household rubbish", "l"), ("local parks and playgrounds", "l"), ("local libraries", "l"), ("approving plans to build a house", "l"),
    ("registering dogs and cats", "l"), ("repairing local streets and footpaths", "l"),
]

UNITS = [
    U("the-constitution-and-levels-of-government", 1, "The Constitution and Levels of Government: Australian Citizenship Test", "Constitution and Government Levels",
      "Australian citizenship test practice on the Australian Constitution, referendums and the double majority, federation, and the federal, state and territory, and local levels of government.",
      "Three levels; change only by referendum", "The Constitution (1901), referendums and the double majority, the High Court, and who does what at federal, state and local level.",
      "The Australian Constitution and the three levels of government",
      ["The <b>Constitution</b> came into force on <b>1 January 1901</b>. It can only be changed by a <b>referendum</b> with a <b>double majority</b>.",
       "Australia has <b>three levels of government</b>: federal (Australian Government), state or territory, and local councils.",
       "Know <b>who does what</b>: federal (defence, immigration, tax, currency), state (schools, hospitals, police, transport), local (rubbish, parks, libraries)."],
      [("Who runs public hospitals: the federal government, the state or the local council?", ["The federal government helps to fund them", "States and territories run them"],
        "The state or territory government")],
      ["Thinking Parliament can change the Constitution on its own; it needs a referendum.", "Thinking local councils run the police; police are a state responsibility.",
       "Forgetting that a referendum needs a majority of states too."],
      [("Why is the Constitution hard to change?", "A referendum must pass with a double majority, so changes need wide support across the country and the states."),
       ("Are territories the same as states?", "No. Territories have their own parliaments, but the federal Parliament can make laws that override them.")],
      dict(qa=CON_QA, tf=CON_TF, topic="the Constitution and government", w_roman=3, w_count=2),
      [(18, level_maker), (18, C.pairs(px(CON_PAIRS), "What is %s?", "What is this: %s?", "%s: %s."))] + grp(G_LEVEL, 22, 14)),
    U("parliament-and-elections", 2, "Parliament and Elections: Australian Citizenship Test", "Parliament and Elections",
      "Australian citizenship test practice on the Senate and the House of Representatives, how government is formed, how laws are made, preferential voting and federal elections.",
      "Government is formed in the House", "The Senate (76) and the House of Representatives, forming government, bills and royal assent, preferential voting and the Electoral Commission.",
      "The federal Parliament and elections",
      ["Parliament has <b>two houses</b>: the <b>Senate</b> (76 senators: 12 per state, 2 per major territory) and the <b>House of Representatives</b> (one member per electorate).",
       "The party or coalition with a majority in the <b>House of Representatives</b> forms the government; its leader becomes <b>Prime Minister</b>.",
       "A bill must pass <b>both houses</b> and get <b>royal assent</b>. For the House you vote by <b>numbering the candidates</b> in order of preference."],
      [("How many senators are there altogether?", ["6 states × 12 = 72", "2 territories × 2 = 4"], "76")],
      ["Thinking Australians vote directly for the Prime Minister; they vote for local members.", "Thinking government is formed in the Senate; it is formed in the House.",
       "Putting only a tick on the House ballot paper; you must number the boxes."],
      [("How often are there federal elections?", "Usually about every three years, because the House of Representatives has a term of up to three years."),
       ("What happens if no party has a majority?", "Parties and independents may agree to support a government, or parties may form a coalition.")],
      dict(qa=PARL_QA, tf=PARL_TF, topic="Parliament and elections", w_roman=2, w_count=1),
      [(24, C.pairs(px(PARL_PAIRS), "What is %s?", "What is this called: %s?", "%s: %s.")), (16, senate_maker), (14, house_maker)] + grp(G_PARL, 18, 12)),
    U("the-king-governor-general-and-executive", 3, "Head of State and the Executive: Australian Citizenship Test", "Head of State and Executive",
      "Australian citizenship test practice on the constitutional monarchy, the King and the Governor-General, the Prime Minister, Premiers and Chief Ministers, ministers and the Cabinet.",
      "The King reigns; elected ministers govern", "Australia’s head of state, the Governor-General and state Governors, the Prime Minister and Cabinet, Premiers, Chief Ministers and public servants.",
      "Australia’s head of state and the executive government",
      ["Australia is a <b>constitutional monarchy</b>. The <b>King</b> is head of state, represented by the <b>Governor-General</b> (and by a <b>Governor</b> in each state).",
       "The <b>Prime Minister</b> leads the federal government and the <b>Cabinet</b>. A state is led by a <b>Premier</b>; a territory by a <b>Chief Minister</b>.",
       "The Governor-General signs bills (royal assent) and acts on the advice of the government."],
      [("Who leads the government of the Northern Territory?", ["States have Premiers", "Territories have Chief Ministers"], "The Chief Minister")],
      ["Mixing up the Governor-General (represents the King) and the Prime Minister (leads the government).", "Calling the leader of a territory a Premier; it is a Chief Minister.",
       "Thinking the Governor-General is elected; the King appoints them on the Prime Minister’s advice."],
      [("Does the King make decisions for Australia?", "No. The King and the Governor-General act on the advice of Australia’s elected ministers."),
       ("Do I need to know the current Prime Minister?", "The test asks about roles, but it is useful to know who the current Prime Minister and Governor-General are.")],
      dict(qa=EXEC_QA, tf=EXEC_TF, topic="the head of state and the executive", w_roman=2, w_count=1),
      [(24, C.people(ROLE, "Who %s?", "What does %s do?")), (22, C.pairs([(a, b, "x") for a, b in TASK], "Who %s?", None, "%s: %s.")), (16, jur_maker), (20, C.limit(C.match([(b, a) for a, b in TASK if b not in ("the Governor-General", "the Prime Minister")] + [(a, b) for a, b, _ in ROLE if a in ("the Governor-General", "the Prime Minister")], "Match each person or body with its job."), 330))] + grp(G_EXEC, 18, 12)),
    U("the-law-and-the-courts", 4, "The Law and the Courts: Australian Citizenship Test", "The Law and the Courts",
      "Australian citizenship test practice on the courts, the High Court, juries, the presumption of innocence, the police, legal aid, the Ombudsman and calling 000.",
      "Innocent until proven guilty", "Courts and judges, juries, the presumption of innocence, federal and state police, legal aid, the Ombudsman, the Fair Work Ombudsman and 000.",
      "The law, the courts and the police in Australia",
      ["Parliaments make laws; <b>courts</b> apply them; the <b>High Court</b> is the highest court. Judges are <b>independent</b>.",
       "A person is <b>innocent until proven guilty</b>. In serious criminal cases a <b>jury</b> of ordinary citizens decides guilt.",
       "Police: the <b>Australian Federal Police</b> (federal law) and state and territory police. In an emergency call <b>000</b>."],
      [("Someone is injured in a car crash. What number do you call?", ["Australia’s emergency number is 000", "It connects police, fire and ambulance"], "000")],
      ["Thinking 911 works in Australia; the emergency number is 000.", "Thinking judges follow the government’s orders; they are independent.",
       "Thinking only lawyers serve on juries; ordinary citizens do."],
      [("Where can I get free legal help?", "Legal aid, community legal centres and the Fair Work Ombudsman (for work problems) can help."),
       ("Can I complain about a government decision?", "Yes. The Ombudsman investigates complaints about government departments.")],
      dict(qa=LAW_QA, tf=LAW_TF, topic="the law and the courts", w_roman=3, w_count=2),
      [(22, C.pairs(px(LAW_PAIRS), "What is %s?", "What is this: %s?", "%s: %s.")), (14, scen(LAW_SC))] + grp(G_LAW, 18, 12)),
]
