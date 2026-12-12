# -*- coding: utf-8 -*-
"""Word lists for 11+ verbal reasoning (word types).
VALID  - every word we should accept as an English word (used to check that an answer is the only one)
common(n, z) - everyday words of length n for answers (dictionary stems, frequent, child-friendly, British spelling)
"""
import re
import wordfreq
from wordfreq import zipf_frequency

_STEMS, _CAPS = set(), set()
for _l in open("/usr/share/hunspell/en_US.dic", encoding="utf-8", errors="ignore").read().split("\n")[1:]:
    _w = _l.split("/")[0]
    if _w.isalpha() and _w.isascii():
        (_STEMS if _w.islower() else _CAPS).add(_w)
_CAPL = {w.lower() for w in _CAPS}


def zf(w):
    return zipf_frequency(w, "en")


# words a child should not meet in a test (and strings that must not appear in a code or span)
BAD = set("""
sex sexy sexual nude naked porn rape raped kill killed killer murder dead death die died dying gun guns bomb bombs drug drugs
beer booze wine gin rum vodka drunk damn hell crap piss shit fuck cock dick tit tits ass arse bum butt poo pee fart slut whore
bitch bastard nazi gay homo suck sucks hate idiot stupid dumb fat ugly knob nob fag retard bloody god jesus christ devil satan
sin sins bra bras pants thong loo wee boob boobs breast virgin lust kiss kissed lover sperm womb pubic hump dope weed pot
smoke cigar beast slave slaves war wars blood stab shot shoot hang hung suicide abuse crime prison jail cop cops thug
gang gangs gore grave tomb coffin corpse skull ghetto bang bomb torture terror racist hitler mafia vomit puke spit snot
penis anal oral cum tampon condom nipple naughty kinky erotic strip stripper hooker pimp horny moron loser freak weird
""".split())
BADSUB = re.compile(r"(sex|fuk|fuc|fck|cum|tit|dik|dick|cock|kkk|nazi|fag|nig|piss|crap|damn|shit|slut|rape|kill|wtf|gay|twat|cnt|porn|nude|bitch|arse|whore|homo|poo|pee|wee|bum|boob|butt|dumb|hell|suck)")

# dictionary entries that are abbreviations, slang or not everyday words
JUNK = set("""sis cha sri pos kat hmm xvi rec vii lex pts xii quo hoc xxx ugh pew tho app non thru spec mega diva oops ouch heck aqua
papa blog bro bye doc etc iii vol yep via opt lol omg wow hey yum gee duh nah yeah okay hmm gonna wanna gotta ain hon dude kinda
anti tad sub caw coo moo tsk aha ahem eh huh oho ooh shh uhm vet lab gym pal mum pub""".split())

_US = set("""color colors favor favors favorite honor honors humor neighbor neighbors labor flavor flavors behavior harbor rumor
vapor center centers theater theaters meter meters liter liters fiber gray mom moms math program programs jewelry aluminum
tire tires curb plow mold molds pajamas catalog dialog defense offense license traveled traveling canceled canceling
modeling cozy donut analyze paralyze realize organize recognize apologize criticize memorize
truck trucks candy cookie cookies diaper eraser faucet flashlight freeway garbage gasoline mailman pacifier
sidewalk soccer stroller vacation zucchini eggplant cellphone apartment elevator closet""".split())


def american(w):
    return w in _US or (w.endswith("ize") and w not in ("size", "prize", "seize")) or w.endswith("ization") or (w.endswith("or") and zf(w[:-2] + "our") > 2.5)


def bad(w):
    return w in BAD or w in JUNK or bool(re.fullmatch(r"[ivxlc]+", w))


def badspan(s):
    """a made-up letter string (code, span) that spells something rude"""
    return bool(BADSUB.search(s.lower()))


VALID = set(_STEMS)
for _w in wordfreq.top_n_list("en", 80000):
    if _w.isalpha() and _w.isascii() and _w not in _CAPL and zf(_w) >= 2.5:
        VALID.add(_w)


def valid(w):
    return w.lower() in VALID


_CACHE = {}


def common(n, z=3.4):
    """everyday dictionary stems of length n (or a tuple of lengths)"""
    key = (n, z)
    if key not in _CACHE:
        ns = n if isinstance(n, tuple) else (n,)
        out = [w for w in wordfreq.top_n_list("en", 60000)
               if len(w) in ns and w.isalpha() and w.isascii() and w in _STEMS and w not in _CAPL
               and zf(w) >= z and not bad(w) and not american(w)]
        _CACHE[key] = sorted(out)
    return _CACHE[key]
