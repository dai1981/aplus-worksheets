## The message that is in a hurry

*“An Post: your parcel could not be delivered. Pay €1.99 within 12 hours or it will be returned.”* Thousands of people in Ireland have had a text like this. Some of them really were waiting for a parcel, and that is the trick: send it to enough people and it will fit somebody’s day.

Look at what the text does not do. It breaks no password and beats no firewall. It works on *you*. This is called **social engineering**, and a false message of this kind is **phishing** (or *smishing* when it comes by SMS).

Three questions unmask most of them:

1. **Did I expect this?**
2. **Does somebody want me to hurry?**
3. **Where does the link really go?** `anpost.com.parcel-fee.example` does not belong to An Post. What counts is the part just before the first single slash, read from the right.

The safe answer is always the same. Do not use the link. Open the real app or type the address yourself, and tell an adult.

## Who is who among the pests

| Name | What gives it away |
| Virus | hides in a file and spreads when you open it |
| Worm | spreads over the network by itself |
| Trojan | looks like something you want, such as a free game |
| Spyware | watches what you type and sends it on |
| Ransomware | locks your files and asks for money |

All of them are **malware**. In May 2021 ransomware hit the computers of the Irish health service. Hospitals went back to pen and paper, and thousands of appointments had to be cancelled. It had begun with one file that somebody opened on one computer.

## Match the lock to the door

No single measure is enough, just as a house needs a lock *and* a roof.

| Danger | What helps | Why |
| guessing your password | a long password, two-factor log-in | too many possibilities, and the thief lacks your phone |
| malware | updates, anti-malware | closes known holes, recognises known pests |
| strangers knocking from outside | a firewall | lets through only what the rules allow |
| ransomware, a broken disk, a spilt drink | a backup | you still have your files |
| somebody listening on the Wi-Fi | encryption (https) | they hear only nonsense |

Examiners love to mix these up. A **firewall** controls the traffic. It does not search your files. A **backup** does not stop an attack. It saves you afterwards. **Encryption** does not prevent stealing. It makes what was stolen useless.

## How long is long enough?

With small letters only, a password of 4 letters has 26 × 26 × 26 × 26 = 456,976 possibilities. A fast computer tries them all in less than a second. Every extra letter multiplies this by 26, so four more letters mean roughly half a million times the work.

That is why four random words such as *kettle-otter-violin-Tuesday* beat *P@55w0rd*, which is on every thief’s list. Do not use the example above, of course. It has now been printed.

And never use one password twice. If a small shop loses its list, thieves try the same mail address and password on the big sites within hours.

## A secret that Caesar kept

Shift each letter by three: A becomes D, B becomes E. *HELLO* turns into *KHOOR*. To read it you go back by three.

```py
secret = "KHOOR"
plain = ""
for letter in secret:
  plain = plain + chr(ord(letter) - 3)
print(plain)
---
HELLO
```

There are only 25 useful shifts, so anybody can try all of them in a minute. It is a nice toy and a bad lock. Real encryption has more keys than there are grains of sand on Inch Strand, by far.

(The little program has a hole. It goes wrong for D, E and F when the shift passes A. Can you mend it?)

## What the law says, and who helps

Getting into somebody’s account without permission is a crime in Ireland, even if the password was “1234” and even if you change nothing. If something happens to *you*, it is not your fault. Keep the message, do not pay, and tell an adult you trust. Illegal content can be reported to Hotline.ie, and a crime to the Garda station.

## Check yourself

1. A program calls itself a photo editor and secretly copies your files. What type of malware is it?
2. Which of these gets your work back after ransomware: a firewall, a backup or a longer password?
3. Decode the word FDW, which was shifted forward by 3.

*Answers: 1. A trojan. 2. The backup. 3. CAT.*
