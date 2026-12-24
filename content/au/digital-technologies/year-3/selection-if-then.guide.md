## A gate with a brain

At the edge of the paddock there's a clever gate. A calf comes. Weight: 180 kg.

```blocks
if weight > 200 then
  open left gate
else
  open right gate
| Left: to the big ones. Right: back to the young ones.
```

::: Which gate?
? Is 180 more than 200? No, that's false.
= The *else* part: right gate
:::

The question between *if* and *then* is the **condition**. It's either true or false. The gate doesn't know *nearly*.

## The calf that weighs exactly 200

::: Which gate now?
? Is 200 more than 200?
= No! It isn't **more**. So it goes to the right. If the farmer wants it on the left, he has to write *weight > 199*
:::

This is where most mistakes are made: exactly **at the edge**. So test three numbers: one below, one above and the edge itself.

## Only one of the two

Then **or** else: never both. What stands **after** the whole if-block always happens.

```blocks
if raining then
  say "Inside play"
else
  say "Outside play"
ring the bell
| The bell stands below, outside the if.
```

::: What do you hear when it's raining?
= "Inside play", and the bell
:::

## Without an else

*If the water bowl is empty then fill it.* And if it isn't? Then nothing happens. That's fine, too.

::: With or without else?
? a) *If you've got a hat you may play in the sun, otherwise in the shade.* b) *If your lace is undone, tie it.*
= a) with b) without
:::

## Ask again and again

The gate mustn't ask only once but for every calf: *forever: if ...* Without a loop it'd check the first one and then go to sleep.

::: The sleepy lamp
? *When program starts: if dark then light on.* You start it at noon. In the evening nothing happens. Why?
= It asked once, at noon. Put the *if* inside a *forever*
:::

## Hot, or not?

::: Read the program
? temperature is 34. *if temperature > 30 then say "Hat and water" else say "Have fun"*
= "Hat and water"
:::

## Rule machine

Choose a rule in your class or in a sport: *no hat, no play; if the ball goes over the line ...* Write it as *if – then – else* with a condition that you can really **measure** or count. Then your partner tries to break your rule with a case you didn't think of. Which number is exactly at the edge?
