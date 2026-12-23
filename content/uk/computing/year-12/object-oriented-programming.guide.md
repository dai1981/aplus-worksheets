## A museum railway

You are to write software for a heritage railway. Engines, carriages, drivers, tickets. You could keep forty lists side by side. Or you ask: *what things are there, what do they know, what can they do?* That is object-oriented thinking.

```py
class Engine:
    def __init__(self, name, water):
        self.__name = name
        self.__water = water

    def get_name(self):
        return self.__name

    def get_water(self):
        return self.__water

    def fill(self, litres):
        if litres > 0:
            self.__water = min(self.__water + litres, 9000)

    def run(self, miles):
        need = miles * 150
        if need > self.__water:
            return False
        self.__water = self.__water - need
        return True

puffer = Engine("Lady Anne", 3000)
print(puffer.run(12), puffer.get_water())
print(puffer.run(12), puffer.get_water())
puffer.fill(20000)
print(puffer.get_water())
---
True 1200
False 1200
9000
```

::: Name the parts
? What is a) `Engine` b) `puffer` c) `__water` d) `fill` e) `__init__`?
= a) class b) object (instance) c) private attribute d) method e) constructor
:::

## Encapsulation: why so much trouble?

::: What could happen without *private*?
? Somebody writes `puffer.water = -500` in line 2,140.
= A boiler explodes, and nobody knows where it comes from. With *private* there is only one door, `fill` and `run`, and that is guarded by rules. The attributes can only be changed in a way that makes sense
:::

A **getter** gives a value out, a **setter** changes it *after checking*. Not every attribute needs a setter: an engine’s name may be fixed.

In the exam language:

```text
class Engine
    private name
    private water
    public procedure new(pName, pWater)
        name = pName
        water = pWater
    endprocedure
    public function getWater()
        return water
    endfunction
endclass

puffer = new Engine("Lady Anne", 3000)
```

## Inheritance: ask "is a …?"

A diesel *is an* engine. It can do everything an engine can, and something else besides.

```py
class Vehicle:
    def __init__(self, name):
        self.name = name
    def sound(self):
        return "..."
    def announce(self):
        return self.name + ": " + self.sound()

class Steam(Vehicle):
    def sound(self):
        return "Choo"

class Diesel(Vehicle):
    def __init__(self, name, power):
        super().__init__(name)
        self.power = power
    def sound(self):
        return "Brrm " + str(self.power)

for v in [Steam("Lady Anne"), Diesel("Bluebell", 350), Vehicle("Coach 7")]:
    print(v.announce())
---
Lady Anne: Choo
Bluebell: Brrm 350
Coach 7: ...
```

::: What happens here?
? *announce* is written only once, in the parent. How does it know what sound to make?
= **Polymorphism**: the same call, `sound()`, does what fits the *object*. *Steam* and *Diesel* have **overridden** the method
:::

::: Why `super().__init__(name)`?
= The parent looks after its own part (the name). If the way it does this is changed later, no child has to be altered
:::

::: "Is a" or "has a"?
? a) Train – carriage b) Buffet car – carriage c) Driver – person d) Driver – licence
= a) has b) is c) is d) has. Only "is" is inheritance. For "has", put an object *into an attribute*
:::

## How to draw it

!draw 440 210 ; r 140 8 160 84 L+K 0 ; - 140,34 300,34 K 1.5 ; - 140,58 300,58 K 1.5 ; t 220 26 "Vehicle" 15 ; t 220 51 "− name" 13 ; t 220 80 "+ sound(), + announce()" 11 ; r 30 130 150 70 Y+K 0 ; - 30,156 180,156 K 1.5 ; t 105 148 "Steam" 15 ; t 105 184 "+ sound()" 13 ; r 260 130 150 70 Y+K 0 ; - 260,156 410,156 K 1.5 ; - 260,177 410,177 K 1.5 ; t 335 148 "Diesel" 15 ; t 335 172 "− power" 12 ; t 335 194 "+ sound()" 13 ; > 105,130 180,94 K ; > 335,130 260,94 K | − means private, + public. The arrow points from the child to the parent.

## Exam: write a class for 6 marks

> *Class* `Ticket` *with private attributes* price *and* used*. When made, the price is handed over and* used *is False. A method* `stamp` *sets* used *to True, and returns whether the ticket had been valid.*

```py
class Ticket:
    def __init__(self, price):
        self.__price = price
        self.__used = False

    def stamp(self):
        if self.__used:
            return False
        self.__used = True
        return True

t = Ticket(12.50)
print(t.stamp(), t.stamp())
---
True False
```

::: What are the marks for?
= class head (1), both attributes private (1), constructor with parameter (1), used = False *without* a parameter (1), check in stamp (1), set and return (1)
:::

## For and against

::: Three pros, two cons
= Pro: classes can be reused; hidden attributes keep mistakes in one place; teams can share out classes. Con: for a small script it is too much ceremony; deep family trees get confusing, since a change at the top hits everyone
:::
