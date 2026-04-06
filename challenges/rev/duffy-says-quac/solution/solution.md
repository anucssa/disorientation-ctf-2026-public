# Solution

"Quac" is a reference to ANU's QuAC ISA, simply searching up QuAC, QuAC ANU, or QuAC assembly will reveal this result. Then, translate the machine code to assembly using version 3 of QuAC, we will get the following:

```
ADDR        DATA
[0x0000]  = 0x01F0   MOVL r1, 0xF0
[0x0002]  = 0x4110   LDR r1, [r1]
[0x0004]  = 0x0210   MOVL r2, 0x10
[0x0006]  = 0xA112   ADD r1, r1, r2 
[0x0008]  = 0x0201   MOVL r2, 0x01
[0x000A]  = 0xB112   SUB r1, r1, r2
[0x000C]  = 0x03FF   MOVL r3, 0xFF
[0x000E]  = 0x2303   SETH r3, 0x03
[0x0010]  = 0x0401   MOVL r4, 0x1
[0x0012]  = 0xA334   ADD r3, r3, r4
[0x0014]  = 0x9113   ORR r1, r1, r3
[0x0016]  = 0x02F0   MOVL r2, 0xF0
[0x0018]  = 0x7120   STR r1, [r2]
```
Tracing with input `0xFADE` it is evident the output is `0xFEED`. This takes a bit of data manipulation.