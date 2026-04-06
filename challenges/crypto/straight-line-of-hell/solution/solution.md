# Solution

**Flag:** `disorientation{l*ne4r1ty-iS-a-cuuuurs3!}`

This challenge was designed for people experienced in cryptography, scripting and mathematics. Check out `sol.py`, configuring the server address and port number in the script and running it will crack this challenge.

Note that this solution assumes basic linear algebra knowledge.

## Explanation 

First, let's summarise the information we have.
- Our goal is to decrypt a mysterious piece of ciphertext.
- The cipher structure is unknown.
- The key is unknown.
- There is a critical security vulnerability in the cipher.
- The same key is used everywhere.
- We have an oracle that can encrypt anything for us.
- There is an unknown python script used during the construction of the cipher. 

Our goal is to identify the vulnerability and decrypt the flag, and since we have an encryption oracle, we are in a **chosen-plaintext setting**. 

Usually, a chosen-plaintext attack means finding patterns in plaintexts and ciphertexts (as we can generate many) to derive the key. However, since we don't even know the structure of the cipher, there is no way we can find the key. Luckily, the security vulnerability allows us to find a way to decrypt the flag **directly** without a key. 

## Linearity 

The vulnerability is that the cipher is *linear*. This comes from a few clues:
1. The name of the challenge: "straight-line-of-hell"
2. The name of the cipher: "HellLine"
3. The unknown python script (more on that later). 

One way to confirm our theory is to first encrypt 0, as we notice that the ciphertext is also 0. This is a good sign, as all linear maps map 0 to 0. We can then confirm that the cipher is linear by running through a couple of tests: pick two random 32-bit plaintext blocks `P1` and `P2`, you can verify that `E(P1 ^ P2) = E(P1) ^ E(P2)`, you will realise that this holds true no matter what values you pick.

*But hold on! What is all the XORing about? Isn't linearity to do with vector spaces?*

That's right, in cryptography, a plaintext/ciphertext block is considered as a vector of bits, that lives in a vector space over the field `GF(2)`, which is a finite field of 2 elements. Addition and multiplication are well-defined with `XOR` and `AND` operations respectively (you can verify this!) Therefore, "addition" of two blocks is simply bitwise-XOR. 

Some of you may recall that in general for linearity to hold for a function `f`, `f(cx) = cf(x)` must hold for all `x`, where `c` is a scalar. However this criteria always holds when our field is `GF(2)`, since `1*x = x` and `0*x = 0` for all 0. 

## Reconstruction

Why is linearity such a big vulnerability? Because we can break it very easily with linear algebra. Recall that every linear map is represented by a matrix. In our case, the entire cipher is precisely `c = A @ p`, where `A` is some unknown 32x32 matrix, and `@` denotes the operator used for matrix multiplication. To find this matrix, we can chose to encrypt standard-basis vectors. **The ciphertext of a standard-basis vector with the i'th bit set to 1 must represent the i'th column of the matrix `A`**. Try drawing this out, and you will see why. For example, encrypting `0b000...01` will give us the `0`'th column, as the plaintext is the `0`'th standard basis vector. 

We can thus reconstruct `A` by encrypting every basis vector. We *can* do this by hand, but let's not, it's too tedious. A simple python script can do it for us instead. 

*Note*: If you are confused about the orientation of the vectors/matrices with respect to the plaintext/ciphertext blocks, the comment in `script.py` can help :). 

## Matrix Inversion 

Having reconstructed the encryption function in our cipher means the cipher is effectively broken. The last step is to decrypt the flags, but that requires us to find the inverse of our encryption function. This is of course, represented by the inverse matrix of `A`. Doing this by hand would be a nightmare, please don't. However, this is where `script.py` comes in. Even though it is heavily obfuscated, reading this carefully reveals that it uses numpy to find an inverse matrix through Gaussian elimination. 

Maybe with some help from Google, we can convert our matrix into a numpy array, pass it in our script and invert it. Indeed, after inverting our matrix, using numpy and multiplying it with our original matrix results in the identity matrix, meaning that we have also found the inverse matrix that represents the decryption function of the cipher. 

## Flag Derivation

Now, apply a matrix multiplication onto each block in `flag.txt`, this requires some data manipulation in python, and then converting it to ascii will review that the flag is `disorientation{l*ne4r1ty-iS-a-cuuuurs3!}`. 

## Conclusion

Indeed, linearity is a curse. If you are designing encryption algorithms, *never* make it linear. In fact, even if your cipher can be closely approximated by a linear map, the cipher will be vulnerable to probabilistic attacks. For this reason, the cryptographic community published measurements of **non-linearity**. Rijndael's S-box, used in AES, is a famous example of a bijective function that helps AES achieve incredibly strong non-linearity.