# -*- coding: utf-8 -*-
"""
Singapore / Computing. country sg, subject computer-science (name «Computing»), grade secondary-3 · secondary-4.
  Singapore-Cambridge SEC G3 Computing (Syllabus K349, first examined 2027, formerly O-Level 7155): Module 1 Computing Fundamentals, 2 Algorithms and Programming (Python), 3 Spreadsheets, 4 Networking, 5 Impact of Computing.
  The GCSE units (uk_cs_gcse) with Python code; spreadsheets, computer architecture, parity / checksums / check digits and Singapore law are our own (sg_cs_gen).
  python3 sg_cs.py secondary-3 [slug|n ...]      seed: 350000 + 1000 * level + sort
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import us_cs_hs as HS
import ca_cs as CA
import sg_cs_gen as S
import sg_cs_gen2 as S2

URL = "https://isomer-user-content.by.gov.sg/334/4320fbe7-b9d7-4024-ab0b-b2d42a9cd8c9/K349_y27_sy.pdf"
MOD = {"1": "Computing Fundamentals", "2": "Algorithms and Programming", "3": "Spreadsheets", "4": "Networking", "5": "Impact of Computing"}
SUB = {"1.1": "Computer Architecture", "1.2": "Data Representation", "1.3": "Logic Gates", "2.1": "Problem Analysis", "2.2": "Constructs", "2.3": "Python Code", "2.4": "Testing and Debugging",
       "2.5": "Algorithm Design", "2.6": "Software Engineering", "3.1": "Program Features", "3.2": "Functions", "4.1": "Concepts", "4.2": "Home Networks and the Internet", "4.3": "Security and Privacy",
       "5.1": "General", "5.2": "Intellectual Property", "5.3": "Communication", "5.4": "Emerging Technologies"}


def u_sheet1():
    return U("spreadsheets-and-functions", "1.1", "Spreadsheets and functions", "Spreadsheet functions",
             "spreadsheet tables, data types and the functions SUM, AVERAGE, MAX, MIN, ROUND, INT, MOD, SQRT, IF, AND, OR and COUNTIF",
             "IF chooses, COUNTIF counts, MOD gives the remainder", "Every formula starts with =. Functions work on ranges such as B2:B6, and IF shows one value when a condition is true and another when it is false.",
             "<p>A spreadsheet table has <b>field names</b> at the top of each column and a <b>data type</b> for each field (numeric, text or date). A formula starts with <b>=</b>. "
             "Useful functions: <b>SUM</b>, <b>AVERAGE</b>, <b>MAX</b> and <b>MIN</b> for a range; <b>ROUND</b>(x, n) to n decimal places; <b>INT</b> to remove the decimal part; "
             "<b>MOD</b>(a, b) for the remainder; <b>SQRT</b> for the square root. <b>IF</b>(condition, value if true, value if false) makes a choice, and <b>AND</b> and <b>OR</b> join conditions. "
             "<b>COUNTIF</b>(range, condition) counts the cells that meet a condition.</p>",
             [("B2 contains 47. What does =IF(B2>=50, \"Pass\", \"Fail\") show?", ["47 ≥ 50 is false.", "IF shows the second value when the condition is false."], "Fail"),
              ("What does =MOD(23, 5) show?", ["23 ÷ 5 = 4 remainder 3.", "MOD gives the remainder."], "3")],
             ["Mixing up >= and > when a value is exactly on the pass mark.", "Thinking COUNTIF adds the values instead of counting the cells.", "Thinking INT rounds 7.9 up to 8."],
             [("Why is a phone number stored as text?", "It is not used for calculations, and storing it as a number would remove a leading 0 or the space."),
              ("What is the difference between ROUND and INT?", "ROUND rounds to the nearest value, so ROUND(7.6, 0) = 8; INT just removes the decimal part, so INT(7.6) = 7.")],
             lambda K, L: [("SUM, AVERAGE, MAX and MIN", [(K.F(S.sh_func), 20)]),
                           ("IF, AND and OR", [(K.F(S.sh_if), 20)]),
                           ("COUNTIF and data types", [(K.F(S.sh_countif), 14), (K.G(S.DATA_TYPES, "Which is best stored as {g}?", "Which is NOT best stored as {g}?"), 6)]),
                           ("Spreadsheet words", [(K.P(S.SHEET_TERMS, "What does {k} do?", "Which feature {v}?"), 12), (K.TF(*S.SHEET_TF, topic="spreadsheets"), 8)]),
                           ("Mixed practice", [(K.F(S.sh_func), 7), (K.F(S.sh_if), 7), (K.F(S.sh_countif), 6)])])


def u_sheet2():
    return U("spreadsheet-lookups-and-what-if-analysis", "1.1", "Lookups, cell references and what-if analysis", "Lookups and references",
             "VLOOKUP and HLOOKUP, relative and absolute cell references, conditional formatting and goal seek for what-if analysis",
             "$ fixes a reference when it is copied", "B2 changes when a formula is copied but $B$2 does not. VLOOKUP searches down the first column and HLOOKUP across the first row.",
             "<p><b>VLOOKUP</b>(value, range, column, FALSE) searches <b>down</b> the first column of the range for an exact match and returns the value in the given column of the same row. "
             "<b>HLOOKUP</b> searches <b>across</b> the first row and returns the value in the given row. When a formula is copied, a <b>relative</b> reference such as B2 changes, "
             "but an <b>absolute</b> reference such as $B$2 stays the same; B$2 fixes only the row. <b>Goal seek</b> changes one input until a formula gives the result you want, "
             "which is a kind of <b>what-if analysis</b>.</p>",
             [("C2 contains =B2*$E$1 and is copied to C4. What is in C4?", ["B2 is relative, so it becomes B4.", "$E$1 is absolute, so it stays."], "=B4*$E$1"),
              ("A table has codes in column A and prices in column C. Which formula finds the price of code B07 in A2:C6?", ["VLOOKUP searches column A.", "The price is the 3rd column of the range."], "=VLOOKUP(\"B07\", A2:C6, 3, FALSE)")],
             ["Forgetting the $ signs, so a tax rate cell moves when the formula is copied.", "Counting the column number from column A of the sheet instead of the first column of the range."],
             [("Why use FALSE in VLOOKUP?", "FALSE asks for an exact match, so a code that is not in the table gives an error instead of a wrong price."),
              ("When is goal seek useful?", "When you know the result you want, for example the selling price needed to make $500 profit, and want the spreadsheet to find the input.")],
             lambda K, L: [("VLOOKUP", [(K.F(S.sh_vlookup), 20)]),
                           ("HLOOKUP", [(K.F(S.sh_hlookup), 20)]),
                           ("Copying formulas", [(K.F(S.sh_copy), 20)]),
                           ("Spreadsheet features", [(K.P(S.SHEET_TERMS, "What does {k} do?", "Which feature {v}?"), 12), (K.TF(*S.SHEET_TF, topic="spreadsheet features"), 8)]),
                           ("Mixed practice", [(K.F(S.sh_vlookup), 7), (K.F(S.sh_hlookup), 6), (K.F(S.sh_copy), 7)])])


def u_arch():
    return U("computer-architecture", "2.1", "Computer architecture", "Computer architecture",
             "the processor, main memory, data and address buses, input and output devices and storage media",
             "Buses connect the processor, memory and I/O", "The address bus carries the memory location; the data bus carries the data. n address lines can address 2ⁿ locations.",
             "<p>A computer has a <b>processor</b>, <b>main memory</b> (RAM and ROM), <b>input</b> and <b>output</b> devices and <b>secondary storage</b>. They are connected by <b>buses</b>: "
             "the <b>address bus</b> carries the memory location the processor wants, and the <b>data bus</b> carries the data in both directions. "
             "With n address lines the processor can address 2<sup>n</sup> different locations. Programs and data are loaded from storage into main memory before the processor uses them.</p>",
             [("How many locations can a 16-line address bus address?", ["Each line is 0 or 1.", "2¹⁶ = 65,536."], "65,536")],
             ["Mixing up the address bus and the data bus.", "Thinking secondary storage is faster than main memory."],
             [("Why does a computer need both RAM and storage?", "RAM is fast but loses its contents without power; storage keeps files when the computer is off."),
              ("What is a storage medium?", "The material that holds the data, such as a hard disk, a solid-state drive, an optical disc or a memory card.")],
             lambda K, L: [("Parts of a computer", [(K.P(S.ARCH, "What does {k} do?", "Which part {v}?"), 20)]),
                           ("Input, output and storage", [(K.G(S.ARCH_G, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("Buses", [(K.F(S.bus_width), 14), (K.P(S.ARCH[:4], "What does {k} do?"), 6)]),
                           ("True or false?", [(K.TF(*S.ARCH_TF, topic="computer architecture"), 16), (K.P(S.ARCH, "What does {k} do?"), 4)]),
                           ("Mixed practice", [(K.P(S.ARCH, "What does {k} do?"), 6), (K.G(S.ARCH_G), 6), (K.F(S.bus_width), 8)])])


def u_err():
    return U("error-detection-and-check-digits", "2.2", "Parity, checksums and check digits", "Error detection",
             "even and odd parity, checksums and check digits such as ISBN-13 and modulo 11",
             "A parity bit makes the number of 1s even or odd", "The receiver checks the parity, recalculates the checksum or the check digit, and asks for the data again if it does not match.",
             "<p>Data can be <b>corrupted</b> while it is sent. A <b>parity bit</b> makes the total number of 1s in a byte <b>even</b> (even parity) or <b>odd</b> (odd parity); "
             "a byte that breaks the rule has an error. A <b>checksum</b> is calculated from all the data in a block and sent with it; the receiver calculates it again and compares. "
             "A <b>check digit</b> at the end of a code (such as the last digit of an ISBN-13) is worked out from the other digits and catches typing and scanning mistakes.</p>",
             [("1011001 is sent with even parity. What is the parity bit?", ["There are 4 ones.", "4 is already even, so the parity bit is 0."], "0"),
              ("Data bytes 200, 100, 60. What is the checksum (mod 256)?", ["200 + 100 + 60 = 360.", "360 ÷ 256 leaves 104."], "104")],
             ["Thinking a parity check can find two flipped bits.", "Thinking a parity bit can correct the error."],
             [("Why can parity miss an error?", "If two bits flip, the number of 1s is still even (or still odd), so the check passes."),
              ("Where are check digits used?", "In barcodes, ISBNs, credit card numbers and identity numbers.")],
             lambda K, L: [("Parity bits", [(K.F(S.parity_bit), 20)]),
                           ("Finding parity errors", [(K.F(S.parity_error), 20)]),
                           ("Checksums", [(K.F(S.checksum), 14), (K.P(S.ERRCHK, "What is {k}?", "Which term means: {v}?"), 6)]),
                           ("Check digits", [(K.F(S.isbn), 10), (K.F(S.mod11), 10)]),
                           ("Mixed practice", [(K.F(S.parity_bit), 5), (K.F(S.checksum), 5), (K.F(S.isbn), 5), (K.TF(*S.ERRCHK_TF, topic="error detection"), 5)])])


def u_law():
    return U("ethics-law-and-society", "1.3", "Ethics, law and society", "Ethics and the law",
             "protecting data, threats to privacy, Singapore computer laws, software licences, plagiarism and piracy, and the social and economic impact of computing",
             "Laws protect data, people and creators", "Unauthorised access is a crime, organisations must protect personal data under the PDPA and copyright protects creative work automatically.",
             "<p>Data must be protected from <b>accidental damage</b> (human error, corruption) and <b>malicious acts</b> (unauthorised access, deletion, copying, malware) with backups, passwords, "
             "anti-malware software and firewalls. Important Singapore laws: the <b>Computer Misuse Act</b>, the <b>Personal Data Protection Act (PDPA)</b> and the <b>Copyright Act 2021</b>, "
             "which allows <b>fair use</b> for limited purposes. Software can be <b>freeware</b>, <b>shareware</b>, <b>open source</b> or <b>proprietary</b>. "
             "Copying software without a licence is <b>piracy</b>, and presenting others’ work as your own is <b>plagiarism</b>.</p>",
             [("A student guesses a classmate’s password and reads their messages. Which law is broken?", ["Getting into an account without permission.", "This is unauthorised access to computer material."], "The Computer Misuse Act")],
             ["Thinking anything online is free to copy.", "Mixing up freeware (free to use) and open source (code can be changed)."],
             [("What is the difference between freeware and shareware?", "Freeware is free to use for as long as you like; shareware is free only for a trial period, after which you should pay."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not.")],
             lambda K, L: [("Singapore laws", [(K.P(S.LAW_SG, "What does {k} cover?", "Which law or rule {v}?"), 20)]),
                           ("Software licences, piracy and plagiarism", [(K.P(S.LICENCE, "What is {k}?", "Which term means: {v}?"), 20)]),
                           ("Protecting data and privacy", [(K.G(S.PROTECT, "Which is {g}?", "Which is NOT {g}?"), 10), (K.P(S.PRIVACY, "What is {k}?", "Which threat is {v}?"), 10)]),
                           ("True or false?", [(K.TF(*S.LAW_SG_TF, topic="computing and the law"), 20)]),
                           ("Social and economic impact", [(K.G(S.IMPACT, "Which is {g}?", "Which is NOT {g}?"), 8), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 6), (K.P(S.LICENCE, "What is {k}?"), 6)])])


OWN = {"spreadsheets-and-functions": u_sheet1, "spreadsheet-lookups-and-what-if-analysis": u_sheet2, "computer-architecture": u_arch,
       "error-detection-and-check-digits": u_err, "ethics-law-and-society": u_law}

ROWS = {
    3: [("G10", "units-binary-and-hexadecimal", "1.2", "Represent positive whole numbers in binary, convert between binary, denary and hexadecimal, and calculate with bits, bytes and their decimal and binary multiples."),
        ("G10", "characters-images-and-sound", "1.2", "Represent characters in 8-bit extended ASCII. How images and sound are stored in bits goes beyond the syllabus."),
        ("SG", "spreadsheets-and-functions", "3.2", "Use logical, mathematical and statistical functions such as IF, AND, OR, NOT, SUM, ROUND, MOD, SQRT, AVERAGE, MAX, MIN and COUNTIF."),
        ("SG", "spreadsheet-lookups-and-what-if-analysis", "3.1", "Use relative, absolute and mixed cell references, Goal Seek and conditional formatting, and the lookup functions VLOOKUP and HLOOKUP."),
        ("SG", "computer-architecture", "1.1", "Describe the processor, main memory and secondary storage, and explain what the data bus and the address bus do."),
        ("G11", "boolean-logic", "1.3", "Construct truth tables for logic circuits and Boolean statements with up to 3 inputs, using the gates AND, OR and NOT."),
        ("G11", "computational-thinking-and-algorithms", "2.1", "Identify the inputs, outputs and requirements of a problem, break it into smaller parts and describe a solution with a flowchart."),
        ("G11", "trace-tables-and-pseudocode", "2.4", "Use a trace table to follow the values of variables, find the output of an algorithm, and locate and correct logic errors."),
        ("G11", "programming-fundamentals", "2.3", "Write Python code with variables, input and output, arithmetic and Boolean operators, if, elif and else, and for and while loops."),
        ("G11", "data-types-and-string-handling", "2.3", "Use integers, floats, strings and Booleans, convert between them, and use string length, indexes and slices."),
        ("SG", "ethics-law-and-society", "5.2", "Explain intellectual property, copyright and licences, tell proprietary software, freeware, shareware and open-source software apart, and recognise software piracy and the impact of computing."),
        ("S2", "twos-complement-and-extended-ascii", "1.2", "Represent negative whole numbers in two’s complement and characters in 8-bit extended ASCII."),
        ("S2", "nand-nor-xor-and-boolean-laws", "1.3", "Use the gates NAND, NOR and XOR, construct truth tables with up to 3 inputs and simplify Boolean statements with the Boolean laws, including De Morgan’s theorem."),
        ("S2", "text-date-and-ranking-functions", "3.2", "Use text, date, lookup, mathematical and statistical functions such as LEFT, MID, FIND, DAYS, INDEX, MATCH, CEILING.MATH, LARGE, SMALL, RANK.EQ and SUMIF.")],
    4: [("G10", "memory-and-storage", "1.1", "Compare main memory with secondary storage, and magnetic, optical and solid-state storage by capacity, speed, cost and durability."),
        ("G10", "networks-and-topologies", "4.1", "Compare wired and wireless media, LANs and WANs, client-server and peer-to-peer networks, and star and mesh topologies."),
        ("SG", "error-detection-and-check-digits", "4.1", "Explain how parity checks, checksums, echo checks and automatic repeat requests detect errors in packets, and use check digits to validate data."),
        ("G10", "network-security", "4.3", "Tell security from privacy, explain threats such as malware, phishing and pharming, and describe how anti-malware, firewalls and encryption protect data."),
        ("G11", "subprograms-and-random-numbers", "2.3", "Write and call user-defined functions with parameters and return values, and import modules such as random."),
        ("G11", "arrays-and-file-handling", "2.3", "Use lists and indexes, loop through a list, and read from and write to text files."),
        ("G11", "searching-and-sorting-algorithms", "2.5", "Use and modify algorithms that find the minimum or maximum and search a list. Binary search and sorting go beyond the syllabus."),
        ("G11", "producing-robust-programs", "2.4", "Apply length, range, presence, format, existence and check digit checks, and design test cases with normal, error and boundary data."),
        ("G11", "programming-languages-and-ides", "2.4", "Tell syntax, logic and run-time errors apart and use the tools of a programming environment to find them. Translators go beyond the syllabus."),
        ("S2", "dictionaries-and-text-algorithms", "2.5", "Use dictionaries, local and global variables, and design algorithms that search, filter and split text without built-in methods."),
        ("S2", "home-networks-packets-and-addresses", "4.2", "Describe the modem, router, switch, wireless access point and network interface controller in a home network, packets and protocols, and MAC, IPv4 and IPv6 addresses."),
        ("S2", "artificial-intelligence-and-online-falsehoods", "5.4", "Explain artificial intelligence and machine learning, classify with the nearest neighbour method, describe the risks of biased AI, and explain how engagement-based feeds spread falsehoods and what POFMA does.")],
}

FIX = [(r"TAX_RATE = 0\.08", "GST_RATE = 0.09"), (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "The syllabus has a name for each: 1 kB (kilobyte) is 1,000 bytes and 1 KiB (kibibyte) is 1,024 bytes."),
       (r"the postcode matches a pattern such as AA9 9AA", "the postal code has exactly 6 digits, such as 520123"), (r"\bpostcode", "postal code"),
       (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bMum\b", "Mother"), (r"\bmum\b", "mother"), (r"£(\d+)", r"$\1"), (r"(\d+)p\b", r"\1 cents"),
       (r"\bmaths\b", "mathematics"), (r"\bmobile phone", "handphone")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    s = "".join(CA.erl_py(p[19:-7]).join(("<span class='code'>", "</span>")) if p.startswith("<span class='code'>") else p for p in parts)
    return s


def lv(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Secondary %d Computing: %s Worksheets (SEC G3 K349)" % (lv(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free Singapore Secondary %d computing worksheets (SEC G3 K349, formerly O-Level 7155) on %s: %s. 100 practice questions with answers and a printable worksheet." % (lv(g), sh, what)


CFG = dict(country="sg", subject="computer-science", kids=(), us=False, fix=fix, url=lambda g: URL, label=lambda g: "Secondary %d" % lv(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the Singapore-Cambridge SEC G3 Computing syllabus K349)",
           domain=lambda d, g: MOD[d[0]],
           leak=r"\bGCSE|\bOCR\b|\bA level|AS level|Data Protection Act 2018|Computer Misuse Act 1990|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|\bEdexcel\b|Ofcom|\bNHS\b")


def units(g):
    n = lv(g)
    src = {"G10": {u["slug"]: u for u, _, _ in GC._y10("py")}, "G11": {u["slug"]: u for u, _, _ in GC._y11("py")}}
    out = []
    for s, slug, d, std in ROWS[n]:
        u = OWN[slug]() if s == "SG" else S2.UNITS[slug]() if s == "S2" else copy.copy(src[s][slug])
        u["dom"] = d
        if s[0] == "G":
            u.update(HS.OVR.get(slug, {}))
        out.append((u, "G3 Computing (K349): %s %s" % (d, SUB[d]), std))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 350000 + 1000 * n + sort, Level(d="py", cc="sg", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
