## Chapter at a glance

Computer memory is the part of a computer that holds data, instructions and results so the CPU can use them. It has four levels: registers, cache, primary memory (RAM and ROM) and secondary storage. As you move away from the CPU, memory gets bigger and cheaper, but slower.

| Level | Where it is | Speed | Size | What it holds |
|---|---|---|---|---|
| Registers | Inside the CPU | Fastest | A few bytes each | The item being processed this moment |
| Cache | Between CPU and RAM | Very fast | KB to MB | Data the CPU is likely to need again |
| Primary memory | On the motherboard | Fast | Usually GB | Programs that are open now |
| Secondary storage | SSD, hard disk, pen drive | Slowest | GB to TB | Files kept for later |

## Why a computer needs memory

A computer takes input, processes it and gives output. Memory supports every stage. When a clerk types the marks of 40 students, the marks wait in memory, the CPU reads them to work out the totals, and the totals go back to memory before they appear on the screen. Because it turns raw data into useful information this way, a computer is also called a **data processing system**.

Two words describe all traffic with memory. **Writing** puts data in, as when you save a file. **Reading** brings it back, as when you open that file.

## Memory cells and memory address

Memory is a very long row of small boxes called **cells** or locations. Each box has its own number, the **memory address**. Think of a street: the address is the house number, and the data is whoever lives there.

Addresses begin at 0, not 1. So a memory with 1,000 locations has addresses 0 to 999. The last address is always *size minus one*.

## Bit, nibble, byte and word

A computer stores everything as 0 (off) and 1 (on). A photo, a song and a WhatsApp message are all long strings of these two digits.

| Unit | Size | Worth knowing |
|---|---|---|
| Bit | One 0 or 1 | Short for *binary digit*; the smallest unit |
| Nibble | 4 bits | Half a byte |
| Byte | 8 bits | 256 different patterns (2 to the power 8) |
| Word | 8, 16, 32 or 64 bits | What the CPU handles in one go |
| KB, MB, GB, TB | Each is 1,024 of the one before | 1 KB = 1,024 bytes |

The number of bits in a word is the **word length**. A 64-bit CPU handles more data in one step than a 32-bit CPU.

## ASCII vs EBCDIC

Letters also have to become 0s and 1s, so each letter gets a code number.

| Point | ASCII | EBCDIC |
|---|---|---|
| Full form | American Standard Code for Information Interchange | Extended Binary Coded Decimal Interchange Code |
| Bits | 7 | 8 |
| Characters | 128 | 256 |
| Used in | Personal computers | IBM mainframes |

ASCII uses 7 bits, but a byte still has 8. Do not let one fact change the other.

## Registers and their jobs

Registers are the smallest and fastest memory. They sit inside the CPU and are **not** part of main memory. Each is built from **flip-flops**, and one flip-flop stores one bit, so an 8-bit register has 8 flip-flops.

| Register | What it keeps |
|---|---|
| Program counter (PC) | Address of the **next** instruction |
| Instruction register (IR) | The instruction running **now** |
| Accumulator (AC) | Data and results of calculations |
| Data register (DR) | Data on its way to or from memory |
| Address register (AR) | Address of the memory location to use |
| I/O address register | Which input or output device is meant |
| I/O buffer register | Data moving between CPU and that device |

*Example:* to add 45 and 30, the CPU keeps the result 75 in the accumulator until it is sent to memory.

> **Memory trick:** **P**C **p**oints ahead, **I**R is **i**n progress.

## Address bus, data bus and control bus

A bus is a set of wires on the motherboard that carries signals between the parts of a computer.

| Bus | Carries | Direction |
|---|---|---|
| Address bus | The location wanted | One way: CPU to memory |
| Data bus | The data itself | Both ways |
| Control bus | Read, write and interrupt signals | Signals to and from the CPU |

Think of a courier: the address bus is the address on the parcel, the data bus is the parcel, and the control bus is the instruction "deliver" or "collect".

## Cache memory: L1, L2 and L3

The CPU works much faster than RAM. Cache is a small, fast memory between them that keeps recently used data close by. If the data is found there, it is a **cache hit** and the CPU does not wait for RAM. If not, it is a **cache miss**.

It is like keeping today's register on your desk instead of walking to the record room each time.

| Level | Speed | Size | Place |
|---|---|---|---|
| L1 | Fastest | Smallest | Inside each CPU core |
| L2 | Slower than L1 | Bigger than L1 | Usually in each core |
| L3 | Slowest of the three | Biggest | Usually shared by all cores |

## Asked in real papers

All of these are from Punjab Police papers on this site. The answers are from the official response sheets.

| Question, in short | Answer | Why | Paper |
|---|---|---|---|
| Which is called half a byte? | Nibble | 4 of the 8 bits | Head Constable 2021 |
| Which holds the address of the next instruction? | Program counter | The IR holds the current one | Head Constable 2021; asked again in Sub Inspector 2021 |
| What does the accumulator do? | Holds data and results | It works with the ALU | Sub Inspector 2021 |
| Is a register part of main memory? | No, it only holds data temporarily | It is inside the CPU | Sub Inspector 2021 |
| The size of the registers is also called? | Word size | It fixes how much is handled at once | Head Constable 2021 |
| What are the levels of cache? | L1, L2 and L3 | L4 was the wrong option | Head Constable 2021 |
| Which small, fast memory feeds current programs to the CPU? | Cache | "Small but high-speed" is the clue | Head Constable 2021 |
| The data bus is a set of wires on the? | Motherboard | It joins the parts together | Head Constable 2021 |
| Which bus does not move data between components? | Security bus | There is no such bus | Sub Inspector 2023 |
| Full form of 7-bit ASCII? | American Standard Code for Information Interchange | Watch "Interchange" | Sub Inspector 2023 |
| Which is secondary memory? | Hard disk drive | Cache, registers and RAM are not | Constable 2023 |

**A trap from Sub Inspector 2021:** "Which is a buffer between the CPU and main memory?" The options were all registers, so the answer was the *memory data register*. When cache is among the options, cache is the usual answer.

## Common mistakes

- **Writing 1 to 1,000 for 1,000 locations.** Addresses run from 0 to 999.
- **Swapping PC and IR.** PC is the next instruction, IR the current one.
- **Calling cache secondary memory.** A Head Constable 2021 question was built on this error.
- **Taking L3 as the fastest because 3 is bigger.** L1 is the fastest.
- **Saying the address bus works both ways.** Only the data bus carries data both ways.

## Quick revision

- Speed: register, cache, RAM, secondary storage. Size runs the opposite way.
- 1 nibble = 4 bits, 1 byte = 8 bits, 1 KB = 1,024 bytes.
- ASCII 7 bits, EBCDIC 8 bits.
- One flip-flop = one bit.
- PC = next, IR = now, AC = results.
- Address bus one way, data bus two ways.
- L1 fastest and smallest, L3 slowest and biggest.

Practise now: [Computer Memory MCQs](/quiz-computer-09-computer-memory-part1). Read next: [Primary Memory: RAM and ROM](/material-computer-primary-memory-notes-english), then [Secondary Memory](/material-computer-secondary-memory-notes-english).
