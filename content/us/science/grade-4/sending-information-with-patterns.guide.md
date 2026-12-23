## Talking without words

Your friend lives across the street. It is evening. You have no phone, but you have a flashlight. How can you tell her "Come over"? You need a **pattern** that both of you understand. For example: two short flashes mean "yes", one long flash means "no".

This is called a **code**. A code has two sides:

- the **sender** turns the message into a pattern (*encodes* it),
- the **receiver** turns the pattern back into the message (*decodes* it).

If only one of them knows the code, it does not work.

!flow The message: YES ; A pattern: 2 short flashes ; It travels: light ; The message again: YES | The idea is the same for a flashlight, a radio, and a phone.

## You know many patterns already

| Pattern | What it means |
| red traffic light | stop |
| school bell, three times | maybe: fire drill |
| a whistle in a game | stop the play |
| a phone that buzzes | someone calls |
| a blinking arrow on a car | it will turn |

## Morse code

About 180 years ago people could send only one thing through a long wire: current on, current off. How can you send words with only on and off? Samuel Morse and his helper Alfred Vail made a code with **short** (•) and **long** (—) signals.

| Letter | Code | Letter | Code |
| A | • — | N | — • |
| E | • | O | — — — |
| I | • • | S | • • • |
| T | — | M | — — |

E and T are the shortest ones. Why? They are used most often in English. So messages go faster.

::: Decode
? What does it say? — / • / • —
— is T. • is E. • — is A.
= TEA
:::

::: Encode
? Write the word SON.
S is • • •, O is — — —, N is — •
= • • • / — — — / — •
:::

The slash shows where one letter ends. When you send it with a light, you make a **pause**. Without a pause you cannot tell what is meant: • — could be A, or it could be E and then T!

## Only two signs: 0 and 1

Computers use a code with two signs, too: **1** for on and **0** for off. With them they can send letters, pictures, and music.

Here is a picture in this code. 1 means "fill in the square". 0 means "leave it white". There are 5 numbers in each row.

!draw 360 190 ; t 78 40 "0 1 0 1 0" 19 ; t 78 68 "1 1 1 1 1" 19 ; t 78 96 "1 1 1 1 1" 19 ; t 78 124 "0 1 1 1 0" 19 ; t 78 152 "0 0 1 0 0" 19 ; > 150,92 194,92 O "" 4 ; r 216 20 140 140 W+K ; r 244 20 28 28 R- ; r 300 20 28 28 R- ; r 216 48 140 56 R- ; r 244 104 84 28 R- ; r 272 132 28 28 R- ; c #999999 1.2 "M244 20V160M272 20V160M300 20V160M328 20V160M216 48H356M216 76H356M216 104H356M216 132H356" | The numbers turn into a heart.

::: One mistake
? In the third row, the receiver writes 1 1 0 1 1 and not 1 1 1 1 1. What happens to the picture?
= The heart has one white hole in the middle
:::

With more and smaller squares, the picture gets finer. A phone photo has millions of them!

## Which way is best?

There is no best way for everything. It depends on the **criteria**: what must the signal be able to do?

| Way | Works in the dark | Works in noise | Goes through a wall | Range |
| flashlight | yes | yes | no | far, if nothing is in between |
| drum | yes | no | a little | middle |
| flags | no | yes | no | as far as you can see |
| string phone | yes | no | the string must be tight | short |

::: Choose
? Two hikers are on two hills. It is night. A loud waterfall is between them. Which way is best?
Dark: no flags. Noise: no drum.
= The flashlight
:::

::: And now with fog
? The next morning there is thick fog, but the waterfall is dry. Which one now?
Fog blocks light and flags. It is quiet now.
= The drum
:::

## Compare two solutions with data

| | Flashlight | Drum |
| time for "HELP" | 20 seconds | 25 seconds |
| farthest distance | 800 m | 300 m |
| mistakes in 10 tries | 3 | 1 |

::: What is better for what?
? Which one is faster? Which one is safer (fewer mistakes)?
20 is less than 25. 1 is less than 3.
= The flashlight is faster and goes farther. The drum had fewer mistakes.
:::

If the message is very important, mistakes are worse than a few seconds. So say first what matters **most**.

## Make your own code

1. Choose three messages: "Come over", "I can't", "Call me".
2. Make a pattern for each one. Make them really **different**. "3 flashes" and "4 flashes" are easy to mix up.
3. Write a key and give it to a partner.
4. Stand far apart. Send ten messages. Count how many were understood.
5. Then make it better. Longer pauses? A start signal? Send each one twice?

Invent a second way with sound and do the same test. Now you have **two solutions** and numbers to compare them. That is what engineers at a phone company do every day.
