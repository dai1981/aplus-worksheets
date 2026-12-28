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
        return subprocess.run(["lftp", "-f", p], capture_output=True, text=True, timeout=600).stderr
    finally:
        os.remove(p)


def get(l, name, tmp):
    """サーバーのファイルの中身。無ければ ""、読めなければ None（フォルダの一覧は、語が多いと途中で切れるので使わない）"""
    path, out = "%s/%s/word/%s" % (BASE, l, name), os.path.join(tmp, "got")
    for _ in range(3):
        if os.path.exists(out):
            os.remove(out)
        err = lftp(["get %s -o %s" % (path, out)], tmp)
        if "failed" not in err and "rror" not in err and os.path.isfile(out):
            return open(out, encoding="utf-8", errors="replace").read()
        if "550" in err and ("No such file" in err or "そのようなファイルやディレクトリはありません" in err):
            return ""
    print("%s: %s" % (l, err.strip()[:200]))
    return None


def main():
    files = [x for x in open(sys.argv[1], encoding="utf-8").read().split() if OK.match(x)]
    sent, same, bad = [], [], []
    with tempfile.TemporaryDirectory() as tmp:
        for f in files:
            l, mine = OK.match(f).group(1), open(f, encoding="utf-8").read()
            now = get(l, ".htaccess", tmp)
            if now == mine:
                same.append(l)
            elif now is None:
                print("::warning::%s: 今の .htaccess を確認できないため送りません" % l)
            elif now.strip() and not any(m in now for m in MARKS):
                print("::warning::%s: 別の .htaccess があるため上書きしません" % l)
            elif not get(l, "index.html", tmp):
                print("%s: サーバーに辞書のページがないので送りません" % l)   # 2026-12-28 は zh・ru。置かれたら次の反映で送る
            else:
                lftp(["put %s -o %s/%s/word/.htaccess" % (json.dumps(f), BASE, l)], tmp)
                (sent if get(l, ".htaccess", tmp) == mine else bad).append(l)
    print("sent: %d %s / same: %d %s" % (len(sent), " ".join(sent), len(same), " ".join(same)))
    if bad:
        raise SystemExit("送信を確認できません: " + " ".join(bad))


if __name__ == "__main__":
    main()
