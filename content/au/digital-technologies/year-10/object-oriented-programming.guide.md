## Penguin parade

On Phillip Island hundreds of little penguins come out of the sea every evening. The rangers know many of them by their microchip. Each one has a number, a weight and a burrow. Each one can **do** the same things: come ashore, get weighed, feed its chicks. A form that's the same for all, and then hundreds of filled-in ones: that's **class** and **object**.

```py
class Penguin:
    def __init__(self, chip, grams):
        self.chip = chip
        self.grams = grams

    def eat(self, fish):
        self.grams = self.grams + fish

    def info(self):
        return f"{self.chip}: {self.grams} g"

a = Penguin(101, 1050)
b = Penguin(102, 980)
a.eat(200)
print(a.info())
print(b.info())
---
101: 1250 g
102: 980 g
```

::: What's what?
? *Penguin*, *a*, *grams*, *eat*, *__init__*
= class, object (instance), attribute, method, constructor
:::

::: Why didn't *b* get heavier?
= *self* is the one in front of the dot. With *a.eat(200)* self is a
:::

!draw 520 190 ; r 180 8 160 74 #f3f8f5+#0b7a43 8 ; t 260 28 "Penguin" 15 #0b7a43 ; t 260 48 "chip, grams" 13 #222 ; t 260 68 "eat(), info()" 13 #222 ; r 40 122 170 56 #fff8ec+#c98a1b 8 ; t 125 145 "a: 101, 1250 g" 14 #222 ; t 125 166 "object" 12 #a86c0b ; r 310 122 170 56 #fff8ec+#c98a1b 8 ; t 395 145 "b: 102, 980 g" 14 #222 ; t 395 166 "object" 12 #a86c0b ; > 225,84 150,119 #888 "" 3 ; > 295,84 370,119 #888 "" 3 | One class, two objects with their own values.

## Forgotten self

::: What's wrong here?
```text
def eat(self, fish):
    grams = grams + fish
```
= *grams* would be a local variable that doesn't even exist. Everything that belongs to the penguin needs *self.*
:::

## Don't touch it from outside

*a.grams = −500*. Python lets you. That's why you hide the attribute and only allow the way through a method that **checks**: **encapsulation**.

```py
class Penguin:
    def __init__(self, grams):
        self.__grams = grams

    def get_grams(self):
        return self.__grams

    def set_grams(self, g):
        if 500 <= g <= 2500:
            self.__grams = g
            return True
        return False

p = Penguin(1050)
print(p.set_grams(-500), p.get_grams())
print(p.set_grams(1100), p.get_grams())
---
False 1050
True 1100
```

::: What use is that in a big program?
= A wrong value can only have come in at **one** place. You know where to look
:::

## Children inherit

A chick's a penguin, too, but with something extra.

```py
class Bird:
    def __init__(self, name):
        self.name = name
    def call(self):
        return "..."
    def intro(self):
        return self.name + " says " + self.call()

class Kookaburra(Bird):
    def call(self):
        return "koo-koo-ka-ka"

class Magpie(Bird):
    def __init__(self, name, swoops):
        super().__init__(name)
        self.swoops = swoops
    def call(self):
        return "quardle oodle"

for b in [Kookaburra("Jack"), Magpie("Maggie", True)]:
    print(b.intro())
---
Jack says koo-koo-ka-ka
Maggie says quardle oodle
```

- *intro* is only there once, and both have it: **inheritance**.
- *call* has been **overridden**.
- The loop doesn't ask what sort of bird it is. Each one knows how to call: **polymorphism**.

::: What would *Bird("X").intro()* give?
= X says ...
:::

::: Is it "is a" or "has a"?
? a) wombat – animal b) burrow – penguin c) ferry – boat d) motor – ferry
= a) is a: inherit b) has a: attribute c) is a d) has a
:::

## When is it worth it?

For ten lines: no. If many things of the same kind each have their own state (players, accounts, sensors), then yes.

## Your colony

Design a class for a wildlife park: at least 3 attributes (one hidden, with a check), 3 methods, 2 subclasses that override one of them. First on paper as a box diagram. Then make a list of six animals, and one loop in which each one does something different.
