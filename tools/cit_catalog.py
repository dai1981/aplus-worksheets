# -*- coding: utf-8 -*-
"""Adds the Canadian (ca-on) and Australian (au) citizenship test practice to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
SUBJ = [
    ("ca-on", "canadian-citizenship-test", "Canadian Citizenship Test", 8,
     "Practice for the Canadian citizenship test: Canada’s history, government and rights, and Canada today, based on the topics of the official study guide Discover Canada. 1000 questions per topic, with answers and explanations.",
     [("canadas-history", "Canada’s History", "Aboriginal peoples, New France, British North America, Confederation, the world wars and modern Canada: 1000 practice questions per topic, from easy to test level."),
      ("government-and-rights", "Government and Rights", "Rights and responsibilities, how Canadians govern themselves, federal elections and voting, and the justice system: 1000 practice questions per topic."),
      ("canada-today", "Canada Today", "Who Canadians are, Canadian symbols, the economy and the regions, provinces, territories and capitals: 1000 practice questions per topic.")]),
    ("au", "australian-citizenship-test", "Australian Citizenship Test", 11,
     "Practice for the Australian citizenship test: Australia and its people, democracy, rights and values, and government and the law, based on the topics of the official book Australian Citizenship: Our Common Bond. 1000 questions per topic, with answers and explanations.",
     [("australia-and-its-people", "Australia and Its People", "Aboriginal and Torres Strait Islander peoples, early history, Federation and modern Australia, the states and territories, and national symbols and days: 1000 practice questions per topic."),
      ("democracy-rights-and-values", "Democracy, Rights and Values", "Democratic beliefs, freedoms and equality, Australian values and the responsibilities and privileges of citizenship: 1000 practice questions per topic."),
      ("government-and-the-law", "Government and the Law", "The Constitution and levels of government, Parliament and elections, the head of state and the executive, and the law and the courts: 1000 practice questions per topic.")]),
]


def main():
    c = json.load(open(CAT))
    for cc, slug, name, sort, intro, grades in SUBJ:
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == cc and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == cc and g.get("subject") == slug)]
        c["subjects"].append({"country": cc, "slug": slug, "name": name, "intro": intro, "sort": sort})
        n = 0
        for i, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", cc, slug, g)):
                c["grades"].append({"country": cc, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": i})
                n += 1
        print("catalog:", cc, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
