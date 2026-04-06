# Solution
`chal.py` shows that the encryption is simply a one-time-pad by XOR'ing with an unknown 16-byte key (repeated to fit the length of the plaintext).

Then we can send a plaintext `m` which is 16 bytes to get `c = m xor k` with `k` being the key. `xor` is its own inverse, so we can rearrange for `k`:
```
c = m xor k
m xor c = m xor m xor k = k.
```
So we can retreive the key and use this to decrypt the flag!

```py
└─$ nc localhost 9056
Oh The Places™ (OTP) is an unbreakable encryption service for all your privacy needs!
Use this service to encrypt any secret message securely...


FLAG: b"\x0e^\n_\xb0\xca/W\x13'\x06\x11\x02Z\x11\x03^T\x12o\xb6\xccgm\x0fu_\x1c\x1f\x00=p\x04PT`\xf6\xe77"

Enter a string to encrypt: AAAAAAAAAAAAAAAA
b'AAAAAAAAAAAAAAAA' ==> b'+v8q\x83\xe2\x0bx&\x0739,u+\x00'

Enter a string to encrypt: ^C
└─$ python3
>>> flag = b"\x0e^\n_\xb0\xca/W\x13'\x06\x11\x02Z\x11\x03^T\x12o\xb6\xccgm\x0fu_\x1c\x1f\x00=p\x04PT`\xf6\xe77"
>>> plain = b'AAAAAAAAAAAAAAAA'
>>> enc = b'+v8q\x83\xe2\x0bx&\x0739,u+\x00'
>>> key = bytes(p^e for p,e in zip(plain, enc))
>>> key *= 6
>>> key
b'j7y0\xc2\xa3J9gFrxm4jAj7y0\xc2\xa3J9gFrxm4jAj7y0\xc2\xa3J9gFrxm4jAj7y0\xc2\xa3J9gFrxm4jAj7y0\xc2\xa3J9gFrxm4jAj7y0\xc2\xa3J9gFrxm4jA'
>>> flag
b"\x0e^\n_\xb0\xca/W\x13'\x06\x11\x02Z\x11\x03^T\x12o\xb6\xccgm\x0fu_\x1c\x1f\x00=p\x04PT`\xf6\xe77"
>>> bytes(f^k for f,k in zip(flag, key))
b'disorientation{B4ck_to-Th3-dr4W1ng-P4D}'
```
