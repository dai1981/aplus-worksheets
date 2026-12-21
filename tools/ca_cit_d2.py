# -*- coding: utf-8 -*-
"""Canadian citizenship test practice, part 2: government and rights (drv.py ca-cit government-and-rights)."""
import drv
import uk_life_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("ca-cit", *a, **k)


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


# ================================================================ 1. rights and responsibilities
G_FREEDOM = {
    "a fundamental freedom in the Charter": ["freedom of conscience and religion", "freedom of thought, belief, opinion and expression", "freedom of peaceful assembly",
                                             "freedom of association", "freedom of speech and of the press"],
    "a responsibility of citizenship": ["obeying the law", "taking responsibility for oneself and one’s family", "serving on a jury when called",
                                        "voting in elections", "helping others in the community", "protecting our heritage and environment"],
    "something that is not required of Canadian citizens": ["joining a political party", "serving in the military", "belonging to a religion", "owning property",
                                                            "speaking both official languages"],
}
G_FREEDOM["a section of the Charter of Rights and Freedoms"] = ["mobility rights", "Aboriginal peoples’ rights", "official language rights",
    "minority language education rights", "multiculturalism", "equality rights", "democratic rights", "legal rights"]
G_CRIME = {
    "a crime in Canada": ["spousal abuse", "forced marriage", "‘honour killings’", "female genital mutilation", "hate propaganda", "drinking and driving"],
    "a right protected in Canada": ["practising your religion", "saying your opinion in public", "moving to another province", "joining a union",
                                    "running for public office", "meeting peacefully with others"],
}
RIGHTS_PAIRS = [
    ("mobility rights", "Canadians can live and work anywhere in Canada, and enter and leave the country freely"),
    ("Aboriginal peoples’ rights", "the rights guaranteed in the Charter do not take away from any Aboriginal treaty or other rights"),
    ("official language rights", "French and English have equal status in Parliament and the federal government"),
    ("minority language education rights", "French- and English-speaking minorities can be educated in their own language"),
    ("multiculturalism", "Canadians celebrate the gift of one another’s presence and respect pluralism"),
    ("equality rights", "everyone is equal before the law, and women and men are equal"),
    ("democratic rights", "every citizen has the right to vote in elections and to run for office"),
    ("legal rights", "everyone has the right to life, liberty and security, and to a fair trial"),
    ("habeas corpus", "the right to challenge being detained by the state"),
    ("the rule of law", "everyone, including the government and the police, must obey the law"),
]
RIGHTS_QA = [
    ("Where do Canadian rights and freedoms come from?", "From many sources, including Magna Carta, the common law and the Charter", ["Only from the Charter of 1982",
     "Only from the British North America Act", "Only from the King’s orders"], "Magna Carta (1215) is the oldest of these sources."),
    ("When was the Canadian Charter of Rights and Freedoms added to the Constitution?", "In 1982", ["In 1867", "In 1215", "In 1960"],
     "The first words of the Charter are ‘Whereas Canada is founded upon principles that recognize the supremacy of God and the rule of law’."),
    ("What does ‘habeas corpus’ mean?", "The right to challenge unlawful detention by the state", ["The right to vote", "The right to own property",
     "The right to speak both official languages"], "It comes from English common law."),
    ("What is the rule of law?", "Everyone, including the government, must obey the law", ["Judges may make any law they like", "The police decide what is legal",
     "The Prime Minister is above the law"], "No one is above the law."),
    ("Is military service compulsory in Canada?", "No, but serving in the Canadian Forces is a noble way to contribute", ["Yes, for all men at 18", "Yes, for all citizens for two years",
     "Yes, for new citizens only"], "Canadians can also serve in the reserves or in their community."),
    ("Which of these is a responsibility of citizenship?", "Serving on a jury when called", ["Joining a political party", "Learning to play hockey", "Owning a house"],
     "Being a juror is a privilege and a legal duty."),
    ("Why is it important to vote?", "Voting is a right and a responsibility of citizenship", ["It is the only way to get a passport", "It is required to keep your job",
     "It is the only way to pay taxes"], "Citizens 18 and over can vote in federal, provincial and municipal elections."),
    ("Which document protects mobility rights?", "The Canadian Charter of Rights and Freedoms", ["The Quebec Act", "The Official Languages Act only", "Magna Carta"],
     "Mobility rights let Canadians live and work anywhere in Canada."),
    ("What does equality of women and men mean in Canada?", "Men and women are equal under the law", ["Men make all family decisions", "Women cannot hold public office",
     "Only men can serve on a jury"], "Violence against women, such as spousal abuse or forced marriage, is a crime in Canada."),
    ("What are you promising when you take the Oath of Citizenship?", "To be loyal to the King and to obey the laws of Canada", ["To join the armed forces",
     "To give up all other languages", "To vote for the governing party"], "The Oath also includes recognising the rights of Indigenous peoples."),
    ("Who is named in the Oath of Citizenship as Canada’s head of state?", "King Charles III", ["The Prime Minister", "The Governor General", "The Chief Justice"],
     "In Canada the Sovereign is personally a symbol of Canada."),
    ("Which part of the Constitution guarantees treaty rights?", "Section 35 of the Constitution Act, 1982", ["The Quebec Act of 1774", "The Official Languages Act",
     "The Statute of Westminster"], "It recognises and affirms the existing Aboriginal and treaty rights."),
    ("What is one way to help others in your community?", "Volunteering", ["Refusing to vote", "Avoiding jury duty", "Ignoring the law"],
     "Volunteering is an excellent way to make a contribution."),
    ("What does taking responsibility for yourself and your family mean?", "Getting a job and taking care of your family", ["Joining the army", "Paying no taxes",
     "Having the government pay for everything"], "Work is honourable and contributes to Canada’s prosperity."),
]
RIGHTS_TF = [
    "the Charter of Rights and Freedoms was added to the Constitution in [1982|1867|1960|1999]",
    "Magna Carta was signed in [1215|1867|1982|1759]",
    "the right to challenge unlawful detention is called [habeas corpus|the rule of law|responsible government|multiculturalism]",
    "Canadians must be [18|16|21|25] or older to vote in federal elections",
    "military service in Canada is [not compulsory|compulsory for all men|compulsory for new citizens|required for all citizens]",
    "the right to live and work anywhere in Canada is called [mobility rights|democratic rights|legal rights|equality rights]",
    "French and English have equal status in [Parliament and the federal government|every city council|only Quebec|only New Brunswick]",
    "serving on [a jury|a city council|the Senate|the Supreme Court] is a legal duty when called",
    ("In Canada, men and women are equal under the law.", "In Canada, men have more rights than women under the law."),
    ("Canada’s laws do not accept spousal abuse, ‘honour killings’ or forced marriage.", "Canada’s laws allow forced marriage if the families agree."),
    ("Obeying the law is a responsibility of every Canadian.", "Obeying the law is optional for Canadian citizens."),
    ("Canadians are free to choose their religion or to have no religion.", "Canadians must belong to the Christian faith."),
    ("Everyone in Canada, including the police, must obey the law.", "The police in Canada are above the law."),
    ("Canadians are free to express their opinions, within the law.", "Canadians may not criticise the government."),
    ("Protecting the environment is part of the responsibilities of citizenship.", "Protecting the environment is a task only for the government."),
]

# ================================================================ 2. how Canadians govern themselves
ROLE = [
    ("the King", "is Canada’s head of state", "r"),
    ("the Governor General", "represents the Sovereign in Canada", "r"),
    ("a Lieutenant Governor", "represents the Sovereign in a province", "r"),
    ("a Commissioner", "represents the federal government in a territory", "r"),
    ("the Prime Minister", "is the head of the federal government", "r"),
    ("a Premier", "is the head of a provincial or territorial government", "r"),
    ("a mayor or reeve", "is the head of a municipal government", "r"),
    ("a senator", "is appointed and serves until the age of 75", "r"),
    ("a Member of Parliament", "is elected to represent a riding in the House of Commons", "r"),
    ("a Cabinet minister", "runs a federal government department", "r"),
    ("the Speaker", "keeps order in the House of Commons", "r"),
    ("a councillor", "is elected to a city or town council", "r"),
]
G_LEVEL = {
    "a federal responsibility": ["national defence", "foreign policy", "the currency", "citizenship", "criminal law", "navigation and shipping",
                                 "interprovincial trade and communications"],
    "a provincial responsibility": ["education", "health care", "natural resources", "property and civil rights", "highways", "municipal government"],
    "a municipal responsibility": ["local policing", "firefighting", "snow removal", "recycling", "local public transit", "water and sewer services"],
}
G_PARL = {
    "a part of Parliament": ["the Sovereign", "the Senate", "the House of Commons"],
    "a branch of government": ["the executive branch", "the legislative branch", "the judicial branch"],
    "a feature of Canada’s system of government": ["federal state", "parliamentary democracy", "constitutional monarchy"],
}
GOV_PAIRS = [
    ("federal state", "Canada has a national government and provincial and territorial governments"),
    ("parliamentary democracy", "the people elect representatives to make the laws"),
    ("constitutional monarchy", "the Sovereign is head of state and the elected government governs"),
    ("responsible government", "the Cabinet must keep the support of a majority of elected MPs"),
    ("royal assent", "the final step before a bill becomes law"),
    ("a bill", "a proposed law that is read three times"),
    ("the Cabinet", "the ministers chosen by the Prime Minister"),
    ("a vote of confidence", "a vote that shows whether the House supports the government"),
]
GOV_QA = [
    ("What are the three parts of Parliament?", "The Sovereign, the Senate and the House of Commons", ["The Prime Minister, the Cabinet and the courts",
     "The Senate, the courts and the police", "The provinces, the territories and the cities"], "Parliament makes federal laws."),
    ("Who is Canada’s head of state?", "The King", ["The Prime Minister", "The Governor General", "The Chief Justice"], "The Sovereign is represented in Canada by the Governor General."),
    ("Who represents the King in Canada?", "The Governor General", ["The Prime Minister", "The Speaker", "A Premier"],
     "The Governor General is appointed by the Sovereign on the advice of the Prime Minister, usually for five years."),
    ("Who represents the King in each province?", "A Lieutenant Governor", ["A Premier", "A mayor", "A senator"], "Territories have Commissioners instead."),
    ("Who is the head of the government of Canada?", "The Prime Minister", ["The Governor General", "The King", "The Speaker"],
     "The Prime Minister chooses the Cabinet ministers."),
    ("Who appoints senators?", "The Governor General, on the advice of the Prime Minister", ["The voters in each province", "The House of Commons",
     "The Supreme Court"], "Senators serve until the age of 75."),
    ("How many seats are there in the House of Commons?", "343", ["308", "105", "151"], "Each seat is an electoral district, also called a riding."),
    ("How many senators are there?", "105", ["343", "75", "120"], "Seats in the Senate are divided among the regions."),
    ("What must happen for a bill to become law?", "It must pass three readings in each House and receive royal assent", ["The Prime Minister must sign it",
     "It must win a referendum", "The Supreme Court must approve it"], "Royal assent is given by the Governor General."),
    ("Who makes the laws in each province?", "The provincial legislature", ["The Governor General", "The Supreme Court", "The federal Senate"],
     "The legislature may be called the National Assembly or House of Assembly."),
    ("What is the head of a provincial government called?", "The Premier", ["The Governor", "The Commissioner", "The Mayor"],
     "The Premier plays a role like that of the Prime Minister."),
    ("Which three territories does Canada have?", "Yukon, the Northwest Territories and Nunavut", ["Yukon, Labrador and Nunavut", "Nunavut, Manitoba and Yukon",
     "The Northwest Territories, Alberta and Yukon"], "Territories get some powers from Parliament, not from the Constitution."),
    ("What is the Official Opposition?", "The party with the second-largest number of seats, which challenges the government", ["The party that forms the government",
     "The Senate", "The Supreme Court"], "Opposition parties hold the government to account."),
    ("What happens if the government loses a confidence vote?", "It must resign, or an election is called", ["Nothing changes", "The Senate takes over",
     "The King becomes Prime Minister"], "This is responsible government."),
    ("What is a minority government?", "A government whose party holds less than half the seats in the House of Commons", ["A government formed by the Senate",
     "A government with all the seats", "A government of the territories only"], "It needs support from other parties to stay in power."),
    ("Which level of government is responsible for education?", "Provincial governments", ["The federal government", "Municipal governments only",
     "The Senate"], "Provinces are responsible for education, health and natural resources."),
    ("Which level of government is responsible for national defence?", "The federal government", ["Provincial governments", "Municipal governments",
     "Band councils"], "Defence, foreign policy and the currency are federal."),
    ("Which responsibilities are shared by the federal and provincial governments?", "Agriculture and immigration", ["Defence and currency", "Education and health only",
     "Snow removal and recycling"], "The Constitution gives these to both levels."),
    ("How do First Nations govern their communities?", "Through band chiefs and councillors", ["Through Lieutenant Governors", "Through the Senate only",
     "Through provincial Premiers"], "They make decisions about housing, schools and other services in their communities."),
]
GOV_TF = [
    "there are [343|308|105|338] seats in the House of Commons",
    "there are [105|343|75|100] seats in the Senate",
    "senators serve until the age of [75|65|70|80]",
    "the Sovereign is represented in a province by a [Lieutenant Governor|Premier|Commissioner|senator]",
    "the head of a provincial government is the [Premier|Lieutenant Governor|Governor General|mayor]",
    "a bill must pass [three|two|four|five] readings in each House",
    "the final step before a bill becomes law is [royal assent|a referendum|a Supreme Court ruling|a vote in the provinces]",
    "Canada has [three|two|four|five] territories",
    "education is mainly a [provincial|federal|municipal|territorial] responsibility",
    "the currency is a [federal|provincial|municipal|shared] responsibility",
    "agriculture and immigration are [shared by the federal and provincial governments|only federal|only municipal|only provincial]",
    ("Canada is a federal state, a parliamentary democracy and a constitutional monarchy.", "Canada is a republic with an elected president."),
    ("The Prime Minister selects the Cabinet ministers.", "The Cabinet ministers are elected directly by all voters."),
    ("The Governor General gives royal assent to bills.", "The Prime Minister gives royal assent to bills."),
    ("Municipal governments are responsible for things like snow removal and firefighting.", "Municipal governments are responsible for national defence."),
    ("The Senate is called the chamber of ‘sober second thought’.", "The Senate is elected by the people every four years."),
    ("A government must keep the support of a majority in the House of Commons.", "A government can stay in power even if the House of Commons votes against it."),
]

# ================================================================ 3. federal elections and voting
G_VOTE = {
    "something you need to vote in a federal election": ["to be a Canadian citizen", "to be at least 18 years old on election day", "to be on the voters’ list",
                                                          "to show proof of identity and address"],
    "something that is not required to vote": ["to own property", "to be born in Canada", "to belong to a political party", "to speak French and English",
                                               "to have lived in Canada for 20 years"],
    "a way to vote": ["at your polling station on election day", "at an advance poll", "by special ballot", "at an Elections Canada office"],
}
VOTE_PAIRS = [
    ("an electoral district", "a geographical area represented by a Member of Parliament; also called a riding"),
    ("a secret ballot", "no one can watch you vote or see how you voted"),
    ("the voters’ list", "the list of the names of people who can vote, prepared by Elections Canada"),
    ("a voter information card", "a card that tells you when and where to vote"),
    ("an advance poll", "a chance to vote before election day"),
    ("a candidate", "a person who runs in an election to represent a riding"),
    ("Elections Canada", "the independent agency that runs federal elections"),
    ("a majority government", "a government whose party holds at least half of the seats"),
    ("a minority government", "a government whose party holds fewer than half of the seats"),
]
VOTE_QA = [
    ("Who can vote in a federal election?", "Canadian citizens who are at least 18 years old on election day", ["Everyone living in Canada",
     "Permanent residents who pay taxes", "Citizens who are 16 or older"], "Your name must also be on the voters’ list."),
    ("What is an electoral district?", "An area represented by a Member of Parliament", ["A province", "A city council", "A federal court"],
     "It is also called a riding or a constituency."),
    ("How many electoral districts are there in Canada?", "343", ["105", "308", "13"], "Each district elects one MP to the House of Commons."),
    ("What is a secret ballot?", "No one can watch you vote, and you do not have to tell anyone how you voted", ["You vote out loud in front of others",
     "Your employer chooses for you", "Only the candidates can see your vote"], "The secret ballot is a right protected by law."),
    ("Who runs federal elections?", "Elections Canada", ["The Prime Minister", "The governing party", "The RCMP"],
     "It is an independent, non-partisan agency."),
    ("Can your employer stop you from voting?", "No; the law gives you time off to vote", ["Yes, if you work full time", "Yes, if the company is busy", "Yes, if you are new"],
     "Employers must give employees three consecutive hours to vote on election day."),
    ("What should you do if you do not receive a voter information card?", "Contact Elections Canada", ["Wait for the next election", "Ask a political party to vote for you",
     "Go to the police"], "You can also register at the polling station."),
    ("When are federal elections held?", "On a fixed date every four years, unless an earlier election is called", ["Every year in January", "Whenever the King decides",
     "Every ten years"], "An election must be held at least every five years under the Constitution."),
    ("Who becomes Prime Minister after an election?", "Usually the leader of the party with the most seats in the House of Commons", ["The candidate with the most votes in Canada",
     "The oldest MP", "The Governor General"], "That party forms the government."),
    ("Which party becomes the Official Opposition?", "The party with the second-most seats", ["The party with the fewest seats", "The party chosen by the Senate",
     "The party chosen by the Prime Minister"], "It has an important role in holding the government to account."),
    ("Must you tell anyone how you voted?", "No, the vote is secret", ["Yes, your employer", "Yes, the police", "Yes, the candidates"],
     "Family, friends and others may ask, but you do not have to tell them."),
    ("Can a Canadian citizen who is 17 years old vote in a federal election?", "No, voters must be at least 18 on election day", ["Yes, with a parent", "Yes, at an advance poll",
     "Yes, if they have a job"], "The minimum voting age is 18."),
    ("Who can be a candidate in a federal election?", "A Canadian citizen who is at least 18 years old", ["Only members of a party", "Only people born in Canada",
     "Only people who own a business"], "Candidates can run for a party or as independents."),
    ("What are provincial and municipal elections?", "Elections for the provincial legislature and for local councils", ["Elections for the Senate",
     "Elections for judges", "Elections for the Governor General"], "Each level of government has its own elections."),
]
VOTE_TF = [
    "you must be at least [18|16|21|25] years old on election day to vote",
    "federal elections are run by [Elections Canada|the Prime Minister|the Senate|the RCMP]",
    "employers must give employees [three consecutive hours|one day|thirty minutes|one week] to vote",
    "an electoral district is also called a [riding|province|county|region]",
    "an election must be held at least every [five|four|three|ten] years under the Constitution",
    "the party with the second-most seats becomes the [Official Opposition|government|Senate|Cabinet]",
    "the voters’ list is prepared by [Elections Canada|the political parties|city councils|the courts]",
    ("Voting in Canada is done by secret ballot.", "In Canada you must tell officials who you voted for."),
    ("You can vote before election day at an advance poll.", "In Canada you can only vote on election day itself."),
    ("Only Canadian citizens can vote in federal elections.", "Permanent residents can vote in federal elections."),
    ("A majority government holds at least half of the seats in the House of Commons.", "A majority government holds fewer than half of the seats."),
    ("A person can run in an election as an independent, without a party.", "Only members of political parties can run in federal elections."),
    ("Canadians do not have to tell anyone how they voted.", "Canadians must tell their employer how they voted."),
]

# ================================================================ 4. the justice system
G_JUST = {
    "a principle of the justice system": ["presumption of innocence", "due process", "equality before the law", "the rule of law", "the right to a fair trial"],
    "a police service in Canada": ["the RCMP", "the Ontario Provincial Police", "the Sûreté du Québec", "a city police service"],
    "a court in Canada": ["the Supreme Court of Canada", "the Federal Court", "a provincial court", "a small claims court", "a superior court", "a family court",
                          "a traffic court", "a youth court"],
    "something that is not part of the justice system": ["the Senate", "Elections Canada", "a city council", "the Bank of Canada", "a political party"],
}
G_HELP = {
    "a way to get legal help": ["legal aid", "a lawyer", "a community legal clinic", "a law society referral service"],
    "something the police may do": ["arrest someone suspected of a crime", "give a ticket for breaking the law", "investigate a crime", "help in an emergency"],
}
JUST_PAIRS = [
    ("the Supreme Court of Canada", "the highest court in Canada"),
    ("the Federal Court of Canada", "deals with matters about the federal government"),
    ("a small claims court", "settles civil cases about small amounts of money"),
    ("legal aid", "helps people who cannot afford a lawyer"),
    ("due process", "the government must respect all the legal rights a person has"),
    ("presumption of innocence", "everyone is innocent until proven guilty"),
    ("the RCMP", "enforces federal laws throughout Canada"),
    ("the Sûreté du Québec", "is the provincial police force in Quebec"),
    ("the Ontario Provincial Police", "is the provincial police force in Ontario"),
]
JUST_QA = [
    ("What is the highest court in Canada?", "The Supreme Court of Canada", ["The Federal Court", "The Senate", "The provincial court"],
     "It hears appeals from the other courts."),
    ("What does ‘presumption of innocence’ mean?", "Everyone is innocent until proven guilty", ["Everyone is guilty until proven innocent",
     "The police decide who is guilty", "Only citizens have rights in court"], "It is a basic principle of Canadian justice."),
    ("What does ‘due process’ mean?", "The government must respect all the legal rights a person has", ["The police can act without rules",
     "Judges must follow the government’s orders", "Courts must decide quickly"], "It protects everyone from unfair treatment."),
    ("Which police force enforces federal laws throughout Canada?", "The Royal Canadian Mounted Police (RCMP)", ["The Ontario Provincial Police",
     "The Sûreté du Québec", "A city police service"], "The RCMP also serves as the provincial police in all provinces except Ontario and Quebec, and in the territories."),
    ("Which provinces have their own provincial police forces?", "Ontario and Quebec", ["British Columbia and Alberta", "Manitoba and Saskatchewan",
     "Nova Scotia and New Brunswick"], "The RCMP is the provincial police in the other provinces."),
    ("What can you do if you have a problem with the police?", "Contact the police service to discuss it, or make a complaint", ["Ignore all police instructions",
     "Leave the country", "Write to the King"], "You can contact the police to discuss a concern."),
    ("What should you do if you cannot afford a lawyer?", "Ask for legal aid", ["Represent the police", "Pay a fine", "Skip the court date"],
     "Legal aid services are available in most communities."),
    ("Who can you trust to help in an emergency, an accident or a crime?", "The police", ["Your landlord", "A political party", "A bank"],
     "In an emergency, call 9-1-1."),
    ("What does the justice system do?", "It guarantees everyone due process under the law", ["It makes the laws", "It chooses the Prime Minister",
     "It collects taxes"], "Courts settle disputes, and police enforce the law."),
    ("What kind of courts settle disputes about small amounts of money?", "Small claims courts", ["The Supreme Court of Canada", "The Senate", "Military courts"],
     "They are a simple, low-cost way to settle disputes."),
    ("Is anyone above the law in Canada?", "No, the law applies to everyone, including the government and the police", ["Yes, the Prime Minister",
     "Yes, judges", "Yes, senators"], "This is the rule of law."),
    ("What number do you call in an emergency?", "9-1-1", ["1-1-1", "9-9-9", "1-1-2 only"], "In most of Canada, 9-1-1 connects to police, fire and ambulance."),
]
JUST_TF = [
    "the highest court in Canada is [the Supreme Court of Canada|the Federal Court|the Senate|the House of Commons]",
    "the RCMP is the [national|municipal|provincial in Ontario only|private] police force",
    "the provincial police force in Quebec is [the Sûreté du Québec|the RCMP|the OPP|a city police service]",
    "people who cannot afford a lawyer can ask for [legal aid|royal assent|a senator|a referendum]",
    "in an emergency in most of Canada, call [9-1-1|1-1-1|9-9-9|1-0-1]",
    "everyone is innocent until proven [guilty|rich|famous|old] in a court",
    ("Canadian courts are independent of the government.", "Judges in Canada must follow the orders of the Prime Minister."),
    ("The police are there to keep people safe and enforce the law.", "In Canada, the police can arrest anyone without any reason."),
    ("Everyone in Canada has the right to a fair trial.", "Only Canadian citizens have the right to a fair trial."),
    ("You can make a complaint if you have a problem with the police.", "It is illegal to complain about the police in Canada."),
    ("Small claims courts settle disputes about small amounts of money.", "Small claims courts decide murder cases."),
]


NAMES = ["Amir", "Priya", "Lucas", "Mei", "Olivia", "Daniel", "Fatima", "Noah", "Sofia", "Jin", "Grace", "Mateo", "Aisha", "Ethan", "Chloé", "Raj"]


def vote_maker(R, lv):
    n = R.choice(NAMES)
    st = R.choice(["c", "c", "c", "pr", "v", "s"])
    age = R.choice([16, 17, 18, 19, 22, 30, 45, 67, 81])
    stt = {"c": "a Canadian citizen", "pr": "a permanent resident", "v": "a visitor from another country", "s": "an international student"}[st]
    q = "%s is %d years old and is %s. Can %s vote in a federal election?" % (n, age, stt, n)
    if st != "c":
        a = "No, only Canadian citizens can vote"
        w = ["Yes, everyone who lives in Canada can vote", "Yes, after one year in Canada", "No, because of the age"] if age >= 18 else \
            ["Yes, everyone who lives in Canada can vote", "Yes, with a parent", "Yes, at an advance poll"]
    elif age < 18:
        a = "No, voters must be at least 18 on election day"
        w = ["Yes, all citizens can vote", "Yes, at an advance poll", "Yes, with a parent’s permission"]
    else:
        a = "Yes, if %s is on the voters’ list or registers" % n
        w = ["No, only people born in Canada can vote", "No, only members of a party can vote", "No, only property owners can vote"]
    return item(q, a, w, "To vote you must be a Canadian citizen, at least 18 years old on election day, and on the voters’ list (you can register at the polling station).")


def seats_maker(R, lv):
    s = R.randrange(100, 250)
    q = "There are 343 seats in the House of Commons. The party with the most seats wins %d of them. What kind of government will it form?" % s
    if s >= 172:
        a, w = "A majority government", ["A minority government", "A coalition of the Senate", "No government until the next election"]
    else:
        a, w = "A minority government", ["A majority government", "A coalition of the Senate", "No government until the next election"]
    return item(q, a, w, "A majority needs at least 172 of the 343 seats (more than half). %d is %s than that." % (s, "more" if s >= 172 else "fewer"))


WHO_J = [
    ("Someone has broken into your home.", "Call the police"), ("There is a fire in your building.", "Call 9-1-1"),
    ("You need a lawyer but cannot pay for one.", "Contact legal aid"), ("A shop owes you $300 and will not pay.", "Go to small claims court"),
    ("You think a police officer treated you unfairly.", "Make a complaint about the officer"), ("You are called for jury duty.", "Serve on the jury if you are able"),
    ("You see a car crash where people are hurt.", "Call 9-1-1"), ("You are not sure of your legal rights at work.", "Ask a lawyer or a community legal clinic"),
]


def who_j(R, lv):
    t, a = R.choice(WHO_J)
    pool = sorted({b for _, b in WHO_J if b != a})
    R.shuffle(pool)
    return item("%s What should you do?" % t, a, pool[:3], "%s %s." % (t, a))


def law_maker(R, lv):
    t, k = R.choice(LAWCASE)
    a = {"f": "The federal government", "p": "The provincial government", "m": "The municipal government"}[k]
    w = [x for x in ("The federal government", "The provincial government", "The municipal government") if x != a] + ["The Supreme Court"]
    e = {"f": "This is a federal responsibility.", "p": "This is a provincial responsibility.", "m": "This is a municipal responsibility."}[k]
    return item("Which level of government is mainly responsible for this? <i>%s</i>" % t, a, w, e)


LAWCASE = [
    ("printing Canada’s money", "f"), ("deciding who can become a citizen", "f"), ("Canada’s army, navy and air force", "f"), ("signing treaties with other countries", "f"),
    ("the criminal law", "f"), ("the post office", "f"), ("ships and navigation", "f"), ("passports", "f"),
    ("running public schools", "p"), ("hospitals and health care", "p"), ("forests, mines and other natural resources", "p"), ("driver’s licences", "p"),
    ("provincial highways", "p"), ("rules for setting up city councils", "p"),
    ("clearing snow from local streets", "m"), ("the local fire department", "m"), ("collecting garbage and recycling", "m"), ("local buses", "m"),
    ("local parks and libraries", "m"), ("water supply and sewers", "m"),
]

UNITS = [
    U("rights-and-responsibilities", 1, "Rights and Responsibilities: Canadian Citizenship Test Practice", "Rights and Responsibilities",
      "Canadian citizenship test practice on the Charter of Rights and Freedoms, fundamental freedoms, equality of women and men, the Oath of Citizenship and the responsibilities of citizenship.",
      "Rights come with responsibilities", "Magna Carta, habeas corpus, the Charter (1982), mobility, language and equality rights, and the six responsibilities of citizenship.",
      "The rights and responsibilities of Canadian citizenship",
      ["Canadian rights come from many sources: <b>Magna Carta (1215)</b>, English common law, and the <b>Charter of Rights and Freedoms (1982)</b>.",
       "Know the <b>fundamental freedoms</b>: conscience and religion, thought and expression, peaceful assembly, association. Men and women are <b>equal</b>.",
       "Know the <b>responsibilities</b>: obey the law, take care of yourself and your family, serve on a jury, vote, help others, protect our heritage and environment."],
      [("Is voting a right, a responsibility or both?", ["Citizens 18 and over have the right to vote", "Voting is also listed as a responsibility of citizenship"], "Both")],
      ["Thinking military service is compulsory; it is not.", "Thinking the Charter dates from 1867; it was added in 1982.",
       "Thinking rights have no limits; for example, free speech does not allow violence."],
      [("What is the Oath of Citizenship?", "It is the promise new citizens make to be loyal to the King, to obey the laws of Canada and to fulfil their duties as Canadian citizens."),
       ("Do I need to learn the whole Charter?", "No. Learn the main rights and freedoms and what they mean in daily life.")],
      dict(qa=RIGHTS_QA, tf=RIGHTS_TF, topic="rights and responsibilities", w_roman=5, w_count=3),
      [(20, C.pairs(px(RIGHTS_PAIRS), "What does ‘%s’ mean?", "Which right or principle means this: %s?", "%s: %s."))]
      + grp(G_FREEDOM, 16, 10) + grp(G_CRIME, 10, 6)),
    U("how-canadians-govern-themselves", 2, "How Canadians Govern Themselves: Canadian Citizenship Test Practice", "How Canada Is Governed",
      "Canadian citizenship test practice on the constitutional monarchy, Parliament, the Senate and House of Commons, how laws are made, and federal, provincial and municipal responsibilities.",
      "King, Senate and Commons make Parliament", "Federal state, parliamentary democracy, constitutional monarchy, the Governor General, the Prime Minister and Premiers, and who does what.",
      "How Canadians govern themselves: the monarchy, Parliament and the three levels of government",
      ["Canada is a <b>federal state</b>, a <b>parliamentary democracy</b> and a <b>constitutional monarchy</b>. The King is head of state; the Prime Minister heads the government.",
       "Parliament has <b>three parts</b>: the Sovereign, the <b>Senate</b> (105 appointed senators) and the <b>House of Commons</b> (343 elected MPs).",
       "Know <b>who does what</b>: federal (defence, currency, citizenship), provincial (education, health, natural resources), municipal (snow removal, firefighting, recycling)."],
      [("Who represents the King in Ontario?", ["In Canada as a whole: the Governor General", "In each province: a Lieutenant Governor"], "The Lieutenant Governor of Ontario")],
      ["Mixing up the Governor General (represents the King) and the Prime Minister (head of government).", "Thinking senators are elected; they are appointed.",
       "Thinking education is federal; it is provincial."],
      [("Do I need to know the names of the Prime Minister and Premier?", "The real test can ask about your own province, so it is useful to learn the names of the current Premier and Prime Minister and your MP."),
       ("Why does Canada still have a King?", "Canada is a constitutional monarchy. The Sovereign is head of state and a symbol of Canada; elected governments make decisions.")],
      dict(qa=GOV_QA, tf=GOV_TF, topic="Canada’s system of government", w_roman=5, w_count=3),
      [(20, C.people(ROLE, "Who %s?", "What does %s do?")), (16, law_maker),
       (12, C.pairs(px(GOV_PAIRS), "What is %s?", "What is this called: %s?", "%s: %s."))] + grp(G_LEVEL, 14, 8) + grp(G_PARL, 8, 4)),
    U("federal-elections-and-voting", 3, "Federal Elections and Voting: Canadian Citizenship Test Practice", "Elections and Voting",
      "Canadian citizenship test practice on federal elections, who can vote, electoral districts, the secret ballot, Elections Canada, forming a government and the opposition.",
      "18, a citizen, on the voters’ list", "Who can vote, ridings, the voters’ list and voter card, advance polls, the secret ballot, majority and minority governments and the opposition.",
      "Federal elections, voting and forming a government in Canada",
      ["To vote in a federal election you must be a <b>Canadian citizen</b>, at least <b>18</b> on election day, and on the <b>voters’ list</b>.",
       "Canada has <b>343 electoral districts (ridings)</b>. Each elects one MP. Voting is by <b>secret ballot</b>, and Elections Canada runs the election.",
       "The leader of the party with the most seats usually becomes <b>Prime Minister</b>; the party with the second-most seats is the <b>Official Opposition</b>."],
      [("A party wins 150 of the 343 seats and forms the government. What kind of government is it?", ["Half of 343 is 171.5", "150 is fewer than half"], "A minority government")],
      ["Thinking permanent residents can vote federally; only citizens can.", "Thinking you elect the Prime Minister directly; you elect your local MP.",
       "Thinking you must tell your employer how you voted; the ballot is secret."],
      [("Do I have to vote?", "Voting is not compulsory in Canada, but it is an important responsibility of citizenship."),
       ("How do I get on the voters’ list?", "You can register with Elections Canada online, by mail, or at your polling station on election day.")],
      dict(qa=VOTE_QA, tf=VOTE_TF, topic="federal elections", w_roman=3, w_count=2),
      [(22, C.pairs(px(VOTE_PAIRS), "What is %s?", "What is this called: %s?", "%s: %s.")), (24, vote_maker), (18, seats_maker)] + grp(G_VOTE, 16, 10)),
    U("the-justice-system", 4, "The Justice System: Canadian Citizenship Test Practice", "The Justice System",
      "Canadian citizenship test practice on the rule of law, presumption of innocence and due process, the courts, the police, legal aid and getting help.",
      "Innocent until proven guilty", "The rule of law, due process, the Supreme Court and other courts, the RCMP and provincial and city police, legal aid and 9-1-1.",
      "The Canadian justice system: courts, police and legal help",
      ["Two principles: <b>presumption of innocence</b> (innocent until proven guilty) and <b>due process</b> (the government must respect your legal rights).",
       "The <b>Supreme Court of Canada</b> is the highest court. Small claims courts deal with small amounts of money.",
       "Police: the <b>RCMP</b> enforces federal laws; Ontario (OPP) and Quebec (Sûreté du Québec) have provincial police; cities have their own police."],
      [("Which police force is the provincial police in Alberta?", ["Only Ontario and Quebec have their own provincial police", "In the other provinces the RCMP does this job"], "The RCMP")],
      ["Thinking judges take orders from the government; courts are independent.", "Thinking the RCMP is the only police force; there are provincial and city police too.",
       "Thinking only citizens have legal rights; everyone in Canada has them."],
      [("Can I get free legal help?", "Legal aid and community legal clinics help people who cannot afford a lawyer."),
       ("What should I do if I see a crime?", "Call the police. In an emergency call 9-1-1.")],
      dict(qa=JUST_QA, tf=JUST_TF, topic="the justice system", w_roman=3, w_count=2),
      [(22, C.pairs(px(JUST_PAIRS), "What is %s?", "What is this: %s?", "%s: %s.")), (10, who_j)] + grp(G_JUST, 16, 10) + grp(G_HELP, 10, 6)),
]
