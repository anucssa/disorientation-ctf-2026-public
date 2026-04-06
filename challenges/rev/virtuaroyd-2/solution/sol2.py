"""
Sample solution for Flag 2

Objective: Buy the Rose Gold Daemon (RGD)
Problem: The machine doesn't seem to sell it at first glance

Observations:
  - trying `buy A 1` gives an invalid format error, even though it should
    work
  - row D is where all the Daemon drinks are located. They're randomly
    distributed on initialisation, but a off-by-one bug means the
    drink we want will never appear here
  - The machine has an "inaccessible" 5th row, with all empty slots
    except for a RGD slot on row 2. If we can somehow order
    from there we win, however it's also empty. 
  - The key is set to the result of the first random shuffle, so if we
    can figure out that value we can unlock the machine.
  - `buy` and `refill` are similar in structure, so we can possibly use the
    same trick to refill the required drink, then buy it
      * the common function between them is `rc_to_ind`


  + `rc_to_ind` has a typo: `i >> 0` instead of `i >= 0`. This will evaluate
    to true only if i != 0, explaining the `buy A 1` bug. Moreover, it means
    `i` can be negative.
  > if we can set `i` to -3, it'll retrieve the 3rd last drink, i.e. the RGD
  > upon further inspection, there are in fact no checks on what the row/col
    values are, only that they're 1 character each. Also the way `rc_to_ind`
    is written is rly hacky lol
  = The slot @2 will evaluate to `i = 4*(-1) + (2 - 1) = -3`, so the
    command `buy @ 2` will do it. The command `refill @ 2` will also refill
    the correct slot, but we need to unlock the machine first.

    

  + On initialisation, `shuffle` is called, then the key is set to the rng value,
    then the counts of the 16 slots are set directly from the rng value WITHOUT
    shuffling first.
  > The counts are set by effectively slicing the rng value into 4-bit chunks
    and mapping the chunks directly to the counts, e.g.

    rng = 0x0123456789ABCDEF

    ind 0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15
    cnt F  E  D  C  B  A  9  8  7  6  5  4  3  2  1  0 

  > Equivalently, the counts are set to each digit of the rng value in hexadecimal,
    in reverse.
  = Concatenate the counts in order, reverse, then convert from base 16
    to base 10. This is the key!


Full Solution
1. Unlock the machine using the `unlock` command, extracting the key
   using the method above.
2. Restock the RGD with the command `refill @ 2`
3. Use the `insert` command to add at least $8.80
4. Buy the RGD with the command `buy @ 2` 

"""
