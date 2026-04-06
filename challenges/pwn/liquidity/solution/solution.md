# Solution
Solution is in `soln.py`.

The idea is to use a buffer overflow to change `ADMIN_ALLOWED` to anything but zero
while also having `strcmp` succeed. Since `strcmp` stops when it hits a null byte,
the first part of our payload is `ZOOWEE\0`. Then, we add in 3 padding bytes to fill
up the 10 byte character buffer and the 11th byte will overflow into the `ADMIN_ALLOWED`
int making it non zero. This means `ADMIN_ALLOWED` will be considered true
and you will get the flag

`disorientation{1702259053}`.
