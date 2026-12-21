# -*- coding: utf-8 -*-
"""Australian citizenship test practice, part 2: democracy, rights and values (drv.py au-cit democracy-rights-and-values)."""
import drv
import uk_life_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("au-cit", *a, **k)


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def px(rows):
    return [(a, b, "x") for a, b in rows]


def scen(rows, q="%s"):
    """rows (situation, right answer, [wrong answers], explanation)"""
    def f(R, lv):
        t, a, w, e = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(q % t, a, w[:3], e)
    return f


# ================================================================ 1. democratic beliefs
G_DEM = {
    "one of Australia’s democratic beliefs": ["parliamentary democracy", "the rule of law", "living peacefully", "respect for all individuals regardless of background"],
    "something that is not accepted in Australia": ["using violence to change someone’s mind", "taking the law into your own hands", "bribing a police officer",
                                                     "forcing someone to vote a certain way", "threatening a judge"],
    "a part of the separation of powers": ["the legislative power of the Parliament", "the executive power of the government", "the judicial power of the courts"],
}
DEM_PAIRS = [
    ("parliamentary democracy", "the people choose representatives to make the laws on their behalf"),
    ("the rule of law", "all Australians are equal under the law and nobody is above it"),
    ("living peacefully", "Australians reject violence as a way to change people’s minds or the law"),
    ("respect for all individuals", "every person is treated with dignity, whatever their background"),
    ("a secret ballot", "nobody can see how a person voted"),
    ("free and fair elections", "voters can choose their representatives without fear or pressure"),
    ("the separation of powers", "the Parliament, the government and the courts each have their own powers"),
    ("an independent judiciary", "judges make decisions without being told what to do by the government"),
]
DEM_QA = [
    ("What is a parliamentary democracy?", "A system in which the people elect representatives to make laws for them", ["A system in which the King makes all the laws",
     "A system in which judges choose the government", "A system with only one political party"], "Australians vote for members of the federal, state and territory parliaments."),
    ("What does the rule of law mean?", "All Australians are equal under the law, and nobody is above it", ["The Prime Minister is above the law",
     "The police make the laws", "Laws apply only to citizens"], "It protects people from the abuse of power."),
    ("Which of these is an example of living peacefully?", "Using peaceful means to change laws, such as writing to a member of parliament", ["Using violence to win an argument",
     "Damaging property to protest", "Threatening a neighbour"], "Violence is not accepted in Australia as a way to settle differences."),
    ("Is it acceptable in Australia to use violence to change someone’s opinion?", "No, violence is never acceptable", ["Yes, if the cause is good",
     "Yes, in a family matter", "Yes, if the person is a stranger"], "Australians settle differences peacefully, through debate and the law."),
    ("Who must obey Australian laws?", "Everyone in Australia, including those who make the laws", ["Only citizens", "Only people born in Australia",
     "Everyone except members of parliament"], "No one is above the law."),
    ("What protects people from the abuse of power by governments?", "The rule of law and an independent court system", ["A strong army", "A single political party",
     "Secret police"], "Courts are independent of the government."),
    ("How can Australians change the law peacefully?", "By voting, joining a group, writing to MPs or holding a peaceful protest", ["By threatening judges",
     "By refusing to pay all taxes", "By damaging public property"], "Peaceful change is part of Australia’s democratic beliefs."),
    ("Are religious laws part of Australian law?", "No, Australian law is made by parliaments, and religious laws have no legal status", ["Yes, for members of each religion",
     "Yes, if the community agrees", "Yes, in some states"], "Australia has a secular government."),
    ("Who chooses the members of Australia’s parliaments?", "The voters, in free and fair elections", ["The King", "The Governor-General alone", "The High Court"],
     "This is parliamentary democracy."),
    ("What does the separation of powers mean?", "Law-making, government and the courts are kept separate so that no one has too much power", ["The states and territories are separate countries",
     "The Prime Minister holds all power", "Men and women vote separately"], "The Constitution divides power between the Parliament, the executive and the judiciary."),
]
DEM_TF = [
    "Australia is a [parliamentary democracy|military government|one-party state|absolute monarchy]",
    "the rule of law means that [nobody is above the law|politicians are above the law|the police make the laws|laws apply only to citizens]",
    "Australians [reject|accept|encourage|ignore] violence as a way to change the law",
    "in Australia, the courts are [independent of the government|controlled by the Prime Minister|run by political parties|run by the army]",
    "Australian laws are made by [parliaments|religious leaders|the police|the army]",
    ("All Australians are equal under the law.", "Some Australians are above the law because of their wealth."),
    ("Australians can work to change laws by peaceful means.", "Australians must use force if they disagree with a law."),
    ("Australia has a secular government.", "Australia has an official state religion."),
    ("Respect for all individuals is one of Australia’s democratic beliefs.", "In Australia, only some groups are respected under the law."),
    ("A secret ballot means nobody can see how you voted.", "In Australia, everyone must show how they voted."),
]

# ================================================================ 2. freedoms and equality
G_FREE = {
    "a freedom that Australians have": ["freedom of speech", "freedom of association", "freedom of religion", "freedom of movement", "freedom of expression"],
    "a kind of equality in Australia": ["equality under the law", "equality of men and women", "equality of opportunity"],
    "something that is against the law in Australia": ["inciting violence against a group", "defaming someone with false statements", "forced marriage",
                                                       "discriminating against a job applicant because of race", "domestic violence"],
}
FREE_PAIRS = [
    ("freedom of speech", "people can say and write what they think, within the law"),
    ("freedom of association", "people can join or leave any legal group, such as a union or a political party"),
    ("freedom of religion", "people can follow any religion or none, as long as they obey the law"),
    ("freedom of movement", "people can move freely within Australia and leave and return"),
    ("equality of opportunity", "people are judged on their merit, not on their background"),
    ("equality of men and women", "men and women have the same rights and responsibilities"),
    ("equality under the law", "the same laws apply to everyone, whatever their background"),
    ("anti-discrimination laws", "make it illegal to treat people unfairly because of race, sex, age or disability"),
]
FREE_SC = [
    ("Anna wants to write a letter to a newspaper criticising the government. Is this allowed?", "Yes, Australians have freedom of speech, within the law",
     ["No, criticising the government is illegal", "Only if the government agrees", "Only during an election"], "People can criticise the government peacefully."),
    ("Can Australians follow any religion or no religion?", "Yes, as long as they obey Australian law", ["No, everyone must be Christian", "Only religions approved by the King",
     "Only one religion per family"], "Australia has no official religion."),
    ("A woman applies for a job as a mechanic. Can she be refused because she is a woman?", "No, men and women have equal opportunities at work",
     ["Yes, some jobs are only for men", "Yes, if the boss prefers men", "Only if she is married"], "Discrimination because of sex is against the law."),
    ("Can a person be refused a flat to rent because of their race?", "No, this is unlawful discrimination", ["Yes, landlords can choose anyone they like",
     "Yes, if they are new to Australia", "Only in some states"], "Anti-discrimination laws protect everyone."),
    ("Can Australians join a trade union or a political party?", "Yes, this is freedom of association", ["No, it is illegal to join groups", "Only if the government agrees",
     "Only citizens over 30"], "People are also free not to join."),
    ("Can a religious leader order a follower to break an Australian law?", "No, religious rules cannot override Australian law", ["Yes, for members of that religion",
     "Yes, if the community agrees", "Yes, in private matters"], "Everyone must obey Australian law."),
    ("Can a person be forced to marry someone they do not want to marry?", "No, forced marriage is a crime in Australia", ["Yes, if the families agree",
     "Yes, if it is a tradition", "Only if they are over 18"], "Both people must freely agree to marry."),
    ("Can people hold a peaceful protest in Australia?", "Yes, peaceful protest is allowed within the law", ["No, all protests are banned", "Only with the Prime Minister’s approval",
     "Only on public holidays"], "Protests must be peaceful and obey the law."),
    ("Is it legal to spread false statements that damage someone’s reputation?", "No, this can be defamation", ["Yes, freedom of speech allows anything",
     "Yes, if it is on the internet", "Yes, about public figures only"], "Freedom of speech has limits."),
    ("Can people be treated differently in hiring because of their age?", "No, age discrimination is against the law", ["Yes, if the boss prefers young people",
     "Yes, for people over 40", "Only in government jobs"], "People should be judged on their ability."),
    ("Is it legal to encourage violence against a group of people?", "No, inciting violence is against the law", ["Yes, under freedom of speech",
     "Yes, if it is a joke", "Only in private"], "Freedom of speech does not include inciting violence."),
    ("Can a man stop his wife from getting a job?", "No, men and women have equal rights", ["Yes, the husband decides", "Yes, if he earns enough",
     "Only if they have children"], "Men and women are equal partners in Australia."),
]
FREE_QA = [
    ("What does freedom of speech mean?", "People can say and write what they think, within the law", ["People can say anything, including threats",
     "Only the government can speak publicly", "People can only speak English"], "Laws against defamation and inciting violence still apply."),
    ("What does freedom of association mean?", "People can join or leave any legal group", ["People must join a political party", "People cannot meet in groups",
     "Only men can join unions"], "Groups must not break the law."),
    ("What does freedom of religion mean in Australia?", "People can follow any religion or none, within the law", ["Everyone must follow the same religion",
     "Religion is illegal", "Religious laws replace Australian laws"], "Religious practices must not break Australian law."),
    ("What does equality of opportunity mean?", "People are judged on their merit, not their background", ["Everyone gets the same job", "Only citizens can work",
     "Men get the first choice of jobs"], "It is sometimes called a ‘fair go’."),
    ("What does ‘a fair go’ mean?", "Everyone deserves equal opportunity, whatever their background", ["Everyone must have the same income",
     "Only some people deserve a chance", "Fairness applies only in sport"], "It is a well-known Australian idea."),
    ("Are men and women equal in Australia?", "Yes, they have equal rights and responsibilities", ["No, men have more rights", "Only in some workplaces",
     "Only after marriage"], "This includes equal rights at work and at home."),
    ("Is domestic violence acceptable in Australia?", "No, it is a crime", ["Yes, if it is a private family matter", "Yes, in some cultures",
     "Only if no one is badly hurt"], "Help is available, and violence must be reported."),
    ("Does Australia have an official religion?", "No, Australia has no official religion", ["Yes, Christianity", "Yes, a different one in each state",
     "Yes, chosen by the Prime Minister"], "The government is secular."),
]
FREE_TF = [
    "freedom of speech allows people to say what they think, but not to [incite violence|criticise the government|write letters|join a party]",
    "in Australia, men and women have [equal rights|different rights at work|different voting rights|different legal rights]",
    "the idea that everyone deserves equal opportunity is often called [a fair go|a free ride|a fair share|a level score]",
    "Australia has [no official religion|Christianity as its official religion|one religion for each state|a religion chosen by Parliament]",
    "forced marriage in Australia is [a crime|allowed if families agree|a private matter|allowed in some states]",
    ("Australians can join or leave any legal group.", "Australians must belong to a political party."),
    ("Anti-discrimination laws protect people from unfair treatment because of race, sex, age or disability.", "Employers may refuse to hire people because of their race."),
    ("People can protest peacefully in Australia.", "All public protests are illegal in Australia."),
    ("Religious rules cannot override Australian law.", "Members of a religion may follow religious laws instead of Australian law."),
]

# ================================================================ 3. Australian values
VALUES = ["respect for the equal worth, dignity and freedom of each individual", "freedom of speech", "freedom of religion and secular government",
          "freedom of association", "support for parliamentary democracy and the rule of law", "equality under the law", "equality of men and women",
          "equality of opportunity", "peacefulness", "a spirit of egalitarianism that embraces mutual respect, tolerance, fair play and compassion for those in need"]
G_VAL = {
    "an Australian value": ["mutual respect", "tolerance", "fair play", "compassion for those in need", "equality of men and women", "peacefulness",
                            "freedom of speech", "equality of opportunity"],
    "something against Australian values": ["discrimination", "violence", "intolerance", "unfair treatment", "abuse of power", "harassment"],
    "the national language": ["English"],
}
VAL_SC = [
    ("Your neighbour practises a different religion from you. What is the Australian way?", "Respect their right to follow their religion", ["Ask them to stop",
     "Report them to the police", "Refuse to speak to them"], "Freedom of religion and mutual respect are Australian values."),
    ("A new worker at your job has a strong accent. What should you do?", "Treat them with respect and include them", ["Ignore them", "Laugh at their accent",
     "Ask the boss to move them"], "Mutual respect and a fair go are Australian values."),
    ("Someone in your street needs help after a flood. What reflects Australian values?", "Offering help where you can", ["Ignoring them", "Taking their things",
     "Waiting for them to ask the government"], "Compassion for those in need and mateship are Australian values."),
    ("You disagree with a new law. What is the Australian way to change it?", "Use peaceful means, such as writing to your member of parliament", ["Damage public property",
     "Threaten the people who made the law", "Refuse to obey all laws"], "Peacefulness and support for parliamentary democracy are Australian values."),
    ("Is it acceptable to pay a public official to get a licence faster?", "No, bribery is a crime", ["Yes, if everyone does it", "Yes, for small amounts",
     "Only in emergencies"], "The rule of law applies to everyone."),
    ("A sports team picks players only from one cultural group. Is this fair play?", "No, everyone should have equal opportunity", ["Yes, the team can choose freely",
     "Yes, if it is a small team", "Only in professional sport"], "Fair play and equality of opportunity are Australian values."),
    ("Why is learning English important in Australia?", "English is the national language and helps people take part fully in society", ["It is the only language allowed",
     "It is needed to have a religion", "It replaces all other languages"], "Australians are free to speak other languages too."),
    ("A woman is elected leader of a local group. Some men refuse to accept her. What does Australian law say?", "Women and men have equal rights to lead",
     ["Only men can lead groups", "Women can lead only women", "The group must vote again"], "Equality of men and women is an Australian value."),
    ("What does mateship mean?", "Helping and supporting each other, especially in hard times", ["Only being friendly to people you know", "Competing against your friends",
     "Following one leader"], "Mateship is often linked to the Anzac spirit."),
    ("Your friend tells you to keep quiet about a crime you saw. What is the right thing to do?", "Report it to the police", ["Keep quiet", "Deal with it yourself",
     "Leave Australia"], "Supporting the rule of law is an Australian value."),
    ("Someone makes a joke that insults a group because of their race. What reflects Australian values?", "Saying that it is not acceptable and showing respect",
     ["Laughing along", "Repeating the joke", "Posting it online"], "Mutual respect and tolerance are Australian values."),
    ("Two candidates apply for a job. Who should get it?", "The person best able to do the job", ["The person from the boss’s country", "The older man",
     "The person with the most friends"], "Equality of opportunity means people are judged on merit."),
]
VAL_QA = [
    ("How many questions about Australian values are in the citizenship test?", "Five", ["One", "Ten", "Twenty"],
     "You must answer all five values questions correctly to pass."),
    ("What must you do to pass the citizenship test?", "Get at least 75% and answer all five values questions correctly", ["Get 50% only",
     "Answer only the history questions correctly", "Speak two languages"], "The test has 20 questions."),
    ("What is the national language of Australia?", "English", ["There is none", "Aboriginal English", "Latin"], "It is a common bond that unites Australians."),
    ("What does ‘egalitarianism’ mean in Australia?", "Treating people as equals, with mutual respect, tolerance and fair play", ["Respecting only important people",
     "Giving everyone the same income", "Following a single leader"], "It is one of the Australian values in the Pledge and the test."),
    ("What does the Australian Citizenship Pledge include?", "Loyalty to Australia and its people, and respect for its democratic beliefs, rights, liberties and laws",
     ["A promise to join the army", "A promise to give up all other languages", "A promise to vote for one party"], "New citizens make the Pledge at a ceremony."),
    ("Is it acceptable to be rude to someone because of their religion?", "No, mutual respect is an Australian value", ["Yes, if you disagree with them",
     "Yes, in private", "Yes, if they are new"], "Australians respect each other’s right to have different beliefs."),
    ("What is compassion for those in need?", "Caring about and helping people who are struggling", ["Giving money only to family", "Ignoring others’ problems",
     "Expecting the government to do everything"], "Many Australians volunteer to help others."),
]
VAL_TF = [
    "the citizenship test includes [five|two|ten|twenty] questions about Australian values",
    "to pass the test you need at least [75%|50%|60%|90%] and all values questions correct",
    "the national language of Australia is [English|Australian|Latin|none]",
    "Australians help each other in hard times; this is often called [mateship|egalitarianism|federation|citizenship]",
    ("Mutual respect and tolerance are Australian values.", "Intolerance of other religions is an Australian value."),
    ("Australians believe in a fair go for everyone.", "Australians believe that only some people deserve a chance."),
    ("Compassion for those in need is an Australian value.", "Australians believe people in need should not be helped."),
    ("Australian values include peacefulness.", "Australian values allow violence to settle arguments."),
]

# ================================================================ 4. responsibilities and privileges
G_RESP = {
    "a responsibility of Australian citizens": ["obeying the law", "voting in federal and state or territory elections", "voting in referendums",
                                                 "defending Australia should the need arise", "serving on a jury if called"],
    "a privilege of Australian citizens": ["applying for an Australian passport", "seeking election to parliament", "getting help from an Australian embassy overseas",
                                           "registering children born overseas as citizens", "working in the Australian Public Service"],
    "something that is not required of Australian citizens": ["joining a political party", "owning a home", "following a religion", "speaking only English at home",
                                                              "joining the army in peacetime"],
}
RESP_SC = [
    ("Who must vote in federal elections?", "All Australian citizens aged 18 and over", ["Everyone who lives in Australia", "Only people who own property",
     "Citizens aged 16 and over"], "Voting is compulsory for citizens aged 18 and over."),
    ("What must Australian citizens do before they can vote?", "Enrol on the electoral roll", ["Join a political party", "Pay a voting fee", "Pass an exam"],
     "You can enrol with the Australian Electoral Commission from age 16, and vote from 18."),
    ("What happens if an enrolled citizen does not vote without a good reason?", "They may be fined", ["Nothing", "They lose their citizenship",
     "They go to prison for a year"], "Voting is compulsory in federal, state and territory elections."),
    ("Who can stand for election to the federal Parliament?", "Australian citizens aged 18 and over who are enrolled to vote", ["Anyone living in Australia",
     "Only people born in Australia", "Only members of a party"], "Candidates must also meet some other rules, such as not holding another citizenship."),
    ("What can an Australian citizen get that a permanent resident cannot?", "An Australian passport", ["A Medicare card", "A driver licence", "A tax file number"],
     "Citizens can also vote and stand for parliament."),
    ("What should you do if you are called for jury service?", "Serve on the jury unless you have a good reason", ["Ignore the letter", "Pay someone to go for you",
     "Send a family member"], "Jury service is a responsibility of citizenship."),
    ("Who can ask an Australian embassy for help while overseas?", "Australian citizens", ["Only government workers", "Only tourists from other countries",
     "Nobody"], "This is called consular assistance."),
    ("Can a child born overseas to an Australian citizen become a citizen?", "Yes, they can be registered as an Australian citizen by descent", ["No, never",
     "Only if born in the Commonwealth", "Only at age 18"], "This is a privilege of Australian citizenship."),
]
RESP_QA = [
    ("At what age can you vote in Australia?", "18", ["16", "21", "25"], "You can enrol at 16 so you are ready to vote at 18."),
    ("Is voting compulsory in Australia?", "Yes, for Australian citizens aged 18 and over", ["No, it is optional", "Only for men", "Only in federal elections"],
     "It is compulsory in federal, state and territory elections and referendums."),
    ("Which body runs federal elections?", "The Australian Electoral Commission", ["The High Court", "The Governor-General", "The Prime Minister’s office"],
     "It is independent of the government."),
    ("What is the Australian Citizenship Pledge?", "A promise of commitment made by new citizens at a ceremony", ["A tax form", "A passport application",
     "An oath to join the army"], "There are two versions, one with and one without reference to God."),
    ("Which of these is a responsibility of Australian citizens?", "Serving on a jury if called", ["Joining a political party", "Owning a car", "Learning a second language"],
     "Other responsibilities include obeying the law and voting."),
    ("Which of these is a privilege of Australian citizens?", "Seeking election to parliament", ["Paying taxes", "Obeying the law", "Using public roads"],
     "Citizens can also apply for an Australian passport."),
    ("Can Australian citizens have another citizenship too?", "Yes, Australia allows dual citizenship", ["No, they must give up all others", "Only British citizenship",
     "Only if born in Australia"], "Some other countries do not allow it, so check their rules."),
]
RESP_TF = [
    "voting is compulsory for Australian citizens aged [18|16|21|25] and over",
    "you can enrol to vote from the age of [16|12|18|21]",
    "federal elections are run by [the Australian Electoral Commission|the High Court|the Governor-General|the Treasury]",
    "a citizen who does not vote without a good reason may be [fined|deported|sent to prison for a year|stripped of citizenship]",
    "only Australian citizens can apply for [an Australian passport|a Medicare card|a driver licence|a bank account]",
    ("Serving on a jury is a responsibility of citizenship.", "Only lawyers can serve on a jury in Australia."),
    ("Defending Australia, should the need arise, is a responsibility of citizenship.", "Australian citizens must serve in the army in peacetime."),
    ("Australian citizens can seek election to parliament.", "Only people born in Australia can stand for parliament."),
    ("Australia allows dual citizenship.", "Australian citizens may not hold any other citizenship."),
]

# ---------------------------------------------------------------- shared large tables (variety)
G_LAWFUL = {
    "something you are allowed to do in Australia": [
        "criticise the government in a letter to a newspaper", "hold a peaceful protest with a permit", "join a trade union", "leave a political party",
        "follow any religion or none", "change your religion", "marry the person you choose, if you are both adults", "move to another state to work",
        "speak your first language at home", "start your own business", "write to your member of parliament", "sign a petition",
        "wear religious clothing at work, within safety rules", "vote for any candidate you like", "stand for local council as a citizen",
        "ask the Ombudsman to look at a government decision", "make a complaint about discrimination", "keep your vote secret",
        "celebrate the festivals of your culture", "decide not to join any group"],
    "something that is against the law in Australia": [
        "hitting your partner or children", "forcing someone to marry", "offering money to a police officer to avoid a fine", "threatening a neighbour",
        "refusing to rent a flat to someone because of their race", "paying a woman less for the same work because she is a woman",
        "encouraging violence against a religious group", "taking the law into your own hands", "damaging property during a protest",
        "not voting in a federal election without a good reason", "refusing jury service without a good reason", "driving after drinking too much alcohol",
        "keeping a worker’s passport so they cannot leave", "harming animals for sport", "posting false statements that damage someone’s reputation",
        "making a young child marry", "carrying a knife in public without a good reason", "stopping a family member from leaving the house"],
}
EX_VALUE = [
    ("letting everyone in a team have the same chance to play", "fair play"), ("helping a neighbour after a bushfire", "compassion for those in need"),
    ("listening politely to someone with a different opinion", "tolerance"), ("treating people from every background with respect", "mutual respect"),
    ("choosing the best person for a job, whatever their background", "equality of opportunity"), ("sharing household decisions equally between husband and wife", "equality of men and women"),
    ("settling an argument by talking, not fighting", "peacefulness"), ("writing a letter to a newspaper about a local problem", "freedom of speech"),
    ("joining a local sports club", "freedom of association"), ("attending a mosque, church, temple or synagogue, or none", "freedom of religion"),
    ("judges deciding a case without favouring the rich", "equality under the law"), ("standing by your mates when times are hard", "mateship"),
    ("giving a newcomer ‘a fair go’ at work", "equality of opportunity"), ("volunteering at a food bank", "compassion for those in need"),
    ("a woman becoming the boss of a company", "equality of men and women"), ("respecting a person who has a disability", "mutual respect"),
    ("voting for the candidate you think is best", "support for parliamentary democracy"), ("obeying the law even when you disagree with it", "support for the rule of law"),
    ("accepting the result of an election peacefully", "support for parliamentary democracy"), ("playing by the rules in sport and at work", "fair play"),
]

G_CHANGE = {
    "a peaceful way to try to change a law": ["writing to your member of parliament", "signing a petition", "joining a community group", "voting in an election",
        "holding a peaceful protest", "standing for election", "writing a letter to a newspaper", "meeting your local councillor", "starting an online campaign",
        "joining a political party", "speaking at a public meeting", "supporting a candidate you agree with"],
    "a way that is not accepted in Australia": ["using violence against officials", "threatening members of parliament", "damaging public property",
        "bribing a public official", "blocking an ambulance during a protest", "forcing people to vote a certain way", "attacking people who disagree with you",
        "taking the law into your own hands", "threatening a judge", "setting fire to a government building"],
}
G_BEH = {
    "behaviour that shows Australian values": ["welcoming a new neighbour", "taking turns and waiting in a queue", "helping an older person with shopping",
        "including a new classmate in a game", "listening to people who disagree with you", "apologising when you are wrong", "volunteering at a local event",
        "sharing housework fairly", "thanking emergency workers", "respecting other people’s religious holidays", "accepting that you lost a fair game",
        "giving a job to the best applicant"],
    "behaviour that goes against Australian values": ["shouting insults at people of another religion", "refusing to serve a customer because of their race",
        "pushing in front of others in a queue", "telling a woman she cannot study", "excluding a classmate because of their accent", "cheating to win a game",
        "mocking a person with a disability", "threatening someone who disagrees with you", "ignoring a person who needs urgent help",
        "spreading lies about a neighbour"],
}
G_WHO = {
    "something only Australian citizens can do": ["vote in federal elections", "apply for an Australian passport", "stand for federal parliament",
        "work in some jobs in the Defence Force", "register a child born overseas as an Australian citizen", "get consular help as an Australian overseas"],
    "something everyone living in Australia must do": ["obey Australian laws", "pay taxes on income earned", "send children to school", "wear a seatbelt in a car",
        "respect the rights of others", "follow road rules"],
}


def disc_maker(R, lv):
    who = R.choice(DISC_WHO)
    act = R.choice(DISC_ACT)
    q = "Is it acceptable in Australia to treat someone unfairly because of their %s when %s?" % (who, act)
    w = ["Yes, it is a private choice", "Yes, if the person is new to Australia", "Yes, in some states only", "Yes, if others agree"]
    R.shuffle(w)
    return item(q, "No, this is unlawful discrimination", w[:3], "Australian law protects people from discrimination because of their %s, including when %s." % (who, act))


DISC_WHO = ["race", "religion", "sex", "age", "disability", "country of birth", "skin colour", "marital status"]
DISC_ACT = ["hiring staff", "renting out a flat", "serving customers in a shop", "choosing players for a sports team", "enrolling a child at school",
            "offering a promotion", "selling a house", "providing health care"]


UNITS = [
    U("democratic-beliefs", 1, "Democratic Beliefs: Australian Citizenship Test", "Democratic Beliefs",
      "Australian citizenship test practice on parliamentary democracy, the rule of law, living peacefully, respect for all individuals, the separation of powers and the independence of the courts.",
      "Democracy, the rule of law, peace, respect", "Australia’s four democratic beliefs, the separation of powers, independent courts and how to change laws peacefully.",
      "Australia’s democratic beliefs",
      ["Australia has <b>four democratic beliefs</b>: parliamentary democracy, the rule of law, living peacefully, and respect for all individuals regardless of background.",
       "The <b>rule of law</b> means nobody is above the law; courts are <b>independent</b> of the government.",
       "Change happens <b>peacefully</b>: by voting, writing to members of parliament, joining groups or protesting peacefully. Violence is never accepted."],
      [("You disagree with a new law. What is the right way to change it?", ["Violence is never accepted", "Australians use peaceful, democratic means"],
        "Write to your member of parliament, join a group or vote")],
      ["Thinking religious laws can replace Australian law; they cannot.", "Thinking the Prime Minister is above the law; nobody is.",
       "Thinking only citizens must obey the law; everyone in Australia must."],
      [("Why does the test ask about democratic beliefs?", "These beliefs are the foundation of Australian society, and new citizens pledge to respect them."),
       ("What is the separation of powers?", "The Constitution separates the power to make laws (Parliament), to carry them out (the executive) and to judge (the courts).")],
      dict(qa=DEM_QA, tf=DEM_TF, topic="Australia’s democratic beliefs", w_roman=2, w_count=1),
      [(22, C.pairs(px(DEM_PAIRS), "What does ‘%s’ mean?", "Which belief or principle is this: %s?", "%s: %s.")), (16, C.one_of(G_CHANGE)), (10, C.odd_out(G_CHANGE)), (20, C.pairs(px(EX_VALUE), "Which value does this show: %s?", "Which of these is an example of %s?", "%s shows %s."))] + grp(G_DEM, 16, 10)),
    U("freedoms-and-equality", 2, "Freedoms and Equality: Australian Citizenship Test", "Freedoms and Equality",
      "Australian citizenship test practice on freedom of speech, association, religion and movement, equality under the law, equality of men and women, equality of opportunity and anti-discrimination.",
      "Free to speak, but within the law", "Freedoms of speech, association, religion and movement, their limits, and equality under the law, of men and women and of opportunity.",
      "Freedoms and equality in Australia",
      ["Australians have <b>freedom of speech, association, religion and movement</b>, but always <b>within the law</b>: no inciting violence, no defamation.",
       "Three kinds of <b>equality</b>: under the law, of men and women, and of opportunity (a <b>‘fair go’</b>).",
       "Religious and cultural rules cannot override Australian law. <b>Forced marriage</b> and <b>domestic violence</b> are crimes."],
      [("Can an employer refuse to hire a woman because she is a woman?", ["Men and women have equal opportunity", "Discrimination because of sex is unlawful"], "No")],
      ["Thinking freedom of speech allows threats or inciting violence; it does not.", "Thinking a family or religious leader can make rules above the law.",
       "Thinking equality of opportunity means everyone gets the same result; it means a fair chance."],
      [("Can I criticise the government?", "Yes. Australians can criticise the government peacefully, in writing or in speech, as long as they obey the law."),
       ("Are there laws against discrimination?", "Yes. It is unlawful to treat people unfairly because of race, sex, age, disability and other reasons.")],
      dict(qa=FREE_QA, tf=FREE_TF, topic="freedoms and equality", w_roman=2, w_count=1),
      [(22, C.pairs(px(FREE_PAIRS), "What does ‘%s’ mean?", "Which right is this: %s?", "%s: %s.")), (24, scen(FREE_SC)), (20, disc_maker), (16, C.one_of(G_LAWFUL)), (10, C.odd_out(G_LAWFUL))] + grp(G_FREE, 16, 10)),
    U("australian-values", 3, "Australian Values: Australian Citizenship Test", "Australian Values",
      "Australian citizenship test practice on Australian values: mutual respect, tolerance, fair play, compassion, equality, peacefulness, the English language and everyday situations.",
      "All five values questions must be right", "Respect, tolerance, fair play and compassion, a fair go, mateship, peacefulness and English, with everyday situations like the test.",
      "Australian values",
      ["The test has <b>five values questions</b>, and you must answer <b>all five</b> correctly. They often describe an everyday situation.",
       "Choose the answer that shows <b>respect, tolerance, fair play, peacefulness</b> and <b>equality of men and women</b>, and that follows the law.",
       "Remember <b>‘a fair go’</b> (equal opportunity), <b>mateship</b> (helping each other) and <b>English</b> as the national language."],
      [("A neighbour follows a different religion. What is the Australian way?", ["Freedom of religion is a value", "Mutual respect is a value"], "Respect their right to their religion")],
      ["Choosing an answer that sounds polite but breaks the law, such as offering money to an official.", "Thinking it is fine to treat someone differently because of their culture.",
       "Forgetting that you need all five values questions right to pass."],
      [("How are the values questions different?", "They test your understanding of Australian values. You must get all five correct, even if your total score is 75% or more."),
       ("What does ‘a fair go’ mean?", "Everyone deserves an equal chance, whatever their background.")],
      dict(qa=VAL_QA, tf=VAL_TF, topic="Australian values", w_roman=2, w_count=1),
      [(30, scen(VAL_SC)), (26, C.pairs(px(EX_VALUE), "Which value does this show: %s?", "Which of these is an example of %s?", "%s shows %s.")), (10, disc_maker), (16, C.one_of(G_BEH)), (10, C.odd_out(G_BEH))] + grp(G_VAL, 16, 10)),
    U("responsibilities-and-privileges", 4, "Responsibilities and Privileges: Australian Citizenship Test", "Responsibilities and Privileges",
      "Australian citizenship test practice on the responsibilities and privileges of citizenship: obeying the law, compulsory voting, jury service, passports, standing for parliament and the Pledge.",
      "Vote, obey the law, serve on a jury", "Duties (obey the law, vote, defend Australia, jury service) and privileges (a passport, standing for parliament, help overseas).",
      "The responsibilities and privileges of Australian citizenship",
      ["The <b>responsibilities</b>: obey the law, <b>vote</b> in federal, state or territory elections and referendums, defend Australia should the need arise, and <b>serve on a jury</b> if called.",
       "The <b>privileges</b>: vote, seek election to parliament, apply for an <b>Australian passport</b>, get help from embassies overseas, register children born overseas.",
       "Voting is <b>compulsory</b> for citizens 18 and over; you can <b>enrol from 16</b>."],
      [("Is voting a privilege or a responsibility?", ["Only citizens can vote: a privilege", "Citizens must vote: a responsibility"], "Both")],
      ["Thinking voting is optional; it is compulsory for citizens.", "Thinking permanent residents can get an Australian passport; only citizens can.",
       "Thinking military service is compulsory in peacetime; it is not."],
      [("What happens at a citizenship ceremony?", "You make the Australian Citizenship Pledge and receive a certificate. Many ceremonies are held on Australia Day and Australian Citizenship Day."),
       ("When can I enrol to vote?", "You can enrol from 16 and vote from 18. Enrol with the Australian Electoral Commission.")],
      dict(qa=RESP_QA, tf=RESP_TF, topic="citizenship", w_roman=2, w_count=1),
      [(24, scen(RESP_SC)), (16, C.one_of(G_WHO)), (10, C.odd_out(G_WHO))] + grp(G_RESP, 20, 12)),
]
