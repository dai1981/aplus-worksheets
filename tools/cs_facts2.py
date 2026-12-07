# -*- coding: utf-8 -*-
"""GCSE fact tables (OCR J277 style)."""

REG = [("the program counter (PC)", "holds the address of the next instruction to be fetched"),
       ("the memory address register (MAR)", "holds the address of the memory location being read or written"),
       ("the memory data register (MDR)", "holds the data or instruction just fetched from memory, or about to be written"),
       ("the accumulator (ACC)", "holds the result of calculations done by the ALU"),
       ("the ALU", "carries out arithmetic and logic operations"),
       ("the control unit (CU)", "decodes instructions and sends control signals to the other parts of the CPU"),
       ("cache", "small, very fast memory in the CPU that holds frequently used data and instructions"),
       ("the clock", "sends out regular pulses that keep the CPU's operations in time")]
FDE = ["The address in the PC is copied to the MAR", "The PC is incremented to point to the next instruction",
       "The instruction at that address is fetched into the MDR", "The control unit decodes the instruction", "The instruction is executed"]
PERF = {"would make a CPU faster": ["a higher clock speed", "more cores", "a larger cache"],
        "would NOT directly make a CPU faster": ["a bigger hard disk", "a higher-resolution monitor", "a faster printer", "a louder speaker"]}
CPU_TF = (["The program counter holds the address of the next instruction.", "Von Neumann architecture stores data and instructions in the same memory.",
           "More cores let a CPU work on several instructions at once.", "Cache is faster than RAM but much smaller.", "The ALU performs calculations and comparisons.",
           "Embedded systems are designed to do one dedicated task.", "Clock speed is measured in hertz (cycles per second)."],
          [("Doubling the cores always doubles the speed of every program.", "Some programs cannot be split up to use several cores."),
           ("The MAR holds the data fetched from memory.", "The MAR holds the address; the MDR holds the data."),
           ("The control unit carries out arithmetic.", "The ALU does arithmetic; the control unit decodes and controls."),
           ("Cache is a type of secondary storage.", "Cache is very fast memory inside the CPU."),
           ("A larger cache makes the CPU slower.", "A larger cache means fewer slow trips to RAM."),
           ("Clock speed is measured in bytes.", "It is measured in hertz, usually gigahertz.")])

MEM = [("RAM", "volatile memory that holds the operating system, programs and data currently in use"),
       ("ROM", "non-volatile memory that holds the boot-up instructions"),
       ("virtual memory", "part of secondary storage used as extra RAM when RAM is full"),
       ("cache", "very fast memory close to the CPU for frequently used instructions"),
       ("secondary storage", "non-volatile storage that keeps files and programs when the power is off")]
STORE = {"magnetic storage": ["a hard disk drive", "magnetic tape", "high capacity at a low cost per gigabyte", "moving parts that can be damaged if dropped"],
         "optical storage": ["a Blu-ray disc", "a DVD", "data read by a laser", "cheap discs that are easy to post"],
         "solid state storage": ["an SSD", "a USB memory stick", "an SD card", "no moving parts and very fast access"]}
STORE_PICK = [("A photographer needs to carry thousands of photos in a pocket.", "an SD card or USB stick (solid state)", ["a DVD", "a magnetic tape", "a desktop hard disk"], "Small, durable and portable."),
              ("A company needs to back up 500 TB of data cheaply every night.", "magnetic tape", ["SD cards", "Blu-ray discs", "a USB stick"], "Tape has a huge capacity at a very low cost per GB."),
              ("A gaming laptop needs to load games as fast as possible.", "an SSD", ["a DVD", "magnetic tape", "a floppy disk"], "SSDs have very fast access times."),
              ("A band wants to post their album to fans cheaply.", "a CD or DVD (optical)", ["an SSD", "magnetic tape", "a hard disk drive"], "Optical discs are cheap and light to post."),
              ("A home desktop needs 4 TB of cheap storage for videos.", "a hard disk drive", ["an SD card", "a CD", "ROM"], "HDDs give a large capacity at a low cost."),
              ("A phone needs storage that survives being dropped.", "flash (solid state) storage", ["a hard disk drive", "a DVD", "magnetic tape"], "Solid state has no moving parts.")]
MEM_TF = (["Virtual memory is slower than RAM.", "ROM is non-volatile.", "Adding RAM can reduce the use of virtual memory.", "SSDs use flash memory.",
           "Optical discs are read with a laser.", "Magnetic tape is often used for archives and backups."],
          [("Virtual memory is faster than RAM.", "It is on secondary storage, which is much slower."),
           ("ROM is used to store the user's documents.", "ROM stores the boot instructions."),
           ("SSDs have spinning platters.", "SSDs have no moving parts; HDDs have platters."),
           ("RAM keeps data after the computer is switched off.", "RAM is volatile."),
           ("Optical discs have the largest capacity of any storage.", "Hard disks and tape hold far more.")])

COMPRESS = {"lossy compression": ["permanently removes some data", "is used for MP3 music and JPEG photos", "can make files much smaller", "cannot rebuild the original file exactly"],
            "lossless compression": ["lets the original file be rebuilt exactly", "is used for text files and program code", "uses methods such as run-length encoding", "usually gives a smaller reduction in size"]}
COMP_TF = (["Compression makes files quicker to send over a network.", "Lossless compression is needed for program files.", "JPEG is a lossy format.",
            "Run-length encoding is a lossless method.", "Compressed files take up less storage space."],
           [("Lossy compression keeps every bit of the original.", "Lossy removes data for good."),
            ("Text documents are usually compressed with lossy compression.", "Losing letters would change the text, so lossless is used."),
            ("Compression always makes files bigger.", "It makes them smaller."),
            ("Run-length encoding throws data away.", "RLE is lossless: it only stores runs as counts.")])
META = [("metadata", "data about the file, such as its width, height and colour depth"), ("a pixel", "the smallest single dot of colour in a bitmap image"),
        ("colour depth", "the number of bits used for each pixel"), ("resolution", "the number of pixels in an image (width × height)"),
        ("sample rate", "how many times per second a sound is measured"), ("sample resolution", "the number of bits used to store each sound sample"),
        ("a character set", "the list of characters a computer can use and the binary code for each one"), ("Unicode", "a character set big enough for every language and emoji")]

LAYERS = [("the application layer", "provides network services to programs, using protocols such as HTTP, SMTP and FTP"),
          ("the transport layer", "splits data into packets and checks they arrive, using TCP"),
          ("the internet layer", "adds IP addresses and routes packets across networks"),
          ("the link layer", "sends data across the physical network hardware, such as Ethernet or Wi-Fi")]
PERF_NET = {"a factor that can slow a network down": ["many users sharing the same bandwidth", "interference with the Wi-Fi signal", "a long distance from the access point",
                                                     "faulty or low-quality cables", "too many devices on one network"],
            "something that can make a network faster": ["using a wired connection instead of Wi-Fi", "upgrading to a faster router or switch", "increasing the bandwidth",
                                                         "moving closer to the wireless access point"]}
HOST = [("hosting", "storing a website or files on a server so others can reach them over the internet"),
        ("the cloud", "remote servers on the internet that store data and run services"),
        ("a web server", "a computer that stores web pages and sends them to browsers"),
        ("a domain name", "an easy-to-remember name for a website, such as example.com"),
        ("a URL", "the full address of a web page"), ("an ISP", "a company that gives people and businesses access to the internet")]

UTIL = [("encryption software", "scrambles files so they cannot be read without the key"),
        ("defragmentation software", "moves the parts of files on a hard disk so they are stored together"),
        ("data compression software", "makes files smaller so they take less space"),
        ("backup software", "makes copies of files so they can be restored if lost"),
        ("anti-malware software", "finds and removes malicious software")]

LANG_TF = (["A compiler produces an executable file.", "An interpreter stops at the first error it finds.", "Machine code is binary.",
            "High-level code is easier for people to read.", "An IDE often has a debugger with breakpoints.", "Assembly language uses short mnemonics such as ADD and LDA."],
           [("An interpreter translates the whole program before it runs.", "That is a compiler; an interpreter goes line by line."),
            ("High-level languages can be run directly by the CPU.", "They must be translated into machine code first."),
            ("A compiler is needed every time a compiled program is run.", "Once compiled, the executable runs without the compiler."),
            ("An assembler translates Python into machine code.", "An assembler translates assembly language."),
            ("Low-level languages are easier to read than high-level ones.", "High-level languages are closer to English.")])
IDE = [("an editor", "where the code is typed, often with colour-coded keywords"), ("error diagnostics", "highlight mistakes and explain them"),
       ("a run-time environment", "lets the program run and shows the output"), ("a translator", "compiles or interprets the code"),
       ("breakpoints", "pause the program at a chosen line"), ("stepping through", "runs the program one line at a time")]

ROBUST = [("authentication", "checks who the user is, for example with a username and password"),
          ("input validation", "checks that data entered is sensible before it is used"),
          ("input sanitisation", "removes unwanted characters from input, such as SQL commands"),
          ("anticipating misuse", "planning for what users might do wrong, such as entering text instead of a number"),
          ("comments", "explain what parts of the code do"), ("meaningful variable names", "make code easier to read, such as total_cost instead of t"),
          ("indentation", "shows which lines belong inside loops and if statements"), ("subprograms", "split code into reusable, testable parts")]
TESTING = [("iterative testing", "testing each part of a program while it is being developed"), ("final testing", "testing the whole program when it is finished"),
           ("a syntax error", "breaks the rules of the language, so the program will not run"), ("a logic error", "lets the program run but gives the wrong result"),
           ("a test plan", "lists the tests, the test data and the expected results"), ("a trace table", "records the values of variables as a program runs, to find errors")]

FILES = [("open()", "connects the program to a file so it can be read or written"), ("readLine()", "reads the next line of a text file"),
         ("writeLine()", "writes a line of text to a file"), ("close()", "closes the file when the program has finished with it"),
         ("endOfFile()", "is true when there are no more lines to read"), ("newFile()", "creates a new, empty file")]
SUBS = [("a procedure", "a subprogram that carries out a task but does not return a value"), ("a function", "a subprogram that returns a value"),
        ("a parameter", "a variable in a subprogram's definition that receives a value"), ("an argument", "the value passed to a subprogram when it is called"),
        ("a local variable", "a variable that can only be used inside the subprogram where it is declared"),
        ("a global variable", "a variable that can be used anywhere in the program"), ("a constant", "a named value that cannot change while the program runs")]
