## Every map lies a little

Peel an orange and try to press the peel flat. It tears. The same thing happens when you want to turn a round Earth into a flat page. You must stretch, squeeze, or cut. The only question is: *which lie do you accept?*

| Projection | Stays right | Goes wrong | Good for |
| **Mercator** (1569) | angles and shapes | size near the poles | steering a ship |
| **Gall-Peters** | area | shapes look pulled down | comparing sizes |
| **Robinson** | nothing perfectly | everything a little | a map on the classroom wall |
| **Azimuthal** (polar) | distance from the center | the edges | flights over the Arctic |

::: Greenland against Africa
? On a Mercator map Greenland looks as big as Africa. In reality Africa has 30.4 million km², and Greenland has 2.2 million km². How many times does Greenland fit into Africa?
30.4 ÷ 2.2 ≈ 13.8
= Almost 14 times!
:::

When you see a world map, always look first at Greenland and Antarctica. If they are huge, do not compare any sizes.

## Latitude and longitude without mixing them up

**Lat**itude: think of the steps of a **lad**der. They lie flat, one above the other. **Long**itude lines are all equally *long*, from pole to pole.

!draw 364 206 ; o 94 100 78 #e6f0fa+B ; e 94 100 78 10 none+R ; e 94 60 67 8 none+#888 ; e 94 140 67 8 none+#888 ; t 94 196 "latitude: N or S" 13 R ; o 270 100 78 #e6f0fa+B ; e 270 100 40 78 none+#888 ; e 270 100 12 78 none+G ; - 270,22 270,178 G 3 ; t 270 196 "longitude: E or W" 13 G | Red: the equator, 0°. Green: the prime meridian, 0°, through Greenwich in London.

Say the latitude first, then the longitude. New York is at 41° N, 74° W.

::: Find the mistake
? A student writes for a city: 120° N, 30° E. Without a map you know that this is wrong. Why?
= Latitude goes only up to 90°. He probably swapped the two: 30° N, 120° E is near Hangzhou in China.
:::

One degree of latitude is always about **69 miles** (111 km). One degree of longitude is 69 miles only at the equator. In Alaska it is about half, and at the pole zero, because the lines meet there.

::: Measure with degrees
? Denver lies at 40° N and El Paso at 32° N, almost straight south. How far is it?
40 − 32 = 8, and 8 × 69 = 552
= About 550 miles
:::

## Scale: large is small

This confuses everybody. A **large-scale** map shows a *small* area with many details, such as a city map at 1:10,000. A **small-scale** map shows a *large* area, such as the world at 1:100,000,000. Think of the fraction: {1/10000} is larger than {1/100000000}.

::: Three ways to give a scale
? A hiking map has the scale 1:24,000. How many feet is one inch on the map?
24,000 inches ÷ 12 = 2,000 feet
= 2,000 feet, a bit less than half a mile
:::

## Time zones: 360 degrees in 24 hours

360 ÷ 24 = 15. So every 15 degrees make one hour. Going east, the clock is *later*, going west *earlier*. If you forget which, remember that the sun reaches Tokyo before it reaches Texas.

::: Call a friend
? It is 6 p.m. in Los Angeles (120° W). What time is it in Cairo (30° E) by the sun?
From 120° W to 30° E are 120 + 30 = 150 degrees. 150 ÷ 15 = 10 hours, going east.
= 4 a.m. on the next day. Better send a message.
:::

In reality borders bend the lines. China is as wide as the U.S. and has *one* time. India is a half hour off. At the **International Date Line** near 180° you lose or win a day.

## Which map for which question?

| Your question | Map |
| Where are the borders? | political |
| Where are the mountains? | physical |
| How steep is the trail? | **topographic**, with contour lines: close together means steep |
| How many people per square mile? | **choropleth**, in shades of color |
| Where exactly are the cases of an illness? | **dot** map |
| Size of countries by their income? | **cartogram** |

### Choropleth maps can fool you

The same numbers look dramatic or harmless, depending on where the mapmaker puts the steps between colors. And large empty states look more important than small crowded ones. "Land does not vote. People do."

## GPS, GIS, and satellites

- **GPS** answers: *Where am I?* Your phone listens to at least four satellites and compares the times of their signals.
- **Remote sensing** answers: *What does it look like from above?* You can see burned forests or sick fields.
- **GIS** answers: *What has it to do with each other?* It puts layers on top of each other like transparent sheets.

::: The first GIS was made of paper
? In 1854 cholera killed hundreds of people in London. The doctor John Snow put two layers on one map: every death as a dash, and the water pumps. What did he see?
= The dashes were crowded around *one* pump in Broad Street. The handle was removed. Bad water, not bad air, carried the disease.
:::

**Try it yourself:** Choose three layers for the question "Where should our town build a new playground?" Say for each layer what it would show. (For example: where children live, which land is empty, where the traffic is dangerous.)
