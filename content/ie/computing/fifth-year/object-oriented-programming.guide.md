## One plan, many boats

A boatyard has one plan for a currach and builds twenty from it. Each has a name of its own, its own number of seats and its own scratches. But all of them can be rowed, and all were built from the same drawing.

In programming the plan is the **class** and each boat is an **object**, also called an *instance*.

```py
class Currach:
  def __init__(self, name, seats):
    self.name = name
    self.seats = seats
    self.aboard = 0

  def board(self, people):
    if self.aboard + people <= self.seats:
      self.aboard = self.aboard + people
      return "welcome aboard"
    return "too many"

a = Currach("Naomh Éanna", 4)
b = Currach("Réalt", 3)
print(a.board(3), a.aboard)
print(a.board(2), a.aboard)
print(b.aboard)
---
welcome aboard 3
too many 3
0
```

The last line shows the point. That three people sit in *a* does not matter to *b*. Each object has its own values.

| Word | In the example |
| class | Currach |
| object, instance | a, b |
| attribute | name, seats, aboard: what it **knows** |
| method | board(): what it **can do** |
| constructor | `__init__`: runs once, when an object is made |
| self | “this one”: the object with which you are speaking at the moment |

When you write `a.board(3)`, Python passes *a* in as *self*. So the method has two parameters, although you give it only one value.

(Object-oriented programming is not demanded by the Leaving Certificate. In larger coursework it keeps things tidy, and you will meet it in almost every course afterwards.)

## Encapsulation: hands off my insides

What stops anyone from writing `a.aboard = 50`? Nothing, and the boat sinks. So attributes are made **private** and changed only through methods that check first. In Python two underscores at the front do that, `self.__aboard`, and a small method lets you read it:

```text
def get_aboard(self):
    return self.__aboard
```

It is like a cash machine. You do not reach into the safe. You ask, and the machine checks your PIN and your balance.

## Inheritance: “is a”

A motor boat **is a** boat, but with a tank. You write down only what is new or different.

```py
class Boat:
  def __init__(self, name):
    self.name = name
  def move(self):
    return self.name + " drifts"

class RowingBoat(Boat):
  def move(self):
    return self.name + " is rowed"

class MotorBoat(Boat):
  def __init__(self, name, litres):
    super().__init__(name)
    self.litres = litres
  def move(self):
    self.litres = self.litres - 1
    return self.name + " chugs along"

for boat in [RowingBoat("Lir"), MotorBoat("Áine", 20), Boat("Raft")]:
  print(boat.move())
---
Lir is rowed
Áine chugs along
Raft drifts
```

*Boat* is the parent class (superclass), the others are subclasses. `super().__init__(name)` lets the parent do its part first.

The loop at the end calls the same method three times, and each object answers in its own way. That is **polymorphism**: *many shapes*. The loop does not need to know which kind of boat it has in front of it. If somebody adds a `SailingBoat` tomorrow, the loop stays as it is.

## “Is a” or “has a”?

::: Inherit or not?
? Say the sentence aloud.
A ferry **is a** boat: yes, a subclass.
An engine **is a** boat: nonsense. A boat **has an** engine: an attribute.
A captain **is a** person: a subclass, or simply a person with a role.
= If “is a” sounds wrong, do not inherit.
:::

## From a text to a class

A question often gives you a paragraph. *“A library lends out books. A book has a title and may be on loan. It can be borrowed and returned.”*

- The **nouns** become classes or attributes: Library, Book, title, on_loan.
- The **verbs** become methods: borrow(), give_back().

Then ask of each method: what must be true beforehand? A book that is on loan cannot be borrowed. That is your *if*.

## Where people slip

- They forget `self.` and so make a local variable that is gone at the end of the method.
- They forget the brackets: `a.board` names the method, `a.board(1)` calls it.
- They say *class* and mean *object*. You can row a boat. You cannot row a plan.

## Check yourself

1. `c = Currach("Dún", 6)`. What is the value of c.aboard?
2. Which word describes a subclass replacing a method of its parent?
3. A class `Stall` for a market has a list of goods. Is *Goods* a subclass of *Stall*?

*Answers: 1. 0. 2. Overriding. 3. No. A stall has goods.*
