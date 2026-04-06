import socket
from script import func1
import numpy as np 

# You will need to install numpy for this. 

# Running local instance, change these to the server and host of the CTF
HOST = "localhost"
PORT = 4589

columns = []

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: 
    s.connect((HOST, PORT))
    s.recv(4000) #get rid of welcome message
    for i in range(0, 32):
        basis_vec = 0b1 << i # get i'th standard basis vector
        s.sendall((bin(basis_vec) + "\n").encode())
        data = s.recv(50)
        columns.append(int(data.decode()[:-1], 0))

print("Extract columns: ")
for i in range(0, 32):
    print(bin(columns[i]))

# Now we have the columns, we will convert it into a matrix 

# Initialise an empty 32x32 matrix
matrix = [[0 for _ in range(32)] for _ in range(32)]

# c = column index, r = row index
for c in range(0, 32):
    col = columns[c]
    for r in range(0, 32):
        matrix[r][c] = (col >> r) & 0b1 #Gets the r'th bit of the column

print("Resulting matrix: ")
for r in range(0, 32):
    print(matrix[r])
    
# Now we will use `func1` to invert our matrix, which will give us all 
# the information needed for decryption. 

#First conver to numpy matrix
np_matrix = np.array(matrix, dtype=int)

inv_matrix = func1(np_matrix)

#We can verify the resulting product: (recall that '@' means matrix multiplication)
#in numpy. Also note that you will have to manually import numpy in the script.py.

print("This should be an identity matrix:")
print((inv_matrix @ np_matrix) % 2) #The mod 2 is important! Remember we are working with GF(2), 
                                    # not the standard real numbers!!!

# At this point, just need to load up our flag.txt ciphertext, and decrypt using matrix-vector multiplication. 
# Copied for convenience: 8980bde7 820307f5 9c4874c4 ed924fd7 8b36abfd 2eb1ad3 33ae908a 46b78a45 9f888345 4a89a32b
ciphertext = [0xe7bd0191, 0xafe0c041, 0x232e1239, 0xebf249b7, 0xbfd56cd1, 0xcb58d740, 0x510975cc, 0xa251ed62, 0xa2c111f9, 0xd4c59152]

# Let's format each 32-bit number as an np-array
def get_array(num):
    vec_list = []
    for i in range(0, 32):
        vec_list.append((num >> i) & 0b1)
    return np.array(vec_list, dtype=int)

def decode_into_chars(vec):
    vec_list = vec.tolist()
    num = 0
    for i in range(32):
        num <<= 1
        num |= vec_list[31-i]
        
    res = num.to_bytes(4, "big").decode("ascii")
    return res

flag = ""
for ct in ciphertext:
    vector = get_array(ct)
    pt = (inv_matrix @ vector) % 2 # This is our decryption!
    print(pt)
    flag = flag + decode_into_chars(pt)
    
print("Finally, we have found our flag!")
print("------------------")
print(flag)
print("------------------")