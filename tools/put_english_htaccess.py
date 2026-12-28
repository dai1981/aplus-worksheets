# -*- coding: utf-8 -*-
"""英語辞書の検索除外（noindex）: site/english/{言語}/word/.htaccess を /aplus/english/{言語}/word/ へ送る。

  python3 tools/put_english_htaccess.py 送るファイルの一覧.txt

/aplus/english/ の中身はこのリポジトリに無いので、.htaccess 以外は送らない。削除もしない。
サーバーに、ここで作ったものではない .htaccess があるときは上書きしない（警告を出して飛ばす）。
検索に戻すときは、その言語の .htaccess の中身を「# 検索に出す（noindex なし）」の1行にして push する。
環境変数: FTP_SERVER, FTP_USERNAME, FTP_PASSWORD
"""
import json, os, re, subprocess, sys, tempfile

OK = re.compile(r"^site/english/([a-z]{2})/word/\.htaccess$")
MARKS = ("辞書（この word フォルダ以下）を Google などの検索結果に出さない", "検索に出す（noindex なし）")
BASE = os.environ.get("ENGLISH_DIR", "/aplus/english")
SET = "set ftp:ssl-allow true; set ssl:verify-certificate no; set net:max-retries 2; set net:timeout 30; set cmd:fail-exit no; set xfer:clobber yes;"


def lftp(cmds, tmp):
    p = os.path.join(tmp, "run.lftp")
    with open(p, "w", encoding="utf-8") as f:
        f.write(SET + "\nopen -u %s,%s %s\n" % tuple(json.dumps(os.environ[k]) for k in ("FTP_USERNAME", "FTP_PASSWORD", "FTP_SERVER")))
        f.write("\n".join(cmds) + "\n")
    os.chmod(p, 0o600)
    try:
        return subprocess.run(["lftp", "-f", p], capture_output=True, text=True, timeout=600).stdout
    finally:
        os.remove(p)


def fetch(langs, tmp, tag):
    """サーバーの今の様子 {言語: (フォルダの一覧, .htaccess の中身 か None)}"""
    cmds = []
    for l in langs:
        d = "%s/%s/word" % (BASE, l)
        cmds.append("cls -1a %s/ > %s/%s-%s.ls" % (d, tmp, tag, l))
        cmds.append("get %s/.htaccess -o %s/%s-%s.ht" % (d, tmp, tag, l))
    lftp(cmds, tmp)
    out = {}
    for l in langs:
        ls, ht = ("%s/%s-%s.%s" % (tmp, tag, l, x) for x in ("ls", "ht"))
        listing = open(ls, encoding="utf-8", errors="replace").read() if os.path.isfile(ls) else ""
        body = open(ht, encoding="utf-8", errors="replace").read() if os.path.isfile(ht) else None
        out[l] = (listing, body)
    return out


def main():
    files = [x for x in open(sys.argv[1], encoding="utf-8").read().split() if OK.match(x)]
    if not files:
        print("no /english/ .htaccess changed")
        return
    langs = {OK.match(f).group(1): f for f in files}
    with tempfile.TemporaryDirectory() as tmp:
        put = []
        for l, (listing, body) in sorted(fetch(langs, tmp, "a").items()):
            if "index.html" not in listing:
                print("::warning::%s: フォルダを確認できないため送りません" % l)
            elif body is None and ".htaccess" in listing:
                print("::warning::%s: 今の .htaccess を読めないため送りません" % l)
            elif body and body.strip() and not any(m in body for m in MARKS):
                print("::warning::%s: 別の .htaccess があるため上書きしません" % l)
            else:
                put.append(l)
        if put:
            lftp(["put %s -o %s/%s/word/.htaccess" % (json.dumps(langs[l]), BASE, l) for l in put], tmp)
        done, bad = [], []
        for l, (_, body) in fetch(put, tmp, "b").items() if put else []:
            (done if body == open(langs[l], encoding="utf-8").read() else bad).append(l)
        print("sent: %d %s" % (len(done), " ".join(sorted(done))))
        if bad:
            raise SystemExit("送信を確認できません: " + " ".join(sorted(bad)))


if __name__ == "__main__":
    main()
