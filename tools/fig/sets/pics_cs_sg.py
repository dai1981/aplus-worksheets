"""Pictures for Computing in Singapore (SEC G3, syllabus K349): the box in the riser and the devices in a flat, a motherboard with its buses, a flowchart for a
fare gate, a worksheet with formulas, a Python dictionary, a parcel SMS, a corrected post, and the nearest neighbour of a new fruit."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, BLU, PIC as BASE
import pics_cs_gb
GB, PIC = pics_cs_gb.PIC, {}
W = {
 "storage": {"ssd": ("solid-state drive", "holds electric charges in tiny cells and has nothing that turns"), "hdd": ("hard disk", "has a head that floats over a turning magnetic plate"), "usb": ("thumb drive", "fits on a keyring and gets lost just as easily"), "dvd": ("optical disc", "is read by light and spoiled by scratches"), "clo": ("cloud storage", "is a disk in somebody else’s building and needs a connection")},
 "ide": {"run": ("run button", "starts the cell or the program"), "num": ("line numbers", "are named in every error message"), "ed": ("editor", "is where the code is typed and coloured"), "err": ("error marker", "points at a line that breaks the rules of Python"), "out": ("output area", "shows what print() sends there")},
 "func": {"nam": ("function name", "follows the word def"), "par": ("parameters", "are local names for the values that come in"), "bod": ("body", "is indented and runs only when it is called"), "ret": ("return", "hands one result back to the line that asked"), "cal": ("function call", "makes the body run"), "arg": ("arguments", "are the actual values for this one call")},
 "packet": {"src": ("source address", "is where a reply has to go"), "dst": ("destination address", "is what every router on the way reads"), "num": ("packet number", "lets the receiver put the pieces back in order"), "dat": ("data", "is one slice of the file or message"), "chk": ("checksum", "is worked out again by the receiver to find damage")},
 "phish": {"sen": ("sender", "has an address that does not belong to the company"), "hey": ("greeting", "could be sent to a thousand people"), "urg": ("deadline", "leaves you no time to ask anybody"), "lin": ("link", "looks like the bank but leads to another site"), "ask": ("request", "wants a password or an OTP, which no bank asks for"), "att": ("attachment", "could install malware when opened")},
}
for k, w in W.items():
    t, b, p = BASE[k]; assert {x[0] for x in p} == set(w), (k, {x[0] for x in p} ^ set(w))
    PIC[k + "_sg"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
t, b, p = GB["topo_gb"] if "topo_gb" in GB else GB["topo"]
w = {"star": ("star topology", "needs only one cable for each device"), "sw": ("switch", "is the one part whose failure stops the whole star"), "mesh": ("mesh topology", "still works when one link breaks, because there is another way round")}
PIC["topo_sg"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
def box(x, y, w, h, t, f="#fff", z=13): return R(x, y, w, h, f, 2.4, 6) + "".join(T(x + w / 2, y + h / 2 + 1 + (i - (len(t.split("|")) - 1) / 2) * 15, l, z) for i, l in enumerate(t.split("|")))
# ---- the network in a flat
PIC["flatnet_sg"] = ("The network in a flat", R(4, 4, 352, 232, "#fbf7ee", 2, 6) + P("M92,64H128M196,64H236M272,86V120", "none", 3.4, "#33424f") + P("M262,150L214,180M284,152V184", "none", 3, "#33424f"), [
 ("ont", "modem", "turns the signals of the provider’s line into signals for the network at home", box(14, 40, 78, 48, "", "#fff3d6") + "".join(E(30 + i * 15, 54, 3.5, 3.5, "#5cb85c", 1) for i in range(4)) + P("M4,76H14", "none", 5, "#e08a00"), 53, 106),
 ("rou", "router", "decides whether a packet stays at home or goes out to the internet", box(128, 40, 68, 48, "", "#d9e8f7") + P("M144,56H178M170,50L178,56L170,62M180,74H146M154,68L146,74L154,80", "none", 2.6), 162, 28),
 ("ap", "wireless access point", "lets handphones and tablets join by radio", box(236, 40, 72, 46, "", "#e9def4") + P("M252,40V20M292,40V20", "none", 4) + "".join(P("M%d,14A%d,%d 0 0 1 %d,14" % (272 - q, q * 1.2, q * 1.2, 272 + q), "none", 2.6, BLU) for q in (7, 13)) + E(272, 64, 6, 6, "#5cb85c", 1.4), 334, 96),
 ("sw", "switch", "gives more sockets for cables and sends data only to the right one", box(232, 120, 80, 32, "", "#dff3e4") + "".join(R(240 + i * 17, 132, 12, 10, "#33424f", 0, 1) for i in range(4)), 334, 138),
 ("nic", "network interface controller", "sits inside the device and carries its MAC address", R(158, 176, 66, 38, "#d6dbdf", 2.4, 4) + R(164, 181, 54, 28, SC, 1.2, 2) + P("M146,220H236L228,214H154Z", "#b9c2c8", 2) + R(208, 172, 18, 14, "#ffd23f", 2, 2), 190, 230),
 ("pho", "handphone", "joins without a cable, so walls can weaken its signal", R(60, 150, 30, 54, "#3b4650", 2.4, 5) + R(64, 157, 22, 38, SC, 1, 2) + "".join(P("M%d,142A%d,%d 0 0 1 %d,142" % (75 - q, q * 1.2, q * 1.2, 75 + q), "none", 2.6, BLU) for q in (7, 13)), 75, 220)])
# ---- processor, memory and buses
PIC["bus_sg"] = ("How the parts are joined", R(4, 4, 352, 232, "#dcebdc", 2, 8, "#5b8a66"), [
 ("cpu", "processor", "carries out the instructions of the program", box(18, 76, 84, 78, "processor", "#ffd89a", 14), 60, 62),
 ("ram", "main memory", "holds the program and data in use and forgets them without power", box(256, 60, 86, 58, "main|memory", "#d9e8f7", 14), 300, 46),
 ("sec", "secondary storage", "keeps files when the computer is off", box(256, 164, 86, 54, "SSD", "#e9def4", 16), 300, 150),
 ("adr", "address bus", "goes one way: the processor says which place in memory it means", P("M104,90H250", "none", 13, "#e08a00") + P("M226,78L250,90L226,102Z", "#e08a00", 1), 178, 72),
 ("dat", "data bus", "goes both ways and carries what is read or written", P("M112,132H246", "none", 13, "#2f8f5b") + P("M126,120L102,132L126,144ZM230,120L254,132L230,144Z", "#2f8f5b", 1), 178, 154),
 ("usb", "USB port", "joins a keyboard, a mouse or a thumb drive", R(28, 190, 52, 22, "#d6dbdf", 2.4, 2) + R(34, 196, 40, 7, "#33424f", 0), 54, 224),
 ("hdm", "HDMI port", "sends pictures and sound to a screen", P("M118,190H172V204L164,212H126L118,204Z", "#d6dbdf", 2.4) + R(126, 196, 38, 6, "#33424f", 0), 146, 224)])
# ---- flowchart for a gate that checks a stored-value card
def ar(d, x, y): return P(d, "none", 2.6) + P("M%d,%dL%d,%dL%d,%dZ" % (x - 6, y - 9, x, y, x + 6, y - 9), K, 1)
PIC["gate_sg"] = ("A flowchart for a gate with a card reader", "", [
 ("ter", "terminator", "shows where the algorithm starts or stops", R(70, 6, 90, 28, "#dff3e4", 2.4, 14) + T(115, 21, "Start", 14) + R(70, 208, 90, 28, "#dff3e4", 2.4, 14) + T(115, 223, "Stop", 14), 200, 20),
 ("io", "input or output", "takes a value in or shows one", P("M56,52H188L174,82H42Z", "#d9e8f7") + T(115, 68, "INPUT balance", 13), 24, 58),
 ("dec", "decision", "asks a question and has exactly two ways out", P("M115,98L196,126L115,154L34,126Z", "#ffe7bd") + T(115, 127, "balance < 3?", 13) + T(206, 116, "Yes", 13) + T(130, 165, "No", 13), 24, 104),
 ("pro", "process", "does something without asking or showing anything", R(52, 174, 126, 24, "#e9def4") + T(115, 187, "open gate", 13), 30, 186),
 ("out", "output on the other branch", "is reached only when the answer is Yes", P("M240,110H350L338,142H228Z", "#f7c9bd") + T(289, 127, "“Top up first”", 13), 292, 94),
 ("lin", "flow line", "shows with its arrow what comes next", ar("M115,34V50", 115, 51) + ar("M115,82V96", 115, 97) + ar("M115,154V172", 115, 173) + ar("M115,198V206", 115, 207) + P("M196,126H232M288,142V222H164", "none", 2.6) + P("M224,120L234,126L224,132ZM172,216L161,222L172,228Z", K, 1), 306, 196)])
# ---- a worksheet
def c(x, y, w, t, f="#fff"): return R(x, y, w, 26, f, 1.4, 0, "#a9b4ba") + T(x + w / 2, y + 14, t, 14)
PIC["sheet_sg"] = ("A worksheet for the canteen", R(20, 40, 320, 150, "#fff", 1.6) + "".join(c(x, 40, w, t, "#dfe6ea") for x, w, t in ((20, 30, ""), (50, 100, "A"), (150, 90, "B"), (240, 100, "C"))) + "".join(c(20, 66 + 26 * i, 30, str(i + 1), "#dfe6ea") for i in range(5)) + c(50, 66, 100, "discount") + c(50, 92, 100, "item") + c(150, 92, 90, "price") + c(240, 92, 100, "to pay")
  + c(50, 118, 100, "laksa") + c(150, 118, 90, "4.50") + c(50, 144, 100, "kaya toast") + c(150, 144, 90, "2.40") + c(50, 170, 100, "milo") + c(240, 144, 100, "2.16") + c(240, 170, 100, "1.62"), [
 ("bar", "formula bar", "shows the formula behind the number in the chosen cell", R(20, 8, 320, 24, "#fff", 2, 3) + M(28, 21, "=B4-B4*$B$1", 14), 306, 20),
 ("abs", "cell B1", "is locked in the formula by the two dollar signs", c(150, 66, 90, "10%", "#ffd89a"), 268, 79),
 ("act", "active cell", "is the one whose formula you can see at the top", R(240, 144, 100, 26, "none", 3.6, 0, "#2f8f5b") + R(335, 165, 8, 8, "#2f8f5b", 0), 352, 156),
 ("cnd", "conditional formatting", "changed the colour of this cell because its price is below 2", c(150, 170, 90, "1.80", "#f7b9ab"), 194, 212),
 ("rel", "cell C3", "has the same formula, but with B3 instead of B4", c(240, 118, 100, "4.05", "#d9e8f7"), 352, 130)])
# ---- a dictionary
PIC["dict_sg"] = ("A dictionary in Python", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("nam", "name of the dictionary", "is used together with a key in square brackets", R(14, 18, 76, 30, "#ffd89a", 1.6, 4) + M(20, 34, "price =", 15), 52, 62),
 ("bra", "curly brackets", "tell Python that this is a dictionary and not a list", M(98, 34, "{", 22) + M(262, 140, "}", 22), 262, 170),
 ("key", "key", "is what you look for; it can appear only once", R(114, 18, 72, 30, "#bfe6cb", 1.6, 4) + M(120, 34, '"kopi"', 15), 150, 6 + 4),
 ("val", "value", "is what you get back for a key", R(204, 18, 52, 30, "#d9e8f7", 1.6, 4) + M(210, 34, "1.60", 15) + M(190, 34, ":", 17) + M(260, 34, ",", 17), 288, 34),
 ("pai", "key–value pair", "belongs together and is followed by a comma", R(110, 58, 150, 30, "#e9def4", 1.6, 4) + M(120, 74, '"teh"  : 1.50,', 15) + M(120, 110, '"milo" : 2.00,', 15) + M(120, 140, '"kaya" : 2.40', 15), 300, 74),
 ("rea", "reading a value", "gives an error if the key is not there", R(14, 194, 150, 30, "#f7c9bd", 1.6, 4) + M(20, 210, 'price["teh"]', 15), 196, 210)])
# ---- a corrected post (invented)
PIC["post_sg"] = ("A post with a correction (an invented example)", R(70, 4, 220, 232, "#fff", 2.6, 10), [
 ("not", "correction notice", "says that the post has a false statement of fact and links to the facts", R(80, 12, 200, 44, "#ffe7bd", 2.2, 5) + T(180, 26, "CORRECTION NOTICE", 13) + T(180, 43, "This post is false. See facts.", 12), 326, 34),
 ("acc", "account", "says who posted it, but a name and a photo can be copied", E(98, 78, 14, 14, "#d9e8f7") + E(98, 74, 5, 5, "#fff", 1.6) + P("M89,87C91,79 105,79 107,87", "#fff", 1.6) + T(174, 78, "SG_News_Today", 13), 40, 78),
 ("cla", "claim", "is a statement of fact, so it can be checked", R(80, 100, 200, 44, "#f6f8fb", 1.8, 5) + T(180, 115, "All swimming pools close", 13) + T(180, 132, "from tomorrow!!!", 13), 326, 122),
 ("pic", "picture", "may be old, from another place or made by AI", R(80, 150, 200, 48, "#d3e7f4", 1.8, 4) + P("M80,186Q100,178 120,186T160,186T200,186T240,186T280,186V198H80Z", "#7fb7de", 1.4) + E(250, 164, 7, 7, "#ffd23f", 1.4), 326, 174),
 ("eng", "engagement", "tells the feed to show the post to more people; it says nothing about truth", P("M94,224C82,214 84,204 94,210C104,204 106,214 94,224Z", "#e06a5a", 1.6) + T(124, 216, "8.2k", 13) + P("M168,220V212H186M180,206L187,212L180,218", "none", 2.4) + T(214, 216, "3.1k", 13), 326, 216)])
# ---- nearest neighbour
def X(m): return 50 + m * 7
def Y(w): return 206 - (w - 10) * 6
pts = lambda ps, f: "".join(E(X(a), Y(b), 7, 7, f, 2) for a, b in ps)
PIC["knn_sg"] = ("Rambutan or longan?", P("M50,20V206H340", "none", 2.8) + "".join(T(X(q), 220, str(q), 12) + P("M%d,206v5" % X(q), "none", 2) for q in (10, 20, 30, 40)) + "".join(T(38, Y(q), str(q), 12) for q in (20, 30, 40)), [
 ("lon", "longans", "are light and small, so their points are at the bottom left", pts(((9, 22), (12, 24), (8, 25), (13, 20)), "#d9b36c"), 118, 168),
 ("ram", "rambutans", "are heavier and wider, so their points are at the top right", pts(((30, 38), (34, 36), (36, 40)), "#e0584a"), 300, 60),
 ("new", "new fruit", "has no label yet", P("M%d,%dl9,9l-9,9l-9,-9Z" % (X(22), Y(31) - 9), "#fff", 2.8), 178, 74),
 ("nea", "nearest neighbour", "gives its label to the new fruit", E(X(28), Y(35), 7, 7, "#e0584a", 2) + E(X(28), Y(35), 13, 13, "none", 2.6, "#2f8f5b"), 262, 30),
 ("dis", "distance", "is √(6² + 4²), the shortest from the new fruit to a known one", P("M%d,%dL%d,%d" % (X(22) + 7, Y(31) - 5, X(28) - 11, Y(35) + 7), "none", 4, "#2f8f5b"), 226, 90),
 ("fea", "feature", "is a property that is measured and used for comparing", T(196, 234, "mass in grams", 13) + "<g transform='rotate(-90 16 112)'>" + T(16, 112, "width in mm", 13) + "</g>", 330, 192)])
