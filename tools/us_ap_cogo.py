# -*- coding: utf-8 -*-
"""Makers for AP Comparative Government and Politics (us_ap.py): concept terms by unit (us_ap_psych.term_maker)
and country questions on the six course countries (UK, Mexico, Russia, Iran, China, Nigeria)."""
from us_ap_own import item, body
import us_ap_psych as P

CT = ["the United Kingdom", "Mexico", "Russia", "Iran", "China", "Nigeria"]

T = {
    1: [("sys", "state", "a political unit with a permanent population, defined territory, sovereignty and a government", ["Nigeria controls its borders and makes its own laws."]),
        ("sys", "nation", "a group of people bound by a shared identity such as language, culture or history", ["Kurds share a language and culture across several countries."]),
        ("sys", "regime", "the fundamental rules and norms of politics that persist even as governments change", ["China has kept one-party rule under several different leaders."]),
        ("sys", "government", "the set of people and institutions currently in power", ["A new prime minister and cabinet take office after an election."]),
        ("sys", "sovereignty", "the ability of a state to govern its territory without outside interference", ["A country rejects a neighbor’s demand to change its laws."]),
        ("sys", "legitimacy", "the belief by citizens that the government has the right to rule", ["Voters accept the results of a fair election even when their party loses."]),
        ("sys", "democracy", "a regime in which citizens choose leaders in free, fair and competitive elections", ["Several parties compete, and power changes hands peacefully."]),
        ("sys", "authoritarian regime", "a regime in which a leader or small group holds power without real accountability to citizens", ["Elections are held, but opposition parties are banned."]),
        ("sys", "illiberal democracy", "a regime with elections but weak protection of civil liberties and the rule of law", ["The ruling party wins elections while it controls the media and courts."]),
        ("sys", "rule of law", "the principle that laws apply equally to everyone, including leaders", ["A former president is tried in court for corruption."]),
        ("sys", "traditional legitimacy", "authority based on custom, history or religion", ["A monarch rules because the family has reigned for centuries."]),
        ("sys", "charismatic legitimacy", "authority based on a leader’s personal appeal", ["A revolutionary hero commands loyalty through powerful speeches."]),
        ("sys", "rational-legal legitimacy", "authority based on laws and constitutional procedures", ["A president serves because she won an election under the constitution."]),
        ("sys", "democratization", "the process of moving from authoritarian rule to democracy", ["Mexico’s ruling party lost the presidency in 2000 after decades of one-party rule."]),
        ("sys", "democratic backsliding", "the decline of democratic institutions and freedoms", ["A leader extends term limits and weakens the courts."]),
        ("sys", "transparency", "openness of government actions and decisions to public view", ["Budgets and court decisions are published online for anyone to read."]),
        ("sys", "federal system", "a system that divides power between a national government and regional governments", ["States elect their own governors and pass their own laws."]),
        ("sys", "unitary system", "a system in which the central government holds most power", ["The national parliament can create or abolish local councils."]),
        ("sys", "devolution", "the transfer of some powers from a central government to regional governments", ["Scotland gains its own parliament with power over schools."]),
        ("sys", "decentralization", "spreading decision-making power away from the center", ["Provinces are given control over their own health budgets."]),
        ("sys", "economic liberalization", "reducing state control of the economy and opening markets", ["The government sells state firms and lowers trade barriers."]),
        ("sys", "rentier state", "a state that earns most of its revenue from selling natural resources", ["Oil sales pay for most of the government budget."]),
        ("sys", "state capacity", "the ability of a government to carry out its policies", ["The government collects taxes and delivers services across the country."]),
        ("sys", "failed state", "a state that cannot provide basic security or services to its people", ["Armed groups control large areas and the government cannot collect taxes."]),
        ("sys", "power", "the ability to get others to do what they would not otherwise do", ["The ruling party can force local leaders to follow its orders."]),
        ("sys", "authority", "the right to use power, accepted by those it governs", ["Citizens obey a court ruling because they see the court as legitimate."])],
    2: [("ins", "parliamentary system", "a system in which the executive comes from and depends on the legislature", ["The prime minister must keep the confidence of the House of Commons."]),
        ("ins", "presidential system", "a system with a separately elected executive and legislature", ["The president serves a fixed term and cannot be removed by a confidence vote."]),
        ("ins", "semi-presidential system", "a system with both a powerful president and a prime minister", ["The president appoints a prime minister who runs daily government."]),
        ("ins", "head of state", "the person who represents the country symbolically", ["A monarch opens parliament and greets foreign leaders."]),
        ("ins", "head of government", "the person who runs the government and directs policy", ["A prime minister leads the cabinet and proposes the budget."]),
        ("ins", "vote of no confidence", "a legislative vote that can force a government to resign", ["Parliament votes that it no longer supports the cabinet."]),
        ("ins", "term limits", "rules that limit how long an official may serve", ["A president may serve only one six-year term."]),
        ("ins", "bicameral legislature", "a legislature with two chambers", ["Laws must pass both a Senate and a Chamber of Deputies."]),
        ("ins", "unicameral legislature", "a legislature with one chamber", ["A single assembly passes all national laws."]),
        ("ins", "judicial review", "the power of courts to strike down laws that violate the constitution", ["The court rules that a new law is unconstitutional."]),
        ("ins", "judicial independence", "the ability of courts to rule without pressure from other branches", ["Judges rule against the president and keep their jobs."]),
        ("ins", "bureaucracy", "the government agencies that carry out laws and policies", ["Civil servants run the tax office and the health ministry."]),
        ("ins", "patronage", "giving government jobs or favors to supporters", ["A new governor fills state jobs with loyal party members."]),
        ("ins", "co-optation", "bringing potential opponents into the system with benefits", ["A regime gives business leaders seats on an advisory council."]),
        ("ins", "clientelism", "exchanging goods or services for political support", ["A party gives food to voters in exchange for their votes."]),
        ("ins", "cabinet", "the group of ministers who head government departments", ["The ministers of finance, defense and health meet each week."]),
        ("ins", "collective responsibility", "the norm that cabinet members publicly support government decisions", ["A minister resigns rather than oppose the cabinet’s policy."]),
        ("ins", "parliamentary sovereignty", "the principle that parliament is the highest legal authority", ["Courts cannot overturn laws passed by the UK Parliament."]),
        ("ins", "constitutional court", "a court that decides whether laws follow the constitution", ["A special court reviews a law on presidential powers."]),
        ("ins", "decree", "an order issued by an executive with the force of law", ["The president issues an order on energy prices without a vote of the legislature."]),
        ("ins", "theocracy", "a regime in which religious leaders hold political power", ["Clerics review candidates and laws to make sure they follow religious law."]),
        ("ins", "Guardian Council", "Iran’s body of clerics and jurists that vets candidates and laws", ["Iran’s 12-member council disqualifies hundreds of candidates before an election."]),
        ("ins", "Supreme Leader", "Iran’s highest political and religious authority", ["Iran’s top cleric commands the armed forces and appoints key judges."]),
        ("ins", "National People’s Congress", "China’s legislature, which formally approves laws and leaders", ["China’s nearly 3,000 deputies meet once a year to approve policies."]),
        ("ins", "Politburo Standing Committee", "the small group at the top of the Chinese Communist Party", ["Seven senior party leaders make China’s key decisions."]),
        ("ins", "Federation Council", "the upper house of Russia’s legislature", ["Russia’s chamber that represents the regions approves the use of troops abroad."]),
        ("ins", "State Duma", "the lower house of Russia’s legislature", ["Russia’s 450-member chamber passes the budget proposed by the government."]),
        ("ins", "House of Lords", "the unelected upper chamber of the UK Parliament", ["The UK’s chamber of appointed members can delay but not block most bills."])],
    3: [("cul", "political culture", "the shared beliefs, values and attitudes about politics in a society", ["Citizens expect leaders to consult elders before big decisions."]),
        ("cul", "political socialization", "the process by which people learn political values", ["Children learn respect for the flag at school and at home."]),
        ("cul", "political ideology", "a set of beliefs about the role of government and the economy", ["A party believes in low taxes and free markets."]),
        ("cul", "liberalism", "an ideology that stresses individual rights, free markets and limited government", ["A party protects free speech and opposes state control of business."]),
        ("cul", "socialism", "an ideology that supports state or collective control of key industries and redistribution", ["A party wants the state to own railways and provide free health care."]),
        ("cul", "communism", "an ideology that seeks a classless society with collective ownership, led in practice by one party", ["A single party controls the state and plans the economy."]),
        ("cul", "fascism", "an authoritarian ideology of extreme nationalism and a single ruler", ["A leader bans all parties and glorifies the nation above the individual."]),
        ("cul", "religious fundamentalism", "a belief that politics should strictly follow religious doctrine", ["A movement calls for laws based only on scripture."]),
        ("cul", "civil liberties", "freedoms that protect individuals from government, such as speech and religion", ["Newspapers can criticize the government without being shut down."]),
        ("cul", "civil rights", "guarantees of equal treatment by the government", ["A law bans discrimination in hiring based on ethnicity."]),
        ("cul", "civil society", "voluntary groups outside the state, such as charities, unions and clubs", ["Neighborhood associations and churches organize relief after a flood."]),
        ("cul", "social movement", "a large, organized effort to bring about political or social change", ["Students march across the country demanding clean elections."]),
        ("cul", "cleavage", "a division in society that shapes political conflict", ["Northern Muslims and southern Christians often vote differently."]),
        ("cul", "cross-cutting cleavage", "a division that overlaps with others, so groups share some interests", ["Workers of several religions join the same union."]),
        ("cul", "coinciding cleavage", "divisions that line up, deepening conflict between groups", ["One region is poorer, speaks a different language and has a different religion."]),
        ("cul", "nationalism", "devotion to the nation and its interests and identity", ["Leaders use national pride to rally support for the government."]),
        ("cul", "ethnic identity", "a sense of belonging based on shared ancestry, language or culture", ["Many Nigerians identify first as Hausa, Yoruba or Igbo."]),
        ("cul", "state media", "news outlets owned or controlled by the government", ["The main television channels repeat the government’s message."]),
        ("cul", "censorship", "government control of what can be published or said", ["Online posts criticizing leaders are deleted within minutes."]),
        ("cul", "Great Firewall", "China’s system for blocking foreign websites and monitoring the internet", ["Users in China need special software to reach many foreign sites."]),
        ("cul", "voter turnout", "the share of eligible voters who vote", ["Only 35 percent of eligible voters cast a ballot."]),
        ("cul", "protest", "public action to express opposition or demands", ["Thousands fill the main square to oppose a fuel price rise."]),
        ("cul", "civic participation", "the ways citizens take part in public life", ["Residents attend town meetings and volunteer in elections."]),
        ("cul", "authoritarian control of civil society", "limits on independent groups through laws, registration and surveillance", ["Foreign-funded charities must register as “foreign agents.”"])],
    4: [("par", "single-member district", "an electoral district that elects one representative", ["Each district elects one member of parliament."]),
        ("par", "first-past-the-post", "a system in which the candidate with the most votes wins, even without a majority", ["A candidate wins a seat with 38 percent of the vote."]),
        ("par", "proportional representation", "a system that gives parties seats in proportion to their share of the vote", ["A party with 20 percent of the vote gets about 20 percent of the seats."]),
        ("par", "mixed electoral system", "a system that combines single-member districts with proportional seats", ["Voters choose a district member and a party list."]),
        ("par", "party list", "a ranked list of candidates submitted by a party under proportional representation", ["The top 15 people on the party’s list win seats."]),
        ("par", "electoral threshold", "the minimum share of the vote a party needs to win seats", ["Parties below 5 percent receive no seats."]),
        ("par", "two-party system", "a system in which two major parties dominate", ["Power alternates between two large parties."]),
        ("par", "multiparty system", "a system in which several parties have a real chance to win seats", ["Five parties win seats and two of them form a coalition."]),
        ("par", "dominant-party system", "a system in which one party wins most elections over a long time", ["The same party wins every national election for decades."]),
        ("par", "coalition government", "a government formed by two or more parties", ["Two parties share cabinet posts to reach a majority."]),
        ("par", "referendum", "a vote by citizens on a specific question", ["Voters decide whether their country should leave a union of states."]),
        ("par", "interest group", "an organization that tries to influence policy", ["Farmers’ associations lobby for lower fuel taxes."]),
        ("par", "pluralism", "a system in which many groups compete freely to influence policy", ["Unions, businesses and environmental groups all lobby lawmakers."]),
        ("par", "corporatism", "a system in which the state grants a few groups official roles in policy", ["The state recognizes one union to negotiate with business leaders."]),
        ("par", "state corporatism", "corporatism in which the state creates and controls the official groups", ["Only party-approved unions are allowed to exist."]),
        ("par", "Duverger’s law", "the idea that single-member plurality systems tend toward two parties", ["Small parties fade because they rarely win a district outright."]),
        ("par", "gerrymandering", "drawing district boundaries to favor one party", ["A district is shaped to include as many of one party’s voters as possible."]),
        ("par", "electoral authoritarianism", "a regime that holds elections that are not free or fair", ["Opposition candidates are blocked from the ballot and the media is controlled."]),
        ("par", "Independent National Electoral Commission", "Nigeria’s body that runs national elections", ["Nigeria’s election commission announces the official presidential result."]),
        ("par", "National Electoral Institute", "Mexico’s independent body that organizes federal elections", ["Mexico’s election authority issues voter ID cards and counts ballots."]),
        ("par", "party discipline", "the expectation that legislators vote with their party", ["Members who vote against the party leadership lose their posts."])],
    5: [("dev", "globalization", "the growing connection of economies and cultures across the world", ["A factory in one country assembles parts made in five others."]),
        ("dev", "neoliberalism", "policies favoring free markets, privatization and reduced state spending", ["The state sells its airline and cuts subsidies."]),
        ("dev", "privatization", "selling state-owned enterprises to private owners", ["The government sells the national oil company to investors."]),
        ("dev", "nationalization", "the state taking ownership of a private industry", ["The government takes control of the country’s oil fields."]),
        ("dev", "import substitution industrialization", "a strategy of protecting domestic industries from imports", ["High tariffs protect local car makers from foreign competition."]),
        ("dev", "export-oriented industrialization", "a strategy of growing by producing goods for foreign markets", ["Factories in special zones make goods for sale abroad."]),
        ("dev", "structural adjustment", "economic reforms required in exchange for international loans", ["The IMF requires cuts in subsidies before releasing a loan."]),
        ("dev", "social policy", "government programs that address social problems such as poverty and health", ["The state pays cash to poor families who keep children in school."]),
        ("dev", "conditional cash transfer", "a payment to poor families that requires actions such as school attendance", ["Families receive money if children attend school and get checkups."]),
        ("dev", "GDP per capita", "the value of a country’s output divided by its population", ["Output is $10 trillion and the population is 500 million: $20,000 per person."]),
        ("dev", "Gini index", "a measure of income inequality from 0 (equal) to 100 (unequal)", ["A country’s inequality score rises from 35 to 48."]),
        ("dev", "Human Development Index", "a measure combining health, education and income", ["A country improves its score as life expectancy and schooling rise."]),
        ("dev", "resource curse", "the problem that resource wealth can weaken development and democracy", ["Oil money funds corruption instead of schools."]),
        ("dev", "urbanization", "the movement of population from rural areas to cities", ["Millions of farmers move to coastal cities for factory jobs."]),
        ("dev", "industrialization", "the growth of manufacturing in an economy", ["Steel mills and car plants replace farms as the main source of jobs."]),
        ("dev", "free trade agreement", "a treaty that lowers trade barriers between countries", ["Three countries drop tariffs on most goods traded among them."]),
        ("dev", "supranational organization", "a body whose rules can bind member states", ["Member states must follow the bloc’s trade rules."]),
        ("dev", "brain drain", "the emigration of skilled workers", ["Doctors leave for higher salaries abroad."]),
        ("dev", "remittances", "money sent home by migrants working abroad", ["Workers in another country send part of their wages to their families."]),
        ("dev", "economic reform", "changes to how an economy is organized, such as opening markets", ["China allows private farms and foreign investment after 1978."])],
}
GN = {"sys": "political systems and regimes", "ins": "political institutions", "cul": "political culture and participation",
      "par": "party and electoral systems", "dev": "political and economic change"}

# (country index, fact, unit)
F = [
    (0, "has an uncodified constitution made up of statutes, court rulings and conventions", 1), (0, "is a constitutional monarchy with a ceremonial monarch", 1),
    (0, "has devolved parliaments or assemblies in Scotland, Wales and Northern Ireland", 1), (0, "is a unitary state", 1),
    (0, "has a parliamentary system in which the prime minister leads the majority party in the House of Commons", 2),
    (0, "has a Supreme Court created in 2009 that cannot strike down acts of Parliament", 2), (0, "has an unelected upper house, the House of Lords", 2),
    (0, "elects members of its lower house by first-past-the-post in single-member districts", 4), (0, "held a 2016 referendum in which voters chose to leave the European Union", 4),
    (0, "has a long tradition of pluralist interest groups and a free press", 3), (0, "pioneered privatization of state industries under Margaret Thatcher in the 1980s", 5),
    (0, "has a National Health Service that provides health care to all residents", 5), (0, "has the Conservative and Labour parties as its two largest parties", 4),
    (1, "is a federal republic with 31 states and Mexico City", 1), (1, "had one party, the PRI, win every presidential election from 1929 to 2000", 1),
    (1, "elects a president for a single six-year term", 2), (1, "has a bicameral Congress of Deputies and Senators", 2),
    (1, "uses a mixed electoral system for its Chamber of Deputies", 4), (1, "has an independent National Electoral Institute that runs elections", 4),
    (1, "joined NAFTA in 1994, later replaced by the USMCA", 5), (1, "created the conditional cash transfer program Prospera (formerly Oportunidades)", 5),
    (1, "saw the Zapatista uprising in Chiapas in 1994", 3), (1, "nationalized its oil industry in 1938, creating PEMEX", 5),
    (1, "elected the MORENA party’s candidate as president in 2018 and 2024", 4),
    (2, "is a federation with a powerful, directly elected president", 1), (2, "has a semi-presidential system with a president and a prime minister", 2),
    (2, "has a bicameral Federal Assembly made up of the State Duma and the Federation Council", 2), (2, "amended its constitution in 2020 to let the president serve until 2036", 1),
    (2, "has a dominant party, United Russia, in its legislature", 4), (2, "requires many foreign-funded groups to register as “foreign agents”", 3),
    (2, "depends heavily on oil and natural gas exports for state revenue", 5), (2, "went through rapid privatization in the 1990s that created wealthy oligarchs", 5),
    (2, "was the largest successor state when the Soviet Union collapsed in 1991", 1), (2, "uses a mixed electoral system for the State Duma with a 5 percent threshold", 4),
    (3, "is a theocratic republic led by a Supreme Leader", 1), (3, "has a Guardian Council that vets candidates and laws", 2),
    (3, "elects a president who is subordinate to the Supreme Leader", 2), (3, "has a unicameral legislature called the Majles", 2),
    (3, "was created by the 1979 revolution that overthrew the shah", 1), (3, "relies heavily on oil revenue, making it a rentier state", 5),
    (3, "saw large protests after the disputed 2009 presidential election", 3), (3, "has an Assembly of Experts that chooses the Supreme Leader", 2),
    (3, "has an economy hurt by international sanctions over its nuclear program", 5), (3, "saw nationwide protests in 2022 after the death of Mahsa Amini", 3),
    (4, "is a one-party state led by the Communist Party", 1), (4, "has a National People’s Congress that meets once a year", 2),
    (4, "has a Politburo Standing Committee at the top of its ruling party", 2), (4, "began market reforms under Deng Xiaoping in 1978", 5),
    (4, "blocks many foreign websites with the Great Firewall", 3), (4, "removed presidential term limits in 2018", 1),
    (4, "created special economic zones to attract foreign investment", 5), (4, "uses a household registration system called hukou", 5),
    (4, "allows only parties that accept the Communist Party’s leadership", 4), (4, "saw the Tiananmen Square protests crushed in 1989", 3),
    (5, "is a federal republic with 36 states", 1), (5, "has a presidential system modeled partly on the United States", 2),
    (5, "has a bicameral National Assembly made up of a Senate and a House of Representatives", 2), (5, "returned to civilian rule in 1999 after years of military government", 1),
    (5, "has an Independent National Electoral Commission that runs elections", 4), (5, "has coinciding ethnic and religious cleavages between its north and south", 3),
    (5, "depends on oil for most of its export earnings", 5), (5, "uses Sharia law for some cases in several northern states", 1),
    (5, "fought the Biafra civil war from 1967 to 1970", 3), (5, "has major ethnic groups including the Hausa-Fulani, Yoruba and Igbo", 3),
    (5, "requires a presidential winner to get at least 25 percent of the vote in two-thirds of the states", 4), (5, "faces attacks from the insurgent group Boko Haram", 1),
]


def country_maker(u):
    rows = [f for f in F if f[2] == u] + [f for f in F if f[2] != u][:0]
    allf = F

    def mk(R, lv):
        ci, fact, _ = R.choice(rows if R.random() < .8 else allf)
        k = R.randrange(3)
        if k == 0:
            w = [c for i, c in enumerate(CT) if i != ci]
            R.shuffle(w)
            return item("Which of the six course countries %s?" % fact, CT[ci][0].upper() + CT[ci][1:], [x[0].upper() + x[1:] for x in w[:3]],
                        "%s %s." % (CT[ci][0].upper() + CT[ci][1:], fact))
        if k == 1:
            oth = [f for f in allf if f[0] != ci]
            R.shuffle(oth)
            oth.sort(key=lambda f: f[2] != u)
            return item("Which statement about %s is accurate?" % CT[ci], "It %s." % fact, ["It %s." % f[1] for f in oth[:3]],
                        "%s %s." % (CT[ci][0].upper() + CT[ci][1:], fact))
        oth = [f for f in allf if f[0] != ci and f[2] == u] or [f for f in allf if f[0] != ci]
        R.shuffle(oth)
        pairs = ["%s: %s" % (CT[f[0]][0].upper() + CT[f[0]][1:], f[1]) for f in oth[:3]]
        wrong = []
        for f in oth:
            j = (f[0] + R.randrange(1, 6)) % 6
            if j != f[0]:
                wrong.append("%s: %s" % (CT[j][0].upper() + CT[j][1:], f[1]))
            if len(wrong) == 3:
                break
        return item("Which country is correctly matched with a feature of its political system?", "%s: %s" % (CT[ci][0].upper() + CT[ci][1:], fact), wrong,
                    "%s %s." % (CT[ci][0].upper() + CT[ci][1:], fact))
    return mk


# simple data questions: seats under different electoral rules
def seats(R, lv):
    n = R.choice([100, 120, 150, 200])
    v = sorted([R.randint(5, 45) for _ in range(3)], reverse=True)
    if sum(v) >= 100 or v[0] == v[1]:
        return None
    rest = 100 - sum(v)
    s = round(n * v[0] / 100)
    return item("Under pure proportional representation with %d seats, parties win %d%%, %d%% and %d%% of the vote, and small parties win the other %d%%. About how many seats does the largest party win?"
                % (n, v[0], v[1], v[2], rest), str(s), [str(round(n * v[1] / 100)), str(round(n * v[0] / 100 * 1.5)), str(n // 2 + 1), str(v[0])],
                "Seats are proportional to votes: %d%% of %d is about %d." % (v[0], n, s))


MAKERS = {}
for _u in range(1, 6):
    MAKERS["cg_terms%d" % _u] = P.term_maker(_u, T[_u], lambda g: GN[g], {})
    MAKERS["cg_country%d" % _u] = country_maker(_u)
MAKERS["cg_all"] = P.term_maker(0, [r for u in T for r in T[u]], lambda g: GN[g], {})
for _u in T:
    MAKERS["cg_near%d" % _u] = P.term_maker(_u, [r for v in T if abs(v - _u) <= 1 for r in T[v]], lambda g: GN[g], {})
MAKERS["cg_seats"] = seats


def _f(*qa):
    return [{"q": q, "a": a} for q, a in qa]


TEXT = {
    "cg1": (body(["Compare <b>states</b> (territory and sovereignty), <b>nations</b> (shared identity), <b>regimes</b> (lasting rules of politics) and <b>governments</b> (the people in power).",
                  "Regimes range from <b>democratic</b> to <b>authoritarian</b>. Their <b>legitimacy</b> can be traditional, charismatic or rational-legal.",
                  "States divide power as <b>federal</b> (Mexico, Russia, Nigeria) or <b>unitary</b> systems (the UK, Iran, China), and they change through democratization or backsliding."],
                 [("Iran’s Supreme Leader rules partly because of his religious role. What source of legitimacy is this?", ["Authority from religion and custom"], "Traditional legitimacy")],
                 ["Confusing a regime with a government.", "Thinking devolution makes the UK federal; Parliament can still take powers back.", "Assuming that holding elections makes a regime democratic."]),
            _f(("Which course countries are federal?", "Mexico, Russia and Nigeria are federal; the United Kingdom, Iran and China are unitary, although the UK has devolved some powers."),
               ("What is the difference between a state and a nation?", "A state is a political unit with territory and sovereignty; a nation is a people with a shared identity. They do not always match."))),
    "cg2": (body(["Executives may be <b>parliamentary</b> (the UK), <b>presidential</b> (Mexico, Nigeria) or <b>semi-presidential</b> (Russia). Iran and China add a powerful religious or party leadership.",
                  "Legislatures check executives through votes of no confidence, budgets and oversight, but in authoritarian states they often only approve decisions.",
                  "Courts with <b>judicial independence</b> and <b>judicial review</b> limit power; the UK relies instead on parliamentary sovereignty."],
                 [("Which country’s upper house is called the Federation Council?", ["Russia’s Federal Assembly has two chambers"], "Russia")],
                 ["Thinking the UK Supreme Court can overturn acts of Parliament.", "Mixing up Iran’s Guardian Council and its Assembly of Experts.",
                  "Assuming China’s National People’s Congress is the real center of power; the party leadership is."]),
            _f(("How is a prime minister different from a president?", "A prime minister depends on the legislature’s confidence; a president is elected separately for a fixed term."),
               ("What does the Guardian Council do?", "It vets candidates for office and reviews laws passed by Iran’s Majles to be sure they follow the constitution and Islamic law."))),
    "cg3": (body(["<b>Political culture</b> and <b>socialization</b> shape how citizens see government. Ideologies range from liberalism and socialism to communism, fascism and religious fundamentalism.",
                  "<b>Civil society</b> and social movements let citizens act outside the state; authoritarian regimes limit them through censorship, registration laws and state media.",
                  "<b>Cleavages</b> divide societies by ethnicity, religion, region or class. Coinciding cleavages deepen conflict; cross-cutting ones soften it."],
                 [("Nigeria’s north is mostly Muslim and Hausa-Fulani; the south is mostly Christian. What is this?", ["Ethnic, religious and regional divisions line up"], "Coinciding cleavages")],
                 ["Confusing civil liberties (freedoms from government) with civil rights (equal treatment).", "Treating every protest as a social movement.",
                  "Assuming censorship means citizens have no way to participate."]),
            _f(("What is civil society?", "Voluntary organizations outside government — such as charities, unions, religious groups and clubs — through which citizens act together."),
               ("How do authoritarian states manage participation?", "They allow limited participation that supports the regime, co-opt groups and restrict independent media and organizations."))),
    "cg4": (body(["<b>First-past-the-post</b> in single-member districts (the UK) tends to produce two large parties; <b>proportional representation</b> gives seats in proportion to votes and supports more parties.",
                  "Mexico and Russia use <b>mixed systems</b>. Thresholds keep very small parties out of the legislature.",
                  "Interest groups influence policy through <b>pluralism</b> (open competition) or <b>corporatism</b> (official roles for a few groups)."],
                 [("A candidate wins a seat with 38 percent of the vote. What system is this?", ["Most votes wins, no majority needed"], "First-past-the-post")],
                 ["Thinking proportional representation always gives one party a majority.", "Confusing a dominant-party system with a one-party state.",
                  "Forgetting that a mixed system combines districts and party lists."]),
            _f(("Why does first-past-the-post favor two parties?", "Small parties rarely win a district outright, so voters and politicians drift toward the two largest parties (Duverger’s law)."),
               ("What is the difference between pluralism and corporatism?", "In pluralism many groups compete freely; in corporatism the state recognizes a few groups and gives them official roles in policy."))),
    "cg5": (body(["States choose between <b>state-led</b> development and <b>market-oriented</b> reform. Privatization, free trade and reduced subsidies are features of neoliberalism.",
                  "Oil-rich states such as Russia, Iran and Nigeria face the <b>resource curse</b>; China grew through export-oriented industrialization after 1978.",
                  "Social policies such as conditional cash transfers address poverty, while globalization and migration bring both growth and inequality."],
                 [("Mexico pays poor families if their children attend school. What policy is this?", ["A cash payment with conditions"], "A conditional cash transfer")],
                 ["Thinking privatization and nationalization mean the same thing.", "Assuming resource wealth always helps democracy.", "Confusing GDP per capita with the Gini index."]),
            _f(("What is the resource curse?", "The tendency for countries that rely on natural resources to suffer corruption, weak institutions and slow development."),
               ("How did China change its economy?", "After 1978 Deng Xiaoping allowed private farming, special economic zones and foreign investment while keeping one-party rule."))),
}
