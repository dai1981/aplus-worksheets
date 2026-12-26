## The doctor does not begin with surgery

A mother brings a computer: “It is broken.” A beginner reaches for the screwdriver. A technician asks: *What exactly happens? Since when? What was done before? Was there a brownout?* Half of the diagnosis is listening.

## Six steps

1. **Identify the problem.** Ask, look, listen, smell. Save the data if you can.
2. **Make a theory** of the most probable cause. The simple ones first.
3. **Test the theory.** Change **one** thing at a time.
4. **Plan and act.**
5. **Check the whole system**, not only the part you have repaired.
6. **Document it.**

Change three things at once and the computer runs again? Congratulations, but you do not know why. Next month you will stand before the same riddle.

## Symptom and suspicion

| Symptom | Look here first |
| nothing at all: no light, no fan | outlet, cord, switch at the back, power supply |
| fans turn, screen is black, beeps | RAM, then graphics |
| turns off after some minutes | heat: dust, fan, dry paste |
| wrong date after each unplugging | CMOS battery |
| clicking, files disappear | hard disk: save the data **now** |
| shuts down when something is plugged in | short circuit in that device |
| laptop: dark picture, visible with a flashlight | backlight or LCD cable |

!tree Any_light_or_fan?(Any_picture?(Look_at_software,Check_RAM_and_monitor),Outlet_works?(Test_the_PSU,Find_the_brownout)) yn | Three questions sort most cases into four drawers.

## Swap to be sure

You think it is the RAM? Put in a module that **surely works**. If the fault goes away, the theory is right. If it stays, you have lost two minutes and not two thousand pesos. Every good workshop has a small box with tested parts.

::: It runs with one module
? A PC with two RAM modules does not start. With only the left one it starts, with only the right one it does not.
test the right module in the left slot
it fails there, too: the module is bad; it works there: the slot is bad
= the cross-check separates part from place
:::

## Laptops are different

Battery out or disconnected first. Many screws, of different lengths. Ribbon cables with tiny locks that break if you pull without opening them. Take a photo of each layer. The course names the usual jobs: LCD, keyboard, battery, RAM, SSD. A **swollen battery** is a danger of fire. Do not press it, do not pierce it, do not throw it into the household trash. Bring it to a collection point for e-waste.

## Preventive is cheaper

| Every … | Do |
| week | malware scan, look at the free space |
| month | updates, clean keyboard and screen, check cables |
| three months | dust out of fans and vents, test the backup |
| year | battery of the UPS, thermal paste if it runs hot |

In a province with an unstable supply, an **AVR** evens out the voltage and a **UPS** gives you minutes to save and shut down. In a thunderstorm the best protection costs nothing: pull the plug, and the cable of the router as well.

## The network tools

`ping` asks: are you there? `ipconfig` shows your own settings. `tracert` lists the stations on the way. `nslookup` tests names. `netstat` shows open connections. Learn to say what each one **proves**, not only how it is typed.

## The job order form

Quarter 4 asks for it, and customers judge you by it: name and date, unit and accessories, the complaint in the customer’s own words, what you found, what you did, parts and labor, signature. Write so that a stranger can understand it in a year. “Fixed” is not a report.

## Role play

One of you is the customer and knows the secret fault (written on a card). The other may only ask questions and order tests. How many do you need? Then change roles, and make the customer impatient. That is the real examination.
