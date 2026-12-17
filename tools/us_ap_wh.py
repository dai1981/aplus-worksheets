# -*- coding: utf-8 -*-
"""Makers for AP World History: Modern (us_ap.py): the us_ap_ush makers run on us_ap_wh_data1–3 (CED units 1–9)."""
import importlib.util
import os
import us_ap_psych as P
import us_ap_wh_data1 as D1
import us_ap_wh_data2 as D2
import us_ap_wh_data3 as D3

_spec = importlib.util.spec_from_file_location("us_ap_ush_wh", os.path.join(os.path.dirname(os.path.abspath(__file__)), "us_ap_ush.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

M.T = {1: D1.T1, 2: D1.T2, 3: D1.T3, 4: D2.T4, 5: D2.T5, 6: D2.T6, 7: D3.T7, 8: D3.T8, 9: D3.T9}
M.E = {1: D1.E1, 2: D1.E2, 3: D1.E3, 4: D2.E4, 5: D2.E5, 6: D2.E6, 7: D3.E7, 8: D3.E8, 9: D3.E9}
M.C = {1: D1.C1, 2: D1.C2, 3: D1.C3, 4: D2.C4, 5: D2.C5, 6: D2.C6, 7: D3.C7, 8: D3.C8, 9: D3.C9}
M.PP = {1: D1.P1, 2: D1.P2, 3: D1.P3, 4: D2.P4, 5: D2.P5, 6: D2.P6, 7: D3.P7, 8: D3.P8, 9: D3.P9}
M.Q = D3.Q
M.WHOSE = "world"
M.SPAN = {1: (1200, 1450), 2: (1200, 1450), 3: (1450, 1750), 4: (1450, 1750), 5: (1750, 1900), 6: (1750, 1900),
          7: (1900, 2030), 8: (1900, 2030), 9: (1900, 2030)}
M.label = lambda p: "c. %d–%s" % (M.SPAN[p][0], "present" if M.SPAN[p][1] > 2000 else str(M.SPAN[p][1]))
M.ALL_E = [(e, y, p) for p in M.E for e, y in M.E[p]]
M.ALL_C = [(c, ef, a, b) for p in M.C for c, ef, a, b in M.C[p]]
GN = {"eas": "East Asia", "dar": "Dar al-Islam, South Asia and Southeast Asia", "amr": "the Americas", "afr": "Africa", "eur": "Europe",
      "silk": "the Silk Roads", "mon": "the Mongol Empire", "io": "the Indian Ocean", "sah": "trans-Saharan trade", "cul": "cultural and environmental effects of exchange",
      "gun": "the Islamic gunpowder empires", "asia": "East Asian and Russian empires", "leg": "empires and legitimacy",
      "tech": "technology and innovation", "exp": "maritime exploration and empires", "exch": "the Columbian Exchange and global trade", "col": "colonial societies and resistance",
      "enl": "the Enlightenment and new ideologies", "rev": "revolutions", "ind": "industrialization",
      "imp": "imperialism", "res": "resistance to imperialism", "eco": "economic imperialism", "mig": "global migration", "soc": "society and reform",
      "ww1": "World War I", "ww2": "the interwar years and World War II", "cw": "the Cold War", "dec": "decolonization", "glo": "the global economy"}
GN9 = dict(GN, tech="science, technology and the environment", soc="rights and society since 1900")
GN7 = dict(GN, rev="revolutions of the twentieth century")
REL = {"silk": ("io", "sah", "cul"), "io": ("silk", "cul"), "sah": ("cul",), "cul": ("silk", "io", "sah", "mon"), "mon": ("cul",),
       "gun": ("leg",), "asia": ("leg",), "leg": ("gun", "asia"), "tech": ("exp", "exch"), "exp": ("tech", "exch", "col"),
       "exch": ("exp", "col"), "col": ("exch", "exp"), "enl": ("rev",), "rev": ("enl",), "imp": ("res", "eco"), "res": ("imp",),
       "eco": ("imp",), "mig": ("soc",), "soc": ("mig",), "ww1": ("ww2",), "ww2": ("ww1",), "cw": ("dec",), "dec": ("cw",), "glo": ("tech",)}

MAKERS = {}
for _p in range(1, 10):
    _g = GN9 if _p == 9 else (GN7 if _p == 7 else GN)
    MAKERS["wh_terms%d" % _p] = P.term_maker(_p, M.T[_p], (lambda g, _g=_g: _g[g]), REL)
    MAKERS["wh_events%d" % _p] = M.events_maker(_p)
    MAKERS["wh_period%d" % _p] = M.period_maker(_p)
    MAKERS["wh_cause%d" % _p] = M.cause_maker(_p)
    MAKERS["wh_people%d" % _p] = M.people_maker(_p)
    MAKERS["wh_quotes%d" % _p] = M.quotes_maker(_p)


TEXT = {
    "w1": (M._body(["Between 1200 and 1450, states grew stronger across the world. <b>Song China</b> used a Confucian bureaucracy, the civil service exams and new rice to support a commercial economy.",
                    "In <b>Dar al-Islam</b>, the Abbasid Caliphate weakened and new Turkic states rose, while Muslim scholars advanced science. In South and Southeast Asia, Hindu, Buddhist and Muslim states competed and traded.",
                    "The Mexica and Inca built tribute and labor empires, African states such as Mali grew rich from trade, and Europe was organized by feudalism and the Catholic Church."],
                   [("A Chinese official earns his post by passing tests on Confucian texts. What system is this?", ["Officials chosen by merit", "Based on the classics"], "The civil service examinations")],
                   ["Confusing the mit’a (Inca labor service) with the encomienda (later Spanish labor grants).",
                    "Thinking all of Dar al-Islam was ruled by one caliph; by 1200 power had split among regional states.",
                    "Mixing up the Swahili city-states (East Africa) with Mali (West Africa)."]),
           M._f(("What does The Global Tapestry cover?", "States and societies from 1200 to 1450 in East Asia, Dar al-Islam, South and Southeast Asia, the Americas, Africa and Europe."),
                ("Why did Song China’s economy grow?", "Champa rice fed more people, the Grand Canal and paper money helped trade, and a strong bureaucracy kept order."))),
    "w2": (M._body(["Trade networks — the <b>Silk Roads</b>, the <b>Indian Ocean</b> and <b>trans-Saharan</b> routes — linked Afro-Eurasia and grew with new technology such as the compass, the lateen sail and the camel saddle.",
                    "The <b>Mongol Empire</b> conquered much of Eurasia, then protected trade (the Pax Mongolica) and moved people, ideas and technology across it.",
                    "Exchange spread religions such as Islam and Buddhism, crops such as Champa rice — and diseases, including the <b>Black Death</b>."],
                   [("Ships sail east across the Indian Ocean in summer and return in winter. What do they rely on?", ["Seasonal wind patterns", "Predictable sailing times"], "The monsoon winds")],
                   ["Thinking the Mongols only destroyed; they also protected trade and moved skilled workers.",
                    "Mixing up the dhow (Arab lateen-rigged ship) and the junk (Chinese ship).", "Forgetting that diseases traveled the same routes as goods."]),
           M._f(("What does Networks of Exchange cover?", "The Silk Roads, the Mongol Empire, Indian Ocean and trans-Saharan trade, and the cultural and environmental effects of exchange from 1200 to 1450."),
                ("How did Islam spread to Southeast Asia?", "Mostly through Muslim merchants and Sufi teachers along Indian Ocean trade routes, as in Melaka."))),
    "w3": (M._body(["From 1450 to 1750, land-based empires grew with <b>gunpowder</b>: the Ottoman, Safavid and Mughal empires, Qing China, Tokugawa Japan and Russia.",
                    "Rulers used bureaucracies, tax systems, military elites such as the janissaries, religion and monumental buildings to <b>legitimize and consolidate</b> power.",
                    "Religion shaped politics: the Sunni Ottomans fought the Shi’a Safavids, and the Protestant Reformation split Europe."],
                   [("Christian boys from the Balkans are taken to be trained as soldiers and officials. What is this Ottoman system?", ["Recruits loyal to the sultan", "Trained as janissaries"], "The devshirme")],
                   ["Confusing the Safavids (Shi’a, Persia) with the Ottomans (Sunni, Anatolia).",
                    "Thinking Akbar forced Hindus to convert; he practiced tolerance and ended the jizya.", "Mixing up zamindars (Mughal tax collectors) and daimyo (Japanese lords)."]),
           M._f(("What does Land-Based Empires cover?", "The expansion and administration of land-based empires from 1450 to 1750 and how rulers legitimized their power."),
                ("Why are the Ottoman, Safavid and Mughal states called gunpowder empires?", "They used cannons and firearms to conquer territory and keep control."))),
    "w4": (M._body(["New maritime technology and state support let Portugal, Spain and later the Dutch, English and French build <b>maritime empires</b>.",
                    "The <b>Columbian Exchange</b> moved crops, animals and diseases between hemispheres, and the <b>Atlantic slave trade</b> supplied labor for plantations.",
                    "American silver flowed to China, joint-stock companies built trading empires, and colonized and enslaved peoples resisted European control."],
                   [("Silver from Potosí is shipped to Manila to buy Chinese silk. What trade is this?", ["Across the Pacific", "Linking the Americas and Asia"], "The Manila galleon trade")],
                   ["Thinking European empires in Asia controlled large territories early on; most were trading-post empires.",
                    "Forgetting that the Columbian Exchange went both ways.", "Confusing mercantilism with free trade."]),
           M._f(("What does Transoceanic Interconnections cover?", "Maritime exploration, the Columbian Exchange, maritime empires, the Atlantic slave trade, global trade and resistance from 1450 to 1750."),
                ("Why did so much silver go to China?", "The Ming required taxes in silver and Chinese goods were in great demand, so American silver flowed to China."))),
    "w5": (M._body(["<b>Enlightenment</b> ideas of natural rights and popular sovereignty inspired the American, French, Haitian and Latin American revolutions and new ideologies such as liberalism and nationalism.",
                    "The <b>Industrial Revolution</b> began in Britain thanks to coal, iron, rivers, capital and new machines, then spread to Western Europe, the United States, Japan and Russia.",
                    "Industrial societies saw new classes, harsh factory conditions and reform movements, including labor unions and socialism."],
                   [("Formerly enslaved people defeat French armies and create a new nation in 1804. What is this?", ["The colony was Saint-Domingue", "Led by Toussaint Louverture"], "The Haitian Revolution")],
                   ["Saying the French Revolution gave women equal rights; it did not.", "Confusing Creole independence leaders with peninsulares.",
                    "Thinking Japan industrialized through private business alone; the Meiji state led the effort."]),
           M._f(("What does Revolutions cover?", "The Enlightenment, revolutions from 1750 to 1900, nationalism and the Industrial Revolution and its effects."),
                ("Why did industrialization begin in Britain?", "Britain had coal and iron, rivers and canals, capital from trade, a labor supply from enclosure and a stable government that supported business."))),
    "w6": (M._body(["Industrial states sought raw materials and markets, leading to the <b>new imperialism</b>: the Scramble for Africa, British rule in India and spheres of influence in China.",
                    "Colonized peoples <b>resisted</b> through wars, religious movements and new nationalist organizations, as at Adwa and in the Boxer Rebellion.",
                    "Export economies and global <b>migration</b> grew, including indentured labor from India and China, while host countries passed laws to restrict migrants."],
                   [("European powers meet to set rules for claiming African territory without African leaders present. What is this?", ["Held in 1884–1885", "It sped up colonization"], "The Berlin Conference")],
                   ["Thinking all of Africa was colonized; Ethiopia and Liberia stayed independent.", "Confusing the Opium Wars with the Boxer Rebellion.",
                    "Treating indentured servitude as slavery; it was contract labor for a set time, though often harsh."]),
           M._f(("What does Consequences of Industrialization cover?", "The causes and effects of imperialism from 1750 to 1900, resistance, global economic development and migration."),
                ("How did technology help imperialism?", "Steamships, railroads, the telegraph, quinine and machine guns let industrial powers conquer and control distant lands."))),
    "w7": (M._body(["Nationalism, militarism, alliances and imperial rivalry led to <b>World War I</b>, a total war that reshaped borders and ended four empires.",
                    "Revolutions in Russia, China and Mexico and the <b>Great Depression</b> shaped the interwar years, as fascist and communist states rose.",
                    "<b>World War II</b> brought total war, the Holocaust and other atrocities, and ended with the United Nations and two superpowers."],
                   [("Britain and France let Germany take the Sudetenland in 1938 to avoid war. What policy is this?", ["Giving in to demands", "At Munich"], "Appeasement")],
                   ["Saying the Treaty of Versailles created the United Nations; it created the League of Nations.",
                    "Confusing collectivization (farms) with the Five-Year Plans (industry).", "Thinking the Mexican Revolution was communist; it focused on land reform and national control of resources."]),
           M._f(("What does Global Conflict cover?", "Global conflict from 1900: World War I, the interwar years and the Depression, revolutions, World War II and mass atrocities."),
                ("Why did the Depression help fascism?", "Unemployment and fear led many people to support leaders who promised order, jobs and national strength."))),
    "w8": (M._body(["After 1945 the <b>Cold War</b> divided the world between the United States and the Soviet Union, with alliances, an arms race and proxy wars.",
                    "<b>Decolonization</b> freed most of Asia and Africa, sometimes through negotiation and sometimes through war, and many new states joined the Non-Aligned Movement.",
                    "Communist China went through the Great Leap Forward and the Cultural Revolution before Deng’s reforms, and the Cold War ended with the Soviet collapse in 1991."],
                   [("Leaders of India, Egypt and Indonesia refuse to join either superpower’s bloc. What is this group?", ["Neutral in the Cold War", "Grew from the Bandung Conference"], "The Non-Aligned Movement")],
                   ["Thinking decolonization was always peaceful; Algeria, Kenya and Vietnam fought wars.",
                    "Confusing NATO (Western) with the Warsaw Pact (Soviet).", "Mixing up the Great Leap Forward (economic, 1958) and the Cultural Revolution (political, 1966)."]),
           M._f(("What does Cold War and Decolonization cover?", "The Cold War, decolonization, new states, communist China, proxy wars and the end of the Cold War."),
                ("Why did the Soviet Union collapse?", "A weak economy, the costs of the arms race and Afghanistan, and Gorbachev’s reforms that loosened control all played a part."))),
    "w9": (M._body(["Since 1900, <b>science and technology</b> — antibiotics, the Green Revolution and the internet — changed health, food and communication, but also brought pollution and climate change.",
                    "<b>Globalization</b> grew through free trade, multinational corporations and organizations such as the WTO and the European Union.",
                    "People pressed for <b>rights</b>: civil rights, women’s rights, the end of apartheid and human rights, while popular culture spread worldwide."],
                   [("New wheat and rice varieties and fertilizer double harvests in India and Mexico. What is this?", ["High-yield crops", "Raised food production"], "The Green Revolution")],
                   ["Thinking globalization helped everyone equally; it also caused job losses and inequality.",
                    "Confusing the IMF (loans in crises) with the WTO (trade rules).", "Forgetting the environmental costs of the Green Revolution."]),
           M._f(("What does Globalization cover?", "Science and the environment, economic globalization, global institutions, rights movements and global culture since 1900."),
                ("What are the effects of globalization?", "More trade and growth, cheaper goods and faster communication, along with job losses in some places, inequality and cultural change."))),
}
