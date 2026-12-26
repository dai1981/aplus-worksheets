## A computer that waits

A server is not a special metal box. It is a computer that **waits** for questions and answers them. An old PC can be one. What makes it a server is the software: a *network operating system* such as Windows Server or a Linux system, and the **roles** you add.

| Role | Question it answers |
| Active Directory (AD DS) | Who are you, and what may you do? |
| DNS | Which address belongs to this name? |
| DHCP | Which address may I have? |
| file services | Where are my files? |
| web server (IIS) | May I see this page? |
| print services | Whose turn is it at the printer? |
| Remote Desktop | May I work here from far away? |

These are the topics of Quarter 3 of your course, and in nearly this order.

## The order has a reason

1. Install the system, give the server a **name** and a **static IP address**. A post office must not move every week.
2. AD DS and DNS come together. The domain needs names.
3. Then DHCP, files, printers.

If the server itself got its address from DHCP, one day nobody would find it any more.

## DHCP: the clerk at the hotel

A guest arrives, gets a room key for a few days, and gives it back. In the language of the server:

- **Scope:** the rooms from 192.168.10.50 to 192.168.10.199
- **Exclusions:** rooms that are never given out, because printers live there
- **Lease:** how long the key is valid
- **Reservation:** always the same room for the same guest

::: Is the scope big enough?
? .50 to .199, with 10 addresses excluded. 120 PCs and phones.
199 − 50 + 1 = 150
150 − 10 = 140
= enough for 120, but not for a parents’ day with 60 more phones; shorten the lease for guests
:::

## DNS: forward and reverse

*Forward lookup:* name to address. *Reverse lookup:* address to name. If a page opens by its number but not by its name, you do not need to look at the cable any more. It is DNS.

## Active Directory: people, groups, drawers

An **organizational unit** (OU) is a drawer: *Faculty*, *Grade 11*, *Grade 12*. A **group** gives rights to many people at once. Never give rights to a single person. When Ana changes from Grade 11 to Grade 12, you move her into another group, and all her rights are correct in one step.

**Least privilege:** everybody gets exactly what the work needs. A learner may save in an own folder. Nobody but the administrator installs programs. And the administrator uses a normal account for reading mail.

## Folders that follow you

With **folder redirection**, your *Documents* lie on the server. You sit down at PC 7 today and at PC 23 tomorrow, and your files are there. A **mapped drive** gives a shared folder a letter, such as Z:. For the teacher it means one single place for the backup.

## Ports: the doors

| Port | Service |
| 21 | FTP |
| 22 | SSH |
| 25 | SMTP |
| 53 | DNS |
| 80 and 443 | HTTP and HTTPS |
| 3389 | Remote Desktop |

A firewall opens only the doors that are needed. 3389 open to the whole world is an invitation. Use a VPN in front of it.

## A server for the class

If you have no spare computer, use a **virtual machine**: a computer inside a computer. You can break it, restore it, and nobody in the office notices. Make a plan for your school: which OUs, which groups, which folders? Who may read, who may write? Show it to a teacher from another subject. If she understands it, it is a good plan.
