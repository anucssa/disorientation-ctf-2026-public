# Let's just make sure solution works. 

import numpy as np 
import mapgen

np.set_printoptions(threshold=np.inf)

with open("pt.bin", 'rb') as pt:
    pt_bytes = bytearray(pt.read())
    
with open("ct.enc", 'rb') as ct:
    ct_bytes = bytearray(ct.read())

print(len(ct_bytes))

print(len(ct_bytes))
del pt_bytes[80:84]
del pt_bytes[8:12]
del ct_bytes[80:84]
print(len(ct_bytes))
del ct_bytes[8:12]

print(len(ct_bytes))
# M @ P = C 
P = mapgen.deserialise(pt_bytes)
C = mapgen.deserialise(ct_bytes) 
P_inv = mapgen.gf2_inverse(P)

mat = (C @ P_inv) % 2
print(mat)

mat_inv = mapgen.gf2_inverse(mat)

# Check flag

with open("flag.enc", 'rb') as flagenc:
    flag_ct = flagenc.read()

flag = ""
for i in range(len(flag_ct) // 4):
    currbytes = flag_ct[i*4:i*4+4]
    vec = mapgen.deserialise_vector(currbytes)
    flag += mapgen.serialise_vec((mat_inv @ vec) % 2).decode("ascii")
print(flag)

