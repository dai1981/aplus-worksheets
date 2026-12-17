# -*- coding: utf-8 -*-
"""Makers for AP European History (us_ap.py): the us_ap_ush makers run on us_ap_euro_data (CED units 1–9)."""
import importlib.util
import os
import us_ap_psych as P
import us_ap_euro_data as D

_spec = importlib.util.spec_from_file_location("us_ap_ush_euro", os.path.join(os.path.dirname(os.path.abspath(__file__)), "us_ap_ush.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

M.T = {i: getattr(D, "T%d" % i) for i in range(1, 10)}
M.E = {i: getattr(D, "E%d" % i) for i in range(1, 10)}
M.C = {i: getattr(D, "C%d" % i) for i in range(1, 10)}
M.PP = {i: getattr(D, "P%d" % i) for i in range(1, 10)}
M.Q = D.Q
M.WHOSE = "European"
M.SPAN = {1: (1450, 1648), 2: (1450, 1648), 3: (1648, 1815), 4: (1648, 1815), 5: (1648, 1815), 6: (1815, 1914), 7: (1815, 1914),
          8: (1914, 2030), 9: (1914, 2030)}
M.label = lambda p: "c. %d–%s" % (M.SPAN[p][0], "present" if M.SPAN[p][1] > 2000 else str(M.SPAN[p][1]))
M.ALL_E = [(e, y, p) for p in M.E for e, y in M.E[p]]
M.ALL_C = [(c, ef, a, b) for p in M.C for c, ef, a, b in M.C[p]]
GN = {"ren": "the Renaissance", "exp": "exploration and the commercial revolution", "ref": "the Protestant Reformation and the wars of religion",
      "cat": "the Catholic Reformation", "soc": "society and culture", "abs": "absolutism", "con": "constitutionalism", "bal": "the balance of power",
      "eco": "economic change", "sci": "the Scientific Revolution", "enl": "the Enlightenment", "rev": "the French Revolution", "nap": "the Napoleonic era",
      "reac": "reaction and Romanticism", "ind": "industrialization", "idl": "nineteenth-century ideologies", "nat": "nationalism and unification",
      "imp": "the New Imperialism", "cul": "culture and science", "ww1": "World War I", "rus": "the Russian Revolution and the Soviet state",
      "int": "the interwar years", "ww2": "World War II", "cw": "the Cold War", "eu": "European integration"}
REL = {"ren": ("exp", "soc"), "exp": ("ren",), "ref": ("cat", "soc"), "cat": ("ref",), "abs": ("con", "bal"), "con": ("abs",), "bal": ("abs",),
       "sci": ("enl",), "enl": ("sci", "soc"), "rev": ("nap", "reac"), "nap": ("rev", "reac"), "reac": ("rev", "nap"), "ind": ("soc", "idl"),
       "idl": ("ind", "soc"), "nat": ("imp",), "imp": ("nat",), "ww1": ("int", "rus"), "rus": ("int", "ww1"), "int": ("ww1", "ww2", "rus"),
       "ww2": ("int",), "cw": ("eu",), "eu": ("cw",), "soc": ("ren", "ref", "enl", "ind", "idl"), "cul": ("idl",)}

MAKERS = {}
for _p in range(1, 10):
    MAKERS["eu_terms%d" % _p] = P.term_maker(_p, M.T[_p], (lambda g: GN[g]), REL)
    MAKERS["eu_events%d" % _p] = M.events_maker(_p)
    MAKERS["eu_period%d" % _p] = M.period_maker(_p)
    MAKERS["eu_cause%d" % _p] = M.cause_maker(_p)
    MAKERS["eu_people%d" % _p] = M.people_maker(_p)
    MAKERS["eu_quotes%d" % _p] = M.quotes_maker(_p)
MAKERS["eu_all"] = P.term_maker(0, [r for p in M.T for r in M.T[p]], (lambda g: GN[g]), REL)
_ERA = {1: 0, 2: 0, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 3, 9: 3}
for _p in M.T:
    MAKERS["eu_upto%d" % _p] = P.term_maker(_p, [r for q in M.T if _ERA[q] == _ERA[_p] for r in M.T[q]], (lambda g: GN[g]), REL)

TEXT = {
    "e1": (M._body(["The <b>Renaissance</b> began in the wealthy Italian city-states. <b>Humanists</b> studied classical texts, and patrons such as the Medici paid artists who used realism and linear perspective.",
                    "The <b>printing press</b> spread ideas quickly, and the Renaissance moved north, where Christian humanists such as Erasmus called for church reform.",
                    "New monarchs strengthened their states, and Portugal and Spain led <b>overseas exploration</b>, creating the Columbian Exchange, the Atlantic slave trade and a commercial revolution."],
                   [("Silver from the Americas floods into Spain and prices rise across Europe. What is this?", ["Too much money chasing goods", "Sixteenth century"], "The price revolution")],
                   ["Thinking the Renaissance rejected religion; most humanists were devout Christians.", "Confusing mercantilism with laissez-faire.",
                    "Forgetting that disease, not only weapons, caused most Native deaths in the Americas."]),
           M._f(("What does Renaissance and Exploration cover?", "The Italian and Northern Renaissance, the printing press, new monarchies, and European exploration and its effects from about 1450 to 1648."),
                ("Why did the Renaissance begin in Italy?", "Italian city-states were rich from trade, had wealthy patrons, and were surrounded by the ruins and texts of ancient Rome."))),
    "e2": (M._body(["Luther’s <b>Ninety-Five Theses</b> (1517) began the Protestant Reformation. He taught justification by faith and the authority of scripture alone.",
                    "Calvinism, Anabaptism and the Church of England followed. The <b>Catholic Reformation</b> answered with the Council of Trent, the Jesuits and Baroque art.",
                    "Religious conflict led to wars in France and the <b>Thirty Years’ War</b>, settled by the Peace of Augsburg (1555), the Edict of Nantes (1598) and the Peace of Westphalia (1648)."],
                   [("A prince decides that everyone in his territory will be Lutheran. What principle is this?", ["Peace of Augsburg, 1555"], "Cuius regio, eius religio")],
                   ["Saying Henry VIII broke with Rome over doctrine; the main issue was his annulment.", "Confusing the Edict of Nantes (toleration) with its revocation in 1685.",
                    "Thinking the Peace of Augsburg recognized Calvinism; that came only with Westphalia."]),
           M._f(("What does the Age of Reformation cover?", "The Protestant and Catholic Reformations, the wars of religion and their social effects from about 1450 to 1648."),
                ("How did the printing press help the Reformation?", "It let Luther’s pamphlets and German Bible spread quickly and cheaply to many readers."))),
    "e3": (M._body(["<b>Absolutism</b> grew in France under Louis XIV, in Prussia, in Austria and in Peter the Great’s Russia, where rulers controlled nobles, armies and taxes.",
                    "England and the Dutch Republic developed <b>constitutionalism</b>: the English Civil War and the Glorious Revolution limited royal power through Parliament and the Bill of Rights.",
                    "States fought to keep a <b>balance of power</b>, while the Agricultural Revolution and the putting-out system changed the economy."],
                   [("Louis XIV keeps nobles busy with court life at his palace. Why?", ["To prevent noble revolts like the Fronde"], "To control the nobility")],
                   ["Thinking England was absolutist after 1689.", "Confusing the English Civil War (1642) with the Glorious Revolution (1688).", "Forgetting that Prussian nobles (Junkers) served the state in the army."]),
           M._f(("What does Absolutism and Constitutionalism cover?", "Absolute monarchies, English and Dutch constitutionalism, the balance of power and economic change from 1648 to 1815."),
                ("What was the Glorious Revolution?", "The 1688 removal of James II and the accession of William and Mary, which led to the English Bill of Rights."))),
    "e4": (M._body(["The <b>Scientific Revolution</b> replaced ancient authority with observation and experiment: Copernicus, Kepler, Galileo and Newton changed the picture of the universe.",
                    "<b>Enlightenment</b> thinkers applied reason to society: Locke on natural rights, Montesquieu on separation of powers, Voltaire on toleration, Rousseau on the general will, Smith on free markets.",
                    "Ideas spread through salons, coffeehouses and print, and some monarchs became <b>enlightened absolutists</b>."],
                   [("A thinker argues that government should be split into legislative, executive and judicial branches. Who?", ["The Spirit of the Laws"], "Montesquieu")],
                   ["Mixing up Hobbes (strong ruler) and Locke (government by consent).", "Calling deism atheism; deists believed in a creator.",
                    "Thinking enlightened absolutists shared power; they kept full authority."]),
           M._f(("What does Scientific, Philosophical, and Political Developments cover?", "The Scientific Revolution, the Enlightenment and its spread, and enlightened absolutism from 1648 to 1815."),
                ("What is the difference between empiricism and rationalism?", "Empiricism (Bacon, Locke) bases knowledge on experience; rationalism (Descartes) bases it on reason."))),
    "e5": (M._body(["France’s debt and unfair taxes led to the <b>French Revolution</b> of 1789: the National Assembly, the Declaration of the Rights of Man, and a constitutional monarchy.",
                    "War and fear radicalized the Revolution: the king’s execution, the <b>Reign of Terror</b>, then the Directory. Napoleon took power, spread the Civil Code and built an empire.",
                    "After Napoleon’s defeat, the <b>Congress of Vienna</b> restored monarchs and a balance of power, and conservatism and Romanticism shaped the new era."],
                   [("Thousands are executed by revolutionary courts in 1793–1794. What is this period?", ["Committee of Public Safety", "Robespierre"], "The Reign of Terror")],
                   ["Thinking the Napoleonic Code gave women equal rights.", "Confusing the Directory with the Committee of Public Safety.", "Forgetting the Haitian Revolution as part of this age of revolution."]),
           M._f(("What does Conflict, Crisis, and Reaction cover?", "The French Revolution, the Napoleonic era, the Congress of Vienna and the Romantic reaction in the late 1700s and early 1800s."),
                ("Why did the Revolution become radical?", "War with foreign powers, internal revolts and economic crisis convinced radicals that harsh measures were needed."))),
    "e6": (M._body(["The <b>Industrial Revolution</b> began in Britain thanks to coal, capital, markets and new machines, then spread to Belgium, France and Germany.",
                    "Industry created a new working class and middle class, crowded cities, child labor and public health crises — and responses such as Factory Acts, unions and Chartism.",
                    "New ideologies — <b>liberalism</b>, <b>socialism</b> and <b>Marxism</b> — tried to explain and change industrial society."],
                   [("Workers smash new looms that threaten their jobs. Who are they?", ["Early 1800s England"], "Luddites")],
                   ["Saying Marx wanted gradual reform; he predicted revolution.", "Confusing utopian socialists with Marxists.", "Forgetting the Second Industrial Revolution of steel, chemicals and electricity."]),
           M._f(("What does Industrialization and Its Effects cover?", "The spread of industry, its social effects and the ideologies and reforms it produced from 1815 to 1914."),
                ("Why did industrialization begin in Britain?", "Britain had coal and iron, capital, colonial markets, a growing labor supply and stable government."))),
    "e7": (M._body(["<b>Nationalism</b> and liberalism drove the Revolutions of 1848, which mostly failed, and later unification: Italy through Cavour and Garibaldi, Germany through Bismarck’s Realpolitik.",
                    "Reform came from above in Russia (emancipation of the serfs) and Britain (wider voting rights), while socialism and feminism grew.",
                    "The <b>New Imperialism</b> carved up Africa and Asia, justified by Social Darwinism; Darwin, Freud and modernist art challenged old certainties."],
                   [("A Prussian minister unites Germany through three short wars. What approach is this?", ["Practical power politics"], "Realpolitik")],
                   ["Thinking the Frankfurt Parliament united Germany; it failed in 1849.", "Confusing Mazzini (idealist) with Cavour (diplomat).", "Mixing up the Berlin Conference (1884) and the Congress of Berlin (1878)."]),
           M._f(("What does 19th-Century Perspectives and Political Developments cover?", "Nationalism, unification, reform, imperialism and new cultural and scientific ideas from 1815 to 1914."),
                ("Why did Europeans build new empires after 1870?", "Industrial demand for raw materials and markets, national rivalry, new technology and racist ideas such as Social Darwinism."))),
    "e8": (M._body(["Alliances, militarism, imperialism and nationalism led to <b>World War I</b>, a total war of trenches that ended four empires and produced the Treaty of Versailles.",
                    "Russia’s revolution created a communist state; the Depression helped fascists rise in Italy and Germany, while appeasement failed to stop Hitler.",
                    "<b>World War II</b> brought total war and the Holocaust, and ended with Europe devastated and divided."],
                   [("Britain and France let Germany take the Sudetenland in 1938. What policy?", ["At Munich"], "Appeasement")],
                   ["Saying the Treaty of Versailles created the United Nations; it created the League of Nations.", "Confusing collectivization (farms) with the Five-Year Plans (industry).",
                    "Thinking Hitler seized power in a coup; he was appointed chancellor in 1933."]),
           M._f(("What does 20th-Century Global Conflicts cover?", "World War I, the Russian Revolution, the interwar years, fascism, World War II and the Holocaust."),
                ("Why did the Weimar Republic fail?", "War debts, hyperinflation, the Depression and attacks from extremists left and right undermined support for democracy."))),
    "e9": (M._body(["The <b>Cold War</b> split Europe: NATO and the Marshall Plan in the West, Soviet control, the Warsaw Pact and the Berlin Wall in the East.",
                    "Western Europe built welfare states and moved toward <b>integration</b>, from the Coal and Steel Community to the European Union and the euro, while empires decolonized.",
                    "Revolts in Hungary, Czechoslovakia and Poland, then Gorbachev’s reforms, led to the <b>Revolutions of 1989</b> and the end of the Soviet Union in 1991."],
                   [("Gorbachev allows open criticism in Soviet newspapers. What policy?", ["Openness"], "Glasnost")],
                   ["Confusing glasnost (openness) with perestroika (restructuring).", "Thinking the European Union began in 1957; the EEC began then and the EU in 1992.",
                    "Forgetting that the Hungarian (1956) and Czech (1968) reforms were crushed."]),
           M._f(("What does Cold War and Contemporary Europe cover?", "The Cold War, decolonization, European integration, the collapse of communism and Europe since 1991."),
                ("Why did European integration begin?", "To make another war between France and Germany impossible and to rebuild economies through shared markets."))),
}
