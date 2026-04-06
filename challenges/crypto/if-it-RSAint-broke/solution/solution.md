# Solution

We have a log containing three ciphertexts encrypted using the [RSA cryptosystem](https://www.geeksforgeeks.org/computer-networks/rsa-algorithm-cryptography/).
All are encrypted from the same plaintext with different private keys and `e=3`.\
This is a classic [Hastad](https://github.com/ashutosh1206/Crypton/blob/master/RSA-encryption/Attack-Hastad-Broadcast/README.md) broadcast attack - we can work out `m^e` (with `m` being the plaintext and `e` being the public exponent) using the Chinese Remainder Theorem, then take a cube root modulo the product of the three public moduli to get the plaintext.

First note that the ciphertext is converted to a byte string as follows:
```py
def encrypt(plaintext: bytes, N: int) -> bytes:
    m = bytes_to_long(pad(plaintext, 256))
    c = pow(m, e, N)
    return long_to_bytes(c)  # <--- Lookey here
```
So first, let's convert the byte strings in the log.txt back to integers.
```py
>>> from Crypto.Util.number import long_to_bytes, bytes_to_long
>>> c1 = b'Ji\xff[...]\x92'
>>> c2 = b'0\xb0[...]\xbc'
>>> c3 = b'0\x13[...]\xf0'
>>> c1 = bytes_to_long(c1)
>>> c2 = bytes_to_long(c2)
>>> c3 = bytes_to_long(c3)
>>> c1
30358287303[...]32274
>>> c2
19864179046[...]35036
>>> c3
19613567256[...]99312
```
Now we can use a tool like `sage` (I used _Sage Cell Server_ online) to compute `m^3` from the system of equations,
```
m^3 = c1 (mod N1)
m^3 = c2 (mod N2)
m^3 = c3 (mod N3),
```
which will give us a solution modulo `N1*N2*N3`. Then we take a cube root in this ring.
```py
crt([389[...]56, 109[...]84, 286[...]74], [0x99e[...]f9, 0xdae[...]6b, 0x800[...]fd]).nth_root(3)
```
```
12675830282968832450843846405074462188864757010253355044438725270647562618504161384766067848756940270093847736660158807295878067316489895375096849777805878193885859213318352056182637762097849433529496265750256422390458950190816645228783482427796366264876420268604155645274360660988971007622436917688718602946526812245339992225975033983924158621011617418980486371828271234696487104330277068059478791130819725812292365164740058475355856669782362185928332621899890415871951755959458585624729539624534563136503327881015846803266289334152614171069733853276904907480856818226200776031630038144619284174645862616037439888604
```
Using `long_to_bytes` to convert this back to a byte string (as is seen in `crt.py`'s `decrypt`), we get the flag with some padding.
```py
>>> long_to_bytes(126[...]04)
b'disorientation{hAst4D-la-v15Ta-b4by}\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc\xdc'
```

So the flag is `disorientation{hAst4D-la-v15Ta-b4by}`!
