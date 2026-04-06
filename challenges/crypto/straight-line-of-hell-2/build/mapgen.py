import numpy as np
import random

np.set_printoptions(threshold=np.inf)
random.seed(946602) # Seed for SLOH 2 - 946602
np.random.seed(36743274) # Seed for SLOH 2 - 36743274

def gen_random(dim):
    mat = np.identity(dim, dtype=int)
    for _ in range(dim * 50):
        i = random.randint(0, dim-1)
        j = random.randint(0, dim-1)
        if i != j:
            mat[i] ^= mat[j]
    np.random.shuffle(mat)
    return mat

def gf2_inverse(matrix):
    n = matrix.shape[0]
    A = matrix.copy() % 2
    I = np.identity(n, dtype=int)

    aug = np.concatenate((A, I), axis=1)
    
    for col in range(n):
        pivot_row = -1
        for row in range(col, n):
            if aug[row, col] == 1:
                pivot_row = row
                break
        if pivot_row == -1:
            raise ValueError("Matrix is singular and cannot be inverted over GF(2)")
        if pivot_row != col:
            aug[[col, pivot_row]] = aug[[pivot_row, col]]
        for row in range(n):
            if row != col and aug[row, col] == 1:
                aug[row] ^= aug[col]
    inv = aug[:, n:]
    return inv

def find_inv(A):
    
    inv_A = gf2_inverse(A)
    #print("Original matrix:\n", A)
    #print("Inverse over GF(2):\n", inv_A)
    
    # Verify
    identity = (A @ inv_A) % 2
    #print("Check A * A^-1 (mod 2):\n", identity)
    return inv_A

def to_hex(A: np.ndarray):
    list = []
    for i in range(0, 32):
        val = 0
        for j in range(0, 32):
            val <<= 1
            val ^= A[i, 31-j]
        list.append(bin(val))
    #print(list)

def serialise(A):
    res = bytearray()

    for j in range(32):
        value = 0
        for i in range(32):
            ind = 31 - i
            value <<= 1
            value |= int(A[ind, j])
            if(i % 8 == 7):
                res.append(value)
                value = 0

    return bytes(res)

def serialise_vec(v):
    res = bytearray()
    value = 0
    for i in range(32):
        ind = 31 - i
        value <<= 1
        value |= int(v[ind])
        if(i % 8 == 7):
            res.append(value)
            value = 0
    return res 

def deserialise(data: bytes):
    if len(data) != 128:
        raise ValueError("Expected 128 bytes")

    A = np.zeros((32, 32), dtype=np.uint8)

    idx = 0

    for j in range(32):
        for block in range(4): 
            byte = data[idx]
            idx += 1

            for bit in range(8):
                bit_val = (byte >> (7 - bit)) & 1
                i = block * 8 + bit
                ind = 31 - i
                A[ind, j] = bit_val

    return A

def deserialise_vector(data: bytes):
    if len(data) != 4:
        raise ValueError("Must be 4 bytes")

    A = np.zeros(32, dtype=np.uint8)

    # Each byte represents 8 bits, MSB first
    for byte_index in range(4):
        byte = data[byte_index]
        for bit in range(8):
            # Extract the bit (MSB first)
            bit_val = (byte >> (7 - bit)) & 1

            # Compute the corresponding row index (row 31 first)
            i = byte_index * 8 + bit
            ind = 31 - i

            A[ind] = bit_val

    return A

mat = gen_random(32) #Encryption map

def encrypt_matrix(matrix):
    return serialise((mat @ matrix) % 2)

def encrypt(bytes_input):
    res = bytearray()
    n = len(bytes_input)
    num_blocks = (n + 3) // 4  # ceil division to include partial blocks
    padded = bytearray(bytes_input) + bytearray(4*num_blocks - n)  # pad to full 4-byte blocks

    for i in range(num_blocks):
        block = padded[i*4:(i+1)*4]
        ct_vec = (mat @ deserialise_vector(block)) % 2
        res += serialise_vec(ct_vec)

    return res


to_hex(mat)
inv_mat = find_inv(mat)



bases = gen_random(32)
ser = bytearray(serialise(bases))

dummy1 = b'\x12\xe5\x90\xff'
dummy2 = b'\xdf\x2c\xec\xe0'
ser[8:8] = dummy1
ser[80:80] = dummy2

with open("pt.bin", 'wb') as pt:
    pt.write(ser)

# Create ciphertext
ct = encrypt(ser)

# print(ct)
# print("\n\n")
# print(ct_alt)

with open("ct.enc", 'wb') as ctf:
    ctf.write(ct)


with open("flag.txt", 'rb') as flag_file:
    flag_bytes = flag_file.read()

with open("flag.enc", 'wb') as flagenc:
    flagenc.write(encrypt(flag_bytes))

