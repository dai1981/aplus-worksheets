"""Pictures for computing in Ireland (Junior Cycle Coding, Leaving Certificate Computer Science): a bus stop with live times, a weather buoy, the cables that land
on the coast, a data centre, a web address, a table of lighthouses, a class in Python, a linked list, a flowchart; the shared pictures with their own words."""
import json, os
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, BLU, PIC as BASE
import pics_cs_gb
GB, PIC = pics_cs_gb.PIC, {}
W = {
 "storage": {"ssd": ("SSD", "traps charge in flash memory; nothing inside it moves"), "hdd": ("hard disk", "magnetises tiny spots on a disk that turns 90 times or more a second"), "usb": ("USB key", "is flash memory that fits in a pocket"), "dvd": ("disc", "has pits and flat parts that a laser reads"), "clo": ("cloud", "is a disk in a data centre, reached over the internet")},
 "ide": {"run": ("run button", "hands your code to the interpreter"), "num": ("line numbers", "are what an error message refers to"), "ed": ("editor", "colours keywords and indents for you"), "err": ("error marker", "warns you before you even press run"), "out": ("console", "shows what the program prints")},
 "func": {"nam": ("name", "is what you write to use it, best chosen as a verb"), "par": ("parameters", "wait for values from outside"), "bod": ("body", "sits further in than the def line and does the job"), "ret": ("return", "sends one result back and leaves the function"), "cal": ("call", "is the moment when the body is carried out"), "arg": ("arguments", "are the values put in the brackets this time")},
 "cpureg": {"ram": ("main memory", "stores the program and its data in numbered cells"), "pc": ("program counter (PC)", "has the address of the instruction that comes next"), "mar": ("address register (MAR)", "has the address that is being looked up right now"), "mdr": ("data register (MDR)", "has whatever has just come from memory or is on its way there"), "cu": ("control unit (CU)", "decodes the instruction and tells the other parts what to do"), "alu": ("ALU", "adds, subtracts and compares"), "acc": ("accumulator (ACC)", "keeps the result of the last calculation")},
 "layers": {"app": ("application", "has the protocols that programs speak: HTTP for pages, SMTP for mail, VoIP for calls"), "tra": ("transport", "cuts the data up, numbers the pieces and checks that all arrive: TCP"), "int": ("internet", "puts an address on each packet and picks a route: IP"), "lnk": ("link", "turns the bits into light, radio or electricity")},
 "packet": {"src": ("source address", "tells the other side where to send its answer"), "dst": ("destination address", "is what each router on the way looks at"), "num": ("sequence number", "says which piece of the message this is"), "dat": ("payload", "is a slice of your message itself"), "chk": ("checksum", "lets the receiver notice a damaged packet")},
 "webpage": {"h1": ("&lt;h1&gt;", "marks the main heading"), "p": ("&lt;p&gt;", "marks a paragraph"), "img": ("&lt;img&gt;", "names a picture file and has no closing tag"), "ul": ("&lt;ul&gt;", "wraps a list with bullets"), "a": ("&lt;a&gt;", "turns words into a link")},
 "phish": {"sen": ("sender’s address", "does not end in the company’s real domain"), "hey": ("“Dear customer”", "shows that they do not know who you are"), "urg": ("deadline", "is there to make you panic"), "lin": ("link", "looks right but opens a copy of the site"), "ask": ("request for a PIN", "is something a real bank never makes"), "att": ("attachment", "may install a program when you open it")},
 "browser": {"tab": ("tab", "holds a page of its own"), "back": ("back button", "goes one step back in your history"), "url": ("address bar", "shows which site you are really on"), "lock": ("padlock", "tells you that nobody can read the traffic on the way"), "link": ("link", "sends a request for another page"), "img": ("picture", "needs a request of its own to the server"), "scr": ("scroll bar", "works on the client, without asking the server")},
}
for k, w in W.items():
    t, b, p = BASE[k]; assert {x[0] for x in p} == set(w), (k, {x[0] for x in p} ^ set(w))
    PIC[k + "_ie"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
def again(name, words, sub=()):
    t, b, p = GB[name]; assert {x[0] for x in p} == set(words), name
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_ie"] = (t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("flow", {"ter": ("start or end", "is drawn with round ends"), "io": ("input or output", "is a slanted box: the program meets the outside world here"), "pro": ("process", "is a rectangle: something is calculated"), "dec": ("decision", "is a diamond with a question and two arrows out"), "sub": ("flow line", "shows where to go next")},
      [("INPUT age", "INPUT sold"), ("years = 18 − age", "left = 53 − sold"), ("years &gt; 0?", "left &gt; 0?")])
again("schoolnet", {"wan": ("internet connection", "is the fibre that comes in from the road"), "rou": ("router", "decides what stays in the building and what goes out"), "srv": ("server", "answers the requests of all the clients"), "sw": ("switch", "reads the MAC address and uses the right socket"), "wap": ("access point", "swaps cable for radio"), "nic": ("network card", "carries a MAC address given by the factory"), "pc": ("client", "starts the conversation with a request")})
again("topo", {"star": ("star", "has one cable to each device, all from the middle"), "sw": ("switch", "is the one part that everybody depends on"), "mesh": ("mesh", "offers a detour if a link is cut")})
def seg(x, w, t, c, z=13): return R(x, 96, w, 44, c, 2.2, 6) + M(x + w / 2, 119, t, z, K, "middle")
PIC["url_ie"] = ("The parts of a web address", M(180, 46, "https://www.cumann.example.ie/fixtures?month=5", 12, "#1a3f63", "middle"), [
 ("pro", "protocol", "says how the two computers talk, here with encryption", seg(4, 70, "https://", "#ffd89a"), 39, 158),
 ("dom", "domain name", "is looked up in the DNS; one registry looks after every name in .ie", seg(78, 132, "…example.ie", "#bfe6cb"), 144, 158),
 ("pat", "path", "says which page on that server", seg(214, 74, "/fixtures", "#d9e8f7", 12), 251, 158),
 ("que", "query", "gives the server a detail to work with, here the month", seg(292, 66, "month=5", "#e9def4", 12), 324, 158)])
SKY, ROAD = R(0, 0, 360, 200, "#eaf3f9", 0), R(0, 196, 360, 44, "#b9bec4", 0)
# ---- live times at the bus stop
PIC["stop_ie"] = ("How the sign at the bus stop knows", SKY + ROAD + P("M0,222H40M70,222H110M140,222H180M210,222H250M280,222H320", "none", 3, "#fff"), [
 ("gps", "GPS receiver on the bus", "is an input: it works out where the bus is from the signals of satellites", E(46, 116, 12, 7, "#fff", 2.2) + P("M46,109V102M30,92a18,18 0 0 1 32,0", "none", 2.6, BLU), 46, 78),
 ("bus", "computer on the bus", "is an embedded system: it sends the position every few seconds", R(8, 122, 128, 66, "#f3c53c", 2.8, 9) + R(16, 132, 30, 24, SC, 1.8, 3) + R(52, 132, 30, 24, SC, 1.8, 3) + R(88, 132, 40, 24, "#2b3038", 1.8, 3) + T(108, 145, "46", 14, "#ffb52e") + E(36, 190, 13, 13, "#3b4650", 2.4) + E(108, 190, 13, 13, "#3b4650", 2.4), 72, 172),
 ("net", "mobile network", "carries the messages by radio", P("M176,122L188,58L200,122M180,102H196M184,82H192", "none", 3) + P("M172,54a18,18 0 0 0 0,18M204,54a18,18 0 0 1 0,18", "none", 3, BLU) + HIT(188, 90, 18, 40), 188, 38),
 ("srv", "server", "compares the position with the timetable and predicts the arrival", R(222, 24, 50, 74, "#59656e", 2.4, 4) + "".join(P("M230,%dH264" % y, "none", 3, "#8cd49a") for y in (38, 54, 70, 86)), 247, 114),
 ("sig", "sign at the stop", "is an output: it shows the minutes and changes them all the time", R(286, 92, 70, 42, "#2b3038", 2.6, 4) + T(321, 106, "46  3 min", 13, "#ffb52e") + T(321, 122, "7  11 min", 13, "#ffb52e") + P("M321,134V196", "none", 5, "#59656e"), 321, 80),
 ("pho", "app", "asks the same server, so it shows the same minutes", R(226, 142, 34, 52, "#2b3038", 2.4, 6) + R(230, 149, 26, 38, SC, 1.2, 2) + T(243, 168, "3′", 15), 278, 170)])
# ---- weather buoy
SEA = R(0, 126, 360, 114, "#6fa9cf", 0) + P("M0,126q15,-10 30,0t30,0t30,0t30,0t30,0t30,0t30,0t30,0t30,0t30,0t30,0t30,0", "#6fa9cf", 2.4, "#2f6c96")
PIC["buoy_ie"] = ("A weather buoy off the west coast", R(0, 0, 360, 130, "#dbe8f0", 0) + SEA, [
 ("sat", "satellite", "takes the numbers from the buoy and passes them to land", R(28, 26, 26, 14, "#3f6fa8", 2, 1) + R(58, 22, 18, 22, "#ffd23f", 2, 3) + R(80, 26, 26, 14, "#3f6fa8", 2, 1), 67, 60),
 ("ane", "anemometer", "is an input: its cups turn faster when the wind gets up", P("M160,100V30M146,30H174", "none", 3) + E(144, 30, 6, 6, "#e5523a", 1.8) + E(176, 30, 6, 6, "#e5523a", 1.8), 204, 28),
 ("sol", "solar panel", "charges the battery, so nobody has to come out in a boat", P("M128,72L152,58L160,84L136,98Z", "#3f6fa8", 2.4) + P("M140,65L148,91", "none", 1.6, "#cfe0f2"), 100, 88),
 ("ant", "aerial", "is an output: it sends a short message every hour", P("M190,100V44", "none", 3.4) + E(190, 42, 4, 4, "#e5523a", 1.4) + P("M202,34a14,14 0 0 1 0,16M211,28a22,22 0 0 1 0,28", "none", 2.8, BLU), 236, 50),
 ("con", "microcontroller", "reads each sensor, takes an average and packs up the numbers", R(140, 100, 60, 28, "#4f9a6d", 2.4, 4) + "".join(R(148 + i * 12, 108, 7, 12, "#2b3038", 0, 1) for i in range(4)), 236, 104),
 ("hul", "wave sensor in the hull", "is an input: it feels how far the buoy rises and falls", P("M122,130H218L204,168H136Z", "#f3b23c", 2.8) + R(156, 136, 28, 20, "#fff", 2, 3) + P("M160,146q4,-7 8,0t8,0", "none", 2.2, "#c8452f"), 170, 184),
 ("lnd", "forecasters on land", "mix the numbers from many buoys into a model of the weather", P("M274,240C280,196 312,166 360,158V240Z", "#7fb069", 2.4) + R(306, 176, 40, 30, "#fff", 2.2) + P("M300,178L326,158L352,178Z", "#8b5a44", 2.2) + R(320, 188, 12, 18, "#3f6fa8", 1.6), 318, 222)])
# ---- cables that land in Ireland
_w = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "map_data", "world.json"), encoding="utf-8"))
X = lambda lon, lat: (150 + (lon + 8) * 34, 118 - (lat - 53.4) * 56)
def land(name, f, box=None):
    o = ""
    for ring in _w[name]:
        q = [X(*c) for c in ring]
        if max(x for x, y in q) < 0 or min(x for x, y in q) > 362 or max(y for x, y in q) < 0 or min(y for x, y in q) > 242: continue
        q = [(max(-6, min(366, x)), max(-6, min(246, y))) for x, y in q]
        o += P("M" + "L".join("%.0f,%.0f" % c for c in q) + "Z", f, 1.6)
    return o
def cable(d, x, y): return P(d, "none", 4, "#c8452f") + E(x, y, 6, 6, "#fff", 2.6)
mayo, gal, cork, dub, val = X(-9.2, 54.25), X(-9.0, 53.25), X(-8.7, 51.65), X(-6.1, 53.5), X(-10.2, 51.95)
PIC["cable_ie"] = ("Cables that land in Ireland", R(2, 2, 356, 236, "#d3e7f4", 2, 8) + land("United Kingdom", "#d5d2c4") + land("Ireland", "#9fcb8b"), [
 ("may", "Mayo", "has cables from America on its beaches", cable("M%.0f,%.0fC70,40 40,46 4,52" % mayo, *mayo), 60, 26),
 ("gal", "Galway", "has a cable that runs north to Iceland", cable("M%.0f,%.0fC60,120 34,80 26,4" % gal, *gal), 66, 142),
 ("cor", "Cork", "has cables from Canada and the south", cable("M%.0f,%.0fC110,232 50,222 4,206" % cork, *cork), 170, 228),
 ("dub", "Dublin", "has short cables to Britain and most of the data centres", cable("M%.0f,%.0fC240,110 270,112 292,122" % dub, *dub), 262, 92),
 ("val", "Valentia Island", "was the end of the first cable across the Atlantic, for the telegraph in 1858", E(val[0], val[1], 7, 7, "#ffd23f", 2.6), 40, 184)])
# ---- data centre
PIC["dc_ie"] = ("What a data centre needs", R(0, 0, 360, 200, "#eaf3f9", 0) + R(0, 190, 360, 50, "#9cc97f", 0), [
 ("rac", "racks of servers", "store photos, films and mail and answer requests day and night", R(112, 92, 136, 100, "#d6dbdf", 2.8, 4) + "".join(R(122 + i * 32, 104, 24, 78, "#3b4650", 1.8, 2) + "".join(P("M%d,%dh16" % (126 + i * 32, y), "none", 2.6, "#8cd49a") for y in range(114, 180, 13)) for i in range(4)), 180, 206),
 ("coo", "cooling", "carries away the heat; cool Irish air helps with it", "".join(R(x, 62, 40, 28, "#fff", 2.4, 3) + E(x + 20, 76, 10, 10, "#cfe6f8", 2) + P("M%d,68V84M%d,76H%d" % (x + 20, x + 12, x + 28), "none", 2) for x in (126, 190)), 180, 46),
 ("ele", "electricity", "is used in huge amounts: more than one fifth of all the metered electricity in the country goes to data centres", P("M40,190L56,70L72,190M46,146H66M50,112H62M34,84H78", "none", 3.4) + P("M78,84C100,96 104,104 112,108", "none", 2.6), 56, 54),
 ("gen", "backup generators", "take over if the grid fails", R(270, 146, 56, 44, "#e5a13c", 2.6, 4) + P("M302,150L290,170H300L294,186L312,164H302L308,150Z", "#fff", 1.8), 298, 132),
 ("fib", "fibre", "links it to the rest of the internet with light", P("M248,120C300,112 316,92 356,96", "none", 5, "#c8452f") + P("M248,126C300,118 318,100 356,104", "none", 3, "#5b9bd5"), 322, 80)])
# ---- a database table
def cell(x, y, w, t, f="#fff"): return R(x, y, w, 28, f, 1.6) + T(x + w / 2, y + 15, t, 14)
rows = [("1", "Hook", "46"), ("2", "Fastnet", "49"), ("3", "Fanad", "39"), ("4", "Loop Head", "84")]
PIC["table_ie"] = ("One table of a database", "".join(cell(100, 72 + i * 28, 130, r[1]) + cell(230, 72 + i * 28, 80, r[2]) for i, r in enumerate(rows) if i != 1) + cell(50, 72, 50, "1", "#ffe7bd") + cell(50, 156, 50, "4", "#ffe7bd"), [
 ("tab", "table name", "is written after FROM", R(50, 8, 260, 28, "#e9def4", 2, 4) + T(180, 23, "lighthouses", 16), 336, 22),
 ("fie", "field", "is a column: the same fact about every lighthouse", cell(100, 42, 130, "name", "#bfe6cb") + cell(230, 42, 80, "light_m", "#bfe6cb") + cell(50, 42, 50, "id", "#bfe6cb"), 336, 56),
 ("rec", "record", "is a row: every fact about one lighthouse", cell(50, 100, 50, "2", "#d9e8f7") + cell(100, 100, 130, "Fastnet", "#d9e8f7") + cell(230, 100, 80, "49", "#d9e8f7") + R(48, 98, 264, 32, "none", 3.4, 3), 336, 114),
 ("key", "primary key", "is never the same twice, so it points to one record only", cell(50, 128, 50, "3", "#ffd23f"), 26, 142)])
PIC["oop_ie"] = ("A class in Python", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("cls", "class", "is the plan; Boat in the brackets is the parent it inherits from", R(12, 12, 336, 26, "#ffd89a", 1.6, 4) + M(16, 26, "class Ferry(Boat):", 14), 300, 26),
 ("con", "constructor", "is run once each time an object is made", R(28, 46, 320, 26, "#d9e8f7", 1.6, 4) + M(34, 60, "def __init__(self, seats):", 14), 306, 60),
 ("att", "attribute", "belongs to the object and is kept after the method has ended", R(48, 78, 300, 26, "#bfe6cb", 1.6, 4) + M(54, 92, "self.seats = seats", 14), 290, 92),
 ("met", "method", "is a function inside the class: something every ferry can do", R(28, 114, 320, 48, "#e9def4", 1.6, 4) + M(34, 128, "def board(self, n):", 14) + M(54, 148, "self.seats -= n", 14), 306, 138),
 ("obj", "object", "is one real ferry with its own values", R(12, 180, 336, 44, "#f7c9bd", 1.6, 4) + M(16, 194, "inis_oirr = Ferry(180)", 14) + M(16, 212, "inis_oirr.board(12)", 14), 306, 202)])
def node(x, t, f="#fff"): return R(x, 92, 58, 40, f, 2.4, 4) + T(x + 29, 113, t, 14)
def ptr(x, f="#ffe7bd"): return R(x + 58, 92, 22, 40, f, 2.4, 3) + E(x + 69, 112, 4, 4, K, 0)
PIC["llist_ie"] = ("A linked list of stations", "".join(P("M%d,112H%d M%d,105L%d,112L%d,119" % (x + 69, x + 112, x + 104, x + 112, x + 104), "none", 2.8) for x in (128,)), [
 ("hea", "head", "holds the place of the first node; lose it and the whole list is lost", R(6, 40, 62, 28, "#e9def4", 2.2, 4) + T(37, 55, "head", 15) + P("M37,68V90M30,82L37,90L44,82", "none", 2.8), 96, 54),
 ("dat", "data", "is the value that the node is there to store", node(8, "Cork", "#bfe6cb"), 37, 150),
 ("ptr", "pointer", "holds the place of the next node, wherever it is in memory", ptr(8) + P("M77,112H124M116,105L124,112L116,119", "none", 2.8), 92, 86),
 ("nod", "node", "is the data and the pointer together", node(128, "Mallow") + ptr(128), 168, 150),
 ("nul", "null pointer", "marks the end: nothing comes after it", node(242, "Tralee") + R(300, 92, 34, 40, "#f7c9bd", 2.4, 3) + P("M306,126L328,98", "none", 2.6), 318, 150)])
