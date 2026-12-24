## How to tear a study apart, politely

This is your last year of general science. In a few years you may have forgotten the formula of ammonia. But you will vote, choose a doctor, read headlines and decide about a loan. For all this you need one skill: to look at data and ask, **"Does it really follow from this?"** We practise it on graphs, on risks and on claims.

## The gradient: what a line says

> **gradient = rise ÷ run = change in y ÷ change in x**, and it has a **unit**: y-unit per x-unit.

!draw 360 226 ; - 50,184 340,184 K 3 ; - 50,184 50,14 K 3 ; - 50,184 320,40 B 3 ; o 98 162 5 R ; o 140 133 5 R ; o 194 112 5 R ; o 248 74 5 R ; o 296 55 5 R ; ~ 125,144 275,144 G 3 ; ~ 275,144 275,64 G 3 ; t 200 162 "run: 5 kg" 14 G ; t 314 110 "rise:" 14 G ; t 314 126 "49 N" 14 G ; t 96 24 "weight (N)" 13 ; t 200 206 "mass (kg)" 13 ; t 200 222 "49 ÷ 5 = 9.8 N per kg" 14 D | The gradient is not just a number. Here it *is* the strength of gravity.

::: Units give away the meaning
? What does the gradient mean? a) distance (m) against time (s) b) gas (mL) against time (min) c) cost ($) against energy (kWh)
Divide the units.
= a) m/s: speed. b) mL/min: rate of reaction. c) $/kWh: the price of electricity
:::

**Three rules**

1. Take two points **on the line**, not two of your measured points.
2. Take them *far apart*. Then a reading error of half a square matters less.
3. If it is a *curve*, the gradient changes. Draw a tangent, or give the average over a section.

And the **intercept** on the y-axis? If a line that "should" start at zero cuts the axis at 2 N, your spring balance has probably not been set to zero. A *systematic error* has shown itself.

## Correlation: direction and strength

| Points | Name | Example |
| close to a rising line | strong positive | height and arm span |
| widely scattered, but rising | weak positive | fertiliser and yield on many farms |
| falling | negative | altitude and temperature |
| cloud | none | shoe size and reaction time |
| clear bend | **not linear** | watering: too little is bad, too much as well |

*Careful with the last one:* the computer says "correlation nearly zero", and yet there is a clear connection. **Always look at the graph first.**

::: Look for three explanations
? In towns with more doctors, more people die each year. Should we get rid of doctors? Find the hidden variable, and a fair way to compare.
Large towns have more doctors *and* more people, and therefore more deaths.
= Compare deaths *per 100 000 people*, and people of the same age. Then the link often turns round
:::

### When may you say "it causes"?

- Best: a **controlled experiment** with groups by chance.
- If this is not possible (you can't order people to smoke): many different studies agree; the cause comes *before* the effect; *more* cause gives *more* effect; there is an explanation *how*; and other explanations have been ruled out. That is how smoking was convicted.

## Risk: hazard is not risk

**Hazard** = what could do harm. **Risk** = how *likely* and how *bad*. A shark in the aquarium is a hazard with almost no risk.

| Hazard | What could happen | Likely? | Bad? | Control |
| hot acid | burns | possible | serious | use cold, dilute acid; glasses |
| glass tube | cut | possible | minor | wet it, hold it with a cloth |
| collecting water at a creek | drowning, snakes | unlikely | very serious | pairs, firm ground, shoes, first-aid kit |
| extension cord near a sink | electric shock | unlikely | deadly | move the experiment, safety switch |

The best control is always to *take the hazard away*. Glasses come last, not first:

!flow remove_it ; replace_it ; protect_by_design ; wear_protection | From the strongest to the weakest measure.

::: Improve this control
? "Hazard: Bunsen burner. Control: be careful."
"Be careful" can't be checked.
= "Tie back hair, clear paper from the bench, burner off or on a yellow flame if nobody uses it, know where the fire blanket is"
:::

## Evaluate the method, not the result

"Our experiment was good because our hypothesis was right." **No!** A bad method can give the expected result by luck, and a good one a surprise.

Use this scheme for each weakness: **What? → How does it affect the result? → How to do it better?**

::: From two marks to six
? The time of *one* swing of a pendulum was measured by hand: 1.4 s. Evaluate.
What? The reaction time is about 0.2 s.
Effect? 0.2 ÷ 1.4 = about 14% uncertainty.
Better? Time 20 swings (28 s) and divide by 20.
= The same 0.2 s is now shared among 20 swings: 0.2 ÷ 28, less than 1%. *A cheap trick with a great effect*
:::

::: Does the conclusion go too far?
? "Plants under blue light grew 12% taller. So blue light is best for all plants." Tested: 6 bean plants, 2 weeks, 2 colours.
All plants? Only beans. Best? Only two colours compared. Certain? Six plants.
= "In our test, bean plants under blue light grew 12% taller than those under green light in two weeks. With so few plants it may be chance."
:::

## Primary and secondary data

*Primary:* you measured it yourself. *Secondary:* others did (Bureau of Meteorology, CSIRO, Atlas of Living Australia). Secondary data let you see 100 years or a whole continent. But you have to ask **how** they were made.

::: Has it really got hotter?
? A weather station stood on a meadow in 1920. Today there's a car park around it. The values rise. What do you check?
Asphalt stores heat: this could imitate a rise.
= Compare with stations in the country and with sea temperatures. This is what the Bureau does. The rise is seen there as well
:::

**Citizen science** gives data nobody could collect alone. In the *Aussie Bird Count* hundreds of thousands of people count birds in October for 20 minutes. *Weakness:* people count where they live and like to report rare birds. *Strength:* millions of sightings, the same way every year. Good scientists know both.

## The claim checker

Take the claim **"Magnetic bracelets cure back pain. 9 out of 10 customers are satisfied!"**

| Question | Answer |
| Compared with what? | with nothing. Back pain often goes away on its own |
| Who was asked? | *customers*. Those who were disappointed sent it back |
| What was measured? | "satisfied", not "without pain" |
| How would it work? | the iron in blood is hardly attracted by magnets |
| Who earns money? | the one who did the survey |

And a *fair* sentence at the end: "This does not prove that it is useless. It proves that this survey can't show that it works."

### Trick graphs

- The y-axis starts at 95 instead of 0: a tiny difference looks huge.
- Only the years that fit are shown.
- Two y-axes, stretched until the lines agree.

## When the experts were wrong, and how it came out

For a long time babies were laid to sleep on their *tummies*. It sounded sensible. Around 1990, researchers in Tasmania and elsewhere asked *before* an illness occurred how babies slept, and followed thousands of them. Babies on their tummies died of sudden infant death far more often. After the campaign "Reducing the Risks" from 1991, the deaths in Australia fell by around 80% over the following decades. **Data that were collected cleanly, and the courage to change an opinion**: that is science at its best.

## Knowledge with a home

If you research on Country, you need more than a hypothesis. Ask: *Whose land is it? Whose knowledge? Who profits? Who decides what is published?* In the 2000s a foreign cosmetics company sought a patent on uses of the *Kakadu plum*, a fruit that people in the north of Australia have known and used since long before cosmetics companies existed. After objections in Australia the application here was withdrawn. Today there are contracts in which communities have a share from the start.

## Your big project

1. **Question:** small enough for four weeks. Not "Is water healthy?", but "How does the caffeine in cola affect the reaction time of 16-year-olds within 30 minutes?"
2. **What is known?** Three good sources.
3. **Hypothesis** with *because*.
4. **Plan** + risk table + consent.
5. **Pilot test** with two people. *Something always goes wrong. Better now.*
6. **Data**, mean ± uncertainty, graph, gradient.
7. **Evaluate** with What–Effect–Better.
8. **Conclusion** that does not go one step further than your data.

*A last tip:* on the evening before, give your report to someone who hates science. If they understand what you did and why, it is good.
