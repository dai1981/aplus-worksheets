# -*- coding: utf-8 -*-
"""US Intro to Computer Science (CSTA level 3A, grades 9-10). The GCSE-level units with Python code and CSTA 3A codes.
UNITS(g) -> [(unit, code, std, uk_year)]"""
import copy
import importlib
import us_cs
import uk_cs_gcse as GC
import cs_gen3 as T
import cs_gen4 as H
import cs_facts2 as F2

FILES_PY = [("open(\"data.txt\", \"r\")", "opens a text file so the program can read it"), ("open(\"data.txt\", \"w\")", "opens a file for writing and replaces what was in it"),
            ("open(\"data.txt\", \"a\")", "opens a file to add lines to the end"), ("f.readline()", "reads the next line of the file"),
            ("f.write(text)", "writes text to the file"), ("f.close()", "closes the file when the program has finished with it"),
            ("line.strip()", "removes the newline and spaces from the ends of a line")]
OVR = {
    "programming-fundamentals": dict(
        what="variables, constants, operators (including //, % and **), and sequence, selection and iteration in Python",
        kb="% gives the remainder, // the whole number", ks="17 // 5 = 3 and 17 % 5 = 2. Sequence, selection and iteration are the three basic constructs.",
        think="<p>Programs use <b>variables</b>, <b>constants</b>, <b>inputs</b> and <b>outputs</b>, and the three constructs <b>sequence</b>, <b>selection</b> (if, elif, else) and <b>iteration</b> (for loops that count and while loops that check a condition). Python operators include arithmetic (+ − * / // % **), comparison (== != &lt; &lt;= &gt; &gt;=) and Boolean (and, or, not).</p>",
        ex=[("What is 23 % 4?", ["23 ÷ 4 = 5 remainder 3."], "3")],
        mist=["Mixing up // and %.", "Using = for comparison instead of ==."],
        faq=[("What is the difference between a for loop and a while loop?", "A for loop repeats a set number of times or once for each item; a while loop repeats as long as its condition is true, so it may not run at all."),
             ("Why use a constant?", "A constant such as TAX_RATE = 0.08 is written in capitals so everyone knows it should not change, and it can be updated in one place.")]),
    "data-types-and-string-handling": dict(
        what="int, float, bool and str, casting with int(), float() and str(), and string indexing, slicing, len, upper and lower",
        ks="Cast with int(), float() and str(); string indexes and slices count from 0, and s[a:b] stops before b.",
        think="<p>Python data types: <b>int</b> (whole numbers), <b>float</b> (decimals), <b>bool</b> (True or False) and <b>str</b> (text). <b>Casting</b> converts between them: int(\"7\") → 7, str(7) → \"7\". Strings are indexed from 0: s[0] is the first character, len(s) is the number of characters and s[2:5] gives the characters at 2, 3 and 4. s.upper() and s.lower() change the case.</p>",
        ex=[("word = \"NETWORK\". What is word[3:5]?", ["Index 3 (counting from 0) is W.", "The slice stops before index 5, so it takes indexes 3 and 4."], "WO")]),
    "arrays-and-file-handling": dict(
        slug="lists-and-file-handling", title="Lists and file handling", short="Lists and files",
        what="lists, 2D lists (lists of lists), looping through lists, and opening, reading, writing and closing text files",
        kb="grid[row][column], counting from 0", ks="A 2D list is like a table: the first index is the row and the second is the column.",
        think="<p>A <b>list</b> stores many values under one name, counted from index 0. A <b>2D list</b> (a list of lists) stores a table: scores[1][2] is row 1, column 2. <b>File handling</b>: open(\"data.txt\", \"r\") opens a file to read (\"w\" to write), a for loop reads it line by line, strip() removes the newline and close() closes it.</p>",
        ex=[("nums = [4, 7, 1, 9]. What is nums[2]?", ["Index 0 is 4, index 1 is 7.", "Index 2 is 1."], "1")],
        faq=[("Why use a list instead of separate variables?", "One name can hold many values, and a loop can process them all."),
             ("Why must a file be closed?", "To make sure all data is written and to free the file for other programs.")],
        sets=lambda K, L: [("Lists", [(K.F(T.t_list, "py"), 20)]),
                           ("2D lists", [(K.F(H.arr2d, "py"), 20)]),
                           ("File handling", [(K.P(FILES_PY, "What does {k} do?", "Which code {v}?"), 6), (K.F(H.file_read, "py"), 14)]),
                           ("Looping through lists", [(K.F(T.t_list, "py"), 10), (K.F(H.arr2d, "py"), 10)]),
                           ("Mixed practice", [(K.F(T.t_list, "py"), 6), (K.F(H.arr2d, "py"), 6), (K.F(H.file_read, "py"), 8)])]),
    "subprograms-and-random-numbers": dict(
        slug="functions-and-random-numbers", title="Functions and random numbers", short="Functions",
        ks="Parameters receive values; local variables exist only inside the function; random.randint(a, b) includes both ends.",
        kb="Functions can return a value",
        think="<p><b>Functions</b> split a program into named, reusable parts. A function made with def can <b>return</b> a value; one without return just carries out a task (a procedure). <b>Parameters</b> receive values; <b>local variables</b> only exist inside the function. random.randint(1, 6) gives a whole number from 1 to 6 inclusive.</p>",
        ex=[("def triple(n): return n * 3. What is triple(4) + 1?", ["triple(4) = 12.", "12 + 1."], "13")],
        mist=["Thinking a local variable keeps its value after the function ends.", "Thinking random.randint(1, 6) cannot give 6."]),
    "trace-tables-and-pseudocode": dict(
        slug="trace-tables", title="Trace tables", short="Trace tables",
        what="following Python loops and selection line by line with trace tables to find the output and spot errors",
        think="<p>A <b>trace table</b> follows an algorithm line by line, with a column for each variable, so you can find its output and spot logic errors. Algorithms can also be planned in <b>pseudocode</b> or as <b>flowcharts</b> before writing them in a language such as Python.</p>",
        ex=[("x = 1; for i in range(1, 4): x = x * 2 + 1. Values of x?", ["i = 1: x = 3.", "i = 2: x = 7.", "i = 3: x = 15 (range stops before 4)."], "3, 7, 15")],
        mist=["Forgetting that range(1, 4) stops at 3.", "Updating a variable in the table before the line that changes it."]),
}

CSTA3 = {
    "3A-CS-01": "Explain how abstractions hide the underlying implementation details of computing systems embedded in everyday objects.",
    "3A-CS-02": "Compare levels of abstraction and interactions between application software, system software, and hardware layers.",
    "3A-CS-03": "Develop guidelines that convey systematic troubleshooting strategies that others can use to identify and fix errors.",
    "3A-NI-04": "Evaluate the scalability and reliability of networks, by describing the relationship between routers, switches, servers, topology, and addressing.",
    "3A-NI-05": "Give examples to illustrate how sensitive data can be affected by malware and other attacks.",
    "3A-NI-06": "Recommend security measures to address various scenarios based on factors such as efficiency, feasibility, and ethical impacts.",
    "3A-DA-09": "Translate between different bit representations of real-world phenomena, such as characters, numbers, and images.",
    "3A-DA-10": "Evaluate the tradeoffs in how data elements are organized and where data is stored.",
    "3A-AP-13": "Create prototypes that use algorithms to solve computational problems by leveraging prior student knowledge and personal interests.",
    "3A-AP-14": "Use lists to simplify solutions, generalizing computational problems instead of repeatedly using simple variables.",
    "3A-AP-15": "Justify the selection of specific control structures when tradeoffs involve implementation, readability, and program performance, and explain the benefits and drawbacks of choices made.",
    "3A-AP-17": "Decompose problems into smaller components through systematic analysis, using constructs such as procedures, modules, and/or objects.",
    "3A-AP-18": "Create artifacts by using procedures within a program, combinations of data and procedures, or independent but interrelated programs.",
    "3A-AP-21": "Evaluate and refine computational artifacts to make them more usable and accessible.",
    "3A-AP-23": "Document design decisions using text, graphics, presentations, and/or demonstrations in the development of complex programs.",
    "3A-IC-24": "Evaluate the ways computing impacts personal, ethical, social, economic, and cultural practices.",
    "3A-IC-28": "Explain the beneficial and harmful effects that intellectual property laws can have on innovation.",
    "3A-IC-29": "Explain the privacy concerns related to the collection and generation of data through automated processes that may not be evident to users.",
}
ROWS = [
    (11, "computational-thinking-and-algorithms", "3A-AP-17", "AP"),
    (11, "programming-fundamentals", "3A-AP-13, 3A-AP-15", "AP"),
    (11, "trace-tables-and-pseudocode", "3A-AP-15, 3A-AP-23", "AP"),
    (11, "data-types-and-string-handling", "3A-AP-13", "AP"),
    (11, "arrays-and-file-handling", "3A-AP-14", "AP"),
    (11, "subprograms-and-random-numbers", "3A-AP-17, 3A-AP-18", "AP"),
    (11, "searching-and-sorting-algorithms", "3A-AP-15", "AP"),
    (11, "producing-robust-programs", "3A-CS-03, 3A-AP-21", "AP"),
    (11, "boolean-logic", "3A-AP-15", "CS"),
    (10, "systems-architecture", "3A-CS-02", "CS"),
    (10, "memory-and-storage", "3A-DA-10", "CS"),
    (10, "systems-software", "3A-CS-02", "CS"),
    (11, "programming-languages-and-ides", "3A-CS-02", "CS"),
    (10, "units-binary-and-hexadecimal", "3A-DA-09", "DA"),
    (10, "binary-addition-and-shifts", "3A-DA-09", "DA"),
    (10, "characters-images-and-sound", "3A-DA-09", "DA"),
    (10, "compression", "3A-DA-10", "DA"),
    (11, "sql-and-records", "3A-DA-10", "DA"),
    (10, "networks-and-topologies", "3A-NI-04", "NI"),
    (10, "protocols-and-layers", "3A-NI-04", "NI"),
    (10, "network-security", "3A-NI-05, 3A-NI-06", "NI"),
    (0, "US:law", "3A-IC-24, 3A-IC-28, 3A-IC-29", "IC"),
]


def UNITS(g):
    gc = {10: {u["slug"]: u for u, _, _ in GC._y10("py")}, 11: {u["slug"]: u for u, _, _ in GC._y11("py")}}
    out = []
    for y, slug, code, dom in ROWS:
        u = us_cs.us_law_unit() if slug == "US:law" else copy.copy(gc[y][slug])
        u["dom"] = dom
        u.update(OVR.get(slug, {}))
        out.append((u, code, " ".join(CSTA3[c.strip()] for c in code.split(",")), 10))
    return out
