## The hall caretaker

In a community hall there are the kapa haka group, a wedding, table tennis and the blood bank. None of them has to think about the others, because there is a caretaker: he gives out the keys, shares out the rooms, switches on the heating, and throws out whoever stays too long. The **operating system** is the caretaker of a computer.

| Job | In the hall | In the computer |
| memory management | who gets which room | which program gets which part of the RAM |
| multitasking | timetable | tiny slices of CPU time |
| peripherals | he knows the old boiler | drivers |
| user management | who has which key | accounts and rights |
| file management | the store room | folders, names, rights |
| user interface | the notice board | windows, touch, commands |

::: Which job is it?
? *Two people with their own desktops. / The new webcam works at once. / Music goes on playing while you write. / A program has crashed, and the others run on.*
= Users. Peripherals. Multitasking. Memory management: each has its own room, so the damage stays inside
:::

## At the same time? Not quite

::: Slices
? One core, 4 programs, 5 ms each in turn. How often does each have its turn in one second?
= One round is 20 ms, so 1000 ÷ 20 = 50 times. To you it looks smooth
? And with 100 programs?
= A round takes half a second: twice a second each. Now it stutters. (In reality most of the 100 are asleep and give their turn away.)
:::

## Windows or commands?

| | Graphical | Command line |
| easy to begin with | yes | no |
| do the same to 300 files | clicking 300 times | one line |
| needs | memory, a screen | hardly anything |

Whoever looks after servers mostly types. Whoever edits photos does not want to.

## Utilities: broom, spanner, spare key

- **Encryption**: a lost laptop is only a lost laptop.
- **Compression**: smaller for sending and storing.
- **Backup**: the spare key.
- **Anti-malware**: compares with known pests and watches for odd behaviour.
- **Defragmentation**: puts the pieces of a file back beside each other.

!cells A B A C A B C C noidx / A A A B B C C C noidx | Before and after: the arm of the disk no longer has to jump

::: And with an SSD?
? Why do you **not** defragment there?
= It has no arm. Each place is reached equally fast. You gain nothing and use up writes, of which it has only so many
:::

## Full or incremental?

Everything is 400 GB, and 5 GB changes each day.

::: One week
? Full backup every day for 7 days: how much? Full on Sunday, then only what has changed?
= 7 × 400 = 2800 GB. 400 + 6 × 5 = 430 GB
? On Saturday evening the disk dies. What do you need in each case?
= Only the last one. Or Sunday's **and** all six small ones; if one of them is damaged, you have a gap
:::

Saving is cheaper with the second, and getting it back is easier with the first. Many people do both: full once a week or month, small ones in between.

## System or application?

::: Decide
? *A spreadsheet. A printer driver. A backup tool. A web browser. The operating system.*
/ Ask: does it serve me, or does it serve the machine?
= Application. System. System. Application. System
:::

## The end of support

Every operating system stops getting updates one day. The computer still works on the day after. But from then on, every new hole stays open for ever.

::: What do you advise?
? Koro's laptop is ten years old and gets no more updates. He uses it for photos and for the bank.
= Do not go on banking with it. Look at whether another, free operating system runs on it (many old laptops wake up with Linux), or let him do the bank on a phone that still gets updates. The photos can stay, with a backup
:::

This is a decision in which reliability, security, cost and rubbish all pull in different directions. Good answers name all four.

## At home

Find out for each device at your place: which operating system, which version, until when does it get updates? Make a list with dates. It is a favour that your family will only notice when others have trouble.

## Try it yourself

1. Look at the list of running processes. Look up three whose names tell you nothing.
2. Plan the backups for a sports club with 80 GB, of which 1 GB changes each week. How much space for a year? Where does the second copy lie?
3. Which of the caretaker's jobs does a phone do more strictly than a PC? *(Rights: each app has to ask for the camera, contacts and location.)*
