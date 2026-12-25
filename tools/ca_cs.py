# -*- coding: utf-8 -*-
"""
Ontario, Canada / Computer Studies. country ca-on, subject computer-science (name «Computer Studies»), grade grade-10 · grade-11 · grade-12.
  Grade 10: ICD2O Digital Technology and Innovations in the Changing World (2022)
  Grade 11: ICS3U Introduction to Computer Science, Grade 12: ICS4U Computer Science (The Ontario Curriculum, Grades 10 to 12: Computer Studies, 2008)
  The GCSE / A level units (uk_cs_gcse, uk_cs_alevel) with Python code, Canadian spelling and Ontario strands; Canadian law unit is our own.
  python3 ca_cs.py grade-11 [slug|n ...]      seed: 210000 + 1000 * grade + sort
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import uk_cs_alevel as AL
import us_cs_hs as HS

URL_ICD = "https://www.dcp.edu.gov.on.ca/en/curriculum/computer-studies/courses/icd2o"
URL_ICS = "https://www.edu.gov.on.ca/eng/curriculum/secondary/computer10to12_2008.pdf"
COURSE = {10: ("ICD2O", "Digital Technology and Innovations in the Changing World"), 11: ("ICS3U", "Introduction to Computer Science"), 12: ("ICS4U", "Computer Science")}
STRANDS = {10: {"A": "Computational Thinking and Making Connections", "B": "Hardware, Software, and Innovations", "C": "Programming"},
           11: {"A": "Programming Concepts and Skills", "B": "Software Development", "C": "Computer Environments and Systems", "D": "Topics in Computer Science"},
           12: {"A": "Software Development", "B": "Algorithms and Data Structures", "C": "Computer Environments and Systems", "D": "Topics in Computer Science"}}

ROWS = {
    10: [("G11", "computational-thinking-and-algorithms", "A", "Apply computational thinking: decomposition, abstraction, pattern recognition and algorithms, planned with flowcharts and pseudocode."),
         ("G11", "programming-fundamentals", "C", "Write programs that use variables, constants, input and output, arithmetic and comparison operators, selection and loops."),
         ("G11", "data-types-and-string-handling", "C", "Use the data types int, float, bool and str, convert between them, and work with strings."),
         ("G11", "trace-tables-and-pseudocode", "C", "Trace code to find its output and correct logic errors; plan programs in pseudocode."),
         ("G10", "systems-architecture", "B", "Describe the functions of the main internal components of a computer, such as the CPU, and the factors that affect performance."),
         ("G10", "memory-and-storage", "B", "Describe types of memory and storage devices and compare their capacity, speed, cost and durability."),
         ("G10", "systems-software", "B", "Explain the role of operating systems and utility software, and manage files and folders."),
         ("G10", "units-binary-and-hexadecimal", "B", "Describe how data is stored in binary and convert between binary, decimal and hexadecimal; use units of data size."),
         ("G10", "network-security", "A", "Identify threats to data and devices, such as malware and phishing, and the measures that protect personal information."),
         ("CA", "law-ethics-and-the-environment", "A", "Describe the social, ethical, legal and environmental issues of digital technology, including privacy, copyright and e-waste.")],
    11: [("G11", "subprograms-and-random-numbers", "A", "Write subprograms (functions) with parameters and return values, use scope correctly and use library functions such as random numbers."),
         ("G11", "arrays-and-file-handling", "A", "Use one-dimensional and two-dimensional lists, and read from and write to text files."),
         ("G11", "searching-and-sorting-algorithms", "A", "Use standard algorithms such as linear and binary search and bubble, insertion and merge sort."),
         ("G11", "producing-robust-programs", "B", "Validate input, test programs with normal, boundary and erroneous data, and correct syntax, run-time and logic errors."),
         ("G11", "programming-languages-and-ides", "B", "Describe high-level and low-level languages, compilers and interpreters, and the tools of an integrated development environment."),
         ("G11", "boolean-logic", "C", "Use Boolean operators and logic gates and complete truth tables for compound conditions."),
         ("G10", "binary-addition-and-shifts", "C", "Add binary numbers, recognize overflow and use binary shifts."),
         ("G10", "characters-images-and-sound", "C", "Describe how characters, images and sound are represented in binary and calculate file sizes."),
         ("G10", "networks-and-topologies", "C", "Describe network types, hardware and topologies, and the client-server and peer-to-peer models."),
         ("G10", "compression", "D", "Compare lossy and lossless compression and describe run-length encoding and Huffman coding."),
         ("G11", "sql-and-records", "D", "Store data in records and tables and use SQL to search a database.")],
    12: [("A12", "software-development-and-paradigms", "A", "Use software development life cycle models, and compare programming paradigms and design approaches."),
         ("A12", "object-oriented-programming", "A", "Design classes with attributes and methods, and use encapsulation, inheritance and polymorphism."),
         ("A13", "algorithm-complexity-and-big-o", "B", "Analyze the efficiency of algorithms using big O notation."),
         ("A13", "sorting-algorithms", "B", "Implement and compare sorting algorithms, including quicksort and merge sort."),
         ("A13", "recursion", "B", "Design recursive algorithms with base cases and recursive calls, and trace the call stack."),
         ("A12", "stacks-queues-and-data-structures", "B", "Use stacks, queues and other data structures to solve problems."),
         ("A13", "linked-lists-and-hash-tables", "B", "Use linked lists and hash tables and compare them with arrays."),
         ("A13", "trees-and-binary-search-trees", "B", "Build and traverse binary trees and binary search trees."),
         ("A13", "graphs-and-shortest-paths", "B", "Represent graphs and use breadth-first search, depth-first search and Dijkstra’s algorithm."),
         ("A12", "number-systems-and-twos-complement", "C", "Represent signed integers in two’s complement and use binary, hexadecimal and fixed-point numbers."),
         ("A12", "boolean-algebra", "C", "Simplify Boolean expressions with Boolean algebra, De Morgan’s laws and Karnaugh maps."),
         ("A12", "encryption-compression-and-hashing", "D", "Describe symmetric and asymmetric encryption, hashing and compression, and their uses."),
         ("A13", "computational-methods", "D", "Use problem-solving techniques such as decomposition, abstraction, heuristics and backtracking.")],
}
OVR_A = {"object-oriented-programming": dict(
              ex=[("A class starts with class Dog(Pet). Which attributes does a Dog object have?", ["It gets everything defined in Pet.", "Plus anything defined in Dog."], "Pet’s attributes and Dog’s own")],
              what="classes, objects, attributes, methods, constructors, encapsulation, inheritance and polymorphism in Python",
              think="<p>A <b>class</b> defines <b>attributes</b> and <b>methods</b>; calling the class runs the <b>constructor</b> __init__ and creates an <b>object</b>. <b>Encapsulation</b> keeps attributes private and uses methods to read and change them. A subclass <b>inherits</b> from its parent and can <b>override</b> methods (<b>polymorphism</b>).</p>"),
          "boolean-algebra": dict(
              think="<p>Notation: <b>∧</b> AND, <b>∨</b> OR, <b>¬</b> NOT, <b>⊻</b> XOR and <b>≡</b> equivalence. <b>De Morgan’s laws</b>: ¬(A ∧ B) ≡ ¬A ∨ ¬B and ¬(A ∨ B) ≡ ¬A ∧ ¬B. Other laws: absorption, distribution, association, commutation and double negation. Simplified expressions need fewer logic gates.</p>")}

LAW_CA = [("the Criminal Code (unauthorized use of a computer)", "makes it a crime to get into a computer system or account without permission"),
          ("the Criminal Code (mischief in relation to computer data)", "makes it a crime to destroy, change or block access to computer data without permission"),
          ("PIPEDA", "sets rules for how businesses collect, use and share personal information"),
          ("the Copyright Act", "protects creative works such as music, images and software from being copied without permission"),
          ("fair dealing", "allows limited use of copyrighted work for purposes such as education, research or review"),
          ("CASL (Canada’s Anti-Spam Legislation)", "requires consent before businesses send commercial emails and texts"),
          ("the AODA", "requires Ontario organizations to make their websites accessible to people with disabilities"),
          ("a Creative Commons licence", "lets creators give permission for others to reuse their work under certain conditions"),
          ("open source software", "software whose source code anyone can see, change and share")]
LAW_CA_TF = (["Logging into someone else’s account without permission is a crime in Canada.", "Copyright protects a work as soon as it is created.",
              "PIPEDA protects the personal information that businesses collect.", "A Creative Commons licence can allow reuse if the creator is credited.",
              "Sending marketing emails without consent can break CASL.", "Recycling old devices properly reduces e-waste.", "Fair dealing can allow a short quotation in a school report."],
             [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
              ("Spreading a virus is legal if you do not make money from it.", "Damaging computer data without permission is a crime under the Criminal Code."),
              ("A work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically in Canada."),
              ("Fair dealing lets you copy a whole movie if you give credit.", "Fair dealing only covers limited uses, such as a short clip for a review."),
              ("Website accessibility is only a matter of style, not law, in Ontario.", "The AODA sets accessibility rules for Ontario organizations.")])


def law_unit():
    return U("law-ethics-and-the-environment", "A", "Law, ethics and the environment", "Law and ethics",
             "Canadian computer laws, copyright and fair dealing, privacy, accessibility, digital citizenship and the environmental cost of technology",
             "Laws protect data, people and creators", "Hacking is a crime, businesses must protect personal information and copyright protects creative work automatically.",
             "<p>Important Canadian laws: the <b>Criminal Code</b> (unauthorized use of a computer and mischief to data), <b>PIPEDA</b> (personal information held by businesses), the <b>Copyright Act</b> with <b>fair dealing</b>, <b>CASL</b> (spam) and, in Ontario, the <b>AODA</b> (accessibility). Digital technology also raises <b>ethical</b> issues (privacy, bias, the digital divide) and <b>environmental</b> issues (e-waste and energy use).</p>",
             [("A student guesses a classmate’s password and reads their messages. Which law is broken?", ["Getting into an account without permission.", "This is unauthorized use of a computer."], "The Criminal Code")],
             ["Thinking anything online is free to copy.", "Thinking fair dealing lets you copy a whole song or movie if you give credit."],
             [("What is the digital divide?", "The gap between people who have good access to technology and the internet and people who do not, for example in remote communities."),
              ("How can we reduce e-waste?", "Repair devices, keep them longer, recycle them at an approved depot and buy refurbished.")],
             lambda K, L: [("Laws and licences", [(K.P(LAW_CA, "What does {k} cover?", "Which law or licence {v}?"), 20)]),
                           ("What kind of issue?", [(K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_CA_TF, topic="computing and the law"), 20)]),
                           ("Threats and the law", [(K.P(F.THREAT, "What is {k}?"), 10), (K.P(LAW_CA, "What does {k} cover?"), 10)]),
                           ("Mixed practice", [(K.P(LAW_CA, "What does {k} cover?"), 7), (K.G(F.ETHICS), 7), (K.TF(*LAW_CA_TF, topic="the law"), 6)])])


IZE = r"\b(organ|recogn|minim|maxim|optim|normal|author|initial|summar|visual|priorit|real|special|custom|standard|categor|memor|util|serial|synchron|character|emphas|apolog)is(e|ed|es|ing|ation|ations|er|ers)\b"
FIX = [(IZE, lambda m: m.group(1) + "iz" + m.group(2)), (r"\banalys(e|ed|es|ing)\b", lambda m: "analyz" + m.group(1)), (r"\bprogramme(s?)\b", lambda m: "program" + m.group(1)),
       (r"\bMum\b", "Mom"), (r"\bmum\b", "mom"), (r"\bmaths\b", "math"), (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bpractise", "practice"),
       (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"), (r"\bmobile phone", "cellphone"), (r"\bpostcode", "postal code"), (r"\bpetrol\b", "gas"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1,000 for a kilobyte (the SI prefix); 1,024 bytes is called a kibibyte and is also used."),
       (r"the postcode matches a pattern such as AA9 9AA", "the postal code matches a pattern such as A1A 1A1"), (r"\badverts?\b", lambda m: "ads" if m.group(0).endswith("s") else "ad"),
       (r"\brubbish\b", "garbage"), (r"\bfull stop\b", "period"), (r"\bholidays\b", "vacations")]


NB = "\u00a0"


def erl_py(span):
    """OCR exam reference language in a code span -> Python (the shapes used by cs_gen5)"""
    lines = span.split("<br>")
    out, attrs, incls = [], [], False
    for ln in lines:
        t = ln.replace(NB, " ")
        ind = len(t) - len(t.lstrip(" "))
        body = t.strip()
        if re.match(r"(endif|endfunction|endprocedure|endwhile|endclass|next \w+)$", body):
            if body == "endclass":
                incls = False
            continue
        m = re.match(r"class (\w+)(?: inherits (\w+))?$", body)
        if m:
            body, incls, attrs = "class %s%s:" % (m.group(1), "(%s)" % m.group(2) if m.group(2) else ""), True, []
        elif re.match(r"private (\w+)$", body):
            attrs.append(body.split()[1])
            continue
        elif re.match(r"(public )?(procedure|function) ", body):
            m = re.match(r"(?:public )?(?:procedure|function) (\w+)\((.*)\)$", body)
            name, args = m.group(1), m.group(2)
            if incls:
                name = "__init__" if name == "new" else name
                args = "self" + (", " + args if args else "")
            body = "def %s(%s):" % (name, args)
        else:
            body = re.sub(r"^if (.*) then$", r"if \1:", body)
            body = re.sub(r"^elseif (.*) then$", r"elif \1:", body)
            body = re.sub(r"^else$", "else:", body)
            body = re.sub(r"^while (.*)$", lambda m: "while %s:" % m.group(1) if not m.group(1).endswith(":") else body, body)
            body = re.sub(r"^for (\w+) = (\S+) to (\S+)$", r"for \1 in range(\2, \3 + 1):", body)
            body = re.sub(r"\bnew (\w+)\(", r"\1(", body)
            if incls:
                for a in attrs:
                    body = re.sub(r"(?<![.\w])%s\b" % a, "self." + a, body)
        body = re.sub(r"\bMOD\b", "%", re.sub(r"\bDIV\b", "//", body))
        out.append((NB * ind + body.replace(" ", NB)) if body != "&nbsp;" else body)
    return "<br>".join(out)


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    s = "".join(erl_py(p[19:-7]).join(("<span class='code'>", "</span>")) if p.startswith("<span class='code'>") else p for p in parts)
    s = re.sub(r"\bMOD\b", "%", re.sub(r"\bDIV\b", "//", s))
    s = s.replace("new creates an object with", "Calling the class creates an object with").replace("changes the private attribute", "changes the attribute")
    return s


def gn(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Grade %d Computer Studies (%s): %s Worksheets" % (gn(g), COURSE[gn(g)][0], title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free Ontario Grade %d computer studies worksheets (%s) on %s: %s. 100 practice questions with answers and a printable worksheet." % (gn(g), COURSE[gn(g)][0], sh, what)


BAD = re.compile(r"\b(color|favorite|behavior|center|gray|Mum|maths|pupils?|Year \d|denary)\b")
CFG = dict(country="ca-on", subject="computer-science", kids=(), us=False, bad=BAD, fix=fix,
           url=lambda g: URL_ICD if gn(g) == 10 else URL_ICS, label=lambda g: "Grade %d" % gn(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the Ontario curriculum, %s %s, Grade %d)" % (COURSE[gn(g)][0], COURSE[gn(g)][1], gn(g)),
           domain=lambda d, g: STRANDS[gn(g)][d],
           leak=r"\bGCSE|\bOCR\b|\bA level|AS level|Data Protection Act|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage")


def units(g):
    n = gn(g)
    src = {"G10": {u["slug"]: u for u, _, _ in GC._y10("py")}, "G11": {u["slug"]: u for u, _, _ in GC._y11("py")},
           "A12": {u["slug"]: u for u, _, _ in AL._y12("py")}, "A13": {u["slug"]: u for u, _, _ in AL._y13("py")}}
    out = []
    for s, slug, strand, std in ROWS[n]:
        u = law_unit() if s == "CA" else copy.copy(src[s][slug])
        u["dom"] = strand
        u.update(HS.OVR.get(slug, {}) if s.startswith("G") else OVR_A.get(slug, {}))
        out.append((u, "%s, Strand %s: %s" % (COURSE[n][0], strand, STRANDS[n][strand]), std))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = gn(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 210000 + 1000 * n + sort, Level(d="py", cc="ca", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
