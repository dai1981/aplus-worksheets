## The bouncer at the ghost train

"You must be **taller than 120 cm**." He holds the stick next to you. There are only two ways: in, or not in. He does not ask your name, or whether you are nice. He checks **one** thing.

```blocks
if height > 120
  say In you go!
else
  say Sorry, next year!
```

::: Who gets on?
? Ela 131 cm, Finn 119 cm, Grace 120 cm
131 > 120 is true. 119 > 120 is false. 120 > 120 is false! <!--wrong-->
= Only Ela. Grace is *exactly* 120: not taller
:::

## The crocodile and the edge

**>** is "more than", **<** is "less than". The sign itself is the edge where most mistakes happen. So always test **three** numbers: one below, the edge itself, one above.

::: Test the edge
? *if age < 5 then ticket is free.* Try 4, 5 and 6.
4 < 5 true; 5 < 5 false; 6 < 5 false <!--wrong-->
= Only the 4-year-old is free. If five-year-olds are to be free as well, we must write *age < 6*
:::

## One way or two?

| if … then | if … then … else |
| do something *extra*, or nothing | do *one* of two things |
| If it is cold, put on a hat. | If it is dry, walk. Else take the bus. |

::: With or without *else*?
? a) When you touch a coin, you get a point. b) A door shows green if it is open, and red if it is shut.
= a) without: if you don’t touch it, nothing happens b) with
:::

## The question must sit in a loop

```blocks
when flag clicked
if touching coin
  change score by 1
```

::: Why does it never count?
= The computer asks *once*, right at the start, in a split second. You are not touching the coin yet. Then the program is over
:::

```blocks
when flag clicked
forever
  if touching coin
    change score by 1
    hide coin
```

Now it asks again and again, many times a second.

## Make a quiz

```blocks
ask What is the capital of Wales?
if answer = Cardiff
  change score by 1
  say Correct!
else
  say Not quite. It is Cardiff.
```

::: Play computer
? Score is 3. The player types *Swansea*. What is the score afterwards, and what does she see?
= Still 3. "Not quite. It is Cardiff."
:::

::: A tricky player
? Somebody types *Cardif*. Is that right for the computer?
= No! To the computer it is a different word. A good quiz could also offer buttons A, B, C
:::

## A question in a question

Is it raining? If yes: is it windy too? Then an umbrella is no use, so put on a raincoat.

!chart Start ; ?Raining? => Look_outside:_windy? => Go_without ; Go_out | First one question, then the next.

::: Decide
? The rule: *If it rains: if it is windy, take a coat, else an umbrella. Else take nothing.* a) rain, no wind b) wind, no rain c) both
= a) umbrella b) nothing c) coat
:::

## Selection at home

Look for ifs around you. The fridge: *if the door is open, switch on the light*. The heating: *if it is colder than 19 degrees, heat*. The toilet cistern: *if it is full, stop*.

::: Invent one
? A rule for a plant that waters itself.
= *If the soil is dry, open the tap for 3 seconds, else wait.* All in a *forever* loop
:::
