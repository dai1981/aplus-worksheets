"""Pictures for computing in South Africa (CAPS Computer Applications Technology, Grades 10-12, and Coding and Robotics, Grades 7-9): a new e-mail, a South African ID number as data,
a questionnaire, a table for the tuckshop, an EFT with an OTP, the way of the power during load-shedding, a smart prepaid meter; the shared pictures with their own words."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, BLU, PIC as BASE
import pics_cs_gb
GB, PIC = pics_cs_gb.PIC, {}
def again(src, name, words, sub=(), title=None):
    t, b, p = src[name]; assert {x[0] for x in p} == set(words), (name, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_za"] = (title or t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again(BASE, "pc", {"mon": ("monitor", "shows soft copy: nothing you can hold in your hand"), "tow": ("system unit", "is the box round the motherboard, the CPU and the drives"), "key": ("keyboard", "puts text and shortcuts such as Ctrl + S into the computer"), "mou": ("mouse", "points, clicks and drags; too much of it strains the wrist"), "spk": ("speakers", "give output for the ears")})
again(BASE, "inside", {"mbo": ("motherboard", "joins all the other parts and lets them exchange data"), "cpu": ("CPU", "carries out the instructions; its speed is given in GHz"), "ram": ("RAM", "holds the programs that are open, until the power goes"), "gpu": ("graphics card", "works out the picture, which games and video editing need"), "ssd": ("SSD", "keeps Windows, the programs and your files"), "psu": ("power supply", "turns 230 V from the wall into the low voltage the parts need")})
again(BASE, "storage", {"ssd": ("SSD", "starts a computer in seconds and does not mind being bumped"), "hdd": ("hard drive", "has spinning platters: cheap per terabyte, but do not drop it"), "usb": ("flash drive", "travels in a blazer pocket and is easily lost or infected"), "dvd": ("DVD", "needs a drive that most new laptops no longer have"), "clo": ("online storage", "survives a burglary at school, but costs data to reach")})
again(BASE, "ide", {"run": ("run button", "starts the program"), "num": ("line numbers", "let you find the line that the error message names"), "ed": ("editor", "is the place where you type and change the code"), "err": ("error mark", "shows that Python cannot read this line"), "out": ("output", "shows what print() has written")}, (("Ada", "Zinhle"), ("Hello!", "Sawubona!"), ("Bye", "Sala kahle")))
again(BASE, "func", {"nam": ("name of the function", "is what you type to use it"), "par": ("parameters", "are empty places in the first line, waiting for values"), "bod": ("body", "is indented, and sleeps until somebody calls"), "ret": ("return", "carries the answer back to the caller"), "cal": ("call", "wakes the function up"), "arg": ("arguments", "are the real values you hand over")})
again(BASE, "cpureg", {"ram": ("RAM", "holds the instructions of the open programs"), "pc": ("program counter (PC)", "knows the address of the next instruction"), "mar": ("memory address register (MAR)", "tells RAM which address is wanted"), "mdr": ("memory data register (MDR)", "receives what comes from that address"), "cu": ("control unit (CU)", "decodes the instruction and directs the other parts"), "alu": ("arithmetic logic unit (ALU)", "adds, subtracts and compares"), "acc": ("accumulator (ACC)", "holds the result that has just been worked out")})
again(BASE, "layers", {"app": ("application layer", "speaks the language of your browser or e-mail program: HTTP, SMTP, IMAP"), "tra": ("transport layer", "cuts the data into numbered pieces and checks that all arrive: TCP"), "int": ("internet layer", "puts IP addresses on and finds the way: IP"), "lnk": ("link layer", "sends the bits through the cable or the air: Ethernet, Wi-Fi")})
again(BASE, "packet", {"src": ("sender’s IP address", "is where an answer must go"), "dst": ("receiver’s IP address", "is read by each router on the road"), "num": ("packet number", "helps to rebuild the file in the right order"), "dat": ("data", "is the piece of your photo or message"), "chk": ("checksum", "shows whether something was damaged on the way")})
again(BASE, "phish", {"sen": ("sender’s address", "does not end in the domain of the real bank"), "hey": ("“Dear customer”", "fits everybody, for they do not know your name"), "urg": ("threat with a deadline", "makes you hurry, so that you do not phone the bank"), "lin": ("link", "leads to a copy of the bank’s page"), "ask": ("request for a password", "is the thing a South African bank never does"), "att": ("attachment", "may carry malware such as ransomware")})
again(BASE, "webpage", {"h1": ("&lt;h1&gt;", "gives the biggest of the six headings"), "p": ("&lt;p&gt;", "begins a new paragraph"), "img": ("&lt;img&gt;", "fetches a picture; alt describes it for people who cannot see it"), "ul": ("&lt;ul&gt;", "makes a bulleted list; each line of it is an &lt;li&gt;"), "a": ("&lt;a&gt;", "makes a link, with the address in href")})
again(BASE, "sensors", {"cam": ("camera", "takes in light and helps the robot to see lines and faces"), "lamp": ("lamp", "is output: it shines when the program says so"), "proc": ("microcontroller", "runs the program: it reads the sensors and decides"), "whe": ("motor and wheel", "is an actuator: it turns current into movement"), "bum": ("touch sensor", "reports 1 when something pushes against it"), "spk": ("buzzer", "turns numbers into sound")})
again(GB, "flow", {"ter": ("oval", "marks the start and the end"), "io": ("parallelogram", "stands for something typed in or shown"), "pro": ("rectangle", "stands for a calculation or an action"), "dec": ("diamond", "asks a question; two arrows leave it"), "sub": ("arrow", "says which way to go on")},
      [("INPUT age", "INPUT rand"), ("years = 18 − age", "short = 12 − rand"), ("years &gt; 0?", "short &gt; 0?")], "A flowchart for a loaf of bread")
again(GB, "schoolnet", {"wan": ("fibre line", "links the school to its internet service provider"), "rou": ("router", "stands between the school’s LAN and the internet"), "srv": ("file server", "keeps the learners’ folders and checks their passwords"), "sw": ("switch", "has many ports and sends data only to the right one"), "wap": ("wireless access point", "gives Wi-Fi to laptops and cellphones"), "nic": ("network interface card (NIC)", "sits in the computer; without it there is no connection"), "pc": ("workstation", "is the computer at which a learner logs on")}, (), "The network of a school in Polokwane")
again(GB, "topo", {"star": ("star", "needs one cable for each device and is easy to extend"), "sw": ("switch", "is the weak spot of the star: without it nobody has a network"), "mesh": ("mesh", "has several ways to every device, so one broken link does no harm")})
arr = lambda d, c="#59656e", w=2.8: P(d, "none", w, c)
def box(x, y, w, h, c, r=5): return R(x, y, w, h, c, 2.2, r)
def seg(x, w, t, c, z=13): return R(x, 96, w, 44, c, 2.2, 6) + M(x + w / 2, 119, t, z, K, "middle")
def lab(x, y, w, h, t, c="#fff", z=13): return R(x, y, w, h, c, 1.8, 4) + "".join(T(x + w / 2, y + h / 2 + 1 + (i - (len(t.split("|")) - 1) / 2) * 15, l, z) for i, l in enumerate(t.split("|")))
# ---- a web address
PIC["url_za"] = ("The parts of a URL", M(180, 44, "https://www.parks.example.org.za/kruger/gates.html", 11.5, "#1a3f63", "middle"), [
 ("pro", "protocol", "is the set of rules; the s says that the connection is encrypted", seg(4, 68, "https://", "#ffd89a"), 38, 158),
 ("dom", "domain name", "is the name that DNS changes into an IP address", seg(76, 106, "….example", "#bfe6cb"), 129, 158),
 ("tld", "org.za", "says: an organisation, registered in South Africa", seg(186, 60, ".org.za", "#ffb98a"), 216, 82),
 ("pat", "folder", "is the place on the web server where the page lies", seg(250, 48, "/kruger", "#d9e8f7", 10.5), 274, 158),
 ("fil", "file name", "is the page that opens", seg(302, 56, "gates.html", "#e9def4", 9), 330, 82)])
# ---- a new e-mail
ml = lambda y, a, b, c: R(14, y, 332, 26, c, 1.6, 3) + T(48, y + 14, a, 13, "#59656e") + M(84, y + 14, b, 12)
PIC["mail_za"] = ("A new e-mail", R(6, 4, 348, 232, "#f6f8fb", 2.4, 8), [
 ("to", "To", "is for the person who has to do something", ml(12, "To", "coach@school.example", "#ffd89a"), 326, 25),
 ("cc", "Cc", "sends a copy, and everybody can see to whom", ml(42, "Cc", "principal@school.example", "#bfe6cb"), 326, 55),
 ("bcc", "Bcc", "sends a copy that the others do not know about", ml(72, "Bcc", "34 parents", "#d9e8f7"), 326, 85),
 ("sub", "subject line", "says in a few words what it is about, so that it can be found again", ml(102, "Subject", "", "#fff") + T(196, 116, "Bus for Saturday’s netball match", 13), 326, 115),
 ("bod", "body", "is the letter itself, with a greeting and a name at the end", R(14, 132, 332, 62, "#fff", 1.6, 3) + T(120, 148, "Good day, Ms Mokoena", 13) + T(150, 165, "The bus leaves at 07:30.", 13) + T(100, 182, "Regards, Lwazi", 13), 326, 164),
 ("att", "attachment", "travels along as a file; a large one can be refused", R(14, 200, 190, 28, "#e9def4", 1.6, 4) + P("M26,220V208a5,5 0 0 1 10,0V218a3,3 0 0 1 -6,0V210", "none", 2.2) + M(46, 215, "times.pdf  180 KB", 12.5), 222, 215)])
# ---- an ID number as data
idb = lambda x, w, t, c: R(x, 92, w, 48, c, 2.2, 6) + M(x + w / 2, 117, t, 19, K, "middle")
PIC["id_za"] = ("What a South African ID number says (an invented one)", M(180, 40, "080214 5012 0 8 3", 20, "#1a3f63", "middle") + T(180, 212, "13 digits, but nobody calculates with them: a text field", 13, "#59656e"), [
 ("dob", "date of birth", "is written as year, month, day: 14 February 2008", idb(8, 122, "080214", "#ffd89a"), 69, 160),
 ("sex", "serial number", "is 5000 or more for a man and less than 5000 for a woman", idb(134, 90, "5012", "#bfe6cb"), 179, 160),
 ("cit", "citizenship digit", "is 0 for a citizen and 1 for a permanent resident", idb(228, 36, "0", "#ffb98a"), 246, 78),
 ("old", "digit without a use today", "is usually 8", idb(268, 36, "8", "#e6e3dc"), 286, 160),
 ("chk", "check digit", "is worked out from the other twelve, so a typing mistake shows", idb(308, 36, "3", "#d9e8f7"), 326, 78)])
# ---- a questionnaire
PIC["quest_za"] = ("A questionnaire about the tuckshop", R(52, 4, 256, 232, "#fff", 2.4, 6), [
 ("pur", "purpose", "tells people why you ask and that no names are needed", lab(62, 12, 236, 38, "We want healthier food.|No names, please.", "#ffe7bd", 13), 330, 30),
 ("clo", "closed question", "gives a set of answers, which COUNTIF can count", R(62, 56, 236, 54, "#f6f8fb", 1.6, 4) + T(180, 70, "How often do you buy lunch?", 13) + "".join(R(70 + i * 78, 86, 12, 12, "#fff", 2, 2) + T(108 + i * 78, 93, w, 12) for i, w in enumerate(("daily", "weekly", "never"))), 30, 82),
 ("sca", "rating scale", "turns an opinion into a number from 1 to 5", R(62, 116, 236, 48, "#f6f8fb", 1.6, 4) + T(180, 129, "The prices are fair.", 13) + "".join(E(100 + i * 40, 150, 9, 9, "#d9e8f7" if i != 3 else "#8cd49a", 1.8) + T(100 + i * 40, 151, str(i + 1), 12) for i in range(5)), 330, 140),
 ("ope", "open question", "gets answers in people’s own words, slow to sort but full of ideas", R(62, 170, 236, 58, "#f6f8fb", 1.6, 4) + T(180, 184, "What should we sell?", 13) + P("M74,204H286M74,220H286", "none", 1.6, "#8d867a"), 30, 198)])
# ---- a database table
HD = "#dfe6ea"
def cell(x, y, w, t, c="#fff", z=13): return R(x, y, w, 28, c, 1.4, 0, "#a9b4ba") + T(x + w / 2, y + 15, t, z)
rw = lambda y, v, c="#fff": "".join(cell(x, y, w, t, c) for x, w, t in zip((20, 80, 200, 270), (60, 120, 70, 70), v))
PIC["table_za"] = ("The table Stock in the tuckshop’s database", rw(94, ("T02", "vetkoek", "R9,00", "Yes")) + rw(150, ("T04", "samoosa", "R8,50", "No")), [
 ("key", "primary key", "is different in every record, so no two can be mixed up", "".join(cell(20, y, 60, t, "#ffe7bd") for y, t in ((94, "T02"), (150, "T04"))) + R(18, 36, 64, 146, "none", 3.6, 4, "#e08a00"), 50, 204),
 ("nam", "field name", "says what the whole column contains", rw(38, ("Code", "Item", "Price", "Vegan"), HD), 140, 24),
 ("rec", "record", "tells everything about one single item", rw(122, ("T03", "apple", "R5,00", "Yes"), "#d9e8f7"), 350, 136),
 ("cur", "currency field", "holds money, with R and two decimals", cell(200, 66, 70, "R12,00", "#bfe6cb") + cell(20, 66, 60, "T01") + cell(80, 66, 120, "chicken mayo"), 235, 204),
 ("yes", "Yes/No field", "can have only two values", cell(270, 66, 70, "No", "#e9def4"), 305, 204)])
# ---- the tuckshop's worksheet
def c(x, y, w, t, f="#fff"): return R(x, y, w, 26, f, 1.4, 0, "#a9b4ba") + T(x + w / 2, y + 14, t, 14)
PIC["sheet_za"] = ("The tuckshop’s worksheet", R(20, 40, 320, 156, "#fff", 1.6) + "".join(c(x, 40, w, t, HD) for x, w, t in ((20, 30, ""), (50, 100, "A"), (150, 90, "B"), (240, 100, "C"))) + "".join(c(20, 66 + 26 * i, 30, str(i + 1), HD) for i in range(5)) + c(50, 66, 100, "VAT") + c(50, 92, 100, "Item") + c(150, 92, 90, "Price") + c(240, 92, 100, "With VAT")
  + c(50, 118, 100, "pie") + c(150, 118, 90, "20,00") + c(50, 144, 100, "juice") + c(150, 144, 90, "14,00") + c(50, 170, 100, "chips") + c(150, 170, 90, "10,00") + c(240, 170, 100, "11,50"), [
 ("bar", "formula bar", "shows what is really in the cell, not only the result", R(20, 8, 320, 24, "#fff", 2, 3) + M(28, 21, "=B3+B3*$B$1", 14), 306, 20),
 ("abs", "cell B1", "stays fixed in every copy of the formula", c(150, 66, 90, "15%", "#ffd89a"), 268, 79),
 ("act", "active cell", "is the one the formula bar is showing", R(240, 118, 100, 26, "#eaf6ee", 3.6, 0, "#2f8f5b") + T(290, 132, "23,00", 14), 352, 130),
 ("hdl", "fill handle", "is the little square you drag to copy the formula down", R(334, 138, 10, 10, "#2f8f5b", 1.4), 352, 158),
 ("cop", "cell C4", "has the copy =B4+B4*$B$1", c(240, 144, 100, "16,10", "#d9e8f7"), 226, 212)])
# ---- an EFT
def phone(x, y, t, cc=K): return R(x, y, 48, 78, "#2b3038", 2.4, 7) + R(x + 5, y + 8, 38, 58, SC, 1.2, 2) + "".join(T(x + 24, y + 30 + i * 16, l, 12, cc) for i, l in enumerate(t.split("|")))
PIC["eft_za"] = ("Paying R250 by EFT", arr("M74,66H112M172,66H244M142,104V138M112,180H86", "#8a4500", 4) + P("M104,58L114,66L104,74ZM236,58L246,66L236,74ZM134,130L142,140L150,130ZM94,172L84,180L94,188Z", "#8a4500", 1, "#8a4500"), [
 ("app", "banking app", "is where you log in and type the amount and the account", phone(22, 26, "R250|pay"), 46, 16),
 ("bnk", "your bank", "checks who you are and whether there is enough money", box(114, 34, 58, 68, "#ffd89a") + P("M120,56L143,42L166,56ZM126,60V88M143,60V88M160,60V88M120,92H166", "#fff", 2.2), 143, 20),
 ("otp", "OTP by SMS", "is valid once and for a few minutes, and only you may read it", box(114, 140, 72, 62, "#e9def4") + T(150, 160, "Your OTP:", 12) + M(150, 182, "40 72 19", 13, K, "middle"), 150, 218),
 ("typ", "typing the OTP", "proves that your cellphone is in your own hand", phone(34, 142, "OTP|✓", "#1d6b40"), 58, 232),
 ("rec", "receiver’s bank", "gets the money, often only the next working day", box(248, 34, 66, 68, "#bfe6cb") + T(281, 58, "+ R250", 13) + T(281, 80, "bank B", 12), 281, 20),
 ("pop", "proof of payment", "is a document; look in your account before you hand over the goods", R(248, 134, 76, 72, "#fff", 2.2, 4) + P("M258,150H314M258,164H314M258,178H296", "none", 2.4, "#8d867a") + T(286, 194, "R250", 12), 286, 222)])
# ---- power during load-shedding
PIC["power_za"] = ("When the power goes and comes back", arr("M58,70H92M156,70H190M262,70H292M226,106V146", "#e08a00", 5), [
 ("soc", "wall socket", "has no current during load-shedding", box(12, 46, 46, 48, "#fff") + E(28, 64, 4, 4, "#33424f", 1) + E(42, 64, 4, 4, "#33424f", 1) + E(35, 78, 5, 5, "#33424f", 1), 35, 112),
 ("sur", "surge protector", "catches the jump in voltage when the power comes back", box(92, 52, 64, 36, "#ffe7bd") + P("M100,70L110,58L116,80L124,60L130,76L138,70H148", "none", 2.6, "#d0593a"), 124, 104),
 ("ups", "UPS", "has a battery and gives you a few minutes to save and shut down", box(190, 34, 72, 72, "#bfe6cb") + T(226, 54, "UPS", 15) + R(204, 68, 40, 22, "#fff", 2.2, 3) + R(244, 74, 5, 10, "#33424f", 0) + "".join(R(208 + i * 12, 72, 8, 14, "#5cb85c", 0) for i in range(3)), 226, 22),
 ("com", "computer", "loses the contents of RAM if it goes off suddenly", R(292, 40, 58, 42, "#3b4650", 2.4, 4) + R(297, 45, 48, 32, SC, 1.2, 2) + P("M321,82V94M306,96H336", "none", 4), 321, 112),
 ("rou", "router", "needs little power, so a small battery keeps the Wi-Fi alive", box(194, 148, 64, 32, "#d9e8f7") + P("M206,148V130M246,148V130", "none", 3.4) + "".join(E(206 + i * 12, 166, 3, 3, "#5cb85c", 1) for i in range(4)), 282, 164),
 ("bak", "backup", "is the copy that saves you when the drive has died after all", box(60, 146, 74, 40, "#e9def4") + P("M74,170h46M78,158h38", "none", 3) + E(120, 170, 3, 3, "#5cb85c", 1), 97, 204)])
# ---- a smart meter
PIC["meter_za"] = ("A smart prepaid electricity meter", R(0, 0, 360, 240, "#f3efe6", 0) + arr("M84,120H112M196,84C226,60 226,60 250,58M282,84V130", "#4f7ea8", 3.4), [
 ("sen", "sensor", "measures the current that flows into the house", box(24, 92, 60, 56, "#ffe7bd") + P("M34,132A20,20 0 0 1 74,132M54,132L66,116", "none", 3.2, "#d0593a"), 54, 78),
 ("scr", "display", "shows how many units (kWh) are left", R(112, 54, 84, 138, "#fff", 2.8, 8) + R(122, 66, 64, 30, "#cfe5cf", 2, 3) + M(154, 82, "17,4 kWh", 12, K, "middle"), 212, 124),
 ("pad", "keypad", "takes the 20 digits of the token you have bought", "".join(R(126 + i % 3 * 20, 106 + i // 3 * 19, 15, 14, "#dfe6ea", 1.6, 2) for i in range(12)), 154, 206),
 ("net", "cellular module", "sends the readings without anyone knocking at the door", P("M250,58m-6,14a14,14 0 1 1 12,0", "none", 0) + "".join(P("M%d,52A%d,%d 0 0 1 %d,52" % (222 - q, q * 1.2, q * 1.2, 222 + q), "none", 3, BLU) for q in (8, 15)) + E(222, 56, 4, 4, BLU, 1), 222, 24),
 ("clo", "server of the municipality", "collects the data of thousands of meters", P("M256,82C234,82 236,56 256,54C260,32 296,30 304,48C328,42 336,80 312,82Z", "#fff", 2.6, BLU), 336, 34),
 ("app", "app", "warns you before you sit in the dark", R(260, 132, 44, 76, "#2b3038", 2.4, 6) + R(265, 140, 34, 56, SC, 1.2, 2) + T(282, 160, "Units", 12) + T(282, 178, "low!", 13, "#b03a1e"), 326, 170)])
