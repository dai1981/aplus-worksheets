# -*- coding: utf-8 -*-
"""A level fact tables (OCR H446 style)."""

ARCH = [("pipelining", "fetching the next instruction while the current one is being decoded and executed"),
        ("CISC", "a processor design with many complex instructions, each taking several clock cycles"),
        ("RISC", "a processor design with a small set of simple instructions, each taking one clock cycle"),
        ("a GPU", "a processor with many cores that does the same operation on lots of data at once"),
        ("Harvard architecture", "separate memories and buses for instructions and data"),
        ("von Neumann architecture", "one memory and bus shared by instructions and data"),
        ("a multicore processor", "a single chip with two or more independent processing units"),
        ("a co-processor", "an extra processor that takes on one kind of task, such as floating point maths")]
ARCH_TF = (["RISC processors usually need more RAM to store programs.", "Pipelining can be slowed when a branch instruction changes the flow.",
            "GPUs are good at processing large amounts of data in parallel.", "Harvard architecture is common in embedded systems.",
            "Compilers for RISC processors have more work to do.", "Parallel processing needs the task to be split into parts."],
           [("CISC processors have fewer instructions than RISC processors.", "CISC has many complex instructions; RISC has a small set."),
            ("A GPU is better than a CPU at every task.", "GPUs suit parallel tasks; CPUs are better for general sequential work."),
            ("Pipelining means two CPUs share one memory.", "Pipelining overlaps the stages of different instructions."),
            ("Harvard architecture stores data and instructions in the same memory.", "Harvard keeps them in separate memories."),
            ("Adding cores always speeds up any program in proportion.", "Only the parts that can run in parallel get faster.")])

OS = [("paging", "splitting memory into equal-sized blocks"), ("segmentation", "splitting memory into blocks of different sizes that match logical parts of a program"),
      ("virtual memory", "using part of secondary storage as an extension of RAM"), ("an interrupt", "a signal to the processor that something needs attention"),
      ("an interrupt service routine (ISR)", "the code that runs to deal with an interrupt"), ("the BIOS", "the program that checks the hardware and starts the boot process"),
      ("a device driver", "software that lets the operating system control a piece of hardware"), ("a virtual machine", "software that imitates a complete computer, such as to run another OS"),
      ("disk thrashing", "the computer slows because it keeps swapping pages between RAM and disk")]
SCHED = [("round robin", "gives each job an equal time slice in turn"), ("first come first served", "runs jobs in the order they arrive until each finishes"),
         ("shortest job first", "runs the job with the smallest total time next"), ("shortest remaining time", "runs the job with the least time left to finish, pre-empting others"),
         ("multi-level feedback queues", "moves jobs between several priority queues depending on how they behave")]
OS_TYPES = [("a real-time OS", "responds to inputs within a guaranteed time, such as in a car’s airbag system"),
            ("a distributed OS", "spreads one task across several computers that appear to the user as one"),
            ("an embedded OS", "runs a dedicated device with limited resources, such as a washing machine"),
            ("a multi-user OS", "lets many users share one computer’s resources fairly"),
            ("a multitasking OS", "lets one user run several programs that seem to run at the same time")]
OS_TF = (["Round robin can be unfair to jobs that need a lot of processor time.", "Paging divides memory into fixed-size pages.", "An interrupt with a higher priority can interrupt an ISR.",
          "The BIOS is stored in non-volatile memory.", "First come first served can make short jobs wait behind long ones."],
         [("Segments are always the same size.", "Pages are fixed in size; segments vary."), ("Disk thrashing makes a computer faster.", "Thrashing slows it down because so much time is spent swapping."),
          ("A virtual machine is a physical computer.", "It is software that imitates a computer."), ("Shortest job first needs no estimate of how long jobs take.", "It needs to know or estimate each job’s time."),
          ("Interrupts are only checked once the program finishes.", "The CPU checks for interrupts at the end of each fetch–execute cycle.")])

TRANSLATE = [("lexical analysis", "removing spaces and comments and turning the code into tokens"), ("syntax analysis", "checking that the tokens follow the rules of the language"),
             ("code generation", "producing the object code"), ("optimisation", "making the code run faster or use less memory"),
             ("a linker", "combines the compiled code with library code into one executable"), ("a loader", "copies a program into memory so it can run"),
             ("a library", "pre-written, tested code that programs can use"), ("a symbol table", "records each identifier and its details during compilation")]

METHOD = [("the waterfall model", "each stage is finished before the next begins, with little going back"),
          ("agile methodologies", "small parts are built in short iterations with frequent feedback from the user"),
          ("extreme programming", "pair programming, frequent releases and test-driven development"),
          ("the spiral model", "repeated cycles that focus on finding and reducing risks"),
          ("rapid application development", "prototypes are built quickly and improved with the user’s feedback")]
METHOD_TF = (["The waterfall model suits projects with clear, fixed requirements.", "Agile development welcomes changes to the requirements.",
              "Extreme programming uses pair programming.", "The spiral model is good for large, high-risk projects."],
             [("The waterfall model makes it easy to change requirements late on.", "Going back to an earlier stage is hard and costly."),
              ("Rapid application development never involves the user.", "Users test prototypes and give feedback."),
              ("Agile projects produce all the documentation before any code is written.", "Agile focuses on working software in short iterations.")])

PARADIGM = [("procedural programming", "programs are written as a sequence of instructions grouped into procedures and functions"),
            ("object-oriented programming", "programs are built from objects that combine data and methods"),
            ("functional programming", "programs are built from functions with no side effects"),
            ("declarative programming", "you state what result you want and the language works out how"),
            ("assembly language", "low-level code using mnemonics, one for each machine instruction")]
OOP = [("a class", "a template that defines the attributes and methods of objects"), ("an object", "an instance of a class"),
       ("an attribute", "a variable that belongs to an object"), ("a method", "a procedure or function that belongs to a class"),
       ("encapsulation", "keeping attributes private so they can only be changed through the class’s methods"),
       ("inheritance", "a subclass takes on the attributes and methods of its parent class"),
       ("polymorphism", "the same method name behaving differently for different classes"),
       ("a constructor", "the method that runs when a new object is created"), ("instantiation", "creating an object from a class")]
OOP_TF = (["A subclass can override a method of its parent class.", "Private attributes are reached through public methods such as getters and setters.",
           "Many objects can be made from one class.", "Encapsulation helps stop data being changed by mistake."],
          [("An object is a template for a class.", "A class is the template; an object is an instance of it."),
           ("Inheritance lets a parent class use its subclass’s methods.", "The subclass inherits from the parent, not the other way round."),
           ("A constructor runs every time a method is called.", "It runs once, when the object is created.")])

NETW = [("packet switching", "data is split into packets that may take different routes and are reassembled"),
        ("circuit switching", "a dedicated path is set up between the two ends for the whole communication"),
        ("a proxy server", "makes requests on behalf of a client and can hide its address or cache pages"),
        ("a firewall", "inspects packets and blocks those that break its rules"),
        ("DNS", "turns a domain name into an IP address"), ("a router", "forwards packets between networks along the best route"),
        ("a gateway", "connects networks that use different protocols"), ("a MAC address", "a unique address built into a network interface card"),
        ("TCP", "splits data into packets, numbers them and checks they all arrive"), ("IP", "addresses packets and routes them across networks")]
NETW_TF = (["Packets can arrive in a different order from the one they were sent in.", "Circuit switching suits real-time phone calls.",
            "A packet has a header with the source and destination addresses.", "A proxy server can cache web pages to speed up access."],
           [("Every packet must follow the same route.", "In packet switching each packet can take its own route."),
            ("Circuit switching uses the network’s capacity very efficiently.", "The circuit is reserved even when no data is sent."),
            ("DNS turns IP addresses into MAC addresses.", "DNS turns domain names into IP addresses.")])

WEB = [("HTML", "describes the structure and content of a web page"), ("CSS", "describes how a web page looks"),
       ("JavaScript", "makes web pages interactive and runs in the browser"), ("indexing", "a search engine storing which words appear on which pages"),
       ("PageRank", "ranks a page by the number and importance of the pages that link to it"),
       ("server-side processing", "code that runs on the web server, such as checking a password against a database"),
       ("client-side processing", "code that runs in the user’s browser, such as checking a form before it is sent"),
       ("a web crawler", "a program that follows links to find pages for a search engine")]
WEB_TF = (["Client-side validation can be bypassed, so data should be checked on the server too.", "Server-side processing can access a database securely.",
           "Pages linked from important pages get a higher PageRank."],
          [("JavaScript in the browser can safely be trusted to check passwords.", "Client-side code can be changed by the user."),
           ("PageRank only counts how many times a word appears on a page.", "It is based on the links pointing to the page."),
           ("CSS adds the content of a web page.", "HTML gives content; CSS gives appearance.")])

DB = [("a primary key", "a field that uniquely identifies each record"), ("a foreign key", "a field that links to the primary key of another table"),
      ("a secondary key", "a field that is indexed so records can be searched quickly by it"), ("a flat file database", "all the data in a single table"),
      ("a relational database", "data in several linked tables to reduce redundancy"), ("referential integrity", "every foreign key must match an existing primary key"),
      ("a transaction", "a single logical operation on the database that must be completed in full"),
      ("record locking", "stops two users changing the same record at the same time"),
      ("data redundancy", "the same data being stored more than once")]
NORMAL = [("first normal form (1NF)", "no repeating groups and every field holds a single value"),
          ("second normal form (2NF)", "in 1NF and no partial dependencies on part of a composite key"),
          ("third normal form (3NF)", "in 2NF and no non-key field depends on another non-key field")]
ACID = [("atomicity", "a transaction is done completely or not at all"), ("consistency", "a transaction keeps the database valid according to its rules"),
        ("isolation", "transactions running at the same time do not affect each other"), ("durability", "once a transaction is committed it stays saved, even after a crash")]
SQL = [("SELECT", "chooses the fields to return"), ("FROM", "names the table to search"), ("WHERE", "sets the condition records must meet"),
       ("ORDER BY", "sorts the results"), ("JOIN", "combines rows from two tables using a shared field"), ("INSERT INTO", "adds a new record"),
       ("UPDATE", "changes values in existing records"), ("DELETE FROM", "removes records"), ("DROP TABLE", "deletes a whole table")]

COMPUT = [("backtracking", "trying a path and going back to the last decision point when it fails"),
          ("a heuristic", "a rule of thumb that finds a good enough answer quickly"),
          ("data mining", "searching large data sets for patterns and relationships"),
          ("divide and conquer", "repeatedly splitting a problem into smaller problems of the same kind"),
          ("performance modelling", "using maths to predict how a system will behave under load"),
          ("visualisation", "showing data or a problem as a picture or graph"),
          ("problem recognition", "identifying that a problem can be solved by computation"),
          ("concurrent processing", "several processes running in overlapping time periods")]
COMPUT_TF = (["A* uses a heuristic to estimate the distance to the goal.", "Binary search is an example of divide and conquer.",
              "Some problems are intractable: they can be solved, but not in a reasonable time.", "Caching stores results that are likely to be needed again."],
             [("A heuristic always finds the perfect answer.", "It finds a good enough answer quickly."),
              ("Backtracking never goes back to an earlier step.", "It returns to the last decision point when a path fails."),
              ("Every problem can be solved by a computer.", "Some problems, such as the halting problem, cannot be solved by any algorithm.")])

DS = [("an array", "a fixed-size, ordered set of items of the same type"), ("a list", "an ordered set of items that can change size"),
      ("a tuple", "an ordered set of items that cannot be changed once created"), ("a stack", "a last in, first out (LIFO) structure"),
      ("a queue", "a first in, first out (FIFO) structure"), ("a linked list", "items that each hold a pointer to the next item"),
      ("a graph", "a set of nodes connected by edges"), ("a tree", "a connected graph with a root and no cycles"),
      ("a hash table", "stores items at positions worked out by a hash function"), ("a binary search tree", "a tree where each left child is smaller and each right child is larger")]
DS_TF = (["A stack is used to store return addresses when subroutines are called.", "A queue is used to hold print jobs.",
          "A collision happens when two keys hash to the same position.", "A static data structure has a fixed size."],
         [("A queue is last in, first out.", "A queue is first in, first out; a stack is last in, first out."),
          ("Adding to a full static array always works.", "A static structure cannot grow."),
          ("A tree can contain cycles.", "A tree has no cycles."),
          ("A linked list stores its items next to each other in memory.", "Items can be anywhere; pointers link them.")])

SEC = [("symmetric encryption", "the same key encrypts and decrypts"), ("asymmetric encryption", "a public key encrypts and a private key decrypts"),
       ("hashing", "a one-way function that turns data into a fixed-length value"), ("a digital signature", "proves who sent a message and that it has not been changed"),
       ("a digital certificate", "links a public key to an organisation, checked by a certificate authority"),
       ("the Vernam cipher", "a one-time pad: a random key as long as the message, used only once")]
SEC_TF = (["Passwords should be stored as hashes, not as plain text.", "The Vernam cipher is perfectly secure if the key is truly random and used once.",
           "In asymmetric encryption the public key can be shared with anyone."],
          [("A hash can easily be reversed to get the original data.", "Hashing is one-way."),
           ("In symmetric encryption each person has a different key.", "Both sides share the same key."),
           ("A Caesar cipher is very hard to break.", "There are only 25 possible shifts, so it is easily broken.")])

LAW_A = [("the Data Protection Act 2018", "controls how personal data is collected, stored and used"),
         ("the Computer Misuse Act 1990", "makes unauthorised access to computer material and modifying it illegal"),
         ("the Copyright, Designs and Patents Act 1988", "protects the creators of original work, including software"),
         ("the Regulation of Investigatory Powers Act 2000", "sets the rules for public bodies intercepting communications")]
ISSUES = {"a moral or ethical issue": ["automated decision making in loans or hiring", "artificial intelligence replacing jobs", "monitoring employees’ behaviour",
                                       "censorship of the internet", "analysing personal data for targeted adverts"],
          "an environmental issue": ["e-waste dumped in poorer countries", "the energy used by data centres", "mining the rare metals in phones",
                                     "devices designed to be replaced every year"]}
