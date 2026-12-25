## Chapter at a glance

Primary memory is the memory the CPU can use directly. It is also called main memory, internal memory or semiconductor memory. It has two parts. RAM holds the programs you are running and forgets them when the power goes. ROM keeps the start-up instructions even when the computer is off.

| Point | RAM | ROM |
|---|---|---|
| Full form | Random Access Memory | Read Only Memory |
| Power off | Data is lost (volatile) | Data stays (non-volatile) |
| Use | Open programs and files | Booting and firmware |
| Read or write | Both, all the time | Mostly read |
| Speed | Faster | Slower |
| Types | SRAM, DRAM | MROM, PROM, EPROM, EEPROM, flash |

## What RAM does and why it is called random access

RAM is the computer's working table. When you switch on, the operating system is copied from the SSD or hard disk to RAM. When you open a program, it comes to RAM too. The CPU works on this copy because the disk is too slow.

**Random access** means the CPU can go straight to any location. To read location 500, it does not pass through the first 499. A cassette tape is the opposite: you must wind it to reach your song.

RAM is **volatile**. If the light goes while you are typing an application and you have not saved it, the typing is gone, because it was only in RAM.

## SRAM vs DRAM

| Point | SRAM (Static RAM) | DRAM (Dynamic RAM) |
|---|---|---|
| Stores a bit in | A flip-flop | A tiny capacitor |
| Refreshing | Not needed | Needed again and again |
| Speed | Faster | Slower |
| Cost | Expensive | Cheap |
| Capacity | Small | Large |
| Used as | Cache memory | Main memory (the RAM stick) |

A capacitor is like a bucket with a small hole: the charge leaks, so DRAM must be refilled many times every second. That refilling is called **refreshing**. Both types are volatile. SRAM needs no refreshing, but it too loses its data without power.

> **Memory trick:** **S**RAM is **s**table and **s**peedy. **D**RAM **d**rains.

## Types of DRAM: from SDRAM to DDR5

- **Asynchronous DRAM (ADRAM):** the oldest kind; it does not keep time with the system clock.
- **Synchronous DRAM (SDRAM):** works in step with the clock, so it is faster.
- **DDR SDRAM:** DDR means *double data rate*. It sends data twice in each clock beat, once as the signal rises and once as it falls.

Each new generation is faster: DDR, DDR2, DDR3, DDR4, DDR5. They do not fit in each other's slots, so a DDR5 stick cannot go in a DDR4 motherboard.

## What ROM does: booting, BIOS and firmware

ROM is **non-volatile**. A new computer has nothing in RAM when you press the power button, so the first instructions must come from a memory that never forgets.

1. The CPU runs the BIOS (Basic Input Output System) kept in ROM.
2. The BIOS checks the hardware.
3. It finds the operating system and starts loading it into RAM.
4. The computer is ready to use.

**Firmware** is software stored permanently inside a device. The BIOS is firmware, and so are the small programs inside a printer, router or keyboard. In new computers the BIOS (now usually UEFI) sits in a flash chip, which is why it can be updated. In an exam, "Where is the BIOS stored?" is still answered with ROM.

## MROM, PROM, EPROM, EEPROM and flash memory

Ask one question about each type: *how can it be changed?*

| Type | Full form | How it is written or erased |
|---|---|---|
| MROM | Masked ROM | Written in the factory; never changed |
| PROM | Programmable ROM | Bought blank, written once by the user |
| EPROM | Erasable Programmable ROM | Erased with ultraviolet light |
| EEPROM | Electrically Erasable Programmable ROM | Erased with electricity, byte by byte |
| Flash | A fast kind of EEPROM | Erased with electricity, a block at a time |

PROM is also called one-time programmable (OTP) memory. Flash memory is in your pen drive, memory card, phone and SSD. Erasing a whole block at once makes it faster than ordinary EEPROM.

> **Memory trick:** each new letter adds one power. **P** = program once. **E**P = erase by light. **EE**P = erase by **e**lectricity.

## Asked in real papers

These are from Punjab Police papers on this site, with answers from the official response sheets.

| Question, in short | Answer | Why | Paper |
|---|---|---|---|
| Which is a part of main memory? | RAM and ROM | Hard disk and CD are secondary | Constable 2023 |
| Which is the fastest: DRAM, EEPROM, EPROM or SRAM? | SRAM | Flip-flops, no refreshing | Constable 2023 |
| Which statement about memory is wrong? | "SRAM needs constant refreshing" | Only DRAM does | Constable 2023 |
| Which stores a bit in a capacitor? | Dynamic RAM | SRAM uses a flip-flop | Head Constable 2021 |
| Compared with DRAM, SRAM is? | Fast and expensive | More parts for each bit | Head Constable 2021 |
| Which memory needs power to keep its data? | Volatile | This is its definition | Constable 2023 |
| Which is volatile: hard disk, cache, ROM or USB storage? | Cache | It is made of SRAM | Constable 2023 |
| Full form of MROM? | Masked Read Only Memory | Not "master" or "marked" | Constable 2023 |
| Which memory can be erased electrically? | EEPROM | The first E is for electrically | Constable 2023 |
| Which is also called flash memory? | EEPROM | Flash is a kind of EEPROM | Head Constable 2021 |
| Where is the BIOS stored? | ROM | It must survive power-off | Head Constable 2021, Sub Inspector 2023 |
| Work was lost at a sudden shutdown. Where was it? | RAM | It had not been saved | Intelligence Assistant 2021 |
| RAM is also called secondary memory. True or false? | False | RAM is primary memory | Sub Inspector 2023 |

Head Constable 2021 also asked about power use: the official answer is that an SRAM module uses **less** power than a DRAM module.

## Common mistakes

- **"SRAM is static, so it keeps data without power."** Static only means it needs no refreshing. It is still volatile.
- **Mixing up EPROM and EEPROM.** One E: ultraviolet light. Two Es: electricity.
- **Calling a pen drive volatile.** It uses flash memory, which keeps data without power. Constable 2023 asked this.
- **Calling ROM secondary memory.** ROM is part of primary memory.
- **"Phone storage is RAM."** The 128 GB on the box is flash storage. RAM is the smaller figure, such as 8 GB.

## Quick revision

- Primary memory = RAM + ROM.
- RAM is volatile; ROM is non-volatile.
- SRAM: flip-flop, no refresh, cache. DRAM: capacitor, refresh, main memory.
- DDR sends data twice in each clock beat.
- BIOS is firmware kept in ROM.
- PROM once, EPROM by UV light, EEPROM by electricity.
- Flash erases in blocks: pen drive, SSD, memory card.

Practise now: [Primary Memory MCQs, part 1](/quiz-computer-09a-primary-memory-part1) and [part 2](/quiz-computer-09a-primary-memory-part2). Read before this: [Computer Memory](/material-computer-memory-notes-english). Next: [Secondary Memory](/material-computer-secondary-memory-notes-english).
