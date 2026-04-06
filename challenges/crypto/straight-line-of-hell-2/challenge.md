# Straight Line of Hell II


**Author(s):** Harold Gao

**Brief Description:** Cryptanalysis of linear cipher, except in a known-plaintext setting, not chosen-plaintext setting.

**Category:** Crypto

**Difficulty:** Hard

**Suggested Point Score:** 500

**Hosting Requirements:** Files Only

**Predecessor:** Straight Line of Hell

## noCTF Challenge Description (Markdown):

Zoowee finally realised that HellLine was vulnerable, but he didn't make any changes to the cipher. Instead, he changed the key, and took down the oracle service. Luckily, Duffy snooped some plaintexts and its corresponding ciphertexts used by Zoowee before the oracle was shut down (with the new key). Apparently, these bytes just happened to satisfy a very helpful property... 

Can you use this information to decrypt the key?


## Flag(s) or Flag Regex:
Exact match:
```
disorientation{also-br34ks-in-kn0wn-pt!}
```

## List of Challenge Filenames [FileSize <15MB]
<!--
Files listed here will be provided to competitors on the challenge page below
the description. Please store all resources for release in the ctf subdir. 
- eg steganography.png
- eg binary.exe
-->
[snooped_files.zip](challenges/crypto/straight-line-of-hell-2/ctf/snooped_files.zip)

## TODO
- [ ] Playtest 1
- [ ] Playtest 2
