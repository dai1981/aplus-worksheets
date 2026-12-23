## Attack – how it works – defence

Most marks are given for *pairs*. Learn threat and answer together.

| Attack | How it works | What helps |
| malware | gets installed, does damage or spies | anti-malware, updates, no strange attachments |
| phishing | a message pretends to be from someone you trust | training; check the sender; two-factor login |
| brute force | tries every password | long passwords; lock after 3 to 5 attempts |
| denial of service | floods a server with requests until it gives up | firewall, filters, spare capacity |
| interception | listens in on packets | encryption |
| SQL injection | database commands typed into a form | check the input; keep data and commands apart |

::: Match
? a) A shop’s website can’t be reached on Black Friday; 40,000 devices keep on calling it up. b) In the café someone reads your login. c) `' OR 1=1 --` stands in the log file as a username.
= a) (distributed) denial of service b) interception c) SQL injection
:::

## SQL injection under the magnifying glass

The program builds its question out of pieces:

```text
"SELECT * FROM Users WHERE name = '" + n + "' AND pw = '" + p + "'"
```

::: What comes out if somebody types these?
? n: `Sam`, p: `x' OR '1'='1`
= … WHERE name = ’Sam’ AND pw = ’x’ OR ’1’=’1’. The end is **always true**, so the database lets the stranger in
:::

In 2015 the details of more than 150,000 customers of the telephone company TalkTalk were stolen in just this way. A 17-year-old was one of those behind it. The firm had to pay a fine of £400,000: the hole was old and well known.

::: Two ways to close it
= **Validate** (are quotation marks allowed in a name at all?), and use **parameters**, so that input is never read as a command
:::

## Prevention: say precisely what it does

- **Penetration testing**: experts attack *on behalf of* the owner, find holes, write a report. It *finds*; somebody must still repair.
- **Firewall**: compares packets with rules, and lets them in or not. *Doesn’t remove viruses!*
- **User access levels**: everyone can do only what their work needs. The damage stays small.
- **Encryption**: doesn’t *prevent* theft. It makes what was stolen worthless.
- **Physical security**: locks, cameras, chained laptops. Even the best password doesn’t help if somebody carries off the server.

::: Which one is best here?
? a) A teacher left a USB stick with reports on the bus. b) Office staff keep installing games. c) A firm wants to know how safe it is. d) Somebody walks into the server room as a "window cleaner".
= a) encryption b) access levels c) penetration testing d) physical security (and training)
:::

## How strong is a password?

::: Lower case letters only: each one multiplies by 26
? 4 letters. And 8?
26 × 26 × 26 × 26 = 456,976
456,976 × 456,976 is about 209 thousand million
= At a thousand million guesses a second the first falls at once, the second in about 3½ minutes. With 14 letters it would take about 2,000 years. **Length beats oddness**
:::

::: Why is "P@ssw0rd!" weak, all the same?
= Attackers begin with lists of common passwords, along with the popular swaps. That’s a *dictionary attack*
:::

## Case study for 6 marks

> *A dentist’s surgery with five computers keeps X-rays and patients’ details. Recommend measures.*

::: Collect first
= What is worth protecting? Health data (Data Protection Act!). Who might get at it? Malware by email, a curious visitor at reception, a thief. Measures: staff training against phishing; anti-malware and automatic updates; screens that lock and can’t be read from the waiting area; access levels (reception sees appointments, not findings); encryption; daily backup, kept away from the surgery
:::

::: What makes the difference between 3 and 6 marks?
= Not "anti-virus, firewall, password", but each with **why here**: *"The screen at reception should lock by itself, because patients stand right beside it"*
:::
