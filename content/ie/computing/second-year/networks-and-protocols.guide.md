## Saying “over”

People who talk by radio at sea say *over* when they have finished and the other may speak. Nothing in the radio forces them to. They have agreed on it, because without a rule both would talk at once. An agreed set of rules for exchanging messages is a **protocol**. Computers have dozens, one for each job.

| Job | Protocol | Remember it like this |
| fetch a web page | HTTP | an open postcard |
| fetch it so that nobody can read along | HTTPS | the same card in a sealed envelope |
| send an email | SMTP | S for *send* |
| read mail that stays on the server | IMAP | the same inbox on phone and laptop |
| fetch mail down to one device | POP | taken out of the letter box |
| move files | FTP | F for *file* |
| find the way for a packet | IP | the address on the envelope |
| make sure that everything arrives | TCP | registered post |

The trap in many questions is the pair IMAP and POP. If you read a mail on the bus and it is also marked as read on your computer at home, that is IMAP.

## A photo goes to New York

A photo is not sent in one piece. It is cut into **packets**, and each packet gets the address of the receiver, the address of the sender and a number.

!flow The photo is cut into numbered packets ; Routers pass each packet on, not always the same way ; TCP sorts them and asks again for a missing one ; The photo is whole again

Why so complicated? Because the lines are shared. While your photo travels, thousands of others use the same cable, and no one has to wait until yours has finished. And if one route breaks, the packets take another.

A good part of that journey is under water. Fibre cables run from the west coast of Ireland along the sea bed, and light in the glass needs only about 30 thousandths of a second to cross the Atlantic. The first cable from Valentia Island carried a telegraph message in 1858. The 98 words from Queen Victoria took about sixteen hours.

## The machines on the way

- A **switch** connects devices *inside* one network, for example in a school.
- A **router** connects *different* networks. The box at home does both jobs, and that is why people mix them up.
- A **wireless access point** lets devices join by radio.
- A **network interface card** is the part in the device itself. Its **MAC address** was given to it in the factory. The **IP address** depends on where it is connected at the moment.

Compare: your name stays the same when you move, your postal address does not.

**DNS** is the phone book. You type a name, it finds the IP address.

## Star or mesh?

!net S=90,70,Switch A=20,25 B=160,25 C=20,115 D=160,115 S-A S-B S-C S-D 200x140 | Star: cut one line and only one device is lost. Lose the switch and all are lost.

!net A=100,20 B=30,70 C=170,70 D=55,130 E=145,130 A-B A-C A-D A-E B-C B-D B-E C-D C-E D-E 200x150 | Mesh: every line can fail, there is always a detour. But five devices already need ten lines.

A star is cheap and easy to repair, so nearly every school has one. A mesh costs more and does not give up. The internet is a mixture that behaves like a huge mesh.

## True or false: explain it

1. *The internet and the World Wide Web are the same.* **False.** The internet is the network, with its cables and routers. The web is one thing that runs on it, like email or games.
2. *The cloud is somewhere in the air.* **False.** It is a data centre full of computers, many of them around Dublin, and it needs a lot of electricity.
3. *Wi-Fi is another word for internet.* **False.** Wi-Fi is the radio link to your router. It can work perfectly while the internet is down.

## A small experiment

Ask your teacher for the command `tracert rte.ie` (on a Mac or Linux: `traceroute`). Every line is one router on the way. Then try a site in Australia. Count the lines and look where the times jump: that is an ocean.

## Check yourself

1. You press *send* in your mail program. Which protocol takes the mail to the server?
2. What is the difference between a router and a switch?
3. Packet 3 of 8 is lost. What happens?

*Answers: 1. SMTP. 2. A router joins networks, a switch joins devices in one network. 3. TCP notices the gap and packet 3 is sent again.*
