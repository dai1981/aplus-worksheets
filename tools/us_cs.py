# -*- coding: utf-8 -*-
"""
US Computer Science (CSTA K-12 Computer Science Standards, 2017; AP Computer Science Principles and AP Computer Science A).
  python3 us_cs.py grade-3 [slug|n ...]       seed: 170000 + 1000 * order + sort
  K-8: the UK units for the same age (US grade N = UK Year N + 1) with CSTA codes, American spelling and US examples.
  High school: us_cs_hs (Intro to Computer Science, Python), us_cs_csp (AP CSP pseudocode), us_cs_csa (AP CSA, Java).
"""
import re
import sys
import copy
import importlib
from cs_common import build, Level, U
import cs_facts as F

GRADES = ["kindergarten", "grade-1", "grade-2", "grade-3", "grade-4", "grade-5", "grade-6", "grade-7", "grade-8",
          "intro-to-computer-science", "ap-computer-science-principles", "ap-computer-science-a"]
NAME = {"kindergarten": "Kindergarten", "intro-to-computer-science": "Intro to Computer Science",
        "ap-computer-science-principles": "AP Computer Science Principles", "ap-computer-science-a": "AP Computer Science A"}
URL_CSTA = "https://csteachers.org/k12standards/"
URL_CSP = "https://apcentral.collegeboard.org/courses/ap-computer-science-principles"
URL_CSA = "https://apcentral.collegeboard.org/courses/ap-computer-science-a"
DOM = {"AP": "Algorithms and Programming", "DA": "Data and Analysis", "CS": "Computing Systems",
       "NI": "Networks and the Internet", "IC": "Impacts of Computing",
       # AP CSP big ideas
       "CRD": "Creative Development", "DAT": "Data", "AAP": "Algorithms and Programming",
       "CSN": "Computer Systems and Networks", "IOC": "Impact of Computing",
       # AP CSA units
       "U1": "Using Objects and Methods", "U2": "Selection and Iteration", "U3": "Class Creation", "U4": "Data Collections"}

# CSTA K-12 Computer Science Standards (2017), the standards these units use
CSTA = {
    "1A-CS-01": "Select and operate appropriate software to perform a variety of tasks, and recognize that users have different needs and preferences for the technology they use.",
    "1A-CS-02": "Use appropriate terminology in identifying and describing the function of common physical components of computing systems (hardware).",
    "1A-NI-04": "Explain what passwords are and why we use them, and use strong passwords to protect devices and information from unauthorized access.",
    "1A-DA-05": "Store, copy, search, retrieve, modify, and delete information using a computing device and define the information stored as data.",
    "1A-DA-06": "Collect and present the same data in various visual formats.",
    "1A-AP-08": "Model daily processes by creating and following algorithms (sets of step-by-step instructions) to complete tasks.",
    "1A-AP-10": "Develop programs with sequences and simple loops, to express ideas or address a problem.",
    "1A-AP-11": "Decompose (break down) the steps needed to solve a problem into a precise sequence of instructions.",
    "1A-AP-14": "Debug (identify and fix) errors in an algorithm or program that includes sequences and simple loops.",
    "1A-IC-16": "Compare how people live and work before and after the implementation or adoption of new computing technology.",
    "1A-IC-18": "Keep login information private, and log off of devices appropriately.",
    "1B-CS-01": "Describe how internal and external parts of computing devices function to form a system.",
    "1B-CS-02": "Model how computer hardware and software work together as a system to accomplish tasks.",
    "1B-NI-04": "Model how information is broken down into smaller pieces, transmitted as packets through multiple devices over networks and the Internet, and reassembled at the destination.",
    "1B-NI-05": "Discuss real-world cybersecurity problems and how personal information can be protected.",
    "1B-DA-06": "Organize and present collected data visually to highlight relationships and support a claim.",
    "1B-DA-07": "Use data to highlight or propose cause-and-effect relationships, predict outcomes, or communicate an idea.",
    "1B-AP-08": "Compare and refine multiple algorithms for the same task and determine which is the most appropriate.",
    "1B-AP-09": "Create programs that use variables to store and modify data.",
    "1B-AP-10": "Create programs that include sequences, events, loops, and conditionals.",
    "1B-AP-15": "Test and debug (identify and fix) errors in a program or algorithm to ensure it runs as intended.",
    "1B-IC-18": "Discuss computing technologies that have changed the world, and express how those technologies influence, and are influenced by, cultural practices.",
    "1B-IC-21": "Use public domain or creative commons media, and refrain from copying or using material created by others without permission.",
    "2-CS-01": "Recommend improvements to the design of computing devices, based on an analysis of how users interact with the devices.",
    "2-CS-02": "Design projects that combine hardware and software components to collect and exchange data.",
    "2-NI-04": "Model the role of protocols in transmitting data across networks and the Internet.",
    "2-NI-05": "Explain how physical and digital security measures protect electronic information.",
    "2-NI-06": "Apply multiple methods of encryption to model the secure transmission of information.",
    "2-DA-07": "Represent data using multiple encoding schemes.",
    "2-DA-08": "Collect data using computational tools and transform the data to make it more useful and reliable.",
    "2-DA-09": "Refine computational models based on the data they have generated.",
    "2-AP-10": "Use flowcharts and/or pseudocode to address complex problems as algorithms.",
    "2-AP-11": "Create clearly named variables that represent different data types and perform operations on their values.",
    "2-AP-12": "Design and iteratively develop programs that combine control structures, including nested loops and compound conditionals.",
    "2-AP-13": "Decompose problems and subproblems into parts to facilitate the design, implementation, and review of programs.",
    "2-AP-14": "Create procedures with parameters to organize code and make it easier to reuse.",
    "2-AP-16": "Incorporate existing code, media, and libraries into original programs, and give attribution.",
    "2-IC-20": "Compare tradeoffs associated with computing technologies that affect people's everyday activities and career options.",
    "2-IC-21": "Discuss issues of bias and accessibility in the design of existing technologies.",
    "2-IC-23": "Describe tradeoffs between allowing information to be public and keeping information private and secure.",
}

# US grade -> (UK year, [(UK slug, CSTA codes, CSTA domain)])
K8 = {
    "kindergarten": (1, [("algorithms-and-instructions", "1A-AP-08", "AP"), ("programming-a-floor-robot", "1A-AP-10", "AP"),
                         ("parts-of-a-computer", "1A-CS-02", "CS"), ("technology-around-us", "1A-IC-16", "IC"),
                         ("staying-safe-online", "1A-NI-04, 1A-IC-18", "NI")]),
    "grade-1": (2, [("algorithms-in-everyday-life", "1A-AP-08", "AP"), ("programming-a-robot", "1A-AP-10", "AP"),
                    ("finding-and-fixing-bugs", "1A-AP-14", "AP"), ("using-a-computer", "1A-CS-01", "CS"),
                    ("technology-around-us", "1A-IC-16", "IC"), ("being-safe-and-kind-online", "1A-IC-18", "IC"),
                    ("sorting-and-grouping-data", "1A-DA-06", "DA")]),
    "grade-2": (3, [("sequences-and-algorithms", "1A-AP-11", "AP"), ("repetition-in-programs", "1A-AP-10", "AP"),
                    ("debugging-programs", "1A-AP-14", "AP"), ("inputs-outputs-and-storage", "1A-CS-02", "CS"),
                    ("branching-databases", "1A-DA-05", "DA"), ("staying-safe-online", "1A-NI-04", "NI")]),
    "grade-3": (4, [("loops-in-programs", "1B-AP-10", "AP"), ("selection-if-then", "1B-AP-10", "AP"),
                    ("the-internet-and-the-web", "1B-NI-04", "NI"), ("searching-the-web", "1B-IC-18", "IC"),
                    ("data-in-tables", "1B-DA-06", "DA"), ("being-responsible-online", "1B-NI-05", "NI")]),
    "grade-4": (5, [("variables-in-programs", "1B-AP-09", "AP"), ("selection-and-conditions", "1B-AP-10", "AP"),
                    ("flowcharts", "1B-AP-08", "AP"), ("spreadsheets-and-formulas", "1B-DA-07", "DA"),
                    ("how-search-engines-work", "1B-IC-18", "IC"), ("networks-and-packets", "1B-NI-04", "NI"),
                    ("digital-footprint-and-wellbeing", "1B-NI-05", "NI")]),
    "grade-5": (6, [("variables-and-loops", "1B-AP-09, 1B-AP-10", "AP"), ("programming-with-selection", "1B-AP-10", "AP"),
                    ("binary-numbers", "2-DA-07", "DA"), ("how-the-internet-works", "1B-NI-04", "NI"),
                    ("web-pages-and-html", "1B-CS-02", "CS"), ("databases-and-records", "1B-DA-06", "DA"),
                    ("inside-a-computer", "1B-CS-01", "CS"), ("online-safety-and-wellbeing", "1B-NI-05", "NI")]),
    "grade-6": (7, [("computational-thinking", "2-AP-13", "AP"), ("algorithms-and-flowcharts", "2-AP-10", "AP"),
                    ("python-sequence-and-variables", "2-AP-11", "AP"), ("python-selection", "2-AP-12", "AP"),
                    ("binary-numbers", "2-DA-07", "DA"), ("hardware-and-software", "2-CS-02", "CS"),
                    ("spreadsheets-and-modelling", "2-DA-08, 2-DA-09", "DA"), ("networks-and-the-internet", "2-NI-04", "NI"),
                    ("online-safety-and-digital-citizenship", "2-IC-23", "IC")]),
    "grade-7": (8, [("python-iteration", "2-AP-12", "AP"), ("python-lists", "2-AP-11", "AP"),
                    ("searching-algorithms", "2-AP-10", "AP"), ("sorting-algorithms", "2-AP-10", "AP"),
                    ("binary-addition-and-hexadecimal", "2-DA-07", "DA"), ("representing-images-and-sound", "2-DA-07", "DA"),
                    ("boolean-logic-and-logic-gates", "2-CS-02, 2-AP-12", "CS"), ("html-and-css", "2-AP-16", "AP"),
                    ("cyber-security", "2-NI-05", "NI")]),
    "grade-8": (9, [("python-functions", "2-AP-14", "AP"), ("python-strings-and-data-types", "2-AP-11", "AP"),
                    ("text-units-and-compression", "2-DA-07", "DA"), ("the-cpu-and-memory", "2-CS-02", "CS"),
                    ("networks-and-protocols", "2-NI-04", "NI"), ("databases-and-sql", "2-DA-08", "DA"),
                    ("encryption", "2-NI-06", "NI"), ("US:ethics-law-and-the-environment", "2-IC-20, 2-IC-21, 2-IC-23", "IC")]),
}
UKMOD = {1: "uk_cs_ks1", 2: "uk_cs_ks1", 3: "uk_cs_ks2", 4: "uk_cs_ks2", 5: "uk_cs_ks2", 6: "uk_cs_ks2", 7: "uk_cs_ks3", 8: "uk_cs_ks3", 9: "uk_cs_ks3", 10: "uk_cs_gcse", 11: "uk_cs_gcse"}

# British words and UK examples -> American (after cs_common.us_text)
FIX = [(r"\bTube map\b", "subway map"), (r"\brubbers\b", "erasers"), (r"\bA satnav\b", "A GPS"), (r"\ba satnav\b", "a GPS"), (r"\bsatnav\b", "GPS"), (r"\bpost box\b", "mailbox"), (r"\bsceptical\b", "skeptical"),
       (r"phones, tills and", "phones, checkouts and"), (r"\bLondon Underground map\b", "subway map"), (r"\badverts\b", "ads"), (r"\badvert\b", "ad"), (r"\bAdverts\b", "Ads"), (r"\bAdvert\b", "Ad"),
       (r"\bmobile phones\b", "cell phones"), (r"\bmobile phone\b", "cell phone"), (r"Your picture is rubbish\.", "Your picture is terrible."),
       (r"\bschool jumper\b", "school sweatshirt"), (r"\ban ad for holidays\b", "an ad for vacations"), (r"\bholidays\b", "vacations"),
       (r"can be reported to CEOP", "can be reported to the NCMEC CyberTipline"), (r"\bCEOP\b", "the NCMEC CyberTipline"),
       (r"the postcode matches a pattern such as AA9 9AA", "the ZIP code is five digits, such as 90210"),
       (r"\bpostcodes?\b", "ZIP code"), (r"\brubbish\b", "garbage"), (r"\bfull stop\b", "period"), (r"\bdata centres\b", "data centers"),
       (r"\bdata centre\b", "data center"), (r"\btimetable\b", "schedule"), (r"\bmaths\b", "math"), (r"\bplaytime\b", "recess"),
       (r"\bqueueing\b", "waiting in line"), (r"\bcurriculum vitae\b", "résumé"), (r"\bthe NHS\b", "a hospital"),
       (r"\bin hospital\b", "in the hospital"), (r"\bcolour\b", "color"), (r"£(\d)", r"$\1"), (r"\bpence\b", "cents"),
       (r"\bfootball pitch\b", "football field"), (r"\bsurname\b", "last name"), (r"\bSurname\b", "Last name"),
       (r"\bforename\b", "first name"), (r"\bForename\b", "First name"), (r"\bmobile\b", "cell phone"), (r"\bcar park\b", "parking lot"),
       (r"; GCSE pseudocode uses arrays\.", "; Java and many other languages use arrays."), (r"\bGCSE (exam )?pseudocode\b", "pseudocode"),
       (r"\bkerb\b", "curb"), (r"\b([Ll])ook right and left\b", r"\1ook left and right"), (r"\btill in a shop\b", "checkout in a store"),
       (r"\bshops\b", "stores"), (r"\bshop\b", "store"), (r"\bShops\b", "Stores"), (r"\bShop\b", "Store"), (r"\btravellers\b", "travelers"),
       (r"(?<!quotation )(?<!question )(?<!speech )(?<!exclamation )\bmarks\b", "scores"), (r"\bfortnight\b", "two weeks"), (r"\btrolley\b", "cart"), (r"\bhalf term\b", "spring break"), (r"\bdenary\b", "decimal"), (r"\b([Gg])eneralisation", r"\1eneralization"), (r"\bsanitisation", "sanitization"), (r"\bneighbour", "neighbor"), (r"\bNeighbour", "Neighbor"), (r"\bDenary\b", "Decimal"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1,000 for a kilobyte (the SI prefix); 1,024 bytes is called a kibibyte and is also used.")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    return s


def order(g):
    return GRADES.index(g)


def label(g):
    return NAME.get(g, "Grade %s" % g.split("-")[-1])


def url(g):
    return URL_CSP if g == "ap-computer-science-principles" else URL_CSA if g == "ap-computer-science-a" else URL_CSTA


def seo(g, title, short):
    if g in ("ap-computer-science-principles", "ap-computer-science-a"):
        s = "%s: %s Practice Questions" % ("AP CSP" if g.endswith("principles") else "AP CSA", title)
    elif g == "intro-to-computer-science":
        s = "Intro to Computer Science: %s Worksheets" % title
    else:
        s = "%s Computer Science: %s Worksheets" % (label(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    if g.startswith("ap-"):
        return "Free %s practice on %s: %s. 100 multiple-choice questions with answers and explanations, plus a printable worksheet." % (label(g), sh, what)
    return "Free %s computer science worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (CSTA %s)." % (label(g), sh, what, code.split(",")[0])


def std_tail(g):
    if g == "ap-computer-science-principles":
        return " (summary of the AP Computer Science Principles Course and Exam Description; code uses the AP CSP exam reference sheet)"
    if g == "ap-computer-science-a":
        return " (summary of the AP Computer Science A Course and Exam Description; code is in Java)"
    return " (CSTA K–12 Computer Science Standards, 2017)"


CFG = dict(country="us", subject="computer-science", kids=("kindergarten", "grade-1"), us=True, url=url, label=label, seo=seo, meta=meta,
           std_tail=std_tail, domain=lambda d, g: DOM[d], fix=fix,
           leak=r"\bYear \d|\bKS\d|Key Stage|National Curriculum|GCSE|\bOCR\b|\bA level|Data Protection Act|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|£|\bCEOP\b|\bpupils?\b|\bmum\b")

# ------------------------------------------------------------ US law and ethics (grade 8)
LAW_US = [("the Computer Fraud and Abuse Act", "makes it a crime to access a computer or account without permission"),
          ("COPPA (Children's Online Privacy Protection Act)", "requires parental consent before websites collect personal information from children under 13"),
          ("FERPA", "protects the privacy of students' education records"),
          ("U.S. copyright law", "protects creative work such as music, images and software from being copied without permission"),
          ("fair use", "allows limited use of copyrighted work for purposes such as teaching, news or commentary"),
          ("the DMCA (Digital Millennium Copyright Act)", "lets copyright owners ask websites to take down copied work"),
          ("a Creative Commons license", "lets creators give permission for others to reuse their work under certain conditions"),
          ("open source software", "software whose source code anyone can see, change and share"),
          ("proprietary software", "software whose source code is kept secret and that is used under a license")]
LAW_US_TF = (["Logging into someone else's account without permission is against the law.", "Downloading a movie illegally breaks copyright law.",
              "A creative work is protected by copyright as soon as it is made.", "Apps for children under 13 need a parent's consent to collect personal information.",
              "Open source software can be changed by its users.", "Creative Commons licenses can allow reuse with credit.",
              "Schools must keep students' education records private.", "Fair use can allow a short quote from a book in a school report."],
             [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
              ("A website can collect a 9-year-old's address without asking anyone.", "COPPA requires parental consent for children under 13."),
              ("Writing and spreading a virus is legal if nobody pays you.", "Damaging computers without permission is a crime."),
              ("Proprietary software comes with its source code for anyone to edit.", "Its code is kept secret; open source code is shared."),
              ("Fair use means you can copy a whole movie as long as you give credit.", "Fair use only covers limited uses, such as a short clip for a review."),
              ("Work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically when the work is created.")])


def us_law_unit():
    return U("ethics-law-and-the-environment", "IC", "Ethics, law and the environment", "Ethics and the law",
             "U.S. computer laws, copyright, fair use and licenses, privacy, bias, the digital divide and the environmental cost of technology",
             "Laws protect data, systems and creators", "Hacking is a crime, children's data needs a parent's consent and copyright protects creative work automatically.",
             "<p>Key U.S. laws: the <b>Computer Fraud and Abuse Act</b> (hacking), <b>COPPA</b> (children's data online), <b>FERPA</b> (student records) and <b>copyright law</b>, with <b>fair use</b> for limited uses such as teaching. Technology also raises <b>ethical</b> issues (privacy, bias, the digital divide) and <b>environmental</b> issues (e-waste, energy use).</p>",
             [("A student guesses a teacher's password and changes grades. Which law is broken?", ["Accessing a computer without permission.", "Changing data without permission."], "The Computer Fraud and Abuse Act")],
             ["Thinking anything online is free to copy.", "Thinking fair use lets you copy a whole song or movie if you give credit."],
             [("What is the digital divide?", "The gap between people who have good access to technology and the internet and people who do not."),
              ("How can we reduce e-waste?", "Repair devices, keep them longer, recycle them properly and buy refurbished.")],
             lambda K, L: [("Laws and licenses", [(K.P(LAW_US, "What does {k} cover?", "Which law or license {v}?"), 20)]),
                           ("What kind of issue?", [(K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_US_TF, topic="computing and the law"), 20)]),
                           ("Threats and the law", [(K.P(F.THREAT, "What is {k}?"), 10), (K.P(LAW_US, "What does {k} cover?"), 10)]),
                           ("Mixed practice", [(K.P(LAW_US, "What does {k} cover?"), 7), (K.G(F.ETHICS), 7), (K.TF(*LAW_US_TF, topic="the law"), 6)])])


def units(g):
    """[(unit, code, std, uk_year)]"""
    if g in K8:
        y, rows = K8[g]
        uk = {u["slug"]: u for u, _, _ in importlib.import_module(UKMOD[y]).UNITS("year-%d" % y)}
        out = []
        for slug, code, dom in rows:
            u = us_law_unit() if slug.startswith("US:") else copy.copy(uk[slug])
            u["dom"] = dom
            u["slug"] = re.sub("modelling", "modeling", u["slug"])
            out.append((u, code, " ".join(CSTA[c.strip()] for c in code.split(",")), y))
        return out
    mod = {"intro-to-computer-science": "us_cs_hs", "ap-computer-science-principles": "us_cs_csp", "ap-computer-science-a": "us_cs_csa"}[g]
    return importlib.import_module(mod).UNITS(g)


def level(g, y):
    if g == "ap-computer-science-principles":
        return Level(d="csp", cc="us", n=11)
    if g == "ap-computer-science-a":
        return Level(d="java", cc="us", n=12)
    if g == "intro-to-computer-science":
        return Level(d="py", cc="us", n=10)
    return Level(d="blk" if y <= 6 else "py", kids=y <= 2, cc="us", n=y)


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    for i, (u, code, std, y) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 170000 + 1000 * order(g) + sort, level(g, y))


if __name__ == "__main__":
    main()
