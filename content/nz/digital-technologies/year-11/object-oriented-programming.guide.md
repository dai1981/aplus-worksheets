## A waka is not just a number

You are programming a race. Each waka has a name, a position and a crew that gets tired. With lists you need *names*, *positions*, *energies*, and you have to be careful never to mix up the places. It would be nicer if each waka looked after **itself**.

```py
class Waka:
    def __init__(self, name):
        self.name = name
        self.position = 0
        self.energy = 10

    def paddle(self):
        if self.energy > 0:
            self.position = self.position + 3
            self.energy = self.energy - 4

red = Waka("Red")
blue = Waka("Blue")
for i in range(4):
    red.paddle()
blue.paddle()
print(red.position, red.energy)
print(blue.position, blue.energy)
---
9 -2
3 6
```

| Word | Here |
| class | Waka, the plan |
| object (instance) | red, blue |
| attribute | name, position, energy |
| method | paddle |
| constructor | \_\_init\_\_, runs when you write Waka("Red") |

::: Trace red
? Write down position and energy after each call.
= 3 and 6. 6 and 2. 9 and −2. The fourth call does nothing, because −2 > 0 is false
? Is −2 sensible?
= No. The test should be *energy >= 4*. The object looks after its own rules, so you mend it in one place
:::

## self is "this one here"

*red.paddle()* means: carry out *paddle*, and *self* is *red*. Each object has its own position. If you forget *self.* and write *position = position + 3*, Python looks for an ordinary variable and complains.

## Keep out: encapsulation

If anybody may write *red.position = 9999*, the race is over. So the inside is private, and there are methods for what is allowed.

```py
class Tank:
    def __init__(self, size):
        self.__size = size
        self.__litres = 0

    def add(self, amount):
        if amount > 0:
            self.__litres = min(self.__size, self.__litres + amount)

    def get_litres(self):
        return self.__litres

t = Tank(100)
t.add(70)
t.add(50)
t.add(-20)
print(t.get_litres())
---
100
```

::: Three calls
? Why 100, and not 120 or 100 − 20?
= After 70 come 50, but only 30 fit. The −20 is refused by the *if*
? What would you have to change if one day the tank counts in gallons inside?
= Only the inside. Whoever uses *add* and *get_litres* notices nothing
:::

The two underscores are a clear "hands off". Python does not lock the door completely, but everybody knows what it means.

## Inheritance: like that, but with something extra

```py
class Bird:
    def __init__(self, name):
        self.name = name

    def move(self):
        return self.name + " flies"

class Kiwi(Bird):
    def move(self):
        return self.name + " walks, and quickly"

for b in [Bird("Tūī"), Kiwi("Kiwi")]:
    print(b.move())
---
Tūī flies
Kiwi walks, and quickly
```

- *Kiwi* **inherits** the name and the constructor.
- It **overrides** *move*.
- The loop calls *move()* on all, and each does it in its own way. That is **polymorphism**.

::: Is a, or has a?
? *Kiwi and Bird. Waka and Paddler. Ute and Vehicle. Car and Engine.*
= Is a: inheritance. Has a: an attribute that is a list. Is a. Has a
:::

If "a … is a …" sounds odd when you say it aloud, then inheritance is the wrong tool.

## Do I need it?

For a program of forty lines, no. Classes are worthwhile when you have **many of the same kind** with a state of their own: players, bookings, sensors. In an assessment nobody asks for classes just because. Use what makes your program clearer.

## At home

Model something that you know: a hen (age, eggs today, *lay()*), a phone plan (data left, *use(mb)*, *top_up()*). First write the methods as a wish list from the outside: what should one be able to say to it? Only then think about the inside.

## Try it yourself

1. Give the waka a method *rest()* that brings back 3 energy, but never more than 10.
2. Make a class *Sprinter* that inherits from *Waka*, moves 5 and uses 6.
3. Let three waka race with random turns to 30. Who wins most often in a thousand races? What do you change to make it fair?
