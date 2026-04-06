"""
Sample solution for Flag 3

Objective: Buy the CSSodA
Problem: The CSSodA may only be obtained by ordering a Mystery Drink. It is
  approx. a 1 in 18 quintillion chance to get it through this method.

Observations:
  - The `buy` method sleeps for 1.75 seconds on a successful buy, so brute-force
    is virtually impossible.
  - The `_buy_mystery' method first shuffles the RNG using `shuffle`, then
    tests the resulting `rng` value against a series of ranges. To get the CSSodA,
    `rng` needs to be exactly 678383652026.
  - There is an undocumented `shake` method:
      * the method is triggered with the command 'shake <val>', where <val> can
        be anything but should be a nonnegative 32-bit integer.
      * `shake` will then XOR `rng` with <val>, indicating success by printing
        some extra stuff.
      + if the RNG value is known, we can set it to anything we want. However,
        since `_buy_mystery` always shuffles first we can't directly set it to
        the required value.
      = if you've solved the 2nd flag, you'll have a method of extracting the
        key on initialisation. Since `shuffle` is not called right after the key
        is set, the same method can be used to extract the current `rng` value.
  - The `shuffle` method seems to generate random 64-bit integers through a series
    of XORs and bit shifts
      + doing a bit of googling reveals an pRNG algorithm named 'xorshift' which
        looks quite similar
      + in fact, when refactored, `shuffle` turns out to be an implementation
        of 'xorshift64' with shifts [15, 13, 28] (see `sol_shuffle`)
      = There are a handful of methods to reverse the 'xorshift64' algorithm,
        e.g. bitwise reversals of each xor-shift pair. The solution presented
        uses boolean linear algebra, taking insights from Marsaglia's 2003 paper
        on the topic (see `sol_reverse`).

Full Solution
1. Before entering the machine, create an inverse of the `shuffle` algorithm
   (e.g. `sol_reverse`) and use it to derive the 64-bit integer `x` such that
   if `rng` = `x`, calling `shuffle` 26 times will result in `rng` becoming the
   target value. 
2. Enter the machine, then extract the current RNG value `rng` using the method
   described in Flag 2. Check it works by unlocking the machine with the value.
3. Compute the value `b = x ^ rng` and run `shake <b>`.
4. Insert $2, then buy the Mystery Drink with the command `buy C 4`.
"""

TARGET = 67_83_83_65_2026

def sol_shuffle(rng: int):
    QQ = (2 ** 64) - 1
    rng ^= (rng << 15) & QQ # take only the first 64 bits
    rng ^= (rng >> 13)
    rng ^= (rng << 28) & QQ
    return rng

def sol_reverse(rng: int):
    QQ = (2 ** 64) - 1
    rng = rng ^ ((rng << 28) & QQ) ^ ((rng << 56) & QQ)
    rng = rng ^ ((rng >> 13) & QQ) ^ ((rng >> 26) & QQ) ^ ((rng >> 39) & QQ) ^ ((rng >> 52) & QQ)
    rng = rng ^ ((rng << 15) & QQ) ^ ((rng << 30) & QQ) ^ ((rng << 45) & QQ) ^ ((rng << 60) & QQ)
    return rng

if __name__ == "__main__":
    # 10910787114385752837
    a = TARGET
    for i in range(26):
        a = sol_reverse(a)
    print(a)