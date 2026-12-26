## Chapter at a glance

A programming language is a set of words, symbols and rules used to give instructions to a computer. The computer itself understands only 0 and 1, so everything written in another language must first be translated. Languages closer to the machine are called **low-level**; those closer to English are called **high-level**.

| | Machine language | Assembly language | High-level language |
|---|---|---|---|
| Looks like | 10110010 | ADD, SUB, MOV | English-like words |
| Translator | Not needed | Assembler | Compiler or interpreter |
| For a person | Very hard | Moderate | Easy |
| Speed | Fastest | Fast | Slower |
| Depends on the machine? | Yes | Yes | No |

## Algorithm, flowchart, pseudocode and DFD

Nobody builds a house without a plan. A programmer also plans first, and has four tools for it.

| Tool | What it is | Shows |
|---|---|---|
| Algorithm | Step-by-step instructions to solve a problem | The steps, in words |
| Flowchart | A picture of the algorithm | Program logic |
| Pseudocode | The logic in simple English-like lines, also called PDL (Program Design Language) | Program logic, close to code |
| DFD (Data Flow Diagram) | A picture of data moving through a system | Movement of data |

An example to separate the last two: "if marks are 33 or more, print Pass" belongs in a **flowchart**. "Student, then registration form, then college database" belongs in a **DFD**.

A flowchart uses fixed shapes:

| Shape | Used for |
|---|---|
| Oval | Start and stop |
| Parallelogram | Input and output |
| Rectangle | A calculation or process |
| Diamond | A decision, yes or no |
| Arrow | Direction of flow |

**Syntax** is the grammar of a language: the rules for writing a statement. In C, `printf("Hello");` needs its semicolon. Leave it out and you get a syntax error.

## Machine language: the only one the CPU understands

Machine language is made of the binary digits 0 and 1. It is also called machine code or object code. It needs no translator, so it runs fastest, but it is hard to write, hard to correct and tied to one type of processor.

Each instruction has two parts:

- **Opcode:** the operation to be done, such as add.
- **Operand:** the data, or its address, on which it is done.

> **Memory trick:** Op**code** = **command**. Oper**and** = the data the command works on.

## Assembly language and mnemonics

Remembering strings of 0 and 1 is difficult, so assembly language replaced them with short words called **mnemonics**, and used symbolic addresses in place of numeric ones. ADD is addition, SUB subtraction, MUL multiplication and MOV moves data.

It is easier to read than machine language but is still low-level and machine dependent. An **assembler** changes it into machine language.

## High-level language: source code and object code

A high-level language uses words close to English. It does not depend on one machine, so the same program can be used on different computers. This quality is called **portability**. What the programmer writes is the **source code**; what the translator produces for the machine is the **object code**.

- A **compiler** translates the whole program at once.
- An **interpreter** translates it line by line.

The full comparison, with examples, is in [Software: compiler, interpreter and assembler](/material-computer-software-notes-english).

## Who developed which language?

| Language | Full form or maker | Year | Known for |
|---|---|---|---|
| FORTRAN | FORmula TRANslation; John Backus, for the IBM 704 | 1956 | First widely used high-level language; science and engineering |
| ALGOL | ALGOrithmic Language | 1958 | Mathematics; influenced many later languages |
| COBOL | COmmon Business Oriented Language | 1959 | Banking, payroll and other business work |
| C | Dennis Ritchie, Bell Laboratories | 1972 | Development of the UNIX operating system |
| C++ | Bjarne Stroustrup | 1980s | Object-oriented programming |

Some books give 1957 for FORTRAN, the year its compiler was released. Our notes and MCQs use 1956; go by the options in front of you.

C++ is often called a **middle-level language** because it has both high-level and low-level features. **Shell** is the command language of UNIX: you type a command, and the shell passes it to the operating system.

> **Memory trick:** **FOR**TRAN is **for** formulas. CO**B**OL is for **B**usiness. **C** came first, and **++** means one step more.

## BCD, ASCII and EBCDIC codes

A coding system gives every digit, letter or symbol a pattern of bits.

| | BCD | ASCII | EBCDIC |
|---|---|---|---|
| Full form | Binary Coded Decimal | American Standard Code for Information Interchange | Extended Binary Coded Decimal Interchange Code |
| Bits | 4 for each decimal digit | 7 | 8 |
| Characters | Digits 0 to 9 | 128 | 256 |
| Linked with | Decimal numbers | ANSI | IBM mainframes |

**Worked example, BCD:** write 84 in BCD. Take each digit alone: 8 = 1000 and 4 = 0100. So 84 = **1000 0100**. Do not convert 84 as one number; that gives 1010100, which is plain binary and not BCD.

**Worked example, ASCII:** if A = 65, what is E? Letters follow in order, so B = 66, C = 67, D = 68 and **E = 69**. Two more starting points to learn: small a = 97 and the digit 0 = 48.

## Asked in real papers

We searched the question papers on this site for this chapter and found these 13. All the answers are from the official response sheets of Punjab Police.

| Question, in short | Answer | Paper |
|---|---|---|
| Which language needs no interpreter or compiler? | Binary language: the computer understands it directly | Sub Inspector 2023 |
| Popular general-purpose object-oriented language? | C++ (the other options were BASIC, PASCAL and C) | Sub Inspector 2023 |
| Language mainly used in statistical software? | R | Sub Inspector 2023 |
| Full form of the 7-bit code ASCII? | American Standard Code for Information Interchange | Sub Inspector 2023 |
| Best language for machine learning? | Python | Intelligence Assistant 2021 |
| Symbol for "not equal to" in pseudocode? | != | Intelligence Assistant 2021 |
| Which is correct about HTML? | It is not a programming language; it is a markup language | Intelligence Assistant 2021 |

**Languages and computer generations** are the examiner's favourite link:

| Question, in short | Answer | Paper |
|---|---|---|
| When did computers move from binary machine language to assembly language? | Second generation | Head Constable 2021 |
| When did FORTRAN and COBOL emerge? | Second generation | Intelligence Assistant 2021 |
| When were high-level languages invented? | Third generation | Head Constable 2021 |
| Which of PL/1, PASCAL and BASIC came in the third generation? | All three | Sub Inspector 2021 |
| C++, COBOL and Java were used in which generation? | Third generation | Sub Inspector 2023 |
| When did C become popular? | Fourth generation | Sub Inspector 2021 |

Notice that the official answers do not fully agree: COBOL is second generation in one paper and third in another. The early forms of FORTRAN and COBOL belong to the second generation. If a question joins COBOL with newer languages, or asks only about "high-level languages", look at the options before you decide. The background is in [Generations of Computers](/material-generations-of-computer-notes-english).

## Common mistakes

- **"Assembly language needs no translator."** Only machine language needs none. Assembly needs an assembler.
- **Mixing up assembler and assembly.** Assembly is the language; the assembler is the program that translates it.
- **Swapping DFD and flowchart.** A DFD follows data; a flowchart follows logic.
- **"ASCII has 256 characters."** Original ASCII has 128. EBCDIC has 256.
- **Giving C++ to Dennis Ritchie.** Ritchie made C; Stroustrup made C++.

## Quick revision

- Flowchart = picture of an algorithm. Pseudocode = PDL.
- Low-level = machine and assembly; both depend on the machine.
- Opcode = operation. Operand = data.
- Source code = what you write. Object code = what the machine runs.
- FORTRAN: Backus, 1956. C: Ritchie, 1972, Bell Labs, for UNIX.
- COBOL = business. ALGOL = algorithms.
- BCD 4 bits, ASCII 7 bits, EBCDIC 8 bits.
- A = 65, a = 97, 0 = 48.

Now test yourself: [Programming Language MCQs, part 1](/quiz-computer-10-programming-language-part1) and [part 2](/quiz-computer-10-programming-language-part2). For more on character codes and units, read [Computer Memory](/material-computer-memory-notes-english).
