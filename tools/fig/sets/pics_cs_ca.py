"""Pictures for Computer Studies in Ontario (ICD2O, ICS3U, ICS4U): a thermostat, the metals inside a phone, a wind chill flowchart, an arena database,
a hockey class in Python, and the shared pictures (pics_cs.py, pics_cs_gb.py) with their own words."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, G3, BLU, PIC as BASE
import pics_cs_gb
GB = pics_cs_gb.PIC
PIC = {}
W = {
 "cpureg": {"ram": ("main memory (RAM)", "is outside the CPU and holds the program and its data"), "pc": ("program counter (PC)", "goes up by one so that the next instruction is not forgotten"), "mar": ("memory address register (MAR)", "tells RAM which address is wanted right now"), "mdr": ("memory data register (MDR)", "receives the copy that RAM sends back"), "cu": ("control unit (CU)", "decodes the instruction and directs the other parts"), "alu": ("arithmetic logic unit (ALU)", "adds, subtracts and compares"), "acc": ("accumulator (ACC)", "catches the answer that the ALU has just worked out")},
 "storage": {"ssd": ("solid-state drive", "is the usual choice in a laptop: quick, silent and shockproof"), "hdd": ("hard disk drive", "gives the most terabytes for the money, on spinning disks"), "usb": ("USB flash drive", "carries a project from school to home without the internet"), "dvd": ("optical disc", "is read by a laser and is rarely used today"), "clo": ("cloud storage", "keeps a copy in a data centre, so a stolen laptop does not mean a lost essay")},
 "ide": {"run": ("run button", "hands your code to the interpreter"), "num": ("line numbers", "match the number in an error message"), "ed": ("editor", "colours the keywords while you type"), "err": ("error marker", "warns you before you even run the program"), "out": ("console", "shows what print() displays and lets the user type input")},
 "layers": {"app": ("application layer", "is where HTTPS, SMTP and other programs prepare the message"), "tra": ("transport layer", "cuts the message into numbered pieces and asks for missing ones again"), "int": ("internet layer", "puts on the IP addresses and picks the next hop"), "lnk": ("link layer", "turns the bits into light, voltage or radio waves")},
 "inside": {"mbo": ("motherboard", "is the circuit board that everything plugs into"), "cpu": ("CPU", "runs the instructions, billions of them each second"), "ram": ("RAM", "holds what is open now and forgets it without power"), "gpu": ("graphics card", "works out thousands of pixels at the same time"), "ssd": ("SSD", "remembers your files when the plug is pulled"), "psu": ("power supply", "turns 120 V from the wall into the low voltages inside")},
 "func": {"nam": ("function name", "is what you write to call it"), "par": ("parameters", "are empty names that wait for values"), "bod": ("body", "is the indented part that runs at every call"), "ret": ("return statement", "sends one value back and ends the function"), "cal": ("function call", "is the line that sets the function to work"), "arg": ("arguments", "are the real values passed in")},
}
for k, w in W.items():
    t, b, p = BASE[k]; assert {x[0] for x in p} == set(w), k
    PIC[k + "_ca"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
def again(name, words, sub=()):
    t, b, p = GB[name]; assert {x[0] for x in p} == set(words), name
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_ca"] = (t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("flow", {"ter": ("start or stop", "is the rounded shape at either end"), "io": ("input or output", "is where data comes in or a message goes out"), "pro": ("process", "is a step that calculates or changes something"), "dec": ("decision", "asks a yes or no question"), "sub": ("flow line", "is the arrow that carries you on to the next step")},
      [("INPUT age", "INPUT chill"), ("years = 18 − age", "d = −28 − chill"), ("years &gt; 0?", "d &gt; 0?")])
again("schoolnet", {"wan": ("internet connection", "joins the school to the board office and the world"), "rou": ("router", "passes packets between the school’s network and the internet"), "srv": ("server", "holds the accounts and the shared drive"), "sw": ("switch", "sends each frame out of the one port that needs it"), "wap": ("wireless access point", "connects Chromebooks by radio"), "nic": ("network card", "gives a computer its MAC address"), "pc": ("client", "asks the server for a file and waits for the answer")})
again("topo", {"star": ("star topology", "gives every device its own cable to the middle"), "sw": ("switch", "is the one box whose failure stops the whole star"), "mesh": ("mesh topology", "has spare routes when a link goes down")})
# ---- a smart thermostat
PIC["thermo_ca"] = ("A smart thermostat in January", R(0, 214, 360, 26, "#e2c79a", 0), [
 ("sen", "temperature sensor", "is an input: it measures the room", E(52, 74, 15, 15, "#e5523a", 2.4) + R(45, 20, 14, 46, "#fff", 2.4, 7) + R(49, 36, 6, 34, "#e5523a", 0) + HIT(52, 50, 24, 44), 52, 102),
 ("mot", "motion sensor", "is an input: it notices when nobody is home", R(28, 138, 48, 38, "#eef2f4", 2.4, 8) + E(52, 157, 11, 11, "#8b98a0", 2) + P("M84,146Q92,157 84,168M94,138Q108,157 94,176", "none", 2.4, BLU), 62, 194),
 ("cpu", "microcontroller", "compares the reading with the setting and decides", R(134, 100, 92, 60, "#4f9a6d", 2.6, 6) + R(160, 114, 40, 32, "#2b2b33", 1.6, 3) + "".join(P("M%d,114V106M%d,146V154" % (x, x), "none", 2, "#dfe4e2") for x in (166, 175, 184, 193)), 180, 174),
 ("scr", "touch screen", "is both: you tap it, and it shows 20 °C", E(180, 48, 38, 38, "#3b4650", 2.6) + E(180, 48, 29, 29, SC, 1.6) + T(180, 50, "20 °C", 16), 240, 24),
 ("wif", "Wi-Fi radio", "gets the weather and lets you change the setting from the bus", P("M250,132v-10M242,118a11,11 0 0 1 16,0M235,110a21,21 0 0 1 30,0", "none", 3, BLU) + R(242, 132, 16, 12, "#4a555e", 2, 2) + HIT(250, 122, 22, 24), 252, 160),
 ("fur", "furnace", "is an output: the program switches it on or off", R(286, 78, 62, 124, "#c4ccd0", 2.6, 5) + R(298, 92, 38, 14, "#8b98a0", 1.6, 2) + P("M317,186C296,184 300,160 312,150C312,160 318,160 317,142C336,156 338,184 317,186Z", "#ff9f3a", 2.2) + P("M286,186H226V160", "none", 3, "#6b7a84"), 317, 66)])
# ---- metals in a phone
PIC["phone_ca"] = ("What a phone is made of", "", [
 ("cas", "aluminum case", "takes far less energy to make from recycled cans than from ore", R(28, 16, 96, 208, "#c4ccd0", 2.8, 16) + HIT(34, 120, 10, 90), 142, 24),
 ("gla", "screen", "is glass with a layer of indium tin oxide that feels your finger", R(40, 32, 72, 60, SC, 2.2, 5) + P("M52,78L74,46M64,80L88,46", "none", 3, "#fff"), 150, 62),
 ("chi", "processor", "is silicon, with thin lines of copper", R(44, 104, 34, 30, "#2b2b33", 2, 3) + "".join(P("M%d,100v4M%d,134v4" % (x, x), "none", 2) for x in (50, 58, 66, 74)), 20, 104),
 ("con", "gold contacts", "do not rust, so a little gold is worth recovering", R(86, 104, 26, 30, "#4f9a6d", 2, 3) + "".join(R(90 + i * 7, 108, 4, 22, "#ffd23f", 0.8) for i in range(3)), 146, 118),
 ("bat", "battery", "needs lithium and often cobalt and nickel", R(42, 146, 68, 62, "#8fc3e8", 2.4, 5) + R(64, 140, 24, 7, "#59656e", 1.8, 2) + T(76, 178, "Li", 22), 146, 178),
 ("min", "mine", "is where most of the harm is done, before the phone is ever switched on", P("M196,210L240,120H258L302,210Z", "#c98a5a", 2.6) + P("M249,120V86M236,86H262M240,98L258,110M258,98L240,110", "none", 3.6) + P("M238,210V184A11,11 0 0 1 260,184V210Z", "#3b2a1c", 2), 250, 224),
 ("dep", "e-waste depot", "takes old phones so the metals can be used again", R(284, 46, 66, 62, "#6fae7c", 2.6, 4) + P("M278,46L317,20L356,46Z", "#4f9a6d", 2.6) + P("M305,84a13,13 0 1 1 8,8M305,84l-6,-5M305,84l7,-4", "none", 3.2, "#fff"), 317, 122)])
# ---- a database table
def cell(x, y, w, t, f="#fff"): return R(x, y, w, 28, f, 1.6) + T(x + w / 2, y + 15, t, 14)
rows = [(1, "Thorold", "2"), (2, "Kenora", "1"), (3, "Kenora", "3"), (4, "Orillia", "2")]
PIC["table_ca"] = ("One table of a database", "".join(cell(120, 72 + i * 28, 110, r[1]) + cell(230, 72 + i * 28, 80, r[2]) for i, r in enumerate(rows) if i != 1) + cell(60, 72, 60, "1", "#ffe7bd") + cell(60, 156, 60, "4", "#ffe7bd"), [
 ("tab", "table name", "comes after FROM in the query", R(60, 8, 250, 28, "#e9def4", 2, 4) + T(185, 23, "arenas", 16), 336, 22),
 ("fie", "field", "is one column; its name comes after SELECT", cell(120, 42, 110, "town", "#bfe6cb") + cell(230, 42, 80, "rinks", "#bfe6cb") + cell(60, 42, 60, "id", "#bfe6cb"), 336, 56),
 ("rec", "record", "is one row: everything about one arena", cell(60, 100, 60, "2", "#d9e8f7") + cell(120, 100, 110, "Kenora", "#d9e8f7") + cell(230, 100, 80, "1", "#d9e8f7") + R(58, 98, 254, 32, "none", 3.4, 3), 336, 114),
 ("key", "primary key", "never repeats, so the two arenas in one town stay apart", cell(60, 128, 60, "3", "#ffd23f"), 34, 142)])
PIC["oop_ca"] = ("A class in Python", R(4, 4, 352, 232, "#f6f8fb", 2, 8), [
 ("cls", "class header", "names the new type and, in brackets, its parent", R(12, 12, 336, 26, "#ffd89a", 1.6, 4) + M(16, 26, "class Goalie(Player):", 14), 306, 26),
 ("con", "constructor", "is called by itself whenever an object is created", R(28, 46, 320, 26, "#d9e8f7", 1.6, 4) + M(34, 60, "def __init__(self, name):", 14), 306, 60),
 ("att", "attribute", "is data that belongs to this one object", R(48, 78, 300, 26, "#bfe6cb", 1.6, 4) + M(54, 92, "self.saves = 0", 14), 284, 92),
 ("met", "method", "is a function inside the class", R(28, 114, 320, 48, "#e9def4", 1.6, 4) + M(34, 128, "def stop(self):", 14) + M(54, 148, "self.saves += 1", 14), 306, 138),
 ("obj", "object", "is one goalie in memory with her own count", R(12, 180, 336, 44, "#f7c9bd", 1.6, 4) + M(16, 194, 'g = Goalie("Noor")', 14) + M(16, 212, "g.stop()", 14), 306, 202)])
