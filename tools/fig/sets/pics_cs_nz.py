"""Pictures for Digital Technologies in New Zealand: an earthquake sensor, a stoat trap that phones home, a cow collar, a soil sensor in the school garden,
a bus card reader, the cables under the sea, a kiwi call database, a class in Python; the shared pictures (pics_cs.py, pics_cs_gb.py) with their own words."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, G3, BLU, PIC as BASE
import pics_cs_gb
GB = pics_cs_gb.PIC
PIC = {}
W = {
 "pc": {"mon": ("screen", "shows you what is going on"), "tow": ("computer", "is the box where the work is done"), "key": ("keyboard", "lets you type letters and numbers"), "mou": ("mouse", "moves the little arrow"), "spk": ("speakers", "lets you hear the waiata")},
 "tablet": {"scr": ("touchscreen", "notices where your finger is"), "app": ("apps", "are little pictures you tap to open something"), "cam": ("camera", "takes the photo"), "spk": ("speaker", "lets you hear the story"), "pow": ("power button", "wakes it up or sends it to sleep"), "plu": ("charging cable", "fills up the battery")},
 "devices": {"lap": ("laptop", "has a screen that folds down over the keys"), "pho": ("phone", "goes in your pocket and rings"), "wat": ("smart watch", "is worn on your arm"), "tra": ("traffic light", "has a computer in a box that decides when it goes green"), "con": ("game controller", "has buttons for your thumbs")},
 "sensors": {"cam": ("camera", "is an input: light comes in"), "lamp": ("lamp", "is an output: light goes out"), "proc": ("processor", "follows the program"), "whe": ("wheels with motors", "are outputs: they move the robot"), "bum": ("touch sensor", "is an input: it notices a bump"), "spk": ("speaker", "is an output: it beeps")},
 "storage": {"ssd": ("SSD", "stores bits as tiny electric charges, with nothing that moves"), "hdd": ("hard disk", "stores bits as tiny magnets on a spinning plate"), "usb": ("USB stick", "hangs on your key ring and holds your project"), "dvd": ("disc", "stores bits as marks that a laser can see"), "clo": ("cloud storage", "is somebody else’s computer, reached over the internet")},
 "inside": {"mbo": ("motherboard", "is the board with the wires between all the others"), "cpu": ("CPU", "does the calculating and deciding"), "ram": ("RAM", "is the desk: what you are using now, gone when the power is off"), "gpu": ("graphics card", "draws the picture on the screen"), "ssd": ("SSD", "is the cupboard: it keeps things while the computer sleeps"), "psu": ("power supply", "turns 230 V from the wall into a few safe volts")},
 "homenet": {"cloud": ("internet", "is everything beyond your front gate"), "rou": ("router", "stands between your home and the internet and passes packets on"), "wifi": ("Wi-Fi signal", "is radio, and gets weaker behind walls"), "pho": ("phone", "is connected without a cable"), "cab": ("network cable", "is the fastest way from the router to a computer"), "pc": ("desktop computer", "is connected by a cable here"), "pri": ("printer", "is shared by everyone in the house")},
 "browser": {"tab": ("tab", "keeps one page open while you look at another"), "back": ("back button", "undoes your last click"), "url": ("address bar", "tells you where you really are"), "lock": ("padlock", "says that the connection is encrypted, not that the site is honest"), "link": ("link", "jumps to another page"), "img": ("image", "is loaded as a file of its own"), "scr": ("scroll bar", "moves you up and down a long page")},
 "ide": {"run": ("run button", "starts the program so that you can test it"), "num": ("line numbers", "help you find the line in an error message"), "ed": ("editor", "is where the code is written"), "err": ("error mark", "points at something Python cannot read"), "out": ("shell", "is where the output appears")},
 "func": {"nam": ("function name", "tells a reader what it does"), "par": ("parameters", "are the names used inside for what comes in"), "bod": ("body", "is indented and waits until somebody calls"), "ret": ("return statement", "hands the result back"), "cal": ("function call", "makes it run"), "arg": ("arguments", "are the actual values you give it")},
 "cpureg": {"ram": ("main memory", "has numbered boxes for instructions and data"), "pc": ("program counter (PC)", "keeps the place in the program, like a finger on a page"), "mar": ("memory address register (MAR)", "says which box to open"), "mdr": ("memory data register (MDR)", "holds what came out of the box"), "cu": ("control unit (CU)", "works out what an instruction wants and gives orders"), "alu": ("arithmetic logic unit (ALU)", "does the sums and the comparing"), "acc": ("accumulator (ACC)", "holds the running result")},
 "layers": {"app": ("application layer", "is where your browser or mail program speaks: HTTPS, SMTP, DNS"), "tra": ("transport layer", "numbers the packets and asks again for a lost one: TCP"), "int": ("internet layer", "finds the way from one address to another: IP"), "lnk": ("link layer", "gets the bits over one piece of fibre, copper or radio")},
 "packet": {"src": ("source address", "says who sent it"), "dst": ("destination address", "is all a router needs in order to pass it on"), "num": ("packet number", "lets the receiver put the pieces back in order"), "dat": ("payload", "is the little piece of your photo"), "chk": ("checksum", "shows whether a bit was damaged on the way")},
 "webpage": {"h1": ("&lt;h1&gt;", "is for the title of the page"), "p": ("&lt;p&gt;", "is for a paragraph of text"), "img": ("&lt;img&gt;", "fetches a picture, and has no end tag"), "ul": ("&lt;ul&gt;", "holds a list with dots"), "a": ("&lt;a&gt;", "makes the text clickable")},
 "phish": {"sen": ("strange sender", "has an address your bank would never use"), "hey": ("no name", "is written to thousands of people at once"), "urg": ("false hurry", "wants you to act before you think"), "lin": ("false link", "leads to a copy of the real site"), "ask": ("request for secrets", "asks for something no bank ever asks for"), "att": ("attachment", "could put a program on your computer")},
}
for k, w in W.items():
    t, b, p = BASE[k]; assert {x[0] for x in p} == set(w), (k, {x[0] for x in p} ^ set(w))
    PIC[k + "_nz"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
def again(name, words, sub=()):
    t, b, p = GB[name]; assert {x[0] for x in p} == set(words), name
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_nz"] = (t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("floorbot", {"fwd": ("forward", "is one step ahead"), "back": ("back", "is one step behind"), "left": ("left", "makes it turn on the spot, that way"), "right": ("right", "makes it turn on the spot, the other way"), "go": ("GO", "makes it do all the steps"), "clr": ("clear", "makes it forget the old steps")})
again("flow", {"ter": ("start or stop", "has round ends"), "io": ("input or output", "leans over: something goes in or comes out"), "pro": ("process", "is a plain box: something is worked out"), "dec": ("decision", "is a diamond with two ways out"), "sub": ("arrow", "shows what comes next")},
      [("INPUT age", "INPUT water"), ("years = 18 − age", "need = 40 − water"), ("years &gt; 0?", "need &gt; 0?")])
again("microbit", {"led": ("LED display", "is an output made of 25 red lights"), "a": ("button A", "is the input under your left thumb"), "b": ("button B", "is the input under your right thumb"), "usb": ("USB socket", "is where your program goes in"), "pin": ("pin", "is for crocodile clips, for example to a soil sensor"), "bat": ("battery socket", "lets you take it outside")})
again("schoolnet", {"wan": ("internet connection", "comes to the school as fibre"), "rou": ("router", "is the door between the school network and the world"), "srv": ("server", "looks after log-ins and shared folders"), "sw": ("switch", "sends data only to the device it is meant for"), "wap": ("wireless access point", "gives a classroom Wi-Fi"), "nic": ("network card", "has its own MAC address"), "pc": ("client", "asks the server for things")})
again("topo", {"star": ("star", "has one cable from each device to the middle"), "sw": ("switch", "would take the whole star down if it failed"), "mesh": ("mesh", "has more than one way round")})
def seg(x, w, t, c, z=14): return R(x, 96, w, 44, c, 2.2, 6) + M(x + w / 2, 119, t, z, K, "middle")
PIC["url_nz"] = ("The parts of a web address", M(180, 46, "https://kura.example.school.nz/roopu/kapahaka", 12, "#1a3f63", "middle"), [
 ("pro", "protocol", "says how the browser and the server talk; the s stands for secure", seg(4, 70, "https://", "#ffd89a", 13), 39, 158),
 ("sub", "subdomain", "is a part of the site that the owner has given its own name", seg(78, 46, "kura", "#e9def4", 13), 101, 158),
 ("dom", "domain name", "is registered; .school.nz is only for schools in New Zealand", seg(128, 138, "example.school.nz", "#bfe6cb", 12), 197, 158),
 ("pat", "path", "leads to one page inside the site", seg(270, 86, "roopu/…", "#d9e8f7", 13), 313, 158)])
GRASS = R(0, 196, 360, 44, "#9cc97f", 0)
# ---- soil sensor in the school māra
PIC["soil_nz"] = ("A soil sensor in the school māra", R(0, 150, 360, 90, "#a9743f", 0) + R(0, 142, 360, 12, "#7fb765", 0) + P("M130,96C120,150 104,150 100,160", "none", 3, "#e5523a") + P("M140,96C134,150 124,152 122,160", "none", 3, "#2b2b33") + P("M214,82H252V60", "none", 4, "#6b7a84"), [
 ("pro", "moisture sensor", "is an input: wet soil lets more electricity through than dry soil", P("M88,158H134V176H124V222H116V176H106V222H98V176H88Z", "#ffd23f", 2.4), 66, 206),
 ("mic", "microcontroller", "is the tiny computer that runs your program", R(118, 52, 96, 60, "#2b3a45", 2.6, 9) + "".join(E(152 + i * 9, 68 + j * 9, 2.4, 2.4, "#ff5a4a", 0) for i in range(4) for j in range(3)) + E(132, 78, 6, 6, "#c4ccd0", 1.6) + E(200, 78, 6, 6, "#c4ccd0", 1.6), 166, 36),
 ("bat", "battery pack", "means that no power point is needed outside", R(20, 62, 56, 38, "#3f6fa8", 2.4, 5) + T(48, 82, "3 V", 15, "#fff") + P("M76,80H118", "none", 3.4), 48, 48),
 ("pum", "pump", "is an output: it starts when the soil is too dry", E(268, 82, 26, 24, "#e5806a", 2.6) + R(262, 104, 12, 40, "#c4ccd0", 2.2) + P("M292,76H322V108", "none", 8, "#6b7a84") + "".join(P("M%d,116v12" % x, "none", 3, BLU) for x in (314, 322, 330)), 268, 46),
 ("plt", "kūmara plant", "is what it is all for", P("M322,186C300,176 296,204 316,212C340,214 344,190 322,186Z", "#b5486a", 2.4) + P("M320,186V152M320,166C306,150 292,154 292,160C304,170 314,170 320,166M320,160C334,144 348,148 348,154C338,164 328,164 320,160", "#4f9a4a", 2.2), 280, 206)])
# ---- earthquake sensor
PIC["quake_nz"] = ("From the ground to your phone", R(0, 150, 360, 90, "#b9a07c", 0) + R(0, 144, 360, 10, "#8bbf6e", 0) + P("M0,216L60,196L120,220L180,198L240,222L300,200L360,218", "none", 2, "#8a6f4a"), [
 ("sen", "seismometer", "is an input: it feels the ground move by less than the width of a hair", R(36, 176, 44, 40, "#c4ccd0", 2.6, 5) + P("M42,198H50L54,184L60,212L64,194L68,198H76", "none", 2.4, "#c8452f") + P("M58,176V132", "none", 3.4), 104, 206),
 ("log", "data logger", "takes 100 readings every second and stamps each with the exact time", R(32, 92, 54, 40, "#4f9a6d", 2.4, 5) + R(40, 100, 38, 14, "#2b3a33", 1.4, 2) + P("M42,107h8l3,-5l4,10l3,-5h12", "none", 1.6, "#8cd49a") + E(48, 123, 3, 3, "#ffd23f", 1), 24, 82),
 ("sol", "solar panel", "keeps it going when the power lines are down", P("M96,96L140,78L148,100L104,118Z", "#3f6fa8", 2.4) + P("M118,87L126,109", "none", 1.6, "#cfe0f2") + P("M122,110V144", "none", 4, "#8b98a0"), 146, 124),
 ("rad", "radio link", "sends the readings on at once", P("M58,92V46", "none", 4) + E(58, 42, 5, 5, "#e5523a", 1.6) + P("M72,34a16,16 0 0 1 0,18M82,28a26,26 0 0 1 0,30M92,22a36,36 0 0 1 0,42", "none", 3, BLU) + HIT(84, 42, 18, 24), 122, 34),
 ("ser", "data centre", "compares many stations to work out where and how strong", R(196, 60, 54, 86, "#59656e", 2.4, 4) + "".join(P("M204,%dH242" % y, "none", 3, "#8cd49a") for y in (74, 90, 106, 122)), 224, 46),
 ("pho", "app", "is an output: it tells people, and lets them report what they felt", R(294, 62, 46, 80, "#2b3038", 2.4, 7) + R(299, 70, 36, 62, SC, 1.4, 2) + E(317, 100, 12, 12, "none", 2.4, "#c8452f") + E(317, 100, 5, 5, "#c8452f", 0) + P("M252,100H288M280,94L288,100L280,106", "none", 3, BLU), 316, 48)])
# ---- trap that phones home
PIC["trap_nz"] = ("A stoat trap that phones home", GRASS + P("M0,150L60,96L120,140L200,70L290,138L360,104V196H0Z", "#5f9a68", 0), [
 ("box", "tunnel", "keeps out kiwi and kea and lets stoats in", R(24, 152, 116, 50, "#b98a55", 2.8, 4) + P("M24,168H140M24,184H140", "none", 1.6, "#8a6a4a") + E(46, 184, 13, 15, "#3b2a1c", 2.2), 82, 218),
 ("sen", "sensor", "is an input: it notices when the trap has snapped shut", R(92, 172, 34, 18, "#ffd23f", 2.2, 3) + P("M98,181H120", "none", 2.4, "#c8452f"), 158, 184),
 ("nod", "radio node", "sends only a few bytes, so one battery lasts for years", R(66, 118, 34, 30, "#4f9a6d", 2.4, 4) + P("M83,118V96", "none", 3) + E(83, 92, 4, 4, "#e5523a", 1.4) + E(76, 134, 3, 3, "#ffd23f", 1), 46, 112),
 ("gat", "gateway on the hill", "listens to hundreds of traps and passes the messages to the internet", P("M190,124L200,56L210,124M193,104H207M196,82H204", "none", 3.4) + P("M184,52a18,18 0 0 0 0,20M216,52a18,18 0 0 1 0,20", "none", 3, BLU) + HIT(200, 84, 18, 40), 200, 40),
 ("map", "map in the app", "is an output: a red dot means go and check this one", R(262, 128, 84, 62, "#2b3038", 2.6, 6) + R(268, 134, 72, 50, "#dff0d8", 1.4, 2) + P("M272,168C288,150 304,178 336,144", "none", 3, BLU) + E(284, 148, 4, 4, G3[1] if isinstance(G3, (list, tuple)) else "#4f9a6d", 1.4) + E(306, 154, 4, 4, "#4f9a6d", 1.4) + E(322, 172, 6, 6, "#e5523a", 1.6), 304, 206),
 ("ran", "trapper", "saves a day’s walk, because she knows which traps are full", E(314, 76, 10, 11, "#c68a5e", 2.2) + P("M300,116V98Q314,84 328,98V116Z", "#2f7fc4", 2.4) + P("M303,72H326L322,62H306Z", "#8a6a4a", 2), 284, 82)])
# ---- cow collar
PIC["cow_nz"] = ("A cow with a smart collar", GRASS + P("M250,196V92M290,196V92M330,196V92M246,112H340M246,140H340", "none", 0), [
 ("cow", "cow", "learns what the sounds mean in a few days", E(116, 130, 66, 36, "#fff", 2.8) + P("M86,104C104,96 116,112 100,124C84,128 76,112 86,104ZM128,126C148,116 162,132 148,148C132,154 118,138 128,126Z", "#2b2b33", 0) + "".join(R(x, 156, 11, 42, "#fff", 2.4, 3) for x in (68, 88, 138, 158)) + P("M50,122C38,132 42,154 36,164", "none", 3.4) + P("M172,112L204,82H232V104L208,116L184,140Z", "#fff", 2.8) + P("M206,84L196,70M222,82L228,68", "none", 4) + E(214, 92, 2.6, 2.6, K, 0) + E(232, 98, 6, 8, "#f0b7a8", 2), 116, 90),
 ("col", "collar", "carries everything and gets its power from the sun", P("M176,104L196,134", "none", 11, "#ffd23f") + P("M176,104L196,134", "none", 2, "#8a6a14") + P("M180,92L194,86L200,98L186,105Z", "#3f6fa8", 2.2), 152, 72),
 ("gps", "GPS receiver", "is an input: it knows where she is, to within a few metres", R(186, 128, 26, 20, "#4f9a6d", 2.2, 4) + E(199, 138, 4, 4, "#dff0d8", 1.4), 212, 166),
 ("sat", "satellites", "send the time; from several of them a position can be worked out", "".join(R(x, y, 14, 10, "#3f6fa8", 1.8, 1) + R(x + 16, y - 2, 12, 14, "#ffd23f", 1.8, 2) + R(x + 30, y, 14, 10, "#3f6fa8", 1.8, 1) for x, y in ((66, 26), (170, 16))), 140, 44),
 ("vir", "virtual fence", "is only a line in the software, moved with one finger", P("M262,196V74", "none", 4, "#c8452f", "stroke-dasharray='8 7'") + HIT(262, 130, 10, 60), 262, 60),
 ("far", "farmer’s phone", "is where the fence is drawn and a sick cow is noticed", R(300, 92, 42, 74, "#2b3038", 2.4, 7) + R(305, 100, 32, 56, "#cfe9c0", 1.4, 2) + P("M321,102V154", "none", 2.4, "#c8452f", "stroke-dasharray='4 4'") + "".join(E(x, y, 3, 3, "#2b2b33", 0) for x, y in ((312, 114), (314, 130), (310, 142))), 320, 78)])
# ---- bus card
PIC["bus_nz"] = ("Tag on, tag off", R(0, 206, 360, 34, "#c9cdd1", 0) + R(92, 20, 268, 188, "#f6d365", 2.8, 14) + R(112, 38, 70, 170, "#e8eef2", 2.4, 4) + P("M147,38V208", "none", 2), [
 ("car", "card", "holds a chip with a number, and no battery", P("M12,96L74,86L80,122L18,132Z", "#2f8f8a", 2.4) + T(46, 110, "kia ora", 12, "#fff"), 46, 148),
 ("rea", "reader", "is an input: its radio field wakes up the chip", R(200, 74, 60, 76, "#2b3038", 2.6, 8) + E(230, 118, 18, 18, "#4a86c4", 2) + P("M222,118a8,8 0 0 1 16,0M217,118a13,13 0 0 1 26,0", "none", 2.2, "#fff"), 230, 166),
 ("scr", "display", "is an output: it shows what is left on your card", R(206, 80, 48, 18, "#dff0d8", 1.6, 2) + T(230, 90, "$7.40", 13), 286, 74),
 ("bee", "beeper", "is an output: one sound for yes, a different one for no", E(296, 112, 15, 15, "#e5806a", 2.4) + P("M318,102a16,16 0 0 1 0,20M327,96a26,26 0 0 1 0,32", "none", 2.6), 302, 142),
 ("gps", "GPS", "tells the program at which stop you got on", E(230, 38, 12, 9, "#fff", 2.2) + P("M230,29V22", "none", 3), 268, 38),
 ("off", "back office", "is the server that works out the fare and takes it off your balance", R(312, 160, 34, 44, "#59656e", 2.4, 3) + "".join(P("M317,%dH341" % y, "none", 2.4, "#8cd49a") for y in (170, 180, 190)), 288, 192)])
# ---- cables under the sea
PIC["cable_nz"] = ("How New Zealand is connected to the world", R(2, 2, 356, 236, "#cfe6f5", 2, 8), [
 ("nz", "New Zealand", "has its landing stations mostly near Auckland", P("M139,146L148,156L152,163L156,162L158,168L171,169L168,179L163,180L162,185L153,196L150,194L153,187L145,181L150,173L148,164L144,154Z M139,189L148,194L146,198L139,208L141,212L130,216L127,226L118,231L110,229L104,226L114,214L130,203L135,194Z", "#6fae7c", 2.2), 214, 206),
 ("aus", "Australia", "is the nearest neighbour, about 2,300 km of cable away", P("M4,96C20,84 34,92 42,80C56,92 66,120 62,140C50,162 26,158 4,152Z", "#e2b98a", 2.2), 34, 172),
 ("haw", "Hawaii", "is where many cables come up for a rest, halfway across the Pacific", E(236, 64, 9, 5, "#6fae7c", 2) + E(222, 58, 4, 3, "#6fae7c", 1.8), 230, 84),
 ("usa", "North America", "is where many of the sites you use have their servers", P("M300,4H356V84L336,70L322,40Z", "#d9b3c8", 2.2), 336, 98),
 ("cab", "undersea cable", "carries nearly all our traffic as flashes of light in glass threads", P("M152,160C176,120 200,80 230,66M242,64C270,58 300,44 326,46", "none", 4, "#c8452f") + P("M147,166C120,150 84,130 62,128", "none", 4, "#c8452f"), 150, 112),
 ("sat", "satellite", "helps where there is no cable, on ships and in the back country", R(96, 26, 22, 12, "#3f6fa8", 2, 1) + R(120, 22, 16, 20, "#ffd23f", 2, 3) + R(138, 26, 22, 12, "#3f6fa8", 2, 1), 128, 56)])
def cell(x, y, w, t, f="#fff"): return R(x, y, w, 28, f, 1.6) + T(x + w / 2, y + 15, t, 14)
rows = [("7", "Zealandia", "14"), ("8", "Tiritiri", "31"), ("9", "Tiritiri", "26"), ("10", "Rakiura", "40")]
PIC["table_nz"] = ("One table of a database", "".join(cell(110, 72 + i * 28, 120, r[1]) + cell(230, 72 + i * 28, 80, r[2]) for i, r in enumerate(rows) if i != 1) + cell(60, 72, 50, "7", "#ffe7bd") + cell(60, 156, 50, "10", "#ffe7bd"), [
 ("tab", "table name", "follows FROM", R(60, 8, 250, 28, "#e9def4", 2, 4) + T(185, 23, "kiwi_calls", 16), 336, 22),
 ("fie", "field", "is a column: the same kind of data for every night", cell(110, 42, 120, "place", "#bfe6cb") + cell(230, 42, 80, "calls", "#bfe6cb") + cell(60, 42, 50, "id", "#bfe6cb"), 336, 56),
 ("rec", "record", "is a row: all we know about one night of listening", cell(60, 100, 50, "8", "#d9e8f7") + cell(110, 100, 120, "Tiritiri", "#d9e8f7") + cell(230, 100, 80, "31", "#d9e8f7") + R(58, 98, 254, 32, "none", 3.4, 3), 336, 114),
 ("key", "primary key", "tells two nights at the same place apart", cell(60, 128, 50, "9", "#ffd23f"), 34, 142)])
PIC["oop_nz"] = ("A class in Python", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("cls", "class", "is the pattern; Bird in brackets is its parent", R(12, 12, 336, 26, "#ffd89a", 1.6, 4) + M(16, 26, "class Kea(Bird):", 14), 300, 26),
 ("con", "constructor", "runs once for every new object", R(28, 46, 320, 26, "#d9e8f7", 1.6, 4) + M(34, 60, "def __init__(self, band):", 14), 306, 60),
 ("att", "attribute", "is something each kea remembers for itself", R(48, 78, 300, 26, "#bfe6cb", 1.6, 4) + M(54, 92, "self.stolen = 0", 14), 284, 92),
 ("met", "method", "is something a kea can do", R(28, 114, 320, 48, "#e9def4", 1.6, 4) + M(34, 128, "def steal(self):", 14) + M(54, 148, "self.stolen += 1", 14), 306, 138),
 ("obj", "object", "is one real bird, made from the pattern", R(12, 180, 336, 44, "#f7c9bd", 1.6, 4) + M(16, 194, 'k = Kea("V-1140")', 14) + M(16, 212, "k.steal()", 14), 306, 202)])
