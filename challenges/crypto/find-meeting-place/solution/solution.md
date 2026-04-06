# Find Meeting Place - Solutions

**Flag**: `disorientation{hanna-neumann-building}` (`disorientation{hanna-neumann}` is also acceptable)

This is a cryptography problem, where you are tasked to break a very weak cipher. The best way to do it is derive the encryption key and decrypt using `cipher.py`.

Reading the python code carefully, you will realise that the encryption is done by first taking a letter let's say `A`, then multiplying it by some value `a`, then with another value `b` added to it, all of which is reduced modulo 23. These operations are done on their alphabetical positions. Characters are formatted in lines of size 16, and then each line is shifted to the right by `s * i` for some s, and `i` is the line number starting at 0. 

The vital starting point of this challenge is the message pair, copied below for convenience.

**Plaintext**
```
E N G I N E E R I N G I S B E T
T E R T H A N C O M P U T I N G
```

**Ciphertext**
```
A Q B C Q A A S C Q B C H K A T
I T C Q B T A S T N V Q W F E R
```

## Finding s

There are many ways of finding out what `s` is, below is one method.

We know that the first line is never shifted since `s * 0` is just 0, and that the last character `T` of the plaintext is mapped to itself. The second line of the plaintext also starts with `T`, and has another `T` three characters away. We can then find the location of the same pattern in the second line of the ciphertext, which is found in index 5. (Don't be fooled into believing that `s` is 1 because the first `T` appears in index 1, this `T` is rolled over from the end of the line). For this reason, we can safely assume that `s` is 5, since the pattern `T . . T` is unique in the plaintext second line.

## Finding a and b

Given a letter `x`, recall that the transformed letter can be derived using the following equation: `T(x) = (a * x + b) mod 23`. Although we reduce modulo 23 in the end, we have well defined arithmetic operations here to work out `a` and `b` as two unknowns if we have a simultaneous equation. Luckily, our plaintext/ciphertext pair comes handy again. We proceed by picking two mappings, let's say, `E -> A` and `G -> B`. We can get their alphabetical position, and derive that `T(4) = 0` and `T(6) = 1`. Hence, 

``` 
0 = (a * 4 + b) mod 23 
1 = (a * 6 + b) mod 23
```
Subtracting equation 1 from equation 2, 
``` 
1 = (a * 6 - a * 4) mod 23

=> 1 = 2 * a mod 23
```
Now, since `12` is the multiplicative inverse of `2` modulo 23, we have `a = 12`. Now that we have access to `a`, we can simply plug it in to equation 1 to derive `b`.

```
0 = (12 * 4 + b) mod 23 
=> 0 = (48 + b) mod 23 
=> 0 = (2 + b) mod 23 
=> 21 = b mod 23 
=> b = 21
```
Now, with the key, which is `(a=12, b=21, s=5)`, simply decrypt the original ciphertext using `cipher.py`, and the result should be

```
C O M E O N F I R S T O F F E B
T H E E N G I N E E R I N G S T
U D E N T S W I L L T A K E O V
E R W E S H A L L M E E T I N T
H E H A N N A N E U M A N N B U
I L D I N G A T T A C K A T S U
N S E T A N D W E W I L L W I N
```
This message reads "Come on first of feb, the engineering students will take over. We shall meet in the Hanna Neumann Building. Attack at subset and we will win."

Hence, the flag is `disorientation{hanna-neumann-building}`.