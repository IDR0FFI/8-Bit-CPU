import sys

OPCODES = {
    "AND": 0b0000,
    "OR":  0b0001,
    "ADD": 0b0010,
    "SUB": 0b0011,
    "MOV": 0b0100,
    "WPX": 0b0101,
    "CMP": 0b0110,
    "JMP": 0b0111,

    "ANDI": 0b100000,
    "ORI":  0b100001,
    "ADDI": 0b100010,
    "SUBI": 0b100011,

    "LW": 0b101000,
    "SW": 0b101001,
    "LM": 0b101010,

    "JGT": 0b110001,
    "JEQ": 0b110010,
    "JGE": 0b110011,
    "JLT": 0b110100,
    "JNE": 0b110101,
    "JLE": 0b110110,
    "JMPI":0b110111
}

def reg(r):
    return int(r) & 0b11

def is_imm(op):
    return OPCODES[op] >= 0b100000


if __name__ == "__main__":

    infile, outfile = sys.argv[1:]

    with open(infile) as f:
        lines = [l.strip() for l in f.readlines()]

    symbols = {}
    pc = 0

    for line in lines:

        if not line or line.startswith("//"):
            continue

        if line.startswith("."):
            symbols[line[1:]] = pc
            continue

        op = line.split()[0]

        if is_imm(op):
            pc += 2
        else:
            pc += 1


    pc = 0
    program = []

    for line in lines:

        if not line or line.startswith("//"):
            continue

        if line.startswith("."):
            continue

        parts = line.split()
        op = parts[0]
        r0 = reg(parts[1])
        arg = parts[2]

        opcode = OPCODES[op]

        if is_imm(op):

            # immediate value
            if arg.isdigit():
                imm = int(arg)
            else:
                imm = symbols[arg]

            byte = (opcode << 2) | r0

            program.append(byte)
            program.append(imm & 0xFF)

            pc += 2

        else:

            if arg.isdigit():
                r1 = reg(arg)
            else:
                r1 = symbols[arg] & 0b11

            byte = (opcode << 4) | (r0 << 2) | r1
            program.append(byte)

            pc += 1


    # ---------- OUTPUT ----------
    hexcode = " ".join(f"{b:02x}" for b in program)

    with open(outfile, "w") as f:
        f.write("v3.0 hex\n")
        f.write(hexcode)

    print(hexcode)
    print(symbols)
