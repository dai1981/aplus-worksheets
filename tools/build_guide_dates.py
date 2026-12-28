# -*- coding: utf-8 -*-
"""解説（*.guide.md）を最後に直した日 -> site/worksheets/inc/guide-dates/{国}.json

{"教科/学年/単元": "YYYY-MM-DD"}。sitemap の lastmod とページの更新日が、単元 JSON の updated と
この日付の新しい方になる（core.php の unit_updated()）。解説は JSON とは別のファイルなので、
これがないと Google に「内容が新しくなった」と伝わらない。
git の全履歴が要る（Actions は fetch-depth: 0）。浅い clone では何も書かない。
"""
import collections, glob, json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "site", "worksheets", "inc", "guide-dates")
EXT = ".guide.md"


def git(*a):
    return subprocess.check_output(["git", "-c", "core.quotepath=off"] + list(a), cwd=ROOT, text=True)


def main():
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        print("shallow clone: guide dates are left as they are")
        return
    dates, day = {}, ""
    for line in git("log", "--format=@%cs", "--name-only", "--no-renames", "--", "content").splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line.endswith(EXT) and line not in dates:      # newest commit first
            dates[line] = day
    out = collections.defaultdict(dict)
    for f in glob.glob(os.path.join(ROOT, "content", "*", "*", "*", "*" + EXT)):
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        if rel in dates:
            _, cc, rest = rel.split("/", 2)
            out[cc][rest[:-len(EXT)]] = dates[rel]
    os.makedirs(OUT, exist_ok=True)
    for cc, m in out.items():
        with open(os.path.join(OUT, cc + ".json"), "w", encoding="utf-8") as fh:
            json.dump(m, fh, separators=(",", ":"), sort_keys=True)
    print("guide dates:", sum(map(len, out.values())), "in", len(out), "countries")


if __name__ == "__main__":
    sys.exit(main())
