import numpy as np
import random

np.set_printoptions(threshold=np.inf)
random.seed(192952342)
np.random.seed(2805218)

def gen_random(dim):
    mat = np.identity(dim, dtype=int)
    for _ in range(dim * 5):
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
    print("Original matrix:\n", A)
    print("Inverse over GF(2):\n", inv_A)
    
    # Verify
    identity = (A @ inv_A) % 2
    print("Check A * A^-1 (mod 2):\n", identity)
    return inv_A

def to_hex(A: np.ndarray):
    list = []
    for i in range(0, 32):
        val = 0
        for j in range(0, 32):
            val <<= 1
            val ^= A[i, 31-j]
        list.append(bin(val))
    print(list)

mat = gen_random(32)
to_hex(mat)
inv_mat = find_inv(mat)
