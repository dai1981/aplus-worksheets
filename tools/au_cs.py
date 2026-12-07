# -*- coding: utf-8 -*-
"""
Australia / Digital Technologies (Australian Curriculum v9.0, Technologies: Digital Technologies F–10).
  country au, subject digital-technologies (name «Digital Technologies»), grade foundation · year-1 … year-10.
  The UK units for the same age (AU Year N = UK Year N + 1) with v9 content description codes, Australian examples and
  sub-strands as domains; Year 9–10 use the GCSE units (Python) and the A level OOP unit; the law unit is our own.
  python3 au_cs.py year-5 [slug|n ...]      seed: 230000 + 1000 * year (foundation 0) + sort
"""
import re
import sys
import copy
import importlib
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import uk_cs_alevel as AL
import us_cs_hs as HS
import ca_cs as CA

GRADES = ["foundation"] + ["year-%d" % n for n in range(1, 11)]
URL = "https://v9.australiancurriculum.edu.au/f-10-curriculum/learning-areas/technologies/digital-technologies"
DOM = {"DS": "Digital systems", "DR": "Data representation", "AD": "Acquiring, managing and analysing data",
       "ID": "Investigating and defining", "GD": "Generating and designing", "PI": "Producing and implementing",
       "EV": "Evaluating", "CM": "Collaborating and managing", "PS": "Privacy and security"}

# Australian Curriculum v9.0 Digital Technologies content descriptions (long ones shortened)
CD = {
    "AC9TDIFK01": "Recognise and explore digital systems (hardware and software) for a purpose.",
    "AC9TDIFK02": "Represent data as objects, pictures and symbols.",
    "AC9TDIFP01": "Identify some data that is personal and owned by them.",
    "AC9TDI2K01": "Identify and explore digital systems and their components for a purpose.",
    "AC9TDI2K02": "Represent data as pictures, symbols, numbers and words.",
    "AC9TDI2P02": "Follow and describe algorithms involving a sequence of steps, branching (decisions) and iteration (repetition).",
    "AC9TDI2P04": "Use the basic features of common digital tools to create, locate and communicate content.",
    "AC9TDI2P05": "Use the basic features of digital tools to share content and collaborate, following agreed behaviours, supported by trusted adults.",
    "AC9TDI2P06": "Access their school account with a recorded username and password.",
    "AC9TDI2P07": "Discuss that some websites and apps store their personal data online.",
    "AC9TDI4K01": "Explore and describe a range of digital systems and their peripherals for a variety of purposes.",
    "AC9TDI4K02": "Explore transmitting different types of data between digital systems.",
    "AC9TDI4K03": "Recognise different types of data and explore how the same data can be represented differently depending on the purpose.",
    "AC9TDI4P02": "Follow and describe algorithms involving sequencing, comparison operators (branching) and iteration.",
    "AC9TDI4P03": "Generate, communicate and compare designs.",
    "AC9TDI4P04": "Implement simple algorithms as visual programs involving control structures and input.",
    "AC9TDI4P06": "Use the core features of common digital tools to create, locate and communicate content, following agreed conventions.",
    "AC9TDI4P07": "Use the core features of digital tools to share content, plan tasks and collaborate, following agreed behaviours.",
    "AC9TDI4P08": "Access their school account with a memorised password, and explain why a password should be easy to remember but hard for others to guess.",
    "AC9TDI4P09": "Identify what personal data is stored and shared in their online accounts and discuss any associated risks.",
    "AC9TDI6K01": "Investigate the main internal components of common digital systems and their function.",
    "AC9TDI6K02": "Examine how digital systems form networks to transmit data.",
    "AC9TDI6K03": "Explain how digital systems represent all data using numbers.",
    "AC9TDI6K04": "Explore how data can be represented by off and on states (zeros and ones in binary).",
    "AC9TDI6P01": "Define problems with given or co-developed design criteria and by creating user stories.",
    "AC9TDI6P02": "Design algorithms involving multiple alternatives (branching) and iteration.",
    "AC9TDI6P03": "Design a user interface for a digital system.",
    "AC9TDI6P05": "Implement algorithms as visual programs involving control structures, variables and input.",
    "AC9TDI6P07": "Select and use appropriate digital tools to create, locate and communicate content, applying common conventions.",
    "AC9TDI6P09": "Access multiple personal accounts using unique passphrases and explain the risks of password re-use.",
    "AC9TDI6P10": "Explain the creation and permanence of their digital footprint and consider privacy when collecting user data.",
    "AC9TDI8K01": "Explain how hardware specifications affect performance and select appropriate hardware for particular tasks and workloads.",
    "AC9TDI8K02": "Investigate how data is transmitted and secured in wired and wireless networks, including the internet.",
    "AC9TDI8K03": "Investigate how digital systems represent text, image and audio data using integers.",
    "AC9TDI8K04": "Explain how and why digital systems represent integers in binary.",
    "AC9TDI8P01": "Acquire, store and validate data from a range of sources using software, including spreadsheets and databases.",
    "AC9TDI8P03": "Model and query the attributes of objects and events using structured data.",
    "AC9TDI8P05": "Design algorithms involving nested control structures and represent them using flowcharts and pseudocode.",
    "AC9TDI8P06": "Trace algorithms to predict output for a given input and to identify errors.",
    "AC9TDI8P09": "Implement, modify and debug programs involving control structures and functions in a general-purpose programming language.",
    "AC9TDI8P11": "Select and use a range of digital tools efficiently, including unfamiliar features, to create, locate and communicate content, consistently applying common conventions.",
    "AC9TDI8P13": "Explain how multi-factor authentication protects an account when the password is compromised and identify phishing and other cyber security threats.",
    "AC9TDI8P14": "Investigate and manage the digital footprint that existing systems and student solutions collect, and assess whether the data is essential to their purpose.",
    "AC9TDI10K01": "Investigate the role of hardware and software in managing, controlling and securing the movement of and access to data in networked digital systems.",
    "AC9TDI10K02": "Explain how and why online documents separate content, structure and presentation.",
    "AC9TDI10K03": "Investigate simple data compression techniques.",
    "AC9TDI10P01": "Develop techniques to acquire, store and validate data from a range of sources.",
    "AC9TDI10P03": "Model and query entities and their relationships using structured data.",
    "AC9TDI10P04": "Define and decompose real-world problems with design criteria and by interviewing stakeholders to create user stories.",
    "AC9TDI10P05": "Design algorithms involving logical operators and represent them as flowcharts and pseudocode.",
    "AC9TDI10P06": "Validate algorithms and programs by comparing their output against a range of test cases.",
    "AC9TDI10P09": "Implement, modify and debug modular programs, applying selected algorithms and data structures, including in an object-oriented programming language.",
    "AC9TDI10P11": "Select and use a range of digital tools efficiently and responsibly, including emerging tools and advanced features, to create interactive content.",
    "AC9TDI10P13": "Develop cyber security threat models, and explore a software, user or software supply chain vulnerability.",
    "AC9TDI10P14": "Apply the Australian Privacy Principles to critique and manage the digital footprint that existing systems and student solutions collect.",
}

# AU grade -> [(source, slug, codes, sub-strand)]   source: UK year number, "G10"/"G11" (GCSE), "A12" (A level), "AU" (our own)
ROWS = {
    "foundation": [(1, "parts-of-a-computer", "AC9TDIFK01", "DS"), (1, "technology-around-us", "AC9TDIFK01", "DS"),
                   (2, "sorting-and-grouping-data", "AC9TDIFK02", "DR"), (1, "staying-safe-online", "AC9TDIFP01", "PS")],
    "year-1": [(1, "algorithms-and-instructions", "AC9TDI2P02", "GD"), (1, "programming-a-floor-robot", "AC9TDI2P02", "GD"),
               (2, "finding-and-fixing-bugs", "AC9TDI2P02", "GD"), (2, "using-a-computer", "AC9TDI2K01, AC9TDI2P04", "DS"),
               (2, "being-safe-and-kind-online", "AC9TDI2P05, AC9TDI2P06", "PS")],
    "year-2": [(3, "sequences-and-algorithms", "AC9TDI2P02", "GD"), (3, "repetition-in-programs", "AC9TDI2P02", "GD"),
               (3, "debugging-programs", "AC9TDI2P02", "GD"), (3, "inputs-outputs-and-storage", "AC9TDI2K01", "DS"),
               (3, "branching-databases", "AC9TDI2K02", "DR"), (3, "staying-safe-online", "AC9TDI2P06, AC9TDI2P07", "PS")],
    "year-3": [(4, "loops-in-programs", "AC9TDI4P02, AC9TDI4P04", "PI"), (4, "selection-if-then", "AC9TDI4P02, AC9TDI4P04", "PI"),
               (4, "the-internet-and-the-web", "AC9TDI4K02", "DS"), (4, "searching-the-web", "AC9TDI4P06", "CM"),
               (4, "data-in-tables", "AC9TDI4K03", "DR"), (4, "being-responsible-online", "AC9TDI4P07, AC9TDI4P09", "PS")],
    "year-4": [(5, "variables-in-programs", "AC9TDI4P04", "PI"), (5, "selection-and-conditions", "AC9TDI4P02", "GD"),
               (5, "flowcharts", "AC9TDI4P02, AC9TDI4P03", "GD"), (5, "spreadsheets-and-formulas", "AC9TDI4K03, AC9TDI4P06", "DR"),
               (5, "how-search-engines-work", "AC9TDI4P06", "CM"), (5, "networks-and-packets", "AC9TDI4K02", "DS"),
               (5, "digital-footprint-and-wellbeing", "AC9TDI4P08, AC9TDI4P09", "PS")],
    "year-5": [(6, "variables-and-loops", "AC9TDI6P05", "PI"), (6, "programming-with-selection", "AC9TDI6P02, AC9TDI6P05", "PI"),
               (6, "binary-numbers", "AC9TDI6K04", "DR"), (6, "how-the-internet-works", "AC9TDI6K02", "DS"),
               (6, "web-pages-and-html", "AC9TDI6P03, AC9TDI6P07", "GD"), (6, "databases-and-records", "AC9TDI6K03", "DR"),
               (6, "inside-a-computer", "AC9TDI6K01", "DS"), (6, "online-safety-and-wellbeing", "AC9TDI6P09, AC9TDI6P10", "PS")],
    "year-6": [(7, "computational-thinking", "AC9TDI6P01", "ID"), (7, "algorithms-and-flowcharts", "AC9TDI6P02", "GD"),
               (7, "binary-numbers", "AC9TDI6K03, AC9TDI6K04", "DR"), (7, "hardware-and-software", "AC9TDI6K01", "DS"),
               (7, "spreadsheets-and-modelling", "AC9TDI6K03, AC9TDI6P07", "AD"), (7, "networks-and-the-internet", "AC9TDI6K02", "DS"),
               (7, "online-safety-and-digital-citizenship", "AC9TDI6P09, AC9TDI6P10", "PS")],
    "year-7": [(7, "python-sequence-and-variables", "AC9TDI8P09", "PI"), (7, "python-selection", "AC9TDI8P09", "PI"),
               (8, "python-iteration", "AC9TDI8P05, AC9TDI8P09", "PI"), (8, "python-lists", "AC9TDI8P09", "PI"),
               (8, "searching-algorithms", "AC9TDI8P05, AC9TDI8P06", "GD"), (8, "sorting-algorithms", "AC9TDI8P05, AC9TDI8P06", "GD"),
               (8, "binary-addition-and-hexadecimal", "AC9TDI8K04", "DR"), (8, "representing-images-and-sound", "AC9TDI8K03", "DR"),
               (8, "boolean-logic-and-logic-gates", "AC9TDI8P05", "GD"), (8, "html-and-css", "AC9TDI8P11", "CM"),
               (8, "cyber-security", "AC9TDI8P13", "PS")],
    "year-8": [(9, "python-functions", "AC9TDI8P09", "PI"), (9, "python-strings-and-data-types", "AC9TDI8P09", "PI"),
               (9, "text-units-and-compression", "AC9TDI8K03", "DR"), (9, "the-cpu-and-memory", "AC9TDI8K01", "DS"),
               (9, "networks-and-protocols", "AC9TDI8K02", "DS"), (9, "databases-and-sql", "AC9TDI8P01, AC9TDI8P03", "AD"),
               (9, "encryption", "AC9TDI8K02, AC9TDI8P13", "PS")],
    "year-9": [("G11", "computational-thinking-and-algorithms", "AC9TDI10P04, AC9TDI10P05", "ID"),
               ("G11", "programming-fundamentals", "AC9TDI10P09", "PI"), ("G11", "data-types-and-string-handling", "AC9TDI10P09", "PI"),
               ("G11", "trace-tables-and-pseudocode", "AC9TDI10P05, AC9TDI10P06", "GD"), ("G11", "boolean-logic", "AC9TDI10P05", "GD"),
               ("G10", "systems-architecture", "AC9TDI10K01", "DS"), ("G10", "memory-and-storage", "AC9TDI10K01", "DS"),
               ("G10", "compression", "AC9TDI10K03", "DR"), ("G10", "networks-and-topologies", "AC9TDI10K01", "DS"),
               ("G10", "network-security", "AC9TDI10P13", "PS")],
    "year-10": [("G11", "subprograms-and-random-numbers", "AC9TDI10P09", "PI"), ("G11", "arrays-and-file-handling", "AC9TDI10P01, AC9TDI10P09", "PI"),
                ("G11", "searching-and-sorting-algorithms", "AC9TDI10P05", "GD"), ("G11", "producing-robust-programs", "AC9TDI10P01, AC9TDI10P06", "EV"),
                ("A12", "object-oriented-programming", "AC9TDI10P09", "PI"), ("G11", "sql-and-records", "AC9TDI10P03", "AD"),
                ("G11", "programming-languages-and-ides", "AC9TDI10P11", "CM"), ("G10", "protocols-and-layers", "AC9TDI10K01", "DS"),
                ("G10", "systems-software", "AC9TDI10K01", "DS"), ("AU", "privacy-law-and-ethics", "AC9TDI10P14", "PS")],
}
UKMOD = {1: "uk_cs_ks1", 2: "uk_cs_ks1", 3: "uk_cs_ks2", 4: "uk_cs_ks2", 5: "uk_cs_ks2", 6: "uk_cs_ks2", 7: "uk_cs_ks3", 8: "uk_cs_ks3", 9: "uk_cs_ks3"}

LAW_AU = [("the Criminal Code Act 1995 (computer offences)", "makes it a crime to access or change data in a computer without permission"),
          ("the Privacy Act 1988", "sets rules for how government agencies and many businesses collect, use and protect personal information"),
          ("the Australian Privacy Principles", "are the 13 rules in the Privacy Act, such as collecting only the personal information that is needed"),
          ("the Copyright Act 1968", "protects creative works such as music, images and software from being copied without permission"),
          ("fair dealing", "allows limited use of copyright work for purposes such as research or study, criticism or review, and news reporting"),
          ("the Spam Act 2003", "requires consent before businesses send commercial emails and text messages"),
          ("the Online Safety Act 2021", "lets the eSafety Commissioner order the removal of serious cyberbullying and other harmful content"),
          ("a Creative Commons licence", "lets creators give permission for others to reuse their work under certain conditions"),
          ("open source software", "software whose source code anyone can see, change and share")]
LAW_AU_TF = (["Logging into someone else’s account without permission is a crime in Australia.", "Copyright protects a work as soon as it is created.",
              "The Australian Privacy Principles are part of the Privacy Act 1988.", "A Creative Commons licence can allow reuse if the creator is credited.",
              "Sending marketing emails without consent can break the Spam Act 2003.", "Serious cyberbullying can be reported to the eSafety Commissioner.",
              "Recycling old devices properly reduces e-waste.", "Fair dealing can allow a short quotation in a school assignment."],
             [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
              ("Spreading a virus is legal if you do not make money from it.", "Changing or damaging computer data without permission is a crime."),
              ("A work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically in Australia."),
              ("Fair dealing lets you copy a whole movie if you give credit.", "Fair dealing only covers limited uses, such as a short clip for a review."),
              ("An app may collect any personal information it likes, even if it does not need it.", "The Australian Privacy Principles say to collect only the information that is needed."),
              ("Open source software must be kept secret by its users.", "Open source code can be seen, changed and shared.")])


def law_unit():
    return U("privacy-law-and-ethics", "PS", "Privacy, law and ethics", "Privacy and the law",
             "the Privacy Act and the Australian Privacy Principles, computer crime, copyright and fair dealing, online safety, ethics and the environmental cost of technology",
             "Laws protect data, people and creators", "Hacking is a crime, organisations must protect personal information and copyright protects creative work automatically.",
             "<p>Important Australian laws: the <b>Criminal Code Act 1995</b> (computer offences), the <b>Privacy Act 1988</b> with the 13 <b>Australian Privacy Principles</b>, the <b>Copyright Act 1968</b> with <b>fair dealing</b>, the <b>Spam Act 2003</b> and the <b>Online Safety Act 2021</b>, which gives powers to the <b>eSafety Commissioner</b>. Digital technology also raises <b>ethical</b> issues (privacy, bias, the digital divide) and <b>environmental</b> issues (e-waste and energy use).</p>",
             [("A student guesses a classmate’s password and reads their messages. Which law is broken?", ["Getting into an account without permission.", "This is unauthorised access to computer data."], "The Criminal Code Act 1995"),
              ("A game app asks for your home address, but the game does not need it. Which rules apply?", ["The app collects personal information it does not need.", "The privacy principles say to collect only what is necessary."], "The Australian Privacy Principles")],
             ["Thinking anything online is free to copy.", "Thinking fair dealing lets you copy a whole song or movie if you give credit."],
             [("What is the digital divide?", "The gap between people who have good access to technology and the internet and people who do not, for example in remote communities."),
              ("How can we reduce e-waste?", "Repair devices, keep them longer, recycle them at an e-waste drop-off point and buy refurbished.")],
             lambda K, L: [("Laws and licences", [(K.P(LAW_AU, "What does {k} cover?", "Which law or licence {v}?"), 20)]),
                           ("What kind of issue?", [(K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_AU_TF, topic="computing and the law"), 20)]),
                           ("Threats and the law", [(K.P(F.THREAT, "What is {k}?"), 10), (K.P(LAW_AU, "What does {k} cover?"), 10)]),
                           ("Mixed practice", [(K.P(LAW_AU, "What does {k} cover?"), 7), (K.G(F.ETHICS), 7), (K.TF(*LAW_AU_TF, topic="the law"), 6)])])


IZE = r"\b(organ|recogn|minim|maxim|optim|normal|author|initial|summar|visual|priorit|real|special|custom|standard|categor|memor|util|serial|synchron|character|emphas|apolog)iz(e|ed|es|ing|ation|ations|er|ers)\b"
FIX = [(IZE, lambda m: m.group(1) + "is" + m.group(2)), (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bPupils\b", "Students"), (r"\bPupil\b", "Student"),
       (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"), (r"£(\d)", r"$\1"), (r"\bpence\b", "cents"), (r"(\d)p\b", r"\1c"),
       (r"can be reported to CEOP", "can be reported to the eSafety Commissioner"), (r"\bCEOP\b", "the eSafety Commissioner"),
       (r"the postcode matches a pattern such as AA9 9AA", "the postcode is four digits, such as 2000"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1,000 for a kilobyte (the SI prefix); 1,024 bytes is called a kibibyte and is also used."),
       (r"; GCSE pseudocode uses arrays\.", "; many other languages use arrays."), (r"\bGCSE (exam )?pseudocode\b", "pseudocode"),
       (r"\bLondon Underground map\b", "train network map"), (r"\bLondon\b", "Sydney"), (r"\bManchester\b", "Melbourne"), (r"\bthe NHS\b", "a hospital"),
       (r"\bfootball pitch\b", "football oval"), (r"\bhalf term\b", "the school holidays"), (r"\bplaytime\b", "recess"), (r"\bjumper\b", "jumper"),
       (r"\bthe Data Protection Act\b", "the Privacy Act"), (r"\bdata protection law\b", "privacy law"), (r"\bmarks\b", "marks")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    if "<span class='code'>" in s and re.search(r"\b(endif|endfunction|endclass|private \w+)\b", s):
        parts = re.split(r"(<span class='code'>.*?</span>)", s)
        s = "".join(CA.erl_py(p[19:-7]).join(("<span class='code'>", "</span>")) if p.startswith("<span class='code'>") else p for p in parts)
    s = re.sub(r"\bMOD\b", "%", re.sub(r"\bDIV\b", "//", s))
    s = s.replace("new creates an object with", "Calling the class creates an object with").replace("changes the private attribute", "changes the attribute")
    return s


def gn(g):
    return 0 if g == "foundation" else int(g.split("-")[1])


def label(g):
    return "Foundation" if g == "foundation" else "Year %d" % gn(g)


def band(g):
    n = gn(g)
    return "Foundation" if n == 0 else "Years %d–%d" % (n - 1 + n % 2, n + n % 2) if n % 2 else "Years %d–%d" % (n - 1, n)


def seo(g, title, short):
    s = "%s Digital Technologies: %s Worksheets" % (label(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free %s Digital Technologies worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (Australian Curriculum v9.0, %s)." % (label(g), sh, what, code.split(",")[0])


BAD = re.compile(r"\b(color|favorite|behavior|center|gray|Mom|math\b|pupils?|denary|Grade \d)")
CFG = dict(country="au", subject="digital-technologies", kids=("foundation", "year-1"), us=False, bad=BAD, fix=fix,
           url=lambda g: URL, label=label, seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the Australian Curriculum v9.0 Digital Technologies content descriptions, %s)" % band(g),
           domain=lambda d, g: DOM[d],
           leak=r"\bGCSE|\bOCR\b|\bA level|AS level|Data Protection Act|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|\bKS\d|\bYear \d|London|NHS|\bCSTA\b")


def units(g):
    out = []
    srcs = {}
    for s, slug, code, dom in ROWS[g]:
        if s == "AU":
            u = law_unit()
        elif isinstance(s, int):
            if s not in srcs:
                srcs[s] = {u["slug"]: u for u, _, _ in importlib.import_module(UKMOD[s]).UNITS("year-%d" % s)}
            u = copy.copy(srcs[s][slug])
        else:
            if s not in srcs:
                srcs[s] = {u["slug"]: u for u, _, _ in {"G10": GC._y10, "G11": GC._y11, "A12": AL._y12}[s]("py")}
            u = copy.copy(srcs[s][slug])
            u.update(HS.OVR.get(slug, {}) if s.startswith("G") else CA.OVR_A.get(slug, {}))
        u["dom"] = dom
        std = " ".join(CD[c.strip()] for c in code.split(","))
        out.append((u, code, std, s))
    return out


def level(g, s):
    if isinstance(s, int):
        return Level(d="blk" if s <= 6 else "py", kids=s <= 2, cc="au", n=s)
    return Level(d="py", cc="au", n=10 if s == "G10" else 11 if s == "G11" else 12)


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    for i, (u, code, std, s) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 230000 + 1000 * gn(g) + sort, level(g, s))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
