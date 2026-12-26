#!/usr/bin/env python3
"""Numbers with all the digits of a computer (21.333333333333332149...) in questions -> 2 decimals (21.33).
   python3 tools/fix_floats.py [--dry]   run it after a unit is made again (check.py reports what is left).
   What a program prints (0.30000000000000004, 17 digits) is left alone: only 20 decimals or more are touched."""
import base64, glob, gzip, json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
LONG = re.compile(r"(= )?(?<![\d.,])(\d+)([.,])(\d{20,})")


def short(m):
    v = "%.2f" % float(m.group(2) + "." + m.group(4)[:12])
    return ("≈ " if m.group(1) else "") + v.replace(".", m.group(3))


def main():
    dry, n = "--dry" in sys.argv, 0
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "*", "*", "*.json"))):
        t = open(f, encoding="utf-8").read()
        new = LONG.sub(short, t)
        m = re.search(r'"more": ?"([A-Za-z0-9+/=]+)"', new)
        if m:
            x = gzip.decompress(base64.b64decode(m.group(1))).decode("utf-8")
            y = LONG.sub(short, x)
            if x != y:
                json.loads(y)
                new = new[:m.start(1)] + base64.b64encode(gzip.compress(y.encode("utf-8"), 9, mtime=0)).decode() + new[m.end(1):]
        if new != t:
            d = json.loads(new)
            for s in d["sets"]:
                for i in s["items"]:
                    if len(set(i["c"])) != 4:
                        print("SAME CHOICES", os.path.relpath(f, ROOT), i["c"])
            n += 1
            if not dry:
                open(f, "w", encoding="utf-8").write(new)
    print("%d unit(s)%s" % (n, " would change" if dry else " changed"))


if __name__ == "__main__":
    main()
