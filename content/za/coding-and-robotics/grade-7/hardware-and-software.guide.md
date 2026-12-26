## If you can drop it on your foot

**Hardware** can be touched: board, wheel, cable. **Software** cannot: it is the instructions. A robot without software is a toy car without a battery. Software without hardware is a recipe without a kitchen.

## A robot has senses, a brain and muscles

| Part of you | Part of the robot | Name |
| eyes, skin, ears | camera, touch sensor, microphone | **input** |
| brain | microcontroller | **processing** |
| muscles, voice | motors, LEDs, buzzer | **output** |
| memory | flash memory | **storage** |

This table is the most important one in robotics. Whatever you build, look for these four.

::: Sort them
? A robot vacuum cleaner has: a bumper with a switch, a wheel motor, a chip, a beeper.
= bumper: input; chip: processing; motor and beeper: output
:::

## Actuator: a word for things that do something

Things that turn electricity into movement are called **actuators**: motor, servo, pump. A **servo** turns to a certain angle and holds it, good for an arm. An ordinary **motor** just goes round and round, good for wheels.

::: Motor or servo?
? A barrier must go up by 90 degrees and stay there.
= a servo
:::

## Same thing at the computer

Keyboard, mouse, microphone, webcam: in. Screen, speakers, printer: out. A **touch screen** can do both. A flash drive is neither, it is storage: things only *lie* there.

The question that helps: *Which way are the data going, into the machine or out to me?*

::: Microphone or speaker?
? They look alike and are even built alike. Which is which?
= The microphone turns sound into data (input); the speaker turns data into sound (output).
:::

## Two kinds of software

- **System software** keeps the machine running: Windows, Android, drivers.
- **Application software** is what you want to do something with: drawing, writing, playing, coding.

On a small robot board there is often no operating system at all. *Your* program is the only one, and it runs as soon as the battery is connected.

::: System or application?
? (a) the program with which you write your code (b) the driver which lets the computer recognise the robot
= (a) application (b) system
:::

## CPU, RAM and the drive

The **CPU** carries out instructions one after another. **RAM** holds what is open now and forgets it when the power goes. The **drive** keeps things. Your program lies on the drive, is loaded into RAM and carried out by the CPU.

::: Power cut
? You were just writing code and had not saved for ten minutes. The lights go out.
= The last ten minutes are lost: they were only in RAM.
:::

## Look after it

Batteries out when the kit goes back into the cupboard. Do not hold a motor fast while it is running, as it will overheat. Never connect plus directly to minus: that is a **short circuit**. And before you touch cables, take the battery off.

## Invent a creature

Draw a robot that solves a problem in *your* street: it finds potholes, waters the vegetable garden, carries school bags. Mark every sensor in blue, every actuator in red, the controller in green. Write beside each sensor *what* it measures and beside each actuator *when* it does something. If you find a red part to which no blue part tells anything, ask yourself: how does it know when it is its turn?
