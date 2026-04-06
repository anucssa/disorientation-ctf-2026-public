#
# Fuzzer for linearity check, do not add to infra
#

import random 
from server import encrypt

iters = 50000

def verifyLinearity():
    for i in range(0, iters):
        lim = (0b1 << 32)-1
        a = random.randint(0, lim)
        b = random.randint(0, lim)
        delta_pt = a ^ b
        x = encrypt(a)
        y = encrypt(b)
        delta_ct = x ^ y
        assert encrypt(delta_pt) == delta_ct
    
verifyLinearity()