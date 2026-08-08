# 8-bit ISA 

## Instruction Formats
	
### Format R-Instruction

IMM = 0 (Register format)
[7] |  [6:4]  |  [3:2] |  [1:0]
 0  |  OPCODE |   RS   |   RT

| Opcode | Mnemonic | Operation       |
|--------|----------|-----------------|
| 000    | AND      | RS ← RS & RT    |
| 001    | OR       | RS ← RS\| RT    |
| 010    | ADD      | RS ← RS + RT    |
| 011    | SUB      | RS ← RS − RT    |
| 100    | MOV      | RS ← RT         |
| 101    | WPX      | (RS, RT) ← x    |
| 110    | CMP      | FLAGS ← RS − RT |
| 111    | JMP      | PC ← RS         |

ALU Flags updated by: ADD, SUB, CMP
MOV : Moves value from RT(second source) to RS(main source)
WPX : Just a fun operation to draw pixels.

### Format I-Instructions

IMM = 1 (Immediate format)
[7] |  [6:5]  |  [4:2] |  [1:0]
 1  |  OPCODE |  FUNC  |   RS
------------------------------
[8]
IMM_VALUE

#### OPCODE = 00 - Arithmetic

| FUNC    | Instruction  |
|---------|--------------|
| 000     | ANDI RS, imm |
| 001     | ORI  RS, imm |
| 001     | ADDI RS, imm |
| 011     | SUBI RS, imm | 
| 100–111 | reserved     |


#### OPCODE = 01 — Memory

| FUNC    | Instruction  |
|---------|--------------|
| 000     | LW RS, [imm] |
| 001     | SW RS, [imm] |
| 010     | LM RS, [imm] |
| 011     | SM RS, [imm] | X
| 100–111 | reserved     |

LW loads the imm value into RS(reg)
SW stores the RS value in addr of RAM given by (imm)

LM and SM meant to function as RS ←  imm++ and imm++ ← RS 
where imm being addr of RAM.

But for our case LM works as RS ← imm loads the value
from (imm) addr of RAM to register.
No implementation for SM.

---

#### OPCODE = 10 — Branch / Jump

| FUNC | Mnemonic | Condition      |
|------|----------|----------------|
| 000  | reserved |                |
| 001  | JGT imm  | Z = 0 & N = 0  |
| 010  | JEQ imm  | Z = 1          |
| 011  | JGE imm  | N = 0          |
| 100  | JLT imm  | N = 1          |
| 101  | JNE imm  | Z = 0          |
| 110  | JLE imm  | Z = 1 \| N = 1 |
| 111  | JMP imm  | unconditional  |

---

#### OPCODE = 11 — System / Misc

NOT GOING TO PERFORM THIS OPERATION NOW!!!!!!!!!!!!!!!

| FUNC    | Instruction |
|---------|-------------|
| 000     | NOP         |
| 001     | HALT        |
| 010     | CALL imm    |
| 011     | RET         |
| 100–111 | free        |

---

## Creation of Machine

Architectural Design: 

### ROM
- 256 addresses of 8bit instruction
- Input  { instructionAddress[7:0] }
- Output { instruction[7:0] }

### RAM
- 256 addresses of 8bit for data
- Input  { writeEnable, writeData[7:0], outEnable }
- Output { Data[7:0] }

### Register File
- General purpose: R0–R3
- Flags:
  - Z (Zero)
  - N (Negative)
- 4x8bit Register
- Input  { writeEnable, writeData[7:0], writeAddr[1:0], setFlag, Z, N, outEnable(opt), rs[1:0], rt[1:0] }
- Output { RS[7:0], RT[7:0], Z, N } 

### ALU-8Bit
- Input  { A[7:0], B[7:0], ALUctrl[1:0] }
- Output { result[7:0], Z, N }

### PC
- Input  { Reset, writeEnable, writeData[7:0], enable }
- Output { instructionAddress[7:0] }

### Instruction Bank
- 2x8bit register
  - IR  (Instruction Register)
  - IMM (Immediate Register)
  
- FSM Logic State:
  - State == 0 → IR_write;
  - State == 1 → IMM_write;
  - State Transisiton »»»
	- if State == 0; { instruction[7] == 0 → State = 0 }
	- if State == 0; { instruction[7] == 1 → State = 1 }
	- if State == 1; { State = 0 }
	
- Input  { instruction[7:0] }
- Output { instructionMode, instruct[6:0] }

### Instruction Type Processor
- if instructionMode == 0;
  - Process as R-Instruction »»»
	- Input  { instruct[6:0] }
	- Output { func[2:0], rs[1:0], rt[1:0] }
   
- if instructionMode == 1:
  - Process as I-Instruction »»»
	- Input  { instruct[6:0] }
	- Output { opcode[1:0], func[2:0], rs[1:0], IMM[7:0] }
		
### I-Instruction Processor
- case ( opcode );
  - ( 00 ) »»»
	- Arithmetic:
	- Input  { func[2:0], RS[7:0], IMM[7:0] }
	- Output { Sends to ALU as it's format  }
  
  - ( 01 ) »»»
	- Load/Store:
	- Input  { func[2:0], RS[7:0], IMM[7:0] }
	- Output { writeRegister, writeRAM, writeData[7:0], writeAddr(variable { [1:0] {7:0] ) } 
  
  - ( 10 ) »»»
	- JUMP:
	- Input  { func[2:0], IMM[7:0], Z, N }
	- Output { writeEnable, writeData } 
	
  - ( 11 ) »»»
	  - IGNORE!!!!!!!!!!!!!!!!!


### FSM Module
- Different Cycles
  - FETCH → (DECODE | ALU\_COMPUTE) → REG_STORE
  - FETCH → (DECODE) → PC_WRITE
  - FETCH → (DECODE) → IMM\_FETCH → (ALU\_COMPUTE) → REG\_STORE
  - FETCH → (DECODE) → IMM\_FETCH → REG\_STORE/MEM\_STORE
  - FETCH → (DECODE) → IMM\_FETCH → PC\_WRITE
**Values in () are combinational**
  
- Total max cyles : 4
| CURR\_STATE   | NEXT\_STATE   | OPCODE |
|---------------|---------------|--------|
| 00-FETCH      | 01-REG\_STORE | 0xxx   |
| 00-FETCH      | 01-PC\_WRITE  | 0111   |
| 00-FETCH      | 01-IMM\_FETCH | 1xxx   |
| 10-REG\_STORE | 00-FETCH      | ----   |
| 01-PC\+WRITE  | 00-FETCH      | ----   |
| 01-IMM\_FETCH | 10-ALU\_LATCH | 00     |
| 10-ALU\_LATCH | 11-REG\_STORE | ----   |
| 01-IMM\_FETCH | 10-RM\_STORE  | 01     |
| 01-IMM\_FETCH | 10-PC\_WRITE  | 10     |
