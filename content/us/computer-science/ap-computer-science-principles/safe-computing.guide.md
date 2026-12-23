## PII: puzzle pieces of your identity

**Personally identifiable information** is everything that identifies you, alone or together with other pieces: name, address, Social Security number, phone number, fingerprint, date of birth, medical data.

::: Harmless on their own?
? A profile shows: first name, a picture with the school jersey, "Happy 16th to me!" with a date, and a photo from the front door with a house number. What can a stranger put together?
= Name, school, exact date of birth, address. That is nearly enough to pretend to be this person. **Together, pieces say more than each one alone.** And what is once on the internet can hardly be taken back.
:::

PII also has advantages: a shop knows your size, a map your way home. It is not about never giving any away, but about *deciding* consciously.

*What pages know without asking you:* IP address, approximate location, device, search history, time spent. **Cookies** remember you when you come back.

## Authentication: three kinds of evidence

| Something you … | Examples |
| **know** | password, PIN |
| **have** | phone, key card |
| **are** | fingerprint, face |

**Multifactor** means: at least two *different kinds*.

::: Is it multifactor?
? (a) password and PIN (b) password and code by text message (c) fingerprint and face (d) bank card and PIN
= (a) no: both know. (b) yes. (c) no: both are. (d) yes: have and know.
:::

## Strong passwords

Easy for you to remember, hard for others to guess, and used only *once*.

::: Rank them
? Dragonpencil!81#, Lucas2010, password1, Jj#9
Length first, then variety, then "can it be guessed?"
= Dragonpencil!81# is the strongest: 16 characters, two unconnected words, signs. Jj#9 has everything, but only 4 characters. Lucas2010 stands on every profile. password1 falls in the first second.
:::

## Two ways to encrypt

**Symmetric:** *one* key locks and unlocks. Fast. But how do you get the key to the other person without anybody seeing it?

**Public key:** *two* keys. With the **public** one everybody can encrypt; only the **private** one can decrypt.

!flow Ben takes Ana's PUBLIC key ; locks the message ; sends it over the internet ; Ana opens it with her PRIVATE key | An open padlock is given to everybody. Only Ana has the key to it.

::: Which key?
? You want to send your bank a secret message. With which key do you encrypt?
(a) your private (b) your public (c) the bank's public (d) the bank's private
Only the bank should be able to open it. For that its private key must fit.
= (c). You do not even *know* (d), and with (a) or (b) the bank's key would not fit.
:::

**But is this really the bank's key?** That is confirmed by a **certificate authority**, like an office that issues ID cards. It gives out *digital certificates*, and the browser checks them. That is what is behind the "s" in https. (The lock says: the connection is encrypted, and it leads to *this address*. It does not say that the owner of the address is honest!)

## The attackers' toolbox

| Name | What it does |
| **virus** | attaches itself to a program, and copies itself when that is run |
| **malware** | umbrella term for all harmful software |
| **phishing** | tricks you into giving away data yourself |
| **keylogger** | records every key you press |
| **rogue access point** | a Wi-Fi of a stranger that looks genuine; he reads along |

::: Which attack?
? (a) "Your package could not be delivered. Click here and enter your card number." (b) At the airport there are two networks: *Airport_WiFi* and *Airport_WiFi_Free*. (c) On a library PC somebody has put a small adapter between the keyboard and the computer.
= (a) phishing (b) possibly a rogue access point (c) keylogger
:::

## What to do?

- **Updates** close known holes. That is why they are the best protection per minute.
- **Antivirus software** finds known malware. It never finds everything.
- **Permissions:** does a calculator need your contacts?
- **Attachments and links** only if you expected them. In case of doubt type the address yourself.
- In foreign Wi-Fi no banking.

::: "It looks official"
? Logo, correct spelling, your name: does this prove that the mail is genuine?
= No. Logos can be copied, and names can be bought. Look at the sender's address and at where the link *really* leads. And: honest companies never ask for your password.
:::

## Exam traps

- Encryption prevents others from *reading*, not from *stealing* or *deleting*.
- The public key can really be public. It is no mistake if everybody knows it.
- Multifactor makes break-ins *more difficult*, not impossible.

**Security check for today, 15 minutes:** (1) turn on two-factor login for your email, since all other passwords can be reset there. (2) Install waiting updates. (3) Take permissions away from three apps. (4) Search for your own name. What would a stranger find out?
