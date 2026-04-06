MOVL r1, 0xF0               # 0x01F0
LDR r1, [r1]                # 0x4110
MOVL r2, 0x10               # 0x0210
ADD r1, r1, r2              # 0xA112
MOVL r2, 0x1                # 0x0201
SUB r1, r1, r2              # 0xB112
MOVL r3, 0xFF               # 0x03FF
SETH r3, 0x03               # 0x2303
MOVL r4, 1                  # 0x0401
ADD r3, r3, r4              # 0xA334
ORR r1, r1, r3              # 0x9113
MOVL r2, 0xF0               # 0x02F0
STR r1 [r2]                 # 0x7120


MOVL r1, 0xF0
LDR r1, [r1]
MOVL r2, 0x10
ADD r1, r1, r2 
MOVL r2, 0x01
SUB r1, r1, r2
MOVL r3, 0xFF
SETH r3, 0x03
MOVL r4, 0x1
ADD r3, r3, r4
ORR r1, r1, r3
MOVL r2, 0xF0
STR r1, [r2]