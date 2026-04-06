# Solution

`chal.hs` is an obfuscated version of `build/original.hs`. Refer to that file
if you want to see the original code.

`chal.hs` uses type families to encode Peano numbers and operations on them.

The encoded equation is `triangle(triangle(triangle(2^4))) + 2`.

The implementation of the triangle numbers and exponentiation has horrible time
complexity in compiled code, so it is easier to just derive the formula yourself.

The triangle number formula is `n(n + 1)/2`

So the number is
```rs
triangle(triangle(triangle(2^4))) + 2
= triangle(triangle(triangle(16))) + 2
= triangle(triangle(136)) + 2
= triangle(9316) + 2
= 43398586 + 2
= 43398588
```
so the flag is `disorientation{43398588}`