welcome = """
##############################################################################################
Welcome to the Supreme Leader Blubberworth's HellLine encryption oracle,
this server is designed for the convenience of Supreme Leader Blubberworth's 
agents, to encrypt message quickly without accidentally leaking
the key!

Usage:
- Input a 32-bit byte-string either as hexadecimal (e.g 0xABCDEFGH) or binary (0b1001010...)
- Enter "exit" to quit.
##############################################################################################
"""

# Linear map over GF(2), matrix multiplication is simple involving only XORs and bit counts 
# I don't want to use numpy for something like this, as I'm trying to minimise docker dependencies.

map = [0b1001011001011011100010111100010, 
       0b1011010011010100101101101100110, 
       0b10110110100000011011010110000101, 
       0b1000000010000010100001011000, 
       0b10010000100010000000011000, 
       0b1000000101000001000001101101, 
       0b10000100100011010001101010001110,
       0b111000101100000001101001011100, 
       0b11010001111100101101100100110101, 
       0b1000001001000001101010001001110, 
       0b11101110010010111010101000001001,
       0b11111100100001010001010110011100, 
       0b1001011001011011110111110010011, 
       0b1001000010000000001000001111,
       0b111100111011100101111001011110,
       0b1010000010000000101001101001, 
       0b10001011010011010010000001101000, 
       0b111100101011000011000000101101, 
       0b1000011000010101001110000, 
       0b11001110010010111011101000010111, 
       0b10101001010110, 
       0b111000101000000000101000010000,
       0b1100101010001101000000000010000, 
       0b11011010001111111011111111100111, 
       0b11101100110110001110101111010100, 
       0b110110111001110101010000110111, 
       0b101000010011100000000000010000,
       0b101110100000000001100011111000,
       0b11111100001001000101101000011110,
       0b1110111101010101000000001111001, 
       0b10100000110000100010000101100001, 
       0b1000000001000010101001110001]

def enc_bit(a, b):
    xor = a & b
    bit = 0
    for i in range(0, 32):
        bit ^= xor & 0b1
        xor >>= 1
    return bit

def encrypt(num):
    ct = 0
    for i in range(0, 32):
        ct <<= 1
        row = map[31-i]
        bit = enc_bit(row, num)
        ct |= bit
    return ct
    

if __name__ == "__main__":

    print(welcome)

    while True:
        res = input()
        if res == "exit":
            break
        if (not res.startswith("0x")) and (not res.startswith("0b")):
            print("Invalid input.")
            continue
        try: 
            inputNum = int(res, 0)
            if inputNum >> 32 != 0:
                print("Invalid input.")
                continue
            print(f"{hex(encrypt(inputNum))}")
        except ValueError:
            print("Invalid input.")
            continue

    print("Goodbye soldier, all hail Blubberworth!")