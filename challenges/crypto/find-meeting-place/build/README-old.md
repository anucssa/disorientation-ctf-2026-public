# Find Meeting Place

## Problem Description 

You've heard news that a group of engineering students are planning to take over ANU, abolish computing and make everyone switch to an engineering degree. As a proud computer science student, you must stop them at all costs. 

You recently received the following message from the engineering students encrypted with their own cipher (how the cipher works is open to the public described in the next sub-section).

```
W F E A F Q M C S H T F M M A K
C Q B H T T N A A Q B C Q A A S
J C P P T V D A F U I L A Q T H
S J A H N V P P E A A T C Q T A
Q Q K I N A N V Q Q V Q A I E V
T T V W D V T H I C P L C Q B V
A T V Q L J A J C P P J C Q Q H 
```
It is guranteed that this message is used to schedule a meeting place for these people to gather and take over the school, and you have been tasked to decrypt this message, and find this meeting place. The flag to this problem is formatted as `disorientation{<place>}` where spaces are replaced with a hyphen. For example, if the place of meeting is the chifley library, then the flag would be `disorientation{chifley-library}`.

## The Cipher 

The cipher used to encrypt the message is described in this section. Firstly, input and outputs of the cipher are restricted to English characters except from characters `X, Y, Z`, in upper case, separated by spaces, with exactly 16 alphabetical characters per line. The encryption key contains three numbers `a`, `b`, and `s` between 0 and 22 (inclusive). 

### Encryption

Each character is first transformed by having their alphabetical position multiplied by `a`, then with `b` added to it, all of which are reduced modulo 23. For example, if `a = 3` and `b = 5`, and we are encrypting the character `I`, then the following steps occur:
1. First, get the alphabetical position of `I`, which is 8 (the alphabetical position of `A` is 0 in 0-indexing).
2. Calculate `a * 8 + b` which is `3 * 8 + 5 = 29`.
3. Reduce it modulo 23: `29 % 23 = 6`. 
4. Convert it as an alphabetical position back to a character. Since the sixth alphabetical character (assuming 0-indexing) is `G`, the answer is `G`.

Once the transformation is applied to every character, each line of characters is shifted to the right by a specific amount. The amount starts at 0 for the first line, and for each new line, the amount to shift increments by `s`. For example, if `s` is 3, then the first line is not shifted at all, the second line is shifted to the right by 3, the third line is shifted by 6, then 9, 12, etc.

Here is an example:

Before shifting:
```
A B C D E F G H I J K L M N O P
A B C D E F G H I J K L M N O P
A B C D E F G H I J K L M N O P
A B C D E F G H I J K L M N O P
```

After shifting:
```
A B C D E F G H I J K L M N O P
N O P A B C D E F G H I J K L M (-> 3 times)
K L M N O P A B C D E F G H I J (-> 6 times)
H I J K L M N O P A B C D E F G (-> 9 times)
```

> Remember that this cipher always works with a modulus of `23`, not `26`! If you are wondering why, `23` is a prime number, which is needed to make sure that decryption is well defined.

## Resources

To help you solve this challenge, you are given a few tools. Firstly, `cipher.py` is a python script that can encrypt and decrypt messages given `a, b, s`. The usage is as follows:

```
python3 cipher.py <m> <input file> <output file> <a> <b> <s>
```

1. `<m>` should be `-e` for encryption, and `-d` for decryption.
2. `<input file>` should be a text file that contains the input plaintext or ciphertext .
3. `<output file>` is the name of an output file for the encrypted ciphertext or decrypted plaintext.
4. `<a>`, `<b>`, `<s>` is the input key for encryption/decryption.

Aside from this, your colleague found a message encrypted **with the same key** as the one you will be trying to decipher. You have access to the message in both plaintext and ciphertext form, given below:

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

Again, your task is to decrypt the encrypted message written in the problem description section, and find the meeting place. Good luck!!
