## Friday, 12 May 2017

At midday screens in hospitals all over England turn red. *"Oops, your files have been encrypted!"* It wants about £230 per computer. Doctors go back to pen and paper. Some 19,000 appointments are cancelled. The program is called **WannaCry**.

In the evening Marcus Hutchins, 22, sitting in his bedroom in Devon, finds a strange web address in the code. It belongs to nobody. He buys it for about eight pounds, and all over the world the program stops spreading. It had kept asking: "Does this address exist?" As soon as the answer was yes, it switched itself off.

::: What sort of malware was it?
? It locked files and asked for money. It also jumped from computer to computer by itself, without anybody clicking.
= **Ransomware** and a **worm** in one
:::

::: What would have protected the hospitals?
? The hole in Windows had been known, and there had been an update for it for two months.
= Installing the **update**. And a **backup** that is not connected to the network
:::

## The family of malware

| Name | How it gets around | Picture |
| **virus** | hangs on to a file; you must open it | a cold: you pass it on |
| **worm** | travels alone through the network | mice in the walls |
| **trojan** | pretends to be something nice | the wooden horse of Troy |
| **spyware** | keeps quiet, and watches | somebody looking over your shoulder |
| **ransomware** | locks your files | a kidnapper |

::: Name it
? a) A free game that secretly records your key presses. b) A document that infects every other document on your disk once you open it.
= a) a trojan that carries spyware (a *keylogger*) b) a virus
:::

## Defence like a castle

One wall alone is never enough. Castles have a moat **and** a wall **and** guards **and** a keep.

!flow firewall ; malware_scan ; access_rights ; backup | Whoever gets over the first obstacle is standing in front of the next.

- **Firewall**: guards the gate. It checks who may go in and out. It does not clean anything inside!
- **Anti-malware**: compares files with a list of known offenders.
- **Access rights**: a pupil may not change marks. So a stolen pupil’s password can’t either.
- **Encryption**: whoever steals the file sees only a jumble.
- **Backup**: the last line. If all else fails, you start again.

::: Which layer?
? a) A laptop with patients’ data is left on a train. b) A stranger from outside knocks at port after port. c) Your younger brother wants to install something.
= a) encryption b) firewall c) access rights
:::

## The weakest link has two legs

- **Phishing**: the net is thrown out for thousands.
- **Spear phishing**: a letter just for you, with your name.
- **Shouldering**: looking over your shoulder at the PIN.
- **Tailgating**: slipping in behind you with a box in their arms: "Could you hold the door?"

::: Politeness or security?
? A man in a high-vis jacket wants to go into the server room: "The head sent me."
= Be friendly, and check: "I’ll just ring the office." Real engineers know that, and wait
:::

## Brute force, in numbers

::: How much does a longer PIN help?
? 4 digits, 6 digits. A machine tries 100 a second.
10,000 ÷ 100 = 100 seconds
1,000,000 ÷ 100 = 10,000 seconds, nearly 3 hours
= That is why phones lock after a few wrong tries: then the 100 per second are no use
:::

## Black, white, and what the law says

**Penetration testers** break in for a living, with a contract in their hand. Without permission exactly the same thing is a crime: **Computer Misuse Act 1990**. That includes "just having a look" at an account that isn’t yours.

::: Allowed?
? You notice that you can read other pupils’ reports if you change a number in the web address.
= Stop, don’t look at any more, don’t tell it around, and report it to the teacher. That makes you useful, not guilty
:::

If you like puzzles of this kind: the National Cyber Security Centre runs **CyberFirst**, with courses and competitions for people of your age.
