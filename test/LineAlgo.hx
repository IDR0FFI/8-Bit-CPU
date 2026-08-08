// Coord Load
LM 0 0
LM 1 1
LM 2 2
LM 3 3

// Set sx_Jump location
CMP 2 0
JGT 0 sx_positive
LW 0 sx_DEC
SW 0 4
JMPI 0 mov1

.sx_positive
LW 0 sx_INC
SW 0 4

// Set sy_Jump location
.mov1
CMP 3  1 
JGT 0 sy_positive
LW 0 sy_DEC
SW 0 5
JMPI 0 mov2

.sy_positive
LW 0 sy_INC
SW 0 5

// dx
.mov2
LM 0 0
CMP 2 0
JGT 0 dx_abs
SUB 0 2
MOV 2 0
JMPI 0 mov3

.dx_abs
SUB 2 0

.mov3
SW 2 6

// dy
CMP 3 1 
JGT 0 dy_abs
SUB 3 1
JMPI 0 mov4

.dy_abs
SUB 1 3
MOV 3 1

.mov4
SW 3 7

// err
ADD 2 3 
SW 2 8

// loop
.loop
LM 0 0 
LM 1 1
WPX 0 1
LM 0 8

// e = 2*err
ADD 0 0

// e - dy
.dy_check
LM 1 7  
CMP 0 1
JGE 0 GTdy

// e - dx
.dx_check
LM 1 6  
CMP 0 1
JLE 0 LTdx

JMPI 0 loop

.END
JMPI 0 END

.GTdy
// e - dy
LM 2 0    
LM 3 2

// (x0 == x1)
CMP 2 3   
JEQ 0 END

// err += dy
LM 3 8
ADD 3 1
SW 3 8 

// x0 + sx_
LM 3 4  
JMP 3 0

.LTdx
// e - dx
LM 2 1   
LM 3 3

// (y0 == y1)
CMP 2 3  
JEQ 0 END

// (err += dx)	
LM 3 8
ADD 3 1
SW 3 8

// y0 + sy_
LM 0 5   
JMP 0 0

.sx_INC
ADDI 2 1
SW 2 0
JMPI 0 dx_check

.sx_DEC
SUBI 2 1
SW 2 0 
JMPI 0 dx_check

.sy_INC
ADDI 2 1
SW 2 1
JMPI 0 loop

.sy_DEC
SUBI 2 1
SW 2 1
JMPI 0 loop
