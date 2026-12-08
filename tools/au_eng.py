# -*- coding: utf-8 -*-
"""
AU English (Australian Curriculum v9.0, English F-10) - country `au`, subject `english`.
Each unit is built from the matching UK English unit one year up (AU Foundation <- UK Year 1, AU Year N <- UK Year N+1),
run with a new seed, then given Australian wording (quotation marks, Standard Australian English, students, $ and c),
the AU year in every "Year N", and the v9 strand (Language, Literature or Literacy).
Runner:  python3 au_eng.py year-5 [slug|number ...]    seed: 630000 + 1000 x AU year + sort
"""
import re
import sys
from sci_common import Unit
from ws_common import write_unit
import uk_eng

UPDATED = "2026-12-08"
STD_URL = "https://v9.australiancurriculum.edu.au/f-10-curriculum/learning-areas/english"
GRADES = ["foundation"] + ["year-%d" % i for i in range(1, 11)]
AUN = {g: i for i, g in enumerate(GRADES)}
DROP = {"year-3-spelling-words", "year-3-and-4-word-list", "statutory-spelling-words", "assessment-objectives"}
RENAME = {"inverted-commas": "quotation-marks", "spelling-for-gcse": "commonly-misspelt-words", "standard-english": "standard-australian-english",
          "standard-english-verb-forms": "standard-australian-english-verb-forms"}
STRAND = {"G": "Language", "P": "Language", "V": "Language", "S": "Literacy", "R": "Literature", "W": "Literacy", "L": "Literacy"}
SUB = {"G": "Language for expressing and developing ideas", "P": "Language for expressing and developing ideas", "V": "Language for expressing and developing ideas",
       "S": "Phonic and word knowledge", "R": "Examining literature", "W": "Creating texts", "L": "Interacting with others"}
WORDS = [("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"), ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"),
         ("Standard English", "Standard Australian English"), ("SPaG questions", "grammar questions"), ("SPaG", "grammar, punctuation and spelling"),
         ("GCSE English Language worksheets", "English worksheets"), ("GCSE English Language", "English"), ("pupils", "students"), ("Pupils", "Students"),
         ("pupil", "student"), ("lorry", "truck"), ("lorries", "trucks"), ("pavement", "footpath"), ("trainers", "runners"), ("primary school", "primary school"),
         ("Spelling for GCSE", "Commonly Misspelt Words"), ("GCSE spelling", "Commonly misspelt words"), ("for GCSE", "for senior school")]
PH = [("Yes. The national curriculum calls them inverted commas.", "Yes. Australian books usually call them quotation marks."),
      ("In the national curriculum,", "In grammar,"), ("Yes. The Year 5–6 statutory spelling list words and homophones often appear in the KS2 spelling test.", "Yes. Homophones and tricky words often appear in spelling tests."),
      ("Yes. The National Curriculum calls them inverted commas.", "Yes. Australian books usually call them quotation marks."), ("This word is on the Year 5–6 statutory spelling list.", "This is a commonly misspelt word."), ("plus tricky words from the statutory list", "plus other tricky words"),
      ("In the KS2 test, yes: put a comma after a fronted adverbial.", "In formal writing, yes: put a comma after a fronted adverbial."),
      ("Are silent letters in the KS2 spelling test?", "Are words with silent letters often tested?"), ("In KS2, no.", "In primary school, usually no."),
      ("Are these questions like the SATs?", "Are these questions like NAPLAN?"), ("The KS2 SPaG test", "The NAPLAN language conventions test"),
      ("The KS2 grammar, punctuation and spelling test", "The NAPLAN language conventions test"), ("How do I spot the passive in the SATs?", "How do I spot the passive in a test?"),
      ("formal writing and the KS2 test expect", "formal writing and tests expect"), ("The KS2 test calls this an omitted relative pronoun.", "This is called an omitted relative pronoun."),
      ("The National Curriculum uses the word progressive.", "Grammar books use the word progressive."), ("The National Curriculum calls them quotation marks.", "Most Australian books call them quotation marks."),
      ("Both are used in British books.", "Both are used in Australian books."), ("the National Curriculum spelling list uses co-ordinate, with a hyphen between the two o’s", "some dictionaries use co-ordinate, with a hyphen between the two o’s"),
      ("Are these words in the SATs?", "Do these words come up in tests?"), ("The KS2 spelling test often includes", "Spelling tests often include"),
      ("100 KS3 English questions", "100 English questions"), ("100 KS3 grammar questions", "100 grammar questions"), ("100 KS3 questions", "100 questions"),
      ("Accurate spelling earns AO6 marks", "Accurate spelling makes writing clear"), ("Spelling is part of AO6, which covers vocabulary, sentence structure, spelling and punctuation.", "Spelling, punctuation and vocabulary are all assessed in extended writing."),
      ("Why does GCSE include 19th-century texts?", "Why read 19th-century texts?"), ("The exam includes texts from the 19th, 20th and 21st centuries.", "Older texts show how English has changed and are studied in secondary English."),
      ("Why does attitude matter for AO3?", "Why does attitude matter when comparing texts?"), ("Comparing questions ask you to compare writers’ viewpoints", "Comparison tasks ask you to compare writers’ viewpoints"),
      ("Yes. AO3 asks how the writers convey their ideas, not only what they think.", "Yes. Compare how the writers convey their ideas, not only what they think."),
      ("these are easy AO6 marks", "these are easy marks"), ("What is the GCSE Spoken Language endorsement?", "How is spoken language assessed?"),
      ("A separate assessment in which you give a presentation, respond to questions and use Standard English.", "Usually through a presentation or discussion in which you respond to questions and use Standard English."),
      ("In most GCSE writing, ‘the data has’ is accepted.", "In most school writing, ‘the data has’ is accepted."), ("Retelling the story in an AO2 question instead of analysing methods.", "Retelling the story instead of analysing methods."),
      ("Free Year 10 GCSE English Language worksheets", "Free Year 10 English worksheets"), ("Free Year 11 GCSE English Language worksheets", "Free Year 11 English worksheets"),
      ("Mount Snowdon is 1,085 metres high.", "Mount Kosciuszko is 2,228 metres high."), ("highest mountain in Wales", "highest mountain in Australia"), ("Snowdon", "Mount Kosciuszko"),
      ("starts in Wales", "starts in the Snowy Mountains"), ("The Severn", "The Murray"), ("longest river in Britain", "longest river in Australia"),
      ("the longest river in England", "the longest river in Australia"), ("flows through London", "flows through three states"), ("The Thames", "The Murray"), ("Thames", "Murray"),
      ("Ben Nevis", "Mount Kosciuszko"), ("highest mountain in Britain", "highest mountain in Australia"), ("is in Scotland", "is in the Snowy Mountains"),
      ("capital of Scotland", "capital of Australia"), ("has a famous castle", "has a famous lake"), ("famous for its walls", "famous for its harbour"),
      ("famous for its cathedral", "famous for its gold"), ("famous for its castle", "famous for its lake"), ("Bath, Somerset", "Albany, Western Australia"),
      ("York, Yorkshire", "Hobart, Tasmania"), ("Truro, Cornwall", "Cairns, Queensland"), ("The Shard", "Q1"), ("is in London", "is on the Gold Coast"),
      ("destitute of London", "destitute of the city"), ("The Romans in Britain", "Ancient Rome"), ("The Romans invaded Britain nearly two thousand years ago.", "The Romans ruled a huge empire nearly two thousand years ago."),
      ("Wolves once lived in Britain.", "Thylacines once lived on mainland Australia."), ("Snakes can seem frightening.", "Spiders can seem frightening."),
      ("most snakes in Britain are harmless", "most garden spiders are harmless"), ("France or Wales", "France or Japan"), ("British spelling", "Australian spelling"),
      ("British English", "Australian English"), ("twenty quid", "twenty bucks"), ("Manchester", "Brisbane"), ("a farm in Devon", "a farm in Victoria"), ("Stonehenge", "Uluru"), ("over four thousand years old", "over five hundred million years old"), ("in Wiltshire", "in the Northern Territory"), ("Hedgehogs eat beetles, worms and slugs.", "Echidnas eat ants, termites and beetle larvae."),
      ("Gardeners like them because they eat pests.", "They catch them with long, sticky tongues."), ("They make nests out of dry leaves.", "They shelter in hollow logs and burrows."),
      ("Some sleep under sheds or log piles.", "Some rest under bushes or piles of rocks."), ("Hedgehogs eat beetles.", "Echidnas eat ants."), ("Hedgehogs live in gardens, hedges and parks", "Echidnas live in forests, woodlands and dry scrub"),
      ("In winter, hedgehogs hibernate", "In cold places, echidnas hibernate in winter"), ("When a hedgehog is scared, it rolls into a ball", "When an echidna is scared, it curls into a ball"),
      ("a hedgehog", "an echidna"), ("A hedgehog", "An echidna"), ("hedgehogs", "echidnas"), ("Hedgehogs", "Echidnas"), ("hedgehog", "echidna"), ("Hedgehog", "Echidna"),
      ("a badger", "a wombat"), ("it snowed in June", "it snowed in Melbourne"), ("Scotland", "the Snowy Mountains"), ("Wales", "Tasmania"), ("Cornwall", "Tasmania"),
      ("England", "Australia"), ("Britain", "Australia"), ("Ireland", "New Zealand"), ("Edinburgh", "Canberra"), ("London", "Sydney"), ("Cardiff", "Perth"),
      ("Leeds", "Darwin"), ("Hull", "Cairns"), ("York", "Hobart"), ("Durham", "Ballarat"), ("Bristol", "Geelong")]
LEAKS = re.compile(r"(?i:national curriculum)|\bKS\d|\bGCSE|SPaG|\bSATs?\b|Appendix|National Curriculum|\bOfsted|£|\bpence\b|\bUK\b|Britain|British|England|English Appendix|"
                   r"statutory|\bAO\d|\bLondon|Scotland|\bWales\b|Severn|Ben Nevis|\bYork\b|Yorkshire|Durham|\bLeeds|\bBath\b|Somerset|Cornwall|Truro|Manchester|Birmingham|Bristol|Liverpool|\bOxford\b|Brighton|Snowdon|Lake District|Devon|Stonehenge|Wiltshire|Big Ben|\bquid\b|\bA level|Year 1[12]\b|\bThames|Edinburgh|Cardiff|\bIreland\b|Bonfire Night|\bconkers?\b|\blorr(y|ies)\b|inverted comma")


BADS = []


def shift(m):
    n = int(m.group(2)) - 1
    if m.group(1) == "Years":
        return m.group(0)
    return "Foundation" if n == 0 else "Year %d" % n


def au(s):
    if not isinstance(s, str):
        return s
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            for a, b in PH:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(Years?) (\d+)\b", shift, p)
            for a, b in WORDS:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = p.replace("£", "$")
        out.append(p)
    return "".join(out)


def std_text(s, area, n):
    s = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", s).rstrip(".")
    s = re.sub(r";? spell words from the Year \d and \d statutory word list", "", s)
    g = "Foundation" if n == 0 else "Year %d" % n
    return au(s) + ". (Summary of the Australian Curriculum v9.0 English, %s: %s strand, %s.)" % (g, STRAND[area], SUB[area])


def walk(x):
    if isinstance(x, str):
        return au(x)
    if isinstance(x, list):
        return [walk(i) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i) for i in x)
    if isinstance(x, dict):
        return {k: (v if k in ("a",) else walk(v)) for k, v in x.items()}
    return x


def units(grade):
    uk = "year-%d" % (AUN[grade] + 1)
    return [(RENAME.get(s, s), s, sort, fn) for s, sort, fn in uk_eng.units(uk) if s not in DROP]


def build(grade, slug, sort, fn):
    n = AUN[grade]
    d = fn(Unit(630000 + 1000 * n + sort))
    area = d["area"]
    g = "Foundation" if n == 0 else "Year %d" % n
    title, short, meta, kb, ks = (au(d[k]) for k in ("title", "short", "meta", "kb", "ks"))
    seo = "%s English: %s Worksheets (Australian Curriculum)" % (g, short)
    body, faq, sets = au(d["body"]), walk(d["faq"]), walk(d["sets"])
    texts = [title, seo, meta, kb, ks, body, std_text(d["std"], area, n)] + [x for f in faq for x in f]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        m = LEAKS.search(re.sub(r"<[^>]+>", " ", t))
        if m:
            BADS.append((grade, slug, m.group(0), re.sub(r"<[^>]+>", " ", t)[max(0, m.start() - 80):m.start() + 80]))
        m = uk_eng.UK_BAD.search(re.sub(r"<[^>]+>|[Qq]uotation [Mm]arks?", " ", t))
        assert not m, (grade, slug, m.group(0), t[:140])
    lim = (40, 40, 90) if n <= 1 else (70, 60, 150)
    assert len(title) <= lim[0] and len(kb) <= lim[1] and len(ks) <= lim[2], (title, kb, ks)
    for st in sets:
        for it in st["items"]:
            assert len({c.lower() for c in it["c"]}) == 4 or len(set(it["c"])) == 4, (slug, it["c"])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": uk_eng.AREA[area],
            "standard_code": "%s: %s" % (g, STRAND[area]), "standard_url": STD_URL, "standard_text": std_text(d["std"], area, n),
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    assert not BADS, BADS
    write_unit("au", "english", grade, unit)


if __name__ == "__main__":
    gs = [sys.argv[1]] if len(sys.argv) > 1 else GRADES
    want = sys.argv[2:]
    for gr in gs:
        for slug, ukslug, sort, fn in units(gr):
            if not want or slug in want or str(sort) in want:
                build(gr, slug, sort, fn)
                print("wrote", gr, slug)
