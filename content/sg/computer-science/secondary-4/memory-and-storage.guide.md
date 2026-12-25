## Forget or remember?

Pull the plug of a desktop. Your half-finished drawing is gone, but the photos from last year are still there. This one observation sorts everything in the unit.

- **Volatile**: forgets without power. Main memory (RAM).
- **Non-volatile**: remembers. ROM and all secondary storage.

"Volatile" has nothing to do with size or speed. If an answer says "RAM is volatile because it is fast", it has mixed up two facts.

## Why not build everything from the fast kind?

Because fast memory is expensive. So a computer has layers, like the way to your books: in your hand, on the desk, on the shelf, in the National Library.

| Layer | Speed | Typical size |
| main memory | very fast | 8 to 16 GB |
| solid-state drive | fast | 256 GB to 2 TB |
| hard disk | slow | 1 to 20 TB |

When you start an app, it is copied from storage into main memory, since the processor works with main memory directly. When main memory is full, the computer puts some of its content on the storage for a while. This is called **virtual memory**, and it makes everything crawl. It is an extra, not part of K349, as are cache and ROM. The questions above include them because they explain what you feel when twenty tabs are open.

## Three ways to keep a 1 and a 0

| Type | A bit is | Example |
| magnetic | a tiny spot magnetised one way or the other | hard disk |
| optical | a flat place or a pit, read by a laser | CD, DVD, Blu-ray |
| solid state | a cell with or without electric charge | SSD, thumb drive, memory card |

From the way it works you can *work out* the properties instead of learning a list:

- A hard disk has a spinning plate and an arm. Moving parts take time and can break when the laptop falls.
- An optical disc is a thin piece of plastic. It is cheap to post and easy to scratch.
- Solid state has nothing that moves. It is quick, silent and does not mind the bus to Tuas.

## "Which storage would you choose?"

Three words help you to structure the answer: **need, choice, because**.

::: A dash camera in a taxi
? Suggest a suitable storage and give a reason.
need: it shakes all day and lies in the hot car; the camera is small
choice: a memory card (solid state)
because: it has no moving parts, and it is tiny
= Solid state, with a reason that comes from the taxi
:::

::: The archive of a TV station
? 200 TB of old programmes, seldom watched.
need: a huge capacity at a low price
speed is not important
= Magnetic: it costs least for each terabyte.
:::

"It is better" or "it is good" earns nothing. Say better *in what*: capacity, speed, portability, durability or cost.

## How much fits?

::: Photos on a thumb drive
? A drive has 32 GB. A photo takes 4 MB. (1 GB = 1000 MB)
32 × 1000 = 32 000 MB
32 000 ÷ 4 = 8000
= 8000 photos
:::

Bring both sizes to the same unit first. If the question uses GiB and MiB, multiply by 1024.

And how long does copying take? At 400 MB per second, a film of 6 GB needs 6000 ÷ 400 = 15 seconds.

```py
drive = 32 * 1000
photo = 4
print(drive // photo, "photos")
print(6 * 1000 / 400, "seconds")
---
8000 photos
15.0 seconds
```

## Is the cloud a fourth type?

No. A photo in the cloud lies on ordinary drives in a data centre, and Singapore has dozens of them. You gain access from anywhere and somebody else’s backups. You lose access when the connection is down, and you must trust the provider with your data.

## Check yourself

1. Which two of these are non-volatile: RAM, SSD, DVD?
2. Why does a laptop with an SSD start faster than one with a hard disk?
3. Your class wants to keep its videos for ten years. Name two dangers and one measure for each.
