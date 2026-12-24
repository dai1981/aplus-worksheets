## Where should the fire crew go first?

Dry lightning over the Snowy Mountains: 40 strikes in one hour, six crews. Nobody can think about 40 fires, wind, roads, water and sleep at the same time. So the problem's made smaller. That's just what this topic's about.

| Tool | Question | Here |
| **abstraction** | What may I leave out? | colour of the trucks, names of the creeks |
| **decomposition** | Which small problems are in it? | find – rate – send – check |
| **algorithmic thinking** | Which steps, in which order? | if wind > 40 and houses within 5 km: first |

::: Which tool is it?
? a) A fire is a dot with a wind speed and a distance to houses. b) One team writes the map, another one the messages. c) *Repeat every 10 minutes: read the wind, sort the list, send.*
= a) abstraction b) decomposition c) algorithmic thinking
:::

## Leave out the right things

A map in a train shows stations and lines, but no hills and no real distances. For the train it's perfect; for a hike it'd be dangerous. An abstraction isn't right or wrong, but **fit for a purpose** or not.

::: What stays in?
? An app shows whether the pool's full. What do you need: a) number of people inside b) their names c) the maximum d) the water temperature e) opening hours
= a, c, and e. No names: that's even a matter of privacy. Temperature: nice, but for another question
:::

## From the top down

!tree Fire_app(Get_data(Map,Wind),Rate(Far?,Risk),Send(Pick,Text)) | A structure diagram: every box is a small problem.

You stop splitting when a box can be written as **one function** and tested alone.

::: What's wrong with this split?
? *School timetable: Monday / Tuesday / Wednesday / Thursday / Friday*
= Those are five times the same problem. Better: rooms, teachers, subjects, check for clashes
:::

## What goes in, what happens, what comes out

::: Fill in the table
? a) smart watch counts steps b) parking machine c) speed camera
= a) in: movement / process: count the peaks / out: number. b) in: time, coins / process: hours × price − paid / out: ticket, change. c) in: two times and a distance / process: distance ÷ time, compare with the limit / out: photo or nothing
:::

## An algorithm, three languages

**In words:** Go through all the fires. Remember the most dangerous one so far.

```text
best = first fire
for each fire
    if danger of fire > danger of best then
        best = fire
output best
```

```py
fires = [("Talbingo", 55), ("Adaminaby", 80), ("Khancoban", 62)]
best = fires[0]
for f in fires:
    if f[1] > best[1]:
        best = f
print(best[0])
---
Adaminaby
```

::: Why not start with *best = 0*?
= With danger it'd work. But with temperatures of −8, −3 and −5, zero would win although it isn't in the list. Always start with the **first real value**
:::

::: How often is it compared with 40 fires?
= 39 useful comparisons (our Python does one more: the first with itself). With 80 fires twice as many
:::

## Right isn't yet good

Two algorithms can both be correct. Then you ask: Which one takes fewer steps? Which one can somebody else understand? What does it do with an **empty** list? (Ours: crash at *fires[0]*.)

## Your emergency

Take a real problem at your school: the queue at the canteen, lost property, who sweeps up. 1. Write down 10 facts and cross out the ones that don't matter. **Reason?** 2. A structure diagram with at least 6 boxes. 3. One box as an algorithm in words and as code. 4. Swap, and look for a case in which it goes wrong.
