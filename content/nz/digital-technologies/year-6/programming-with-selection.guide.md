## The heater in the hen house

Ten chicks sit in a box in Room 14. A small computer measures the temperature once a minute. What should it do?

```blocks
if temperature < 30
  heater on
else
  heater off
```

::: Three minutes
? It measures 28, then 30, then 33. What does the heater do?
= On. Off, because 30 is not less than 30. Off
:::

## Change first, ask later

```blocks
set temperature to 27
change temperature by 4
if temperature < 30
  say "Brr"
else
  say "Cheep"
```

::: Which word?
? Write down the new value **before** you look at the question.
= 27 + 4 = 31. Is 31 less than 30? No: "Cheep"
? And if the change is 2?
= 29 < 30 is true: "Brr"
:::

Whoever checks with the 27 gets it wrong. A program always uses the value of **now**.

## On, off, on, off

At exactly 30 degrees the heater will click all the time: 29.9 on, 30.1 off, 29.9 on. That wears it out. Real heaters have **two** numbers.

!chart Start ; ?Colder_than_29? => Heater_on => Look_again ; ?Warmer_than_32? => Heater_off => Leave_it_alone ; End

::: Between the two
? It is 30.5 degrees. What happens?
= Neither question is true, so nothing changes. If it was on, it stays on
:::

## Choices inside a loop

Selection becomes strong when it is asked again and again.

```blocks
set eggs to 0
repeat 5
  look into the next nest
  if there is an egg
    change eggs by 1
say eggs
```

::: Five nests
? The nests hold: egg, nothing, egg, egg, nothing. How often is the question asked? What does it say?
= Asked 5 times. It says 3
? What if *say eggs* is inside the loop?
= Then it says 1, 1, 2, 3, 3
:::

## Which boxes to tick

A tester wants to see **both** branches at least once, and the edge as well.

::: Choose the tests
? *If age < 13 then "child ticket" else "adult ticket".* Which three ages do you try?
= 12, 13 and one far away, such as 40. Trying 5, 7 and 9 tests only one branch
:::

## Make it: a micro:bit night light

If the light level is under 50, switch on the lamp. Otherwise switch it off. Put it in a loop that runs for ever. Then test it with your hand over the sensor. Is 50 the right number in **your** room? You will have to measure.

## For families

Look for things at home that decide by themselves: the fridge light, the heat pump, the jug that turns itself off. Ask "What does it measure? What is its number? What happens exactly at that number?" Your child can answer the first two, and the third one makes everybody think.
