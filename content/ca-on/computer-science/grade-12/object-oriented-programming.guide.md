## Why put data and functions in one box?

Imagine a program for a canoe rental in Algonquin Park with separate lists: names, seats, renters, days. To hand back canoe 7 you have to change four lists at the same place. Forget one, and the program is wrong without telling you. With objects, each canoe carries its own data **and** knows what can be done with it.

```py
class Canoe:
    def __init__(self, name, seats):
        self.name = name
        self.seats = seats
        self.renter = None

    def rent(self, who):
        if self.renter is not None:
            return self.name + " is out already"
        self.renter = who
        return who + " takes " + self.name

    def bring_back(self):
        self.renter = None

loon = Canoe("Loon", 2)
heron = Canoe("Heron", 3)
print(loon.rent("Mika"))
print(loon.rent("Sam"))
print(heron.rent("Sam"))
---
Mika takes Loon
Loon is out already
Sam takes Heron
```

| Word | In the program |
| class | Canoe, the plan |
| object, instance | loon and heron |
| attribute | name, seats, renter |
| method | rent, bring_back |
| constructor | `__init__`, runs when Canoe("Loon", 2) is called |
| self | the object that was asked |

If *self* seems mysterious, read `loon.rent("Mika")` as “Loon, rent **yourself** to Mika.”

## Encapsulation: ask, don’t grab

What if some code simply writes loon.renter = "Sam"? Then the check in rent() is skipped, and two people stand at the dock with one canoe. Encapsulation means that other code goes **through the methods**. In Python an underscore says “please keep out”:

`self._renter = None`

Python doesn’t lock the door. Java does, with the word *private*. The idea is the same: one place where the rule is checked.

## Inheritance: is a, or has a?

```py
class Boat:
    def __init__(self, name):
        self.name = name

    def info(self):
        return self.name + " is a boat"

class Kayak(Boat):
    def info(self):
        return super().info() + " with a double paddle"

class Raft(Boat):
    pass

for b in [Kayak("Otter"), Raft("Log")]:
    print(b.info())
---
Otter is a boat with a double paddle
Log is a boat
```

- Raft has no method of its own, so it uses the one it **inherited**.
- Kayak **overrides** info(), and asks its parent for the first half with super().
- The loop doesn’t care which kind of boat it gets. It says info() to each, and each answers in its own way. That is **polymorphism**.

Test every inheritance with a sentence. *A kayak **is a** boat*: good. *A canoe **is a** renter*: nonsense. A canoe **has a** renter, so that’s an attribute.

::: Is a or has a?
? A team, a goalie, a player, a jersey number
A goalie is a player: inheritance
A team has players: a list as an attribute
A player has a jersey number
= Only Goalie(Player) uses inheritance
:::

## A trap with lists

```py
class Team:
    roster = []
    def add(self, name):
        self.roster.append(name)

a = Team()
b = Team()
a.add("Noor")
print(b.roster)
---
['Noor']
```

Noor joined team a, and there she is in team b! The list was made **once, for the class**, and all objects share it. Move `self.roster = []` into `__init__`, and each team gets its own. <!--wrong-->

## UML: a class on a sticky note

| Canoe |
| name, seats, renter |
| rent(who), bring_back() |

Three boxes: name, attributes, methods. Before you write a class, draw it. If you can’t fill the third box, you may not need a class. A dictionary would do.

## Design something with your class

Plan the classes for a hockey league: league, team, player, goalie, game. Say for each arrow *is a* or *has a*. Then decide who should be responsible for counting the points. The team? The game? The league? There is more than one good answer. What counts in ICS4U is that you can defend yours.
