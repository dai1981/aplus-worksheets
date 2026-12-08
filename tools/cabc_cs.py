# -*- coding: utf-8 -*-
"""
British Columbia, Canada / Computer Science. country ca-bc, subject computer-science (name «Computer Science»).
  Grades 6-9: BC's Curriculum, Applied Design, Skills, and Technologies (ADST) modules Computational Thinking,
  Computers and Communications Devices and Digital Literacy.
  computer-studies-10: Computer Studies 10 (ADST). computer-science-11, computer-science-12: Computer Science 11 and 12 (Mathematics).
  The UK units (KS2/KS3 for grades 6-9, GCSE and A level for 10-12) with Canadian spelling (ca_cs.fix) and our own B.C. law unit.
  python3 cabc_cs.py grade-7 [slug|n ...]      seed: 420000 + 1000 * n + sort  (n: grade number, 10/11/12 for the courses)
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import ca_cs
import uk_cs_ks2 as KS2
import uk_cs_ks3 as KS3
import uk_cs_gcse as GC
import uk_cs_alevel as AL
import us_cs_hs as HS

GRADES = ["grade-6", "grade-7", "grade-8", "grade-9", "computer-studies-10", "computer-science-11", "computer-science-12",
          "computer-programming-11", "computer-programming-12"]
NAME = {"computer-studies-10": "Computer Studies 10", "computer-science-11": "Computer Science 11", "computer-science-12": "Computer Science 12",
        "computer-programming-11": "Computer Programming 11", "computer-programming-12": "Computer Programming 12"}
NUM = {"grade-6": 6, "grade-7": 7, "grade-8": 8, "grade-9": 9, "computer-studies-10": 10, "computer-science-11": 11, "computer-science-12": 12,
       "computer-programming-11": 21, "computer-programming-12": 22}
URL = {6: "https://curriculum.gov.bc.ca/curriculum/adst/6", 7: "https://curriculum.gov.bc.ca/curriculum/adst/7", 8: "https://curriculum.gov.bc.ca/curriculum/adst/8",
       9: "https://curriculum.gov.bc.ca/curriculum/adst/9", 10: "https://curriculum.gov.bc.ca/curriculum/adst/10/computer-studies",
       11: "https://curriculum.gov.bc.ca/curriculum/mathematics/11/computer-science", 12: "https://curriculum.gov.bc.ca/curriculum/mathematics/12/computer-science",
       21: "https://curriculum.gov.bc.ca/curriculum/adst/11/computer-programming", 22: "https://curriculum.gov.bc.ca/curriculum/adst/12/computer-programming"}
DOM = {"CT": "Computational Thinking", "CC": "Computers and Communications Devices", "DL": "Digital Literacy",
       "HW": "Computer Hardware, Software and Networks", "PR": "Computer Programming", "SO": "Technology and Society",
       "PG": "Programming", "U1": "Java Fundamentals and Objects", "U2": "Selection and Iteration", "U3": "Classes and Methods",
       "U4": "Arrays, Algorithms and Files", "DA": "Data and Algorithms", "OO": "Data Structures and Object-Oriented Design"}

# (source, slug, domain, content summary)
ROWS = {
    6: [("Y6", "variables-and-loops", "CT", "Use visual programming to create programs with sequence, repetition and variables."),
        ("Y6", "programming-with-selection", "CT", "Use visual programming to create programs that make decisions with selection."),
        ("Y5", "flowcharts", "CT", "Represent algorithms and problems visually, for example with flow charts."),
        ("Y6", "binary-numbers", "CT", "Represent data in different ways, including binary numbers."),
        ("Y6", "inside-a-computer", "CC", "Describe computer system architecture, including hardware and software, and the function of input and output devices."),
        ("Y5", "networks-and-packets", "CC", "Describe local networks and the internet and how data travels across them."),
        ("Y6", "how-the-internet-works", "CC", "Describe the internet, the World Wide Web and personal communication devices."),
        ("Y6", "online-safety-and-wellbeing", "DL", "Practise safe, responsible and healthy use of digital technology.")],
    7: [("Y7", "computational-thinking", "CT", "Use decomposition, pattern recognition, abstraction and algorithms to solve problems."),
        ("Y7", "algorithms-and-flowcharts", "CT", "Write specific statements to complete a task and represent algorithms with flow charts."),
        ("Y8", "searching-algorithms", "CT", "Use simple algorithms for searching."),
        ("Y8", "sorting-algorithms", "CT", "Use simple algorithms for sorting."),
        ("Y9", "encryption", "CT", "Explore cryptography and code-breaking, for example with cyphers."),
        ("Y7", "binary-numbers", "CT", "Represent numbers and data in binary."),
        ("Y7", "hardware-and-software", "CC", "Describe computer system architecture, including hardware and software."),
        ("Y7", "networks-and-the-internet", "CC", "Describe local networks, intranets and the internet."),
        ("Y7", "online-safety-and-digital-citizenship", "DL", "Practise digital citizenship and protect personal information online.")],
    8: [("Y7", "python-sequence-and-variables", "CT", "Write simple programs as specific and sequential instructions, using variables."),
        ("Y7", "python-selection", "CT", "Write simple programs that make decisions with selection."),
        ("Y8", "python-iteration", "CT", "Write simple programs that use repetition."),
        ("Y8", "python-lists", "CT", "Use lists to store and process data in programs."),
        ("Y8", "binary-addition-and-hexadecimal", "CT", "Represent data in binary and hexadecimal and add binary numbers."),
        ("Y8", "representing-images-and-sound", "CC", "Describe how computers represent images and sound."),
        ("Y8", "boolean-logic-and-logic-gates", "CC", "Use Boolean logic and logic gates to describe how computers make decisions."),
        ("Y8", "html-and-css", "DL", "Create simple web pages with HTML and CSS."),
        ("Y8", "cyber-security", "DL", "Identify security threats and protect devices and personal information.")],
    9: [("Y9", "python-functions", "CT", "Write programs that use functions with parameters and return values."),
        ("Y9", "python-strings-and-data-types", "CT", "Use data types and string operations in programs."),
        ("Y9", "text-units-and-compression", "CC", "Describe units of data, character sets and compression."),
        ("Y9", "the-cpu-and-memory", "CC", "Describe the CPU, memory and storage and how they work together."),
        ("Y9", "networks-and-protocols", "CC", "Describe network hardware and the protocols that let devices communicate."),
        ("Y9", "databases-and-sql", "DL", "Store data in tables and find information with queries."),
        ("BC", "law-ethics-and-the-environment", "DL", "Describe the legal, ethical and environmental issues of digital technology, including privacy, copyright and e-waste.")],
    10: [("G10", "systems-architecture", "HW", "Describe computer hardware such as the CPU, RAM, storage and peripherals."),
         ("G10", "memory-and-storage", "HW", "Compare types of memory and storage devices."),
         ("G10", "systems-software", "HW", "Distinguish between software types and use operating system features, shortcuts and command line operations."),
         ("G10", "networks-and-topologies", "HW", "Describe wired and wireless computer networking."),
         ("G10", "network-security", "HW", "Identify computer security risks and ways to reduce them."),
         ("G10", "units-binary-and-hexadecimal", "HW", "Describe how digital technology stores data in binary and convert between number systems."),
         ("G11", "computational-thinking-and-algorithms", "PR", "Apply the principles of computational thinking: decomposition, abstraction, patterns and algorithms."),
         ("G11", "programming-fundamentals", "PR", "Use introductory computer programming concepts and constructs: variables, operators, selection and loops."),
         ("G11", "trace-tables-and-pseudocode", "PR", "Plan and write simple programs, trace code and correct errors."),
         ("BC", "law-ethics-and-the-environment", "SO", "Describe the impacts and ethical considerations of technology use, including environmental sustainability, digital literacy and digital citizenship.")],
    11: [("G11", "data-types-and-string-handling", "PG", "Represent basic data types: strings, integers, characters and floating-point values."),
         ("G10", "binary-addition-and-shifts", "PG", "Use number systems such as binary and hexadecimal."),
         ("G10", "characters-images-and-sound", "PG", "Represent characters, images and sound as data."),
         ("G11", "subprograms-and-random-numbers", "PG", "Use modularity with functions, parameters and return values, variable scope (local and global) and random numbers."),
         ("G11", "boolean-logic", "PG", "Use logical and relational operators, logical equivalences, simplification and truth tables."),
         ("G11", "arrays-and-file-handling", "DA", "Use arrays and lists: appending, removing, inserting and deleting elements."),
         ("G11", "searching-and-sorting-algorithms", "DA", "Search lists with linear and binary search and develop algorithms with stepwise refinement."),
         ("G11", "producing-robust-programs", "DA", "Test programs and correct errors, translating between pseudocode and code.")],
    12: [("A12", "object-oriented-programming", "OO", "Use encapsulation: create your own data type or class with public, private and static variables."),
         ("A12", "stacks-queues-and-data-structures", "OO", "Describe how data structures such as lists, queues, stacks, dictionaries and maps are organized in memory."),
         ("A13", "linked-lists-and-hash-tables", "OO", "Compare data structures such as lists, maps and dictionaries in memory."),
         ("A13", "trees-and-binary-search-trees", "OO", "Use trees and data structure traversal."),
         ("A13", "sorting-algorithms", "DA", "Use classical sorting algorithms such as bubble, insertion, selection, quick and merge sort."),
         ("A13", "algorithm-complexity-and-big-o", "DA", "Use Big-O notation to predict run-time performance with large data sets."),
         ("A13", "recursion", "DA", "Solve problems recursively, for example factorials, the Fibonacci sequence and palindromes."),
         ("A12", "number-systems-and-twos-complement", "DA", "Represent numbers in memory, including signed integers."),
         ("A13", "computational-methods", "DA", "Model problems computationally and choose suitable problem-solving methods.")],
}

LAW_BC = [("the Criminal Code (unauthorized use of a computer)", "makes it a crime to get into a computer system or account without permission"),
          ("the Criminal Code (mischief in relation to computer data)", "makes it a crime to destroy, change or block access to computer data without permission"),
          ("B.C.’s Personal Information Protection Act (PIPA)", "sets rules for how private organizations in B.C. collect, use and share personal information"),
          ("B.C.’s Freedom of Information and Protection of Privacy Act (FIPPA)", "protects personal information held by public bodies such as B.C. schools and school districts"),
          ("the Copyright Act", "protects creative works such as music, images and software from being copied without permission"),
          ("fair dealing", "allows limited use of copyrighted work for purposes such as education, research or review"),
          ("CASL (Canada’s Anti-Spam Legislation)", "requires consent before businesses send commercial emails and texts"),
          ("the Accessible British Columbia Act", "requires B.C. public organizations to identify and remove barriers for people with disabilities"),
          ("a Creative Commons licence", "lets creators give permission for others to reuse their work under certain conditions"),
          ("open source software", "software whose source code anyone can see, change and share")]
LAW_BC_TF = (["Logging into someone else’s account without permission is a crime in Canada.", "Copyright protects a work as soon as it is created.",
              "In B.C., schools must protect the personal information they hold about students.", "A Creative Commons licence can allow reuse if the creator is credited.",
              "Sending marketing emails without consent can break CASL.", "Recycling old devices at an approved depot reduces e-waste.", "Fair dealing can allow a short quotation in a school report."],
             [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
              ("Spreading a virus is legal if you do not make money from it.", "Damaging computer data without permission is a crime under the Criminal Code."),
              ("A work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically in Canada."),
              ("Fair dealing lets you copy a whole movie if you give credit.", "Fair dealing only covers limited uses, such as a short clip for a review."),
              ("Privacy laws in B.C. only apply to the government.", "PIPA also applies to private organizations such as stores and apps.")])


def law_unit():
    return U("law-ethics-and-the-environment", "SO", "Law, ethics and the environment", "Law and ethics",
             "Canadian and B.C. computer laws, copyright and fair dealing, privacy, accessibility, digital citizenship and the environmental cost of technology",
             "Laws protect data, people and creators", "Hacking is a crime, organizations must protect personal information and copyright protects creative work automatically.",
             "<p>Important laws: the <b>Criminal Code</b> (unauthorized use of a computer and mischief to data), B.C.’s <b>PIPA</b> (personal information held by private organizations) and <b>FIPPA</b> (personal information held by public bodies such as schools), the <b>Copyright Act</b> with <b>fair dealing</b>, <b>CASL</b> (spam) and the <b>Accessible British Columbia Act</b>. Digital technology also raises <b>ethical</b> issues (privacy, bias, cultural appropriation, the digital divide) and <b>environmental</b> issues (e-waste and energy use).</p>",
             [("A student guesses a classmate’s password and reads their messages. Which law is broken?", ["Getting into an account without permission.", "This is unauthorized use of a computer."], "The Criminal Code")],
             ["Thinking anything online is free to copy.", "Thinking fair dealing lets you copy a whole song or movie if you give credit."],
             [("What is the digital divide?", "The gap between people who have good access to technology and the internet and people who do not, for example in remote communities."),
              ("How can we reduce e-waste?", "Repair devices, keep them longer, recycle them at an approved depot and buy refurbished.")],
             lambda K, L: [("Laws and licences", [(K.P(LAW_BC, "What does {k} cover?", "Which law or licence {v}?"), 20)]),
                           ("What kind of issue?", [(K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_BC_TF, topic="computing and the law"), 20)]),
                           ("Threats and the law", [(K.P(F.THREAT, "What is {k}?"), 10), (K.P(LAW_BC, "What does {k} cover?"), 10)]),
                           ("Mixed practice", [(K.P(LAW_BC, "What does {k} cover?"), 7), (K.G(F.ETHICS), 7), (K.TF(*LAW_BC_TF, topic="the law"), 6)])])


def label(g):
    return NAME.get(g, "Grade %d" % NUM[g])


def code(g, d):
    n = NUM[g]
    return ("ADST %d: %s" % (n, DOM[d])) if n <= 9 else "%s: %s" % (NAME[g], DOM[d])


def seo(g, title, short):
    s = ("Grade %d Computer Science: %s Worksheets (BC Curriculum)" % (NUM[g], title)) if NUM[g] <= 9 else "%s: %s Worksheets (BC Curriculum)" % (NAME[g], title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code_):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free B.C. %s computer science worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (label(g), sh, what)


def std_tail(g):
    n = NUM[g]
    if n <= 9:
        return " (summary of BC’s Curriculum, Applied Design, Skills, and Technologies %d)" % n
    if n == 10:
        return " (summary of BC’s Curriculum, Computer Studies 10)"
    return " (summary of BC’s Curriculum, %s)" % NAME[g]


FIX = [(r"\bLondon Underground map\b", "SkyTrain map"), (r"can be reported to CEOP", "can be reported to Cybertip.ca"), (r"\bCEOP\b", "Cybertip.ca"),
       (r"; GCSE pseudocode uses arrays\.", "; Java and many other languages use arrays."), (r"\bGCSE (exam )?pseudocode\b", "pseudocode")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    return ca_cs.fix(s)


CFG = dict(ca_cs.CFG, country="ca-bc", fix=fix, url=lambda g: URL[NUM[g]], label=label, seo=seo, meta=meta, std_tail=std_tail,
           domain=lambda d, g: DOM[d], leak=ca_cs.CFG["leak"].replace("British", "British(?! Columbia)") + r"|Ontario|\bAODA\b|\bPIPEDA\b|\bICS\dU|\bICD2O")


CP_UNITS = {21: ("U1", "U2"), 22: ("U3", "U4")}


def units(g):
    n = NUM[g]
    if n in CP_UNITS:
        import us_cs_csa as CSA
        out = []
        for u, _, std, _ in CSA.UNITS("ap-computer-science-a"):
            if u["dom"] in CP_UNITS[n]:
                out.append((copy.copy(u), code(g, u["dom"]), std, n))
        return out
    src = {"Y5": lambda: KS2.UNITS("year-5"), "Y6": lambda: KS2.UNITS("year-6"), "Y7": lambda: KS3.UNITS("year-7"), "Y8": lambda: KS3.UNITS("year-8"),
           "Y9": lambda: KS3.UNITS("year-9"), "G10": lambda: GC._y10("py"), "G11": lambda: GC._y11("py"), "A12": lambda: AL._y12("py"), "A13": lambda: AL._y13("py")}
    cache = {}
    out = []
    for s, slug, d, std in ROWS[n]:
        if s == "BC":
            u = law_unit()
            y = 9
        else:
            if s not in cache:
                cache[s] = {u["slug"]: u for u, _, _ in src[s]()}
            u = copy.copy(cache[s][slug])
            u.update(HS.OVR.get(slug, {}) if s.startswith("G") else ca_cs.OVR_A.get(slug, {}) if s.startswith("A") else {})
            y = {"Y5": 5, "Y6": 6, "Y7": 7, "Y8": 8, "Y9": 9}.get(s, n)
        u["dom"] = d
        u["slug"] = u["slug"].replace("modelling", "modeling")
        out.append((u, code(g, d), std, y))
    return out


def level(g, y):
    n = NUM[g]
    if n in CP_UNITS:
        return Level(d="java", cc="ca", n=12)
    if n <= 9:
        return Level(d="blk" if y <= 6 else "py", cc="ca", n=y)
    return Level(d="py", cc="ca", n=n)


def cp_fix(s):
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    return "".join(p if p.startswith("<span class='code'>") else
                   re.sub(r"\bon the exam\b", "in this course", re.sub(r"\bbehavior", "behaviour", re.sub(r"\bBehavior", "Behaviour", p))) for p in parts)


CFG_CP = dict(CFG, us=True, fix=cp_fix, bad=re.compile(r"\b(color|favorite|behavior|center|gray|maths|pupils?|Year \d|denary)\b"),
              leak=CFG["leak"] + r"|\bAP\b|College Board|\bexam\b|\bU\.S\.|America")


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    for i, (u, c, std, y) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG_CP if NUM[g] in CP_UNITS else CFG, g, u, sort, c, std, 420000 + 1000 * NUM[g] + sort, level(g, y))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
