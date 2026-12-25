## A penetration test at a small-town council

The council pays somebody to break in. Officially, with a contract. On day one she walks through the back door behind a smoker. On day two she finds a password on a yellow sticker. On day three, somebody opens her attachment *Staff_parking_2026*. She has not used a single line of clever code.

Her report names what was missing: a locked door, a password rule, and somebody who asks "Who are you here for?"

## Threat and answer

| Threat | What happens | What helps most |
| phishing | somebody is tricked | training, second factor |
| brute force | trying passwords | length, a lock after 5 tries |
| malware | a program does harm | anti-malware, updates |
| denial of service | flooded with requests | filters, spare capacity |
| interception | somebody listens on the way | encryption |
| SQL injection | commands typed into a form | checking the input, prepared queries |
| theft of a device | gone with the bag | encryption, locks |

::: Not everything helps against everything
? The council buys the best firewall. Which of the seven threats does it hardly touch?
= Phishing, theft of a device, and mostly SQL injection as well: it comes in through the front door of the web page, which has to be open
:::

## A DoS attack in numbers

::: Flooded
? A server can answer 2000 requests a second. 50 000 hijacked devices each send one every 5 seconds. What happens?
= 50 000 ÷ 5 = 10 000 a second. Five times too many. Four out of five get no answer, and among them are the real people
:::

If the requests come from many devices, it is called **distributed**: DDoS. The devices are often other people's badly protected cameras and routers. In 2020, the New Zealand stock exchange had to stop trading several days in a row because of one.

## SQL injection, taken apart

A form asks for a name and puts it straight into a query:

```text
SELECT * FROM Members WHERE name = '[what was typed]'
```

::: What if somebody types this?
? `x' OR '1' = '1`
= The query becomes *… WHERE name = 'x' OR '1' = '1'*. One equals one is always true. The table gives out **every** member
? How do you stop it?
= Never glue input into commands. Use queries with placeholders, which treat it only as text. Also check whether a name can look like that at all
:::

(Trying this on a page that is not yours is a crime, even if you only look. Practise on systems that were made for it.)

## Access levels: as little as possible

| | Pay rates | Hall bookings | Settings |
| visitor | – | read | – |
| hall manager | – | read, change | – |
| accounts | read, change | read | – |
| administrator | – | read | change |

::: Why does the administrator not see the pay?
? Discuss.
= Because she does not need it for her work. If somebody takes over her account, that much less is lost. This is the *principle of least privilege*
:::

## Is this password any good?

::: Reckon
? 8 small letters: 26 to the power of 8, about 200 thousand million. A stolen list can be tried at ten thousand million a second. How long?
= About 20 seconds
? And four random words from a list of 7776?
= 7776 to the power of 4 is about 3.7 million thousand million. About 100 hours. With **five** words: about 90 years
:::

And if the same password is used somewhere else, all of these sums are worth nothing.

## And when it has happened?

1. **Stop** it: take the machine off the net, but do not switch it off.
2. **Say so**, at once, to whoever is responsible.
3. **Change** passwords, from a clean device.
4. **Report**. In New Zealand the National Cyber Security Centre (it now includes CERT NZ) takes reports from anybody. If private information about people has got out and could seriously harm them, the Privacy Act 2020 says that the Privacy Commissioner and the people themselves have to be told.

## At home

Do your own harmless test: walk round your home as a stranger. Which screens are unlocked? Where is a password written down? Does the router still have the one it came with? Then mend the **cheapest** hole first.

## Try it yourself

Choose a kura, a dairy or a sports club. Name its three most likely threats and, for each, one measure that costs nothing. Say why you chose this order.
