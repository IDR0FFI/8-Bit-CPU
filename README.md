
# 8-Bit CPU — Logisim

A simple **8-bit multi-cycle CPU** designed and implemented in **Logisim**.
The project focuses on understanding CPU datapath design, instruction decoding, control logic, memory access, and multi-cycle instruction execution.

## Overview

The CPU currently includes:

* 8-bit datapath
* 4 general-purpose registers (`R0–R3`)
* Zero (`Z`) and Negative (`N`) flags
* 8-bit Program Counter
* 256 × 8-bit ROM for instructions
* 256 × 8-bit RAM for data
* ALU supporting basic arithmetic and logical operations
* Register-based and immediate instructions
* Load/store memory operations
* Conditional and unconditional jumps
* Pixel drawing operation (`WPX`) (This was just fun little experimentation to try the cpu to make lines.)(Not in later on)
* FSM-based multi-cycle control logic
* Immediate instruction handling through a dedicated immediate-fetch cycle

There is **no pipelining implemented yet**. Instructions are executed sequentially using a multi-cycle FSM.

## CPU Architecture

The main components are:

```text
              ┌──────────────┐
              │     ROM      │
              └──────┬───────┘
                     │
                     ▼
              ┌──────────────┐
              │ Instruction  │
              │    Bank      │
              └──────┬───────┘
                     │
              ┌──────▼───────┐
              │   Decoder    │
              └──────┬───────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
   Register File    ALU          FSM
        │            │            │
        └────────────┼────────────┘
                     │
                     ▼
                   RAM
```

The CPU uses a small register file with four 8-bit general-purpose registers and maintains `Z` and `N` flags for arithmetic and comparison operations.

## Multi-Cycle Execution

Instructions can require different numbers of cycles depending on their format.

The control unit is implemented using an **FSM** that manages the execution sequence.

Typical execution paths include:

```text
FETCH → REG_STORE
FETCH → PC_WRITE

FETCH → IMM_FETCH → ALU_COMPUTE → REG_STORE

FETCH → IMM_FETCH → MEM_STORE
FETCH → IMM_FETCH → PC_WRITE
```

Immediate instructions require an additional fetch cycle because the immediate value is stored in the instruction following the opcode.

The FSM determines the appropriate cycle sequence by examining the instruction mode and opcode.

## Instruction Set

The CPU has two primary instruction formats:

* **R-type** — register-to-register operations
* **I-type** — immediate, memory, and branch operations

The ISA includes basic operations such as:

```text
AND   OR   ADD   SUB
MOV   CMP   JMP
ANDI  ORI  ADDI SUBI
LW    SW    LM
JGT   JEQ   JGE  JLT
JNE   JLE   JMP
WPX
```

Some ISA operations are currently reserved or not implemented.

> The complete ISA specification is maintained separately to keep this README concise.

## Line Drawing Test

The project includes a **test program/algorithm for drawing lines using the `WPX` pixel operation**.

This provides a simple way to verify:

* Instruction execution
* Register operations
* Branching
* Memory/control behavior
* Multi-cycle instruction handling

## Simple Assembler

A small **Python-based assembler** is included with the project.

It provides a simple way to write assembly-like programs and convert them into the instruction format understood by the CPU.
Includes the basic aid for loop creation. There is no variable symbol creation.

## Current Status

**Implemented / Working**

* [x] 8-bit datapath
* [x] Register file
* [x] ALU
* [x] Program Counter
* [x] ROM / RAM
* [x] Instruction decoding
* [x] R-type instructions
* [x] I-type instruction handling
* [x] Conditional branching
* [x] Multi-cycle FSM
* [x] Immediate fetch and execution
* [x] Basic Python assembler

**Not implemented yet**

* [ ] Pipeline architecture
* [ ] System/Misc instructions
* [ ] `SM` memory operation
* [ ] Additional optimization and control improvements

## Project Goal

The primary goal of this project is to build a small CPU from the ground up in **Logisim** and explore how instruction encoding, datapaths, registers, ALU operations, memory, and FSM-based control logic work together to execute programs.
