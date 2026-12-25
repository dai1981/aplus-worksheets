## The box behind the TV

It blinks, it is warm, and everybody calls it "the Wi-Fi". In truth it is several devices in one case, and the exam wants them separately.

| Device | Its job | Without it |
| modem | translates the signals of the provider’s line | no internet |
| router | passes packets between home and internet | no way out |
| switch | joins the wired devices | no cable connection |
| access point | joins the wireless devices | no Wi-Fi |

Each phone or laptop also has a **network interface controller (NIC)**. It is the part that actually puts bits on the cable or into the air.

(With fibre broadband the box of the provider has another name, but its place in the chain is that of the modem.)

::: Find the faulty part
? At home the laptop on the cable is online. All phones have lost the connection.
the cable way works, so modem, router and switch are fine
only wireless devices are affected
= The wireless access point
:::

That is how to answer all such questions: which way still works? Everything on that way is innocent.

## Why cut a message into pieces?

A photo does not travel as one block. It is cut into **packets**. Each has a **header**, like the label on a parcel, with the address of the sender, the address of the receiver and a number.

- If a packet gets damaged, only this one is sent again, not the whole photo.
- Many people can share a line, as their packets take turns.
- Packets may take different ways and arrive in the wrong order. The number puts them right.

::: How many packets?
? 3200 bytes, at most 1000 bytes of data in each packet
3200 ÷ 1000 = 3.2
three full packets are not enough, and there are no "0.2 packets"
= 4 packets, the last one is only partly filled
:::

You always round **up** here. In Python:

```py
def packets(size, limit):
  n = size // limit
  if size % limit > 0:
    n = n + 1
  return n

print(packets(3200, 1000), packets(3000, 1000))
---
4 3
```

## Two addresses, like you

Your NRIC number stays the same when you move. Your postal code changes.

- **MAC address**: given to the network hardware by its maker, 48 bits, written in hexadecimal such as 3C:5A:B4:01:9E:F2. It works *inside* one network.
- **IP address**: given by the network you join. It is used to find the way *between* networks.

So a printer that moves from home to the library keeps its MAC address and gets a new IP address. (Modern phones may show a random MAC address to strangers, to protect your privacy. The exam works with the simple rule.)

## IPv4 and IPv6

| | IPv4 | IPv6 |
| Bits | 32 | 128 |
| Looks like | 192.168.1.20 | 2001:db8:0:0:0:0:0:1f |
| Parts | 4 numbers, 0 to 255 | 8 groups of 4 hex digits |

32 bits allow about 4.3 billion addresses. That was plenty in 1981 and is far too few for a world with several devices for each person. IPv6 has so many that they will not run out.

::: Can this be an IPv4 address?
? 172.349.190.186
one part is stored in 8 bits
the largest 8-bit number is 255, but 349 is larger
= No
:::

Check three things: exactly four numbers, three dots, none above 255.

```py
def is_ipv4(text):
  parts = text.split(".")
  if len(parts) != 4:
    return False
  for p in parts:
    if not p.isdigit() or int(p) > 255:
      return False
  return True

print(is_ipv4("192.168.1.20"), is_ipv4("172.349.190.186"), is_ipv4("10.0.1"))
---
True False False
```

## Follow one tap

You open a video on your phone in Punggol.

!flow Phone (NIC) ; Access point ; Router ; Modem

From there the request goes to the provider and on to the server. The answer returns the same way in hundreds of packets. If one is missing, it is requested again, and you see nothing of it but a tiny pause.

## Do it at home

Ask an adult, then look in the settings of your phone under Wi-Fi details. Find the IP address and the MAC address. Switch to mobile data and compare: which one is different? Turn the box around and count the sockets of the switch.
