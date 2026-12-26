#!/usr/bin/env python3
"""ZA computing: British examples -> South African ones (run after za_cs.py / za_cr.py, then apply_distractors.py). Safe to run again.   usage: za_cs_own.py [--dry]"""
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = [("A Tube map leaves out", "A Gautrain route map leaves out"), ("build a snowman", "build a sandcastle"), ("Roll a big snowball", "Fill a bucket with wet sand"), ("roll a big snowball", "fill a bucket with wet sand"),
       ("Roll a smaller snowball", "Press the sand down"), ("roll a smaller snowball", "press the sand down"), ("Put the small ball on top", "Turn the bucket over"), ("put the small ball on top", "turn the bucket over"),
       ("Add eyes and a nose", "Lift the bucket off"), ("add eyes and a nose", "lift the bucket off"), ("Add a scarf", "Press shells into the walls"), ("add a scarf", "press shells into the walls"),
       ("a satnav route", "a GPS route"), ("www.bbc.co.uk", "www.example.co.za"), ("bbc.co.uk", "example.co.za"), ("an NRIC number", "an ID number"), ("NRIC number", "ID number"), ("NRIC", "ID number")]
n = 0
for p in sorted(glob.glob(os.path.join(ROOT, "content/za/computer-science/*/*.json")) + glob.glob(os.path.join(ROOT, "content/za/coding-and-robotics/*/*.json"))):
    s = t = open(p, encoding="utf-8").read()
    for a, b in SUB: t = t.replace(a, b)
    if t != s:
        n += 1; print(p[len(ROOT) + 1:])
        if "--dry" not in sys.argv: open(p, "w", encoding="utf-8").write(t)
print(n, "files")
