## Eight wires and a click

Terminating a cable is the job that looks easy and fails most often at the first try. Take your time with the first five. After that your fingers know it.

## The colors

| Pin | T568A | T568B |
| 1 | white-green | white-orange |
| 2 | green | orange |
| 3 | white-orange | white-green |
| 4 | blue | blue |
| 5 | white-blue | white-blue |
| 6 | orange | green |
| 7 | white-brown | white-brown |
| 8 | brown | brown |

Only green and orange change places. Blue and brown never move. Notice pins 3 and 6: one pair is **split** around the blue one. If you simply put pair beside pair, the tester may even show all eight lights, and still the cable will be slow or unstable.

## Step by step

1. Slide the boot over the cable. (Everybody forgets it once.)
2. Remove about 2 cm of the jacket without cutting into the wires.
3. Untwist, straighten, put in order. Hold the plug with the clip **away from you**: pin 1 is on the left.
4. Cut straight, about 1.3 cm long.
5. Push in until you see copper at the front. The **jacket** must reach into the plug; it carries the pull.
6. Crimp firmly. Test.

Keep the twists as long as possible. They are not there to annoy you: they cancel interference.

::: The tester says 1–2–3–5–4–6–7–8
? What has happened?
4 and 5 are exchanged: blue and white-blue
= cut the plug off and make a new one; a crimped plug cannot be repaired
:::

## Straight or crossover?

Same standard at both ends: **straight-through**, for PC to switch, switch to router. A at one end and B at the other: **crossover**, for PC to PC. Many newer devices find out by themselves (*Auto MDI-X*), but the exam wants to know, and old devices too. A cable run should stay under 100 m.

## Now the numbers

Every device needs four entries:

| Entry | Example | Question it answers |
| IP address | 192.168.10.25 | Who am I? |
| subnet mask | 255.255.255.0 | Who is my neighbor? |
| default gateway | 192.168.10.1 | Where is the way out? |
| DNS server | 192.168.10.2 | Whom do I ask for names? |

If the first three numbers are the same under this mask, two computers are neighbors and talk directly. Otherwise the message goes to the gateway.

::: How many fit into a /27?
? The mask ends with 224.
32 − 27 = 5 bits are left for hosts
2^5 = 32; minus network and broadcast address
= 30 devices: enough for a class of 28 and two printers
:::

## Private streets

These ranges are free for everybody inside a house and are not valid outside: 10.x.x.x, **172.16** to **172.31**, 192.168.x.x. If a computer suddenly has 169.254.x.x, it has given itself an address out of despair: it has not found a DHCP server.

## Test in this order

`ipconfig` – do I have a proper address? `ping 127.0.0.1` – is my own network software alive? `ping` gateway – is the way to the door free? `ping 8.8.8.8` – is the internet there? `nslookup` – do names work?

The first failure shows the place of the fault. Write the results into your report. Quarter 2 ends with **documentation**: a map, a label at each end of each cable, a table of the addresses. The technician who comes after you, and it may be you, will be thankful.

## Practice with a clock

Make one meter of patch cable. Note the time and the result of the tester. Do it again tomorrow, and the day after. When three in a row are perfect, write your name on the last one. You will be using it for years.
