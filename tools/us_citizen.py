# -*- coding: utf-8 -*-
"""
U.S. citizenship test practice: the civics part of the naturalization interview (USCIS).
country `us`, subject `citizenship-test` (name "Citizenship Test"), grade `civics` (name "Civics Test").
Each unit has 100 questions (5 sets × 20), easy → hard: first every civics fact of the topic (us_civics.FACTS),
then questions from this site's social studies units and own makers (us_adult_own, us_civics), pooled as in us_ap.py.
No question depends on who holds an office today.
  python3 tools/us_citizen.py [slug|n …] [--dry]
seed: 2400000 + sort.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit, balance
import us_adult  # noqa: F401  (sandbox, script resolver, fixes)
import us_ap as A
import us_ap_own, us_adult_own, us_civics
from us_ap_own import body

UPDATED = "2026-12-16"
URL = "https://www.uscis.gov/citizenship/find-study-materials-and-resources/study-for-the-test"
STD0 = "practice for the civics test of the U.S. naturalization interview (USCIS)"
us_ap_own.MAKERS.update(us_adult_own.MAKERS)
us_ap_own.MAKERS.update(us_civics.MAKERS)
SETS = ["Civics test questions", "Practice 1", "Practice 2", "Practice 3", "Mixed review"]
SG, SH = "us/social-studies/us-government", "us/social-studies/us-history"
S3, S4, S5, S8 = ("us/social-studies/grade-3", "us/social-studies/grade-4", "us/social-studies/grade-5", "us/social-studies/grade-8")


def P(prefix, *slugs):
    return ["%s/%s" % (prefix, s) for s in slugs]


def U(slug, dom, title, kb, ks, std, facts, src, own, think, ex, mist, faq):
    return dict(slug=slug, dom=dom, title=title, kb=kb, ks=ks, std=std, facts=facts, src=src, own=own,
                body=body(think, ex, mist), faq=[{"q": q, "a": a} for q, a in faq])


UNITS = [
    U("principles-of-american-democracy", "American Government", "Principles of American Democracy",
      "Power comes from the people", "The Constitution, the Bill of Rights, amendments, the Declaration of Independence, the rule of law and self-government.",
      "Principles of American democracy: the Constitution, amendments, rights, the rule of law and the economic system", "civ_P",
      P(SG, "foundations-of-american-government", "principles-of-the-constitution") + P(S5, "the-constitution"),
      [(30, "civ_principles"), (12, "ss_docs")],
      ["The <b>Constitution</b> is the supreme law of the land. It sets up the government, defines it and protects basic rights.",
       "Its first three words, <b>“We the People,”</b> show the idea of self-government: power comes from the people.",
       "An <b>amendment</b> is a change or addition. The first ten amendments are the <b>Bill of Rights</b>; there are 27 amendments in all."],
      [("What is the supreme law of the land?", ["The Constitution calls itself “the supreme Law of the Land”"], "the Constitution")],
      ["Mixing up the Declaration of Independence (1776, independence) and the Constitution (1787, the plan of government).",
       "Saying there are 10 amendments; there are 27, and the first 10 are the Bill of Rights."],
      [("How many civics questions are asked at the interview?", "The officer asks questions from the official USCIS list. Check the USCIS study page for the current number of questions asked and how many you must answer correctly."),
       ("What is the rule of law?", "Everyone, including leaders and the government, must follow the law.")]),
    U("system-of-government", "American Government", "System of Government",
      "Three branches check each other", "Congress, the president and the courts; checks and balances; federal and state powers; elections and terms.",
      "The system of government: the three branches, Congress, the president, the courts, federalism and elections", "civ_B",
      P(SG, "congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch", "federalism")
      + P(S4, "three-branches-of-government") + P(S3, "local-state-and-national-government"),
      [(25, "ss_powers")],
      ["The <b>legislative</b> branch (Congress: the Senate and the House) makes laws; the <b>executive</b> branch (the president) carries them out; the <b>judicial</b> branch (the courts) explains them.",
       "There are <b>100 senators</b> (six-year terms) and <b>435 representatives</b> (two-year terms). The president serves <b>four years</b>; Supreme Court justices serve for life.",
       "Some powers belong to the federal government (print money, declare war, make treaties) and some to the states (schools, driver’s licenses, police)."],
      [("If the president can no longer serve, who becomes president?", ["First in line is the vice president"], "the vice president"),
       ("How many U.S. senators are there?", ["Two from each of the 50 states", "2 × 50"], "100")],
      ["Saying senators serve four years; they serve six.", "Mixing up the Senate (100, equal for every state) and the House (435, by population)."],
      [("Do I need to know the names of current officials?", "Some interview questions ask for current officeholders, such as the president, your senators and your governor. Look these up close to your interview, because they change."),
       ("What does checks and balances mean?", "Each branch can limit the others, so no branch becomes too powerful. For example, the president can veto a bill, and Congress can override the veto.")]),
    U("rights-and-responsibilities", "American Government", "Rights and Responsibilities",
      "Rights come with responsibilities", "First Amendment freedoms, voting rights, the oath of allegiance and the duties of citizens and residents.",
      "Rights and responsibilities: freedoms, voting, the oath of allegiance, jury service and taxes", "civ_R",
      P(SG, "the-bill-of-rights-and-amendments", "civil-liberties-and-civil-rights", "citizenship-and-civic-participation", "elections-parties-and-voting"),
      [(20, "ss_amend")],
      ["The <b>First Amendment</b> protects speech, religion, the press, assembly and petition. These rights belong to everyone living in the United States.",
       "Only citizens may <b>vote in federal elections</b> and <b>serve on a jury</b>. Everyone must obey the law and pay taxes.",
       "Four amendments expanded voting: the 15th (race), 19th (women), 24th (no poll tax) and 26th (age 18)."],
      [("What is one responsibility that is only for U.S. citizens?", ["Everyone must obey laws and pay taxes", "Only citizens serve on juries and vote in federal elections"], "serve on a jury")],
      ["Saying that only citizens have freedom of speech; everyone in the United States has it.", "Saying the voting age is 21; the 26th Amendment set it at 18."],
      [("What is the Oath of Allegiance?", "At the naturalization ceremony new citizens promise to give up loyalty to other countries, support and defend the Constitution and laws, and serve the country if required."),
       ("When must men register for the Selective Service?", "Between the ages of 18 and 26.")]),
    U("colonial-period-and-independence", "American History", "Colonial Period and Independence",
      "Taxation without representation", "Why colonists came, the 13 colonies, the Revolution, the Declaration of Independence and the Constitution.",
      "American history: the colonial period, the Revolution, the Declaration of Independence and the Constitutional Convention", "civ_C",
      P(S5, "thirteen-colonies", "road-to-revolution", "american-revolution") + P(SH, "colonial-america-and-the-revolution", "the-constitution-and-the-early-republic"),
      [(12, "ss_docs"), (12, "ss_chrono")],
      ["Colonists came for <b>freedom</b>, <b>religious freedom</b> and <b>economic opportunity</b>. American Indians lived here before Europeans arrived.",
       "The colonists fought Britain over <b>taxation without representation</b>. <b>Thomas Jefferson</b> wrote the Declaration of Independence, adopted on <b>July 4, 1776</b>.",
       "The Constitution was written in <b>1787</b> at the Constitutional Convention in Philadelphia. <b>George Washington</b> was the first president."],
      [("Who wrote the Declaration of Independence?", ["The main author was a delegate from Virginia"], "Thomas Jefferson")],
      ["Saying the Constitution was written in 1776; that was the Declaration of Independence.", "Naming a state that was not one of the 13 original colonies, such as Vermont or Maine."],
      [("Name the 13 original states.", "New Hampshire, Massachusetts, Rhode Island, Connecticut, New York, New Jersey, Pennsylvania, Delaware, Maryland, Virginia, North Carolina, South Carolina and Georgia."),
       ("Who wrote the Federalist Papers?", "James Madison, Alexander Hamilton and John Jay, writing as “Publius.”")]),
    U("the-1800s", "American History", "The 1800s",
      "Expansion, Civil War, emancipation", "The Louisiana Purchase, wars of the 1800s, the Civil War, Abraham Lincoln and the fight for women’s rights.",
      "American history in the 1800s: expansion, wars, the Civil War, emancipation and reform", "civ_H",
      P(S8, "the-early-republic", "westward-expansion", "sectionalism-and-slavery", "the-civil-war", "reconstruction") + P(SH, "civil-war-and-reconstruction"),
      [(12, "ss_chrono")],
      ["The United States bought the <b>Louisiana Territory</b> from France in 1803 and <b>Alaska</b> from Russia in 1867.",
       "Wars of the 1800s: the War of 1812, the Mexican-American War, the <b>Civil War</b> (North against South, 1861–1865) and the Spanish-American War.",
       "<b>Abraham Lincoln</b> preserved the Union and issued the Emancipation Proclamation. The 13th Amendment ended slavery. <b>Susan B. Anthony</b> fought for women’s rights."],
      [("Name one problem that led to the Civil War.", ["Slavery, economic reasons and states’ rights are all accepted"], "slavery")],
      ["Saying the Emancipation Proclamation freed every enslaved person in the country; it applied to the Confederate states, and the 13th Amendment ended slavery everywhere.",
       "Placing World War I in the 1800s; it was 1914–1918."],
      [("What did the Emancipation Proclamation do?", "Issued by Lincoln in 1863, it declared enslaved people in the Confederate states to be free."),
       ("Which territory did the United States buy from France?", "The Louisiana Territory, in 1803.")]),
    U("recent-american-history", "American History", "Recent American History",
      "World wars, Cold War, civil rights", "The world wars, the Great Depression, the Cold War, the civil rights movement and September 11, 2001.",
      "American history since 1900: the world wars, the Great Depression, the Cold War, civil rights and September 11", "civ_M",
      P(SH, "world-war-i-and-the-1920s", "great-depression-and-the-new-deal", "world-war-ii", "the-cold-war", "the-civil-rights-movement", "modern-america"),
      [(12, "ss_chrono"), (12, "ss_cases")],
      ["Wars of the 1900s: World War I (president <b>Woodrow Wilson</b>), World War II (president <b>Franklin Roosevelt</b>), Korea, Vietnam and the Persian Gulf War.",
       "During the <b>Cold War</b> the main concern was communism. The <b>civil rights movement</b> worked to end racial discrimination; <b>Martin Luther King, Jr.</b> led it.",
       "On <b>September 11, 2001</b>, terrorists attacked the United States."],
      [("Who did the United States fight in World War II?", ["The Axis powers"], "Japan, Germany and Italy")],
      ["Saying Woodrow Wilson led during World War II; he led during World War I.", "Mixing up the Cold War (against communism) with World War II."],
      [("What did Martin Luther King, Jr. do?", "He fought for civil rights and worked for equality for all Americans."),
       ("Before he was president, Eisenhower was a general. What war was he in?", "World War II.")]),
    U("geography-symbols-and-holidays", "Integrated Civics", "Geography, Symbols and Holidays",
      "50 states, 13 stripes", "Rivers, oceans, borders, territories and the capital; the flag and the anthem; national holidays.",
      "Integrated civics: geography, national symbols and national holidays", "civ_S",
      P(S3, "american-symbols-and-holidays", "maps-and-globes", "landforms-and-bodies-of-water") + P(S4, "regions-of-the-united-states", "states-and-capitals"),
      [],
      ["The <b>Pacific Ocean</b> is on the West Coast and the <b>Atlantic Ocean</b> on the East Coast. The two longest rivers are the <b>Missouri</b> and the <b>Mississippi</b>.",
       "The flag has <b>13 stripes</b> for the 13 original colonies and <b>50 stars</b> for the 50 states. The national anthem is <b>“The Star-Spangled Banner.”</b>",
       "National holidays include Independence Day (July 4), Memorial Day, Labor Day, Veterans Day and Thanksgiving."],
      [("Why does the flag have 50 stars?", ["One star for each state"], "because there are 50 states")],
      ["Mixing up Memorial Day (honors those who died in service) and Veterans Day (honors all veterans).", "Saying the stripes stand for the states; they stand for the 13 colonies."],
      [("What is the capital of the United States?", "Washington, D.C."),
       ("Name one U.S. territory.", "Puerto Rico, Guam, the U.S. Virgin Islands, American Samoa or the Northern Mariana Islands.")]),
]


def make(u, sort, dry):
    R = random.Random(2400000 + sort)
    A.DROP = None
    rows = [f for f in us_civics.FACTS if f[0] == u["facts"][-1]]
    got, tot = A.pool(u["src"], 160, step=4, kmax=8, own=[(len(rows), u["facts"])] + u["own"], cap=8)
    facts = [it for lv, it in got.pop("own", []) if it["q"] in {r[1] for r in rows}]
    rest = [(lv, it) for s, v in got.items() for lv, it in v]
    own_other = [x for x in rest]
    R.shuffle(own_other)
    own_other.sort(key=lambda x: x[0])
    need = 100 - len(facts)
    if len(own_other) < need:
        print("SHORT", u["slug"], len(facts), len(own_other))
        return
    # spread the other questions over the levels
    step = len(own_other) / need
    other = [own_other[int(i * step)][1] for i in range(need)]
    items = facts + other
    sets = [{"title": SETS[i], "items": items[20 * i: 20 * i + 20]} for i in range(5)]
    for st in sets[1:]:
        R.shuffle(st["items"])
    title = "U.S. Citizenship Test: %s" % u["title"]
    unit = {"slug": u["slug"], "title": title, "seo_title": "%s – Civics Test Practice Questions with Answers" % u["title"],
            "short_title": u["title"], "domain": u["dom"], "standard_code": "USCIS civics test: %s" % u["dom"], "standard_url": URL,
            "standard_text": u["std"] + " (" + STD0 + ")",
            "meta_desc": "Free U.S. citizenship test practice: %s. 100 civics questions with answers and short explanations." % u["ks"][:-1].lower()
            if u["ks"].endswith(".") else u["ks"],
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": u["body"], "faq": u["faq"], "sets": sets, "pdf_url": "", "sort": sort,
            "updated": UPDATED}
    balance(unit["sets"], random.Random("pos:cit" + u["slug"]))
    print(u["slug"], "facts", len(facts), "pool", tot)
    if dry:
        if os.environ.get("ADDUMP"):
            json.dump(unit, open(os.path.join(os.environ["ADDUMP"], "cit-" + u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("us", "citizenship-test", "civics", unit)


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    want = [a for a in sys.argv[1:] if a != "--dry"]
    for i, u in enumerate(UNITS, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(u, i, dry)
