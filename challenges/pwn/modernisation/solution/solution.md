# Solution

`modernisation` is a buffer overflow challenge just like `liquidity`, but there is
now a length check on the rust side and you can't overflow on the rust side.

The trick here is that Rust encodes its stirngs in UTF-8 and the `.chars().count()` api
counts the number of characters and not bytes. A character like `𒀀` occupies 4
bytes but is only 1 character. Since the len measurement is done in rust, we can
supply a string containing 𒀀 characters to occupy more bytes than the number
stored in the `len` argument. This will let us overflow into ADMIN_ALLOWED.

Trying to directly overflow won't work though because the c code uses `strcpy` to
copy our rust string into a c buffer. `strcpy` will stop on the `\0` in `ZOOWEE\0` so
it will stop before overflowing. It seems like if we don't put in `ZOOWEE\0` we won't
get pass the username check, but that isn't the case.

Inspecting ghidra we know that the buffers are placed at:

- `-0x2f`: `my_copy`
- `-0x1b`: `correct_username`
- `-0x14`: `ADMIN_ALLOWED`
- `-0x10`: `correct_username_len`

Since our comparison uses `memcmp` with `correct_username_len` as the length arg,
if we set `correct_username_len` to 0 using an overflow, `correct_username` will
be completely ignored so we don't need a null byte to terminate `correct_username`
or `my_copy`.

The first part of the payload is 𒀀 repeated 5 times (4 bytes/𒀀 * 5 𒀀 = 20 bytes)
to fill out `my_copy`.

The second part is 7 bytes `𒀀AAA` to fill out `correct_username`.

The third part is 4 bytes of anything nonzero (i.e. `𒀀`) for `ADMIN_ALLOWED`.

The last part is a single `\0` byte to end the `strcpy`. Since the system
is little endian we only have to overwrite the least significant byte (LSB) with
null. The original value of `correct_username_len` is 7 which doesn't use the
higher 3 bytes. But notice that the Rust program automatically adds a `\0` byte, so
you don't actually need to add anything for the last part.

So the solution is
```bash
printf "𒀀𒀀𒀀𒀀𒀀𒀀AAA𒀀\n" | nc localhost 4312
```
The `\n` is to make Rust stop taking input.

You will then get the flag
```
disorientation{407314488}
```
You'll also have logged in as `𒀀AAA𒀀` (printf doesn't stop inside `correct_username` because of missing null byte).