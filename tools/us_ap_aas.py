# -*- coding: utf-8 -*-
"""Makers for AP African American Studies (us_ap.py): the us_ap_ush makers run on us_ap_aas_data (CED units 1–4)."""
import importlib.util
import os
import us_ap_psych as P
import us_ap_aas_data as D

_spec = importlib.util.spec_from_file_location("us_ap_ush_aas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "us_ap_ush.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

M.T = {u: D.ALL[u][0] for u in D.ALL}
M.E = {u: D.ALL[u][1] for u in D.ALL}
M.C = {u: D.ALL[u][2] for u in D.ALL}
M.PP = {u: D.ALL[u][3] for u in D.ALL}
M.Q = D.Q
M.WHOSE = "African American"
M.SPAN = {1: (300, 1600), 2: (1600, 1865), 3: (1865, 1940), 4: (1940, 2030)}
M.label = lambda p: "c. %d–%s" % (M.SPAN[p][0], "present" if M.SPAN[p][1] > 2000 else str(M.SPAN[p][1]))
M.ALL_E = [(e, y, p) for p in M.E for e, y in M.E[p]]
M.ALL_C = [(c, ef, a, b) for p in M.C for c, ef, a, b in M.C[p]]
GN = {"emp": "early African states and empires", "cul": "African culture, trade and learning", "dia": "the early African diaspora",
      "sla": "slavery in the Americas", "res": "resistance to slavery", "fre": "free communities, abolition and emancipation",
      "rec": "Reconstruction", "jc": "Jim Crow", "ins": "Black institutions and leaders", "mig": "migration and the Harlem Renaissance",
      "cr": "the civil rights movement", "org": "civil rights organizations", "bp": "Black Power and Black thought", "con": "contemporary debates"}
REL = {"emp": ("cul",), "cul": ("emp", "dia"), "dia": ("cul",), "sla": ("res",), "res": ("sla", "fre"), "fre": ("res",),
       "rec": ("jc",), "jc": ("rec", "ins"), "ins": ("jc", "mig"), "mig": ("ins",), "cr": ("org",), "org": ("cr", "bp"), "bp": ("org", "con"), "con": ("bp",)}

MAKERS = {}
for _p in range(1, 5):
    MAKERS["aa_terms%d" % _p] = P.term_maker(_p, M.T[_p], lambda g: GN[g], REL)
    MAKERS["aa_events%d" % _p] = M.events_maker(_p)
    MAKERS["aa_period%d" % _p] = M.period_maker(_p)
    MAKERS["aa_cause%d" % _p] = M.cause_maker(_p)
    MAKERS["aa_people%d" % _p] = M.people_maker(_p)
    MAKERS["aa_quotes%d" % _p] = M.quotes_maker(_p)

TEXT = {
    "aa1": (M._body(["Long before the Atlantic slave trade, Africa had powerful states: <b>Aksum</b>, <b>Ghana</b>, <b>Mali</b>, <b>Songhai</b>, <b>Benin</b>, <b>Kongo</b> and <b>Great Zimbabwe</b>.",
                     "Trade across the Sahara and the Indian Ocean brought wealth, Islam and learning to cities such as Timbuktu and Kilwa; griots kept history alive through oral tradition.",
                     "From the 1400s, Africans reached Iberia and the Americas, first as free and enslaved members of expeditions and then in the growing Atlantic slave trade."],
                    [("Which Mali ruler made a famous pilgrimage to Mecca in 1324?", ["Mali Empire", "Wealth from gold"], "Mansa Musa")],
                    ["Treating Africa before 1500 as one place without states or history.", "Mixing up Mali (West Africa) and Great Zimbabwe (southern Africa).",
                     "Thinking the first Africans in the Americas arrived in 1619; Africans came with Spanish expeditions a century earlier."]),
            M._f(("Why were Ghana and Mali so rich?", "They controlled the trade in gold from the south and salt from the Sahara and taxed the caravans."),
                 ("What did griots do?", "Griots were historians, storytellers and musicians who preserved genealogies and history through oral tradition."))),
    "aa2": (M._body(["The <b>Middle Passage</b> carried millions of Africans to the Americas, where <b>chattel slavery</b> made them and their children property for life.",
                     "Enslaved people resisted every day — through culture, family, faith, escape, maroon communities and revolts such as Stono (1739) and Nat Turner’s (1831).",
                     "Free Black communities built churches and institutions, and Black abolitionists such as Douglass, Truth and Tubman helped end slavery with the Thirteenth Amendment (1865)."],
                    [("Which 1857 ruling declared that Black Americans were not citizens?", ["Supreme Court", "A man who had lived in free territory"], "Dred Scott v. Sandford")],
                    ["Thinking resistance meant only armed revolt.", "Believing the Emancipation Proclamation freed everyone; it covered only Confederate-held areas.",
                     "Mixing up the Underground Railroad with an actual railroad."]),
            M._f(("What was the Haitian Revolution?", "The 1791–1804 revolution in which enslaved people in Saint-Domingue overthrew French rule and created Haiti, the first Black republic."),
                 ("Why are slave narratives important sources?", "They give firsthand accounts of slavery and were used by abolitionists to win support."))),
    "aa3": (M._body(["<b>Reconstruction</b> brought citizenship, voting rights and Black officeholders, but it ended in 1877 and was followed by <b>Jim Crow</b>.",
                     "Black Americans built institutions — churches, colleges, newspapers, women’s clubs and the NAACP — and debated strategies, as in Washington versus Du Bois.",
                     "The <b>Great Migration</b> moved millions north and west and helped create the <b>Harlem Renaissance</b> in literature, art and music."],
                    [("Which 1896 ruling allowed separate but equal segregation?", ["Supreme Court", "Railroad cars in Louisiana"], "Plessy v. Ferguson")],
                    ["Confusing Booker T. Washington’s gradual approach with Du Bois’s demand for full rights.", "Thinking Black Codes and Jim Crow are the same period; Black Codes came right after 1865.",
                     "Forgetting women such as Ida B. Wells and Mary Church Terrell."]),
            M._f(("What was the Great Migration?", "The movement of about six million Black Southerners to Northern and Western cities between about 1916 and 1970."),
                 ("What did Du Bois mean by double consciousness?", "The sense of always seeing oneself through the eyes of a society that looks on in contempt."))),
    "aa4": (M._body(["After World War II, the <b>civil rights movement</b> won Brown v. Board (1954), the Civil Rights Act (1964) and the Voting Rights Act (1965).",
                     "Its methods included court cases, boycotts, sit-ins, Freedom Rides and marches; groups such as SNCC, SCLC and CORE worked together and debated.",
                     "<b>Black Power</b>, the Black Arts Movement, Black studies and Black feminism followed, and debates continue over affirmative action, incarceration and reparations."],
                    [("Which 1965 law banned literacy tests for voting?", ["After Selma", "Federal protection for voters"], "Voting Rights Act")],
                    ["Thinking Martin Luther King Jr. acted alone; grassroots organizers such as Ella Baker were essential.", "Seeing Black Power only as violence; it stressed self-determination and community programs.",
                     "Mixing up the Civil Rights Act (1964) and the Voting Rights Act (1965)."]),
            M._f(("What is intersectionality?", "Kimberlé Crenshaw’s term for how race, gender and other identities overlap to shape experiences of discrimination."),
                 ("How did Black studies begin?", "Student strikes in the late 1960s, such as at San Francisco State, led to the first Black studies departments."))),
}
