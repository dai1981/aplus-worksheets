"""残りのページ（読解・敬語・送りがな・同音異義語／同訓異字・助動詞・文の組み立て・まとめ）"""
JOBS = []
import data_dokkai, t_dokkai
for p, d in data_dokkai.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_dokkai.build(p, sets, d["new"], d["ruby"], seed)))
import t_keigo
for p, d in t_keigo.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_keigo.build(p, sets, d, seed)))
import t_okuri
for p, d in t_okuri.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_okuri.build(p, sets, d, seed)))
import t_homo
for p, d in t_homo.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_homo.build(p, sets, d, seed)))
import t_jodo
for p, d in t_jodo.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_jodo.build(p, sets, d, seed)))
import t_bun
for p, d in t_bun.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t_bun.build(p, sets, d, seed)))
for p in ["3nen/bun-01", "3nen/kana-01", "5nen/tsunagi-01", "chu3/joshi-01"]:
    JOBS.append((p, lambda sets, seed=0: t_bun.matome(sets, seed)))
