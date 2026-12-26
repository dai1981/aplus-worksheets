## A phone rings at dinner time

“Sir, I am speaking from your bank. Your KYC has expired and your account will be closed in one hour. I am sending you an OTP, please read it to me.”

No virus is involved. Nobody has broken into the bank. The whole attack is made of three things: a name you trust, a clock that is running and a small request. This is **social engineering**, and it is far more common than the hooded figure at a green screen.

| What was said | The trick behind it | What a calm person does |
| “I am from your bank” | borrowed trust | rings the number printed on the card |
| “in one hour” | hurry, so that you do not think | waits; a real bank gives time |
| “read me the OTP” | asks for the key itself | never says it; the bank does not need it |

An OTP is the bank asking “is this really you?”. If you read it out, you have answered yes on behalf of a stranger.

## Malware: name it by what it does

The Class IX syllabus of CBSE names viruses and adware. The questions above use a few more names. Do not learn them as a list; ask how each one arrives and what it wants.

| Name | How it gets in | What it does |
| Virus | fixed to a file that you open | copies itself into other files |
| Worm | through the network, alone | spreads without any help from you |
| Trojan | you install it, thinking it is useful | opens a door for others |
| Spyware | often together with a free app | watches and reports, for instance your keys |
| Adware | with free programs | shows advertisements again and again |
| Ransomware | often through an attachment | locks your files and asks for money |

::: Virus or worm?
? A program spreads from PC to PC in a school lab at night, when nobody is using the machines. Which of the two is it?
A virus needs somebody to open the infected file.
At night nobody opens anything, yet it spreads.
= a worm
:::

## One attack, one answer

Protections are not a pile in which more is always better. Each closes a particular door.

- A **firewall** looks at the traffic that comes and goes. It cannot help if you give away your password by phone.
- **Anti-malware** knows the patterns of bad files. It must be updated, for new ones appear every day.
- **Encryption** makes stolen data unreadable. It does not stop the theft.
- **Two-factor authentication** asks for something you know and something you have. A stolen password alone is then useless.
- **A backup** is the answer to ransomware. The files are locked, but you own a second copy, kept apart from the computer.
- **Updates** repair the holes that attackers already know.

!flow Password is stolen ; Site asks for an OTP ; Thief has no phone ; Login fails | Why a second factor helps, and why the OTP must never be read out

## Why length beats cleverness

A program that tries every possible password is called a **brute-force attack**. Look at how the work grows.

| Password | Number of possibilities | At a million tries a second |
| 4 digits | 10⁴ = 10,000 | a hundredth of a second |
| 8 digits | 10⁸ = 100,000,000 | 100 seconds |
| 8 small letters | 26⁸, about 209 billion | about 2.4 days |
| 12 small letters | 26¹², about 95 million billion | about 3,000 years |

Four more letters turned days into thousands of years. But this holds only for letters chosen without a pattern. “password” has eight letters and is among the first words that are tried, and so are names, birthdays and `cricket123`.

A phrase that only you would put together is long and can still be remembered: four odd words, a number and a sign. Use another one for each important account, because a leak at a game site should not open your mail.

## The Caesar questions

Some questions above ask you to shift letters. The rule is old and weak, but it shows what a **key** is. With key 5, R is replaced by W, and after Z you go on with A.

::: Go round the end of the alphabet
? Encrypt the word YAK with a shift of 3.
Y is followed by Z, A, B, so it becomes B.
A becomes D, and K becomes N.
= BDN
:::

## If it has already happened

1. Ring **1930**, the national helpline for financial cyber fraud, as soon as you can. The sooner the banks know, the better the chance of holding the money.
2. Block the card or the UPI account through the bank’s own app or number.
3. Keep the messages, numbers and screenshots. Do not delete them out of shame.
4. File the complaint on **cybercrime.gov.in**.
5. Tell a grown-up. Clever people are cheated every day, and silence helps only the cheat.

## Family drill for one evening

Play the call from the beginning of this page with your parents and grandparents. You are the “bank officer”; they practise one sentence: “I will ring the bank myself.” Say it aloud until it comes without thinking, in whichever language is spoken at home.
