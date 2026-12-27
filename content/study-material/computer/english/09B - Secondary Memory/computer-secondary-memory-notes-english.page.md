## Chapter at a glance

Secondary memory is storage that keeps data after the power is off. It is also called auxiliary, external or permanent storage. Hard disks, SSDs, pen drives, memory cards, CDs, DVDs and magnetic tapes all belong to it. The CPU cannot work on it directly: data is first copied to RAM.

| Device | How it stores data | Access | Best use |
|---|---|---|---|
| Hard disk (HDD) | Magnetic platters | Direct | Large, cheap storage |
| SSD | Flash memory chips | Direct | Fast laptops and phones |
| Pen drive, memory card | Flash memory chips | Direct | Carrying files |
| CD, DVD, Blu-ray | Laser light on an optical disc | Direct | Films, music, old software |
| Magnetic tape | Magnetic coating on a ribbon | **Sequential** | Backup |
| Floppy disk | Magnetic coating on a thin disc | Direct | Out of use now |

## Primary vs secondary memory

| Point | Primary memory | Secondary memory |
|---|---|---|
| Example | RAM, ROM, cache | Hard disk, SSD, pen drive |
| Power off | RAM and cache lose data | Data stays (non-volatile) |
| Speed | Faster | Slower |
| Size | Small, in GB | Large, up to many TB |
| Cost per GB | High | Low |
| CPU access | Direct | Only through RAM |

Think of a study table and a cupboard. The table (RAM) is quick to reach but small. The cupboard (hard disk) holds everything, but you must bring a book to the table to read it.

## Hard disk drive (HDD)

A hard disk stores data on spinning magnetic plates called **platters**. A small arm carries the **read/write head** over them. The first one was the **IBM Model 350 Disk File** of 1956.

- **Track:** a circular path on the surface of a platter.
- **Sector:** a small part of a track.
- **Cylinder:** tracks of the same radius on all the platters, taken together.
- **Formatting:** dividing the disk into tracks and sectors so that the operating system can keep files on it.

| Term | Meaning |
|---|---|
| Seek time | Time for the head to reach the right **track** |
| Rotational latency | Time for the right **sector** to turn under the head |
| Data transfer time | Time to move the data from the disk to memory |

Two interfaces matter: **SATA** is common in home computers, and **SCSI** or SAS is used in servers. The old way to locate data was **CHS** (cylinder, head, sector). Today's systems use **LBA** (logical block addressing), which simply numbers the blocks.

## SSD vs HDD

An SSD (solid state drive) uses **flash memory** and has no moving part.

| Point | HDD | SSD |
|---|---|---|
| Technology | Magnetic platters | Flash memory |
| Moving parts | Yes | No |
| Speed | Slower | Much faster |
| Noise | Some | Silent |
| Power use | Higher | Lower |
| If it falls | Easily damaged | Safer |
| Price per GB | Cheaper | Costlier |

> **Memory trick:** **S**SD: **s**ilent, **s**peedy, **s**till. An HDD has a **h**ead that moves.

## Flash memory: pen drive and memory card

Flash memory is a non-volatile chip that can be erased and written again. It is used in pen drives, SSDs, SD cards, phones and cameras.

- **Pen drive:** its other name is USB flash drive. You plug it in and it works; this is called *plug and play*.
- **Memory card:** comes as standard SD, miniSD and microSD.

## Optical discs: CD, DVD and Blu-ray

A laser reads tiny marks on an optical disc.

| Disc | Year | Usual capacity | Laser |
|---|---|---|---|
| CD (Compact Disc) | 1982 | About 700 MB | Infrared |
| DVD (Digital Versatile Disc) | 1995 | 4.7 GB on one layer | Red |
| Blu-ray (BD) | 2006 | 25 GB on one layer | Blue-violet |

**WORM** means *write once, read many*: a disc you can write only one time, such as a CD-R.

## Magnetic tape

Magnetic tape is a long plastic ribbon with a magnetic coating. **Fritz Pfleumer** developed it in **Germany** in 1928. To reach a file in the middle, the tape must pass over everything before it. That is **sequential access**, so it is slow, but it is cheap and holds a lot. Large offices still use it for backup.

- Older computer tape has nine tracks: eight for data and one for the **parity bit**, which helps find errors.
- The gap between two blocks of data is the **inter-block gap (IBG)**.
- Capacity of a tape = recording density × length of the tape.

## Ways to reach data in memory

| Method | How it works | Example |
|---|---|---|
| Sequential | One after another, from the start | Magnetic tape |
| Random | Straight to any address, in equal time | RAM |
| Direct | Straight to the area, then a short search | Hard disk, CD |
| Associative | By the content, not the address | Cache memory |

## Virtual memory

Virtual memory is a part of the hard disk or SSD used as if it were RAM. When RAM is full, the operating system moves data you are not using to the disk. More programs can stay open, but the computer becomes slower.

## Asked in real papers

These questions come from papers kept on this site. "Official" marks the recruitment board's own answer.

| Question, in short | Answer | Paper | Why |
|---|---|---|---|
| Which is secondary memory: cache, hard disk drive, registers or RAM? | Hard disk drive | Punjab Police Constable 2023 (official) | The other three lose data without power |
| Which statement about a USB flash drive is wrong? | "It is a volatile device" | Punjab Police Constable 2023 (official) | Flash memory keeps its data |
| What kind of storage device is magnetic tape? | Sequential access | Head Constable 2021 (official) | It is read from the start onwards |
| In which country was magnetic tape developed? | Germany | Head Constable 2021 (official) | Fritz Pfleumer, 1928 |
| Which was the first hard disk drive? | IBM Model 350 Disk File | Head Constable 2021 (official) | It came in 1956 |
| How is the storage capacity of a magnetic tape found? | Recording density × length | Punjab Police Intelligence and Investigation 2021 (official) | More data on each inch and more inches |
| Which holds 1.44 MB in a thin plastic jacket: pen drive, floppy, CD or DVD? | Floppy disk | Punjab Police Intelligence and Investigation 2021 (official) | A CD holds about 700 MB |
| Is an optical disk drive secondary memory, or is cache? | Only the optical disk drive | Head Constable 2021 (official) | Cache is a primary memory |
| Which is not a part of a USB flash drive: flash chip, spindle motor, crystal oscillator or USB plug? | Drive spindle motor | Head Constable 2021 (official) | A pen drive has nothing that turns |

## Common mistakes

- **"ROM is secondary memory because it is permanent."** ROM is primary memory. Non-volatile does not mean secondary.
- **Seek time and latency.** Seek is for the track, latency is for the sector.
- **Track, sector, cylinder.** A sector is a part of a track; a cylinder is many tracks.
- **SSD and hard disk.** An SSD has no disk inside, in spite of the word "drive".
- **Virtual memory is not extra RAM.** It is space on the disk.

## Quick revision

- Secondary memory: non-volatile, large, cheap, slower, reached through RAM.
- HDD: magnetic platters, tracks, sectors, cylinders.
- SSD, pen drive and SD card: flash memory.
- CD about 700 MB, DVD 4.7 GB, Blu-ray 25 GB.
- Magnetic tape: Germany, sequential access, backup.
- Cache uses associative access.
- Virtual memory: part of the disk used like RAM.

Practise now: [Secondary Memory MCQs](/category-computer-09b-secondary-memory). Read before this: [Primary Memory: RAM and ROM](/material-computer-primary-memory-notes-english). Next: [Programming Language](/material-computer-programming-language-notes-english).
