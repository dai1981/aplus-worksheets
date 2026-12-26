"""Pictures for computing in India (CBSE Computer Applications 165, Computer Science 083): a UPI payment, a false SMS, a farm with sensors, the functional blocks of a computer,
a campus with four blocks, transmission media, Python lists, dictionaries, files, exceptions, the Python-MySQL connection, tables and queries; the shared pictures with their own words."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, BLU, PIC as BASE
import pics_cs_gb
PIC = {}
def again(src, name, words, sub=(), title=None):
    t, b, p = src[name]; assert {x[0] for x in p} == set(words), (name, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_in"] = (title or t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again(BASE, "pc", {"mon": ("monitor", "is an output device: it gives you a soft copy"), "tow": ("system unit", "has the motherboard, the processor and the memory inside"), "key": ("keyboard", "is an input device for text and numbers"), "mou": ("mouse", "is an input device for pointing and clicking"), "spk": ("speakers", "is an output device for sound")})
again(BASE, "storage", {"ssd": ("SSD", "is electronic: nothing inside it turns, so it is quick and survives a fall better"), "hdd": ("hard disk", "is magnetic: a head writes on platters that spin"), "usb": ("pen drive", "is flash memory you can wear on a key ring"), "dvd": ("DVD", "is optical: a laser reads marks on it"), "clo": ("cloud", "is storage on somebody else’s servers, used over the internet")})
again(BASE, "ide", {"run": ("Run button", "gives the program to the Python interpreter"), "num": ("line numbers", "is what an error message points to"), "ed": ("editor", "is where the script is typed and saved as .py"), "err": ("error mark", "shows where the syntax breaks down"), "out": ("shell", "is where the output appears and where input() waits for you")}, (("Ada", "Anu"), ("Hello!", "Namaste!"), ("Bye", "Welcome")))
again(BASE, "func", {"nam": ("function name", "follows the word def and obeys the rules for identifiers"), "par": ("parameters", "stands in the header and waits for values"), "bod": ("function body", "is the indented block that runs at each call"), "ret": ("return statement", "ends the function and hands a value back"), "cal": ("function call", "is where the flow of execution jumps into the function"), "arg": ("arguments", "is an actual value passed to the function")})
again(BASE, "webpage", {"h1": ("&lt;h1&gt;", "gives the largest of six headings"), "p": ("&lt;p&gt;", "begins a new paragraph"), "img": ("&lt;img&gt;", "is an empty element that needs src to find the picture"), "ul": ("&lt;ul&gt;", "makes an unordered list, with bullets"), "a": ("&lt;a&gt;", "makes a hyperlink; its address stands in href")})
again(BASE, "phish", {"sen": ("sender’s address", "ends in a domain that is not the bank’s"), "hey": ("“Dear customer”", "tells you that they are writing to thousands"), "urg": ("threat", "wants you to act before you think"), "lin": ("link", "opens a copy of the real page that stores what you type"), "ask": ("request for a PIN or OTP", "alone proves the fraud: no bank ever asks for this"), "att": ("attachment", "can bring malware onto the computer")})
again(pics_cs_gb.PIC, "flow", {"ter": ("terminal box", "is the oval for Start and Stop"), "io": ("input/output box", "is the parallelogram: a value comes in or goes out"), "pro": ("process box", "is the rectangle for a calculation"), "dec": ("decision box", "is the diamond: Yes leaves on one side, No on the other"), "sub": ("flow line", "is the arrow to the next step")},
      [("INPUT age", "INPUT seats"), ("years = 18 − age", "left = 50 − seats"), ("years &gt; 0?", "left &gt; 0?")], "A flowchart for a school bus")
again(pics_cs_gb.PIC, "schoolnet", {"wan": ("broadband line", "is the way out of the school to the internet"), "rou": ("router", "joins the school LAN to another network"), "srv": ("server", "stores the files that all the computers in the lab share"), "sw": ("switch", "passes data only to the port of the right computer"), "wap": ("Wi-Fi access point", "lets phones and laptops in without a cable"), "nic": ("Ethernet card (NIC)", "sits in the computer, has a MAC address and a socket for the RJ45 plug"), "pc": ("client", "asks the server for a service")}, (), "The network of a school in Nagpur")
arr = lambda d, c="#59656e", w=2.8: P(d, "none", w, c)
def box(x, y, w, h, c, r=5): return R(x, y, w, h, c, 2.2, r)
# ---- a web address
def seg(x, w, t, c, z=13): return R(x, 96, w, 44, c, 2.2, 6) + M(x + w / 2, 119, t, z, K, "middle")
PIC["url_in"] = ("The parts of a URL", M(180, 44, "https://www.museum.example.in/tickets/book.html", 12, "#1a3f63", "middle"), [
 ("pro", "protocol", "is the set of rules for the talk; the s stands for secure", seg(4, 70, "https://", "#ffd89a"), 40, 158),
 ("dom", "domain name", "is the name of the site; DNS turns it into an IP address", seg(78, 118, "….example", "#bfe6cb"), 134, 158),
 ("tld", "top-level domain", "is the last part of the name; this one belongs to India", seg(198, 36, ".in", "#ffb98a"), 216, 82),
 ("pat", "path", "is the folder on the web server", seg(238, 50, "/tickets", "#d9e8f7", 11), 263, 158),
 ("fil", "file name", "is the page itself", seg(292, 66, "book.html", "#e9def4", 11.5), 325, 82)])
# ---- a false message
PIC["sms_in"] = ("A message on a phone (an invented example)", R(76, 4, 208, 232, "#2b3038", 2.6, 18) + R(86, 18, 188, 204, "#f6f8fb", 1.6, 6), [
 ("sen", "unknown number", "is a private mobile number, not the name of an office", R(92, 24, 176, 26, "#d9e8f7", 1.6, 4) + T(180, 38, "+91 90000 00000", 14), 322, 38),
 ("thr", "threat", "makes you afraid so that you do not ask anybody", R(92, 58, 176, 40, "#ffe7bd", 1.6, 4) + T(180, 71, "Your electricity will be", 13) + T(180, 88, "cut TONIGHT at 9 pm!", 13), 322, 78),
 ("lin", "link", "leads to a false page; the real board has its own app and website", R(92, 104, 176, 26, "#fff", 1.6, 4) + M(180, 118, "bill-pay-now.example", 12.5, "#1d5fa8", "middle"), 38, 118),
 ("apk", "app to install", "could let a stranger see your screen and your OTPs", R(92, 136, 176, 26, "#f7c9bd", 1.6, 4) + T(180, 150, "Install: QuickHelp.apk", 13), 322, 150),
 ("otp", "request for the OTP", "is the last thing the thief needs to take the money", R(92, 168, 176, 26, "#f2a593", 1.6, 4) + T(180, 182, "Send us the OTP", 13.5), 38, 182),
 ("blk", "Block and Report", "is the button to use, before you tell somebody at home", R(116, 200, 128, 18, "#8cd49a", 1.6, 8) + T(180, 210, "Block and Report", 12), 322, 210)])
# ---- a UPI payment
def phone(x, y, t, c): return R(x, y, 44, 76, "#2b3038", 2.4, 7) + R(x + 5, y + 8, 34, 56, SC, 1.2, 2) + T(x + 22, y + 36, t, 13, c)
qr = lambda x, y, s: R(x, y, s * 7 + 6, s * 7 + 6, "#fff", 2.4, 3) + "".join(R(x + 3 + i * s, y + 3 + j * s, s, s, "#111", 0) for j, l in enumerate(("1110111", "1010101", "1110111", "0001000", "1110110", "1010011", "1110101")) for i, b in enumerate(l) if b == "1")
PIC["upi_in"] = ("₹60 for vegetables, by UPI", arr("M92,176H120M126,66L150,52M212,52L246,66M300,104V128", "#8a4500", 4), [
 ("qr", "QR code", "holds the UPI ID of the shop, so nobody has to type it", qr(16, 142, 9), 52, 224),
 ("pay", "customer’s app", "asks for the UPI PIN, for money is going out", phone(124, 128, "₹60", "#8a4500"), 146, 220),
 ("bk1", "customer’s bank", "checks the PIN and takes ₹60 from the account", box(16, 52, 108, 50, "#ffd89a") + T(70, 70, "bank A", 14) + T(70, 88, "− ₹60", 14), 70, 38),
 ("npc", "UPI network (NPCI)", "carries the messages between the two banks within seconds", box(140, 14, 82, 44, "#e9def4") + T(181, 29, "UPI", 15) + T(181, 46, "switch", 13), 181, 72),
 ("bk2", "shopkeeper’s bank", "adds ₹60 to the account", box(242, 52, 104, 50, "#bfe6cb") + T(294, 70, "bank B", 14) + T(294, 88, "+ ₹60", 14), 294, 38),
 ("rec", "shopkeeper’s phone", "tells that the money has come; no PIN is needed for this", phone(278, 132, "₹60 ✓", "#1d6b40"), 262, 222)])
# ---- a farm with sensors
PIC["farm_in"] = ("Smart watering of a sugar cane field", R(0, 0, 360, 150, "#eaf3f9", 0) + R(0, 150, 360, 90, "#b98a5a", 0) + "".join(P("M%d,150C%d,120 %d,100 %d,86M%d,120q12,-12 20,-8M%d,130q-12,-12 -18,-6" % (x, x, x + 4, x + 2, x + 1, x), "none", 4, "#5d9a4b") for x in (24, 56, 88)), [
 ("sen", "soil sensor", "measures how damp the ground is", R(116, 138, 14, 22, "#f3c53c", 2.2, 3) + P("M119,160V196M127,160V196", "none", 3.4, "#d9dde0"), 124, 210),
 ("con", "controller", "compares the reading with the limit: below 30%, water", box(142, 104, 58, 40, "#4f9a6d") + "".join(R(150 + i * 12, 112, 7, 12, "#2b3038", 0, 1) for i in range(4)) + T(171, 134, "&lt; 30%?", 12, "#fff"), 171, 92),
 ("pum", "pump", "is switched on and off by the program", E(232, 176, 20, 16, "#d86a4e") + R(246, 168, 24, 14, "#c4ccd0", 2.2) + P("M212,176H40V206M70,176V206M100,176V206", "none", 4, "#5b9bd5"), 236, 206),
 ("sol", "solar panel", "gives the current, even far from the village", P("M212,128L228,100H276L260,128Z", "#3f6fa8", 2.4) + P("M236,128V152M228,114H268M244,100L236,128", "none", 1.8, "#cfe0f2"), 246, 88),
 ("clo", "cloud", "stores all the readings and adds the weather forecast", P("M232,62C210,62 212,36 232,34C236,12 272,10 280,28C304,22 312,60 288,62Z", "#fff", 2.6, BLU), 258, 48),
 ("pho", "farmer’s phone", "shows the state of the field and can stop the pump from anywhere", R(310, 88, 34, 58, "#2b3038", 2.4, 6) + R(314, 95, 26, 42, SC, 1.2, 2) + T(327, 116, "27%", 12), 324, 164)])
# ---- sending mail
def srv(x, y): return R(x, y, 40, 62, "#59656e", 2.4, 4) + "".join(P("M%d,%dH%d" % (x + 7, y + q, x + 33), "none", 3, "#8cd49a") for q in (12, 26, 40, 52))
def lap(x, y): return R(x, y, 58, 38, "#3b4650", 2.4, 4) + R(x + 5, y + 5, 48, 28, SC, 1.2, 2) + P("M%d,%dH%dL%d,%dH%dZ" % (x - 4, y + 38, x + 62, x + 68, y + 48, x - 10), "#c4ccd0", 2)
PIC["mail_in"] = ("How an e-mail from Kochi reaches Shimla", "", [
 ("sen", "sender’s computer", "has the mail program in which the message is written", lap(20, 24), 52, 90),
 ("sm1", "SMTP, first step", "pushes the mail from the sender to the mail server", arr("M92,48H146M138,40L148,48L138,56", "#c8452f", 4) + T(118, 30, "SMTP", 14, "#c8452f"), 118, 70),
 ("se1", "sender’s mail server", "asks DNS where the other domain is and passes the mail on", srv(156, 18), 176, 96),
 ("sm2", "SMTP, second step", "carries the mail from one server to the other", arr("M204,60C250,80 280,100 292,128M280,122L294,132L300,114", "#c8452f", 4) + T(276, 78, "SMTP", 14, "#c8452f"), 300, 60),
 ("se2", "receiver’s mail server", "keeps the mail in a mailbox until somebody fetches it", srv(286, 142), 300, 220),
 ("imp", "IMAP or POP3", "pulls the mail out of the mailbox", arr("M278,176H128M138,168L126,176L138,184", "#2f7fd6", 4) + T(204, 160, "IMAP / POP3", 14, "#2f7fd6"), 204, 196),
 ("rec", "receiver’s phone", "shows the mail; the sender may be offline long ago", R(74, 138, 44, 76, "#2b3038", 2.4, 7) + R(79, 146, 34, 56, SC, 1.2, 2) + R(84, 160, 24, 16, "#fff", 1.6) + P("M84,160L96,169L108,160", "none", 1.6), 62, 226)])
# ---- three topologies
nd = lambda x, y, c="#bfe6cb": R(x - 9, y - 7, 18, 14, c, 1.8, 3)
PIC["topo3_in"] = ("Bus, star and tree", "", [
 ("bus", "bus topology", "needs little cable, but one break in it stops everybody", "".join(P("M%d,%dV60" % (x, y), "none", 2.6, "#59656e") + nd(x, y) for x, y in ((30, 34), (62, 86), (94, 34), (126, 86))) + HIT(78, 60, 70, 40), 78, 112),
 ("bac", "backbone", "is the one cable that all the computers of the bus share", P("M12,60H148", "none", 6, "#d86a4e"), 160, 40),
 ("ter", "terminator", "swallows the signal at the end so that it does not come back", R(6, 50, 8, 20, "#3b4650", 1.6) + R(146, 50, 8, 20, "#3b4650", 1.6), 36, 14),
 ("sta", "star topology", "is easy to repair: one bad cable cuts off one computer", "".join(P("M270,62L%d,%d" % q, "none", 2.6, "#59656e") + nd(*q) for q in ((226, 30), (314, 30), (220, 84), (320, 84), (270, 108))), 270, 14),
 ("sw", "switch", "is the centre: if it fails, the whole star is down", R(252, 52, 36, 20, "#ffd89a", 2.2, 4), 208, 58),
 ("tre", "tree topology", "joins several stars and is easy to extend floor by floor", P("M180,148L104,178M180,148L256,178M104,178L64,208M104,178L104,208M104,178L144,208M256,178L216,208M256,178L256,208M256,178L296,208", "none", 2.6, "#59656e") + R(162, 138, 36, 18, "#ffd89a", 2.2, 4) + R(88, 170, 32, 16, "#ffd89a", 2, 4) + R(240, 170, 32, 16, "#ffd89a", 2, 4) + "".join(nd(x, 210) for x in (64, 104, 144, 216, 256, 296)), 180, 230)])
# ---- the campus question of the board paper
def bld(x, y, n, c): return R(x, y, 74, 50, c, 2.4, 4) + T(x + 37, y + 16, n, 13) 
PIC["campus_in"] = ("The campus question: 4 blocks, one server", P("M88,64L150,104M210,104L272,64M150,136L88,178M210,136L272,178", "none", 4, "#e2a23b"), [
 ("srv", "ADMIN block (90 PCs)", "gets the server: most of the traffic stays inside it", R(134, 94, 92, 54, "#bfe6cb", 2.6, 5) + T(180, 110, "ADMIN", 14) + T(180, 130, "90 PCs", 14), 180, 160),
 ("lib", "LIBRARY (15 PCs)", "is a leaf of the star", bld(14, 36, "LIBRARY", "#d9e8f7") + T(51, 70, "15 PCs", 13), 52, 100),
 ("lab", "LAB (40 PCs)", "is so far away that copper cable needs help", bld(272, 36, "LAB", "#d9e8f7") + T(309, 70, "40 PCs", 13), 312, 100),
 ("sw", "switch in each block", "joins the computers inside a building", bld(14, 160, "HOSTEL", "#d9e8f7") + R(30, 188, 42, 16, "#ffd89a", 2, 3) + T(51, 196, "switch", 12), 52, 224),
 ("rep", "repeater", "is placed where a cable is longer than about 90 to 100 m", E(240, 85, 11, 11, "#f2a593", 2.4) + T(240, 85, "R", 14), 226, 62),
 ("rou", "router", "joins the campus to the internet", bld(272, 160, "GATE", "#d9e8f7") + R(286, 188, 46, 16, "#e9def4", 2, 3) + T(309, 196, "router", 12), 312, 224)])
# ---- transmission media
PIC["media_in"] = ("Six transmission media", P("M180,8V232", "none", 1.6, "#c9c2b4"), [
 ("twi", "twisted pair", "is the cheap copper cable of a LAN; twisting keeps noise down", P("M14,44C26,30 38,58 50,44S74,30 86,44S110,58 122,44S146,30 158,44", "none", 5, "#e58a2f") + P("M14,44C26,58 38,30 50,44S74,58 86,44S110,30 122,44S146,58 158,44", "none", 5, "#3f6fa8"), 86, 70),
 ("coa", "coaxial cable", "has one core inside a metal shield, as for cable TV", R(14, 100, 84, 30, "#3b4650", 2.4, 4) + R(98, 105, 26, 20, "#c4ccd0", 2) + R(124, 109, 18, 12, "#fff", 2) + P("M142,115H160", "none", 4.5, "#d9853b"), 86, 144),
 ("fib", "optical fibre", "sends light through glass; no electric noise can disturb it", P("M14,192C60,170 110,214 158,186", "none", 13, "#cfe6f8") + P("M14,192C60,170 110,214 158,186", "none", 4, "#ffd23f") + P("M158,186l10,-8M158,186l12,2M158,186l8,10", "none", 2.4, "#e2a23b"), 86, 222),
 ("rad", "radio waves", "goes through walls in all directions", E(212, 44, 6, 6, "#c8452f", 1.8) + "".join(P("M%d,%dA%d,%d 0 0 1 %d,%d" % (212 + r * .7, 44 - r * .7, r, r, 212 + r * .7, 44 + r * .7), "none", 3, BLU) for r in (16, 28, 40)) + R(286, 26, 24, 38, "#2b3038", 2.2, 4), 270, 78),
 ("mic", "microwaves", "travels in a straight line from tower to tower", P("M204,150L216,100L228,150M314,150L326,100L338,150", "none", 3) + E(222, 104, 7, 12, "#fff", 2.4) + E(320, 104, 7, 12, "#fff", 2.4) + P("M234,104H308", "none", 3, "#c8452f' stroke-dasharray='9 6"), 270, 132),
 ("inf", "infrared", "needs a clear view and stays inside the room", R(196, 184, 48, 18, "#2b3038", 2.2, 5) + E(206, 193, 3, 3, "#e5523a", 0) + P("M248,188L290,178M248,193H290M248,198L290,208", "none", 2.6, "#e5523a") + R(298, 172, 46, 36, "#59656e", 2.4, 3), 270, 222)])
# ---- a list
cl = lambda x, y, w, t, c, z=15: R(x, y, w, 36, c, 2, 3) + M(x + w / 2, y + 19, t, z, K, "middle")
L_ = ("34", "7", "81", "56")
PIC["list_in"] = ("The list runs in memory", M(14, 26, "runs = [34, 7, 81, 56]", 16), [
 ("nam", "list name", "refers to the whole list", R(12, 80, 58, 36, "#ffd89a", 2, 5) + M(41, 98, "runs", 15, K, "middle") + arr("M72,98H86M80,92L88,98L80,104"), 41, 132),
 ("ele", "element", "is one value; it can be of any type", "".join(cl(92 + i * 62, 80, 60, v, "#d9e8f7") for i, v in enumerate(L_)), 324, 128),
 ("pos", "positive index", "counts from the left and begins with 0", "".join(M(122 + i * 62, 66, str(i), 15, "#1d6b40", "middle") for i in range(4)), 214, 50),
 ("neg", "negative index", "counts from the right: the last element has −1", "".join(M(122 + i * 62, 132, str(i - 4).replace("-", "−"), 15, "#c8452f", "middle") for i in range(4)) + HIT(215, 134, 110, 9), 214, 150),
 ("sli", "slice", "is a new list: from index 1 up to, but not including, 3", R(40, 178, 130, 32, "#e9def4", 2, 5) + M(105, 195, "runs[1:3]", 15, K, "middle"), 105, 224),
 ("len", "len(runs)", "is the number of elements, one more than the last index", R(204, 178, 130, 32, "#bfe6cb", 2, 5) + M(269, 195, "len(runs) → 4", 14, K, "middle"), 269, 224)])
# ---- a dictionary
PIC["dict_in"] = ("A dictionary with prices", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("nam", "dictionary", "is written in curly brackets and can be changed", R(12, 14, 62, 30, "#ffd89a", 1.6, 4) + M(18, 30, "menu", 15) + M(80, 30, "= {", 15) + M(108, 150, "}", 16), 43, 58),
 ("key", "key", "must be unique and immutable", R(112, 14, 74, 30, "#bfe6cb", 1.6, 4) + M(118, 30, '"idli"', 15), 80, 96),
 ("val", "value", "can be anything, even a list; it may occur twice", R(204, 14, 36, 30, "#d9e8f7", 1.6, 4) + M(210, 30, "30", 15) + M(191, 30, ":", 16) + M(243, 30, ",", 16), 262, 28),
 ("ite", "item", "is a key with its value; commas stand between the items", R(108, 52, 140, 30, "#e9def4", 1.6, 4) + M(118, 68, '"dosa" : 60,', 15) + M(118, 100, '"poha" : 30', 15), 280, 68),
 ("get", "look-up", "gives 60; a key that is not there raises KeyError", R(14, 176, 142, 30, "#f7c9bd", 1.6, 4) + M(20, 192, 'menu["dosa"]', 15), 85, 220),
 ("set", "assignment", "changes the price, or adds the dish if it is new", R(172, 176, 174, 30, "#ffe7bd", 1.6, 4) + M(178, 192, 'menu["vada"] = 25', 15), 262, 220)])
# ---- functional units
PIC["org_in"] = ("The functional units of a computer", R(92, 12, 176, 150, "#eef2f4", 2.6, 8), [
 ("inp", "input unit", "turns what you type or scan into binary", box(6, 62, 66, 48, "#ffd89a") + T(39, 87, "Input", 15) + arr("M74,86H102M94,80L104,86L94,92"), 40, 126),
 ("cu", "control unit (CU)", "fetches and decodes instructions and directs all the others", box(106, 24, 148, 30, "#e9def4") + T(180, 40, "Control unit", 14), 306, 28),
 ("alu", "arithmetic logic unit (ALU)", "does the sums and the comparisons", box(106, 60, 148, 30, "#f7c9bd") + T(180, 76, "ALU", 15), 180, 102),
 ("reg", "registers", "is the smallest and fastest memory, inside the CPU", "".join(R(110 + i * 36, 114, 32, 20, "#fff", 1.8, 2) for i in range(4)) + T(180, 148, "registers", 13), 60, 28),
 ("mem", "primary memory", "holds the program and data that are in use", box(106, 182, 148, 36, "#bfe6cb") + T(180, 201, "RAM and ROM", 14) + arr("M164,180V164M158,171L164,162L170,171M196,164V180M190,173L196,182L202,173"), 60, 200),
 ("out", "output unit", "turns binary back into something people can read", box(288, 62, 66, 48, "#ffd89a") + T(321, 87, "Output", 14) + arr("M258,86H284M276,80L286,86L276,92"), 320, 126)])
# ---- csv
PIC["csv_in"] = ("Writing marks.csv with Python", R(4, 4, 352, 122, "#f6f8fb", 2, 8) + M(12, 104, "f.close()", 13.5) + R(64, 140, 232, 96, "#fffdf2", 2.2, 4), [
 ("imp", "csv module", "knows the rules for commas and quotation marks", R(10, 10, 100, 20, "#ffd89a", 1.4, 3) + M(12, 21, "import csv", 13.5), 152, 21),
 ("opn", "newline=''", "stops an empty line after each row", M(12, 42, 'f = open("marks.csv","w",', 13.5) + R(212, 32, 98, 20, "#f7c9bd", 1.4, 3) + M(216, 43, "newline='')", 13.5), 330, 64),
 ("wri", "writer object", "turns a list into a line of text", R(10, 53, 154, 20, "#e9def4", 1.4, 3) + M(12, 64, "w = csv.writer(f)", 13.5), 214, 65),
 ("row", "writerow()", "writes one record", R(10, 74, 264, 20, "#d9e8f7", 1.4, 3) + M(12, 85, 'w.writerow([7, "Anu", 81])', 13.5), 312, 86),
 ("hea", "header row", "gives the names of the columns", R(70, 146, 220, 22, "#ffe7bd", 1.4, 3) + M(76, 158, "Roll,Name,Marks", 14), 30, 158),
 ("rec", "record", "is one line of the file", R(70, 172, 220, 22, "#d9e8f7", 1.4, 3) + M(76, 184, "7,Anu,81", 14) + M(76, 208, "8,Farhan,74", 14), 328, 184),
 ("com", "delimiter", "stands between two fields; here it is a comma", R(83, 199, 9, 20, "#8cd49a", 1.2, 2) + M(84, 208, ",", 14), 30, 212)])
# ---- exceptions
PIC["try_in"] = ("The blocks of exception handling", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("try", "try block", "contains the lines in which something may go wrong", R(12, 10, 252, 66, "#d9e8f7", 1.6, 4) + M(18, 22, "try:", 14) + M(42, 42, 'n = int(input("People: "))', 13.5) + M(42, 62, "print(600 / n)", 13.5), 304, 24),
 ("zer", "first except block", "runs if the user types 0", R(12, 82, 252, 42, "#f7c9bd", 1.6, 4) + M(18, 93, "except ZeroDivisionError:", 13.5) + M(42, 112, 'print("Nobody?")', 13.5), 308, 104),
 ("val", "second except block", "runs if the user types ten in letters", R(12, 130, 252, 42, "#ffe7bd", 1.6, 4) + M(18, 141, "except ValueError:", 13.5) + M(42, 160, 'print("Digits, please")', 13.5), 308, 152),
 ("fin", "finally block", "runs in every case, with or without an error", R(12, 178, 252, 48, "#bfe6cb", 1.6, 4) + M(18, 191, "finally:", 13.5) + M(42, 212, 'print("Bill closed")', 13.5), 306, 202)])
# ---- connection to MySQL
def step(y, t, c, w): return R(10, y, w, 26, c, 1.6, 4) + M(16, y + 14, t, 13.5)
PIC["conn_in"] = ("From Python to a MySQL table and back", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("con", "connection object", "is the open line to the database, made with host, user, password and database", step(12, "con = mysql.connector.connect(…)", "#ffd89a", 274), 322, 25),
 ("cur", "cursor object", "carries your queries to the database and the rows back", step(48, "cur = con.cursor()", "#e9def4", 170), 216, 61),
 ("exe", "execute()", "sends one SQL statement", R(10, 84, 340, 46, "#d9e8f7", 1.6, 4) + M(16, 97, 'cur.execute("SELECT * FROM BOOK', 13.5) + M(116, 118, 'WHERE Price > %s"', 13.5), 60, 118),
 ("par", "parameters", "goes in place of %s, safely, as a tuple", R(268, 107, 72, 21, "#ffe7bd", 1.4, 3) + M(272, 118, ", (300,))", 13), 304, 142),
 ("fet", "fetchall()", "gives a list of tuples, one for each row", step(154, "for r in cur.fetchall(): print(r)", "#bfe6cb", 278), 322, 168),
 ("com", "commit()", "is needed after INSERT, UPDATE and DELETE to keep the change", step(196, "con.commit()", "#f7c9bd", 118), 172, 209)])
# ---- a relation
cell = lambda x, y, w, t, c="#fff": R(x, y, w, 26, c, 1.4) + T(x + w / 2, y + 14, t, 13.5)
row = lambda y, v, c="#fff": "".join(cell(x, y, w, t, c) for (x, w), t in zip(((40, 62), (102, 90), (192, 72), (264, 62)), v))
PIC["table_in"] = ("A relation", row(100, ("102", "Imran", "XII", "R4")) + row(152, ("104", "Lalita", "XI", "R4")), [
 ("rel", "relation", "is the table with its name; it stands after FROM", R(40, 8, 286, 28, "#e9def4", 2, 4) + T(183, 23, "PUPIL", 16), 22, 22),
 ("att", "attribute", "is a column; their number is the degree", row(44, ("AdmNo", "Name", "Class", "Route"), "#bfe6cb"), 342, 58),
 ("tup", "tuple", "is a row; their number is the cardinality", row(126, ("103", "Tenzin", "XII", "R1"), "#d9e8f7") + R(38, 124, 290, 30, "none", 3.2, 3), 346, 140),
 ("pri", "primary key", "tells every tuple from every other and is never NULL", cell(40, 74, 62, "101", "#ffd23f"), 18, 88),
 ("dom", "domain", "is the set of values allowed in a column, here XI and XII", cell(192, 74, 72, "XI", "#ffe7bd") + M(170, 208, "Class ∈ {XI, XII}", 14, "#8a4500"), 236, 226),
 ("for", "foreign key", "is the primary key of another table, ROUTE", cell(264, 74, 62, "R2", "#f7c9bd") + arr("M340,88H350V196H330"), 312, 194)])
PIC["table_in"][2][1:1] = [("nam", "value", "belongs to one row and one column and is a single fact", cell(102, 74, 90, "Ritu"), 60, 200)]
# ---- group by
def gr(x, y, c, v): return "".join(R(x, y + i * 21, 82, 20, q, 1.2) + M(x + 5, y + 11 + i * 21, t, 12.5) for i, (t, q) in enumerate(zip(v, c)))
a_, b_, c_ = "#ffd89a", "#bfe6cb", "#d9e8f7"
PIC["group_in"] = ("SELECT House, AVG(Runs) … GROUP BY House", M(12, 20, "SELECT House, AVG(Runs) FROM MATCHES", 12.5) + M(12, 38, "WHERE Runs > 0 GROUP BY House", 12.5) + M(12, 56, "HAVING COUNT(*) > 1;", 12.5) + arr("M100,142H124M116,136L126,142L116,148M218,142H242M234,136L244,142L234,148", "#8a4500", 3.4), [
 ("tab", "all rows", "comes straight from the table named after FROM", gr(14, 80, (a_, b_, "#fff", a_, c_, b_), ("Ganga 40", "Kaveri 20", "Tapi   0", "Ganga 60", "Tapi  35", "Kaveri 70")), 55, 220),
 ("whe", "row with 0 runs", "is thrown out by WHERE before any group is made", P("M14,122L96,142M14,142L96,122", "none", 3, "#c8452f") + HIT(55, 132, 40, 9), 122, 116),
 ("gro", "groups", "is made by GROUP BY: equal names go together", gr(132, 80, (a_, a_), ("Ganga 40", "Ganga 60")) + gr(132, 130, (b_, b_), ("Kaveri 20", "Kaveri 70")), 174, 70),
 ("hav", "group with one row", "is thrown out by HAVING", gr(132, 180, (c_,), ("Tapi  35",)) + P("M132,180L214,200M132,200L214,180", "none", 3, "#c8452f"), 174, 214),
 ("res", "result", "has one row for each group that is left", gr(250, 112, ("#33607f",), ("",)) + M(255, 123, "House AVG", 12.5, "#fff") + gr(250, 133, (a_, b_), ("Ganga 50", "Kaveri 45")), 292, 98)])
# ---- a query
def kw(y, a, b, w, c): return R(12, y, w, 26, c, 1.6, 4) + M(18, y + 14, a, 14, "#8a4500") + M(18 + (len(a) + 1) * 8.45, y + 14, b, 14)
PIC["query_in"] = ("The clauses of a SELECT statement", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("sel", "SELECT", "chooses the columns", kw(14, "SELECT", "Name, City", 156, "#ffd89a"), 212, 27),
 ("ali", "alias", "gives a column another heading in the output", R(74, 46, 184, 26, "#e9def4", 1.6, 4) + M(80, 60, "Fee * 12 AS Yearly", 14), 286, 60),
 ("fro", "FROM", "names the table", kw(80, "FROM", "STUDENT", 130, "#bfe6cb"), 186, 93),
 ("whe", "WHERE", "chooses the rows", kw(114, "WHERE", "City IN ('Patna', 'Gaya')", 288, "#d9e8f7"), 326, 128),
 ("lik", "LIKE", "compares with a pattern: % stands for any number of letters", R(46, 146, 200, 26, "#ffe7bd", 1.6, 4) + M(52, 160, "AND Name LIKE 'S%'", 14), 284, 160),
 ("ord", "ORDER BY", "sorts the output; DESC means from large to small", kw(180, "ORDER BY", "Fee DESC;", 178, "#f7c9bd"), 236, 194)])
# ---- a stack
pl = lambda y, t, c: R(120, y, 100, 30, c, 2, 3) + M(170, y + 16, t, 15, K, "middle")
PIC["stack_in"] = ("A stack as a Python list", P("M112,56V220H228V56", "none", 4) + pl(186, "'home'", "#d9e8f7") + pl(154, "'news'", "#d9e8f7") + pl(122, "'cricket'", "#d9e8f7"), [
 ("top", "top", "is the only end where anything happens: s[-1]", pl(90, "'score'", "#ffd89a"), 260, 128),
 ("pus", "push", "adds an element: s.append(x)", arr("M52,26C110,10 146,30 150,78M141,70L151,82L160,69", "#1d6b40", 5), 40, 44),
 ("pop", "pop", "takes the last element off: s.pop()", arr("M190,78C194,30 230,10 292,26M280,16L295,27L280,36", "#c8452f", 5), 306, 46),
 ("bot", "bottom", "was put in first and comes out last: s[0]", R(118, 184, 104, 34, "none", 3.4, 4) + HIT(170, 201, 48, 14), 256, 202),
 ("und", "underflow", "happens if you pop from an empty stack", P("M20,130V206H76V130", "none", 4) + T(48, 170, "[ ]", 18, "#8b98a0"), 48, 222)])
# ---- a text file
PIC["file_in"] = ("Reading a text file", R(20, 12, 200, 128, "#fffdf2", 2.4, 4) + M(32, 56, "Rain comes to Pune.", 13.5) + M(32, 80, "Peacocks dance.", 13.5), [
 ("nl", "newline character", "ends each line and counts as one character", R(184, 24, 26, 20, "#f7c9bd", 1.4, 3) + M(186, 35, r"\n", 13.5) + M(32, 35, "June is hot.", 13.5) + M(168, 35, "", 13), 262, 34),
 ("poi", "file pointer", "marks the place where the next read begins; tell() gives it", P("M32,92V66", "none", 3.4, "#c8452f") + P("M26,96L32,86L38,96Z", "#c8452f", 1.4, "#c8452f"), 92, 104),
 ("eof", "end of file", "is reached when read() gives an empty string", R(156, 114, 56, 20, "#d9e8f7", 1.4, 3) + T(184, 124, "EOF", 13), 262, 124),
 ("opn", "open() with 'r'", "opens the file for reading only and puts the pointer at 0", R(20, 152, 218, 22, "#ffd89a", 1.4, 3) + M(26, 163, 'f = open("a.txt", "r")', 13.5), 298, 164),
 ("rdl", "readline()", "reads one line and moves on to the next", R(20, 178, 160, 22, "#e9def4", 1.4, 3) + M(26, 189, "s = f.readline()", 13.5), 222, 190),
 ("clo", "close()", "gives the file free and saves what is still in the buffer", R(20, 204, 100, 22, "#bfe6cb", 1.4, 3) + M(26, 215, "f.close()", 13.5), 160, 216)])
# ---- a worksheet
CX = (14, 40, 138, 196, 254); CW = (26, 98, 58, 58, 92); HD = "#e6eaec"
def sc(c, r, t, f="#fff", a=1): return R(CX[c], 40 + r * 27, CW[c], 27, f, 1, 0, "#b7c0c4") + (T(CX[c] + CW[c] / 2, 54 + r * 27, t, 13.5) if t else "")
rows = (("", "A", "B", "C", "D"), ("1", "Name", "Test 1", "Test 2", "Average"), ("2", "Meera", "62", "74", "68"), ("3", "Joseph", "35", "27", "31"), ("4", "Arjun", "88", "92", "90"), ("5", "highest", "88", "92", ""))
PIC["sheet_in"] = ("A mark sheet in a spreadsheet", "".join(sc(c, r, t, HD if r == 0 or c == 0 else "#eef6ea" if r == 1 else "#fff") for r, l in enumerate(rows) for c, t in enumerate(l) if (c, r) not in ((4, 4), (4, 3), (3, 5))), [
 ("bar", "formula bar", "shows what is really in the active cell", R(14, 8, 332, 24, "#fff", 1.8, 4) + T(42, 21, "D4", 13.5) + P("M66,10V30", "none", 1.4) + M(76, 21, "=AVERAGE(B4:C4)", 13.5), 296, 21),
 ("act", "active cell D4", "is the cell you clicked: column D, row 4", R(254, 148, 92, 27, "#fff", 3.4, 0, "#1d6b40") + T(300, 162, "90", 13.5), 300, 226),
 ("hdl", "fill handle", "copies the formula down when you drag it", R(341, 170, 9, 9, "#1d6b40", 1), 352, 194),
 ("cnd", "conditional formatting", "colours the cell by itself, because the average is below 33", R(254, 121, 92, 27, "#f2a593", 1) + T(300, 135, "31", 13.5), 180, 226),
 ("max", "cell C5", "finds the best result with =MAX(C2:C4)", R(196, 175, 58, 27, "#ffe7bd", 1) + T(225, 189, "92", 13.5), 60, 226)])
