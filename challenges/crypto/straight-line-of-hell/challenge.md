# Straight Line of Hell

**Author(s):** Harold Gao

**Brief Description:** Symmetric-key cryptanalysis, cryptanalysis is a very tough field, and although this question is labeled hard, the cipher has a security vulnerability that is widely regarded as "trivially breakable". This CTF is designated to people who have strong cybersecurity, scripting and math background and wants a nice challenge.

**Category:** Crypto

**Difficulty:** Hard

**Suggested Point Score:** 450

**Hosting Requirements:** Hosted Service

## noCTF Challenge Description (Markdown):

Zoowee Blubberworth is planning to wreak havoc on earth. This secret operation is communicated through a mysterious symmetric-key cipher with an unknown key. All their messages are encrypted with the same key.

Your team found an exposed server which works as an oracle for the cipher, you may encrypt anything into ciphertexts with Zoowee's key, but you may not decrypt. He calls his cipher "HellLine", Blubberworth is a good cryptographer, but he seems to have forgotten about a critical security design choice. Your team snooped some bytes you suspect contains a code word they use encrypted with this cipher, this piece of text is in `flag.txt`. Furthermore, a mysterious python script were found containing code which helped the development HellLine, which lies in `script.py`.

You are not given the key, nor the encryption scheme, can you find the code word?

Note: *Everything in this challenge is encrypted with the same key.*

## Flag(s) or Flag Regex:

`disorientation{l*ne4r1ty-iS-a-cuuuurs3!}`

## List of Challenge Filenames [FileSize <15MB]
<!--
Files listed here will be provided to competitors on the challenge page below
the description. Please store all resources for release in the ctf subdir. 
- eg steganography.png
- eg binary.exe
-->
[flag.txt](ctf/flag.txt)
[script.py](ctf/script.py)

## TODO
- [ ] Playtest 1
- [ ] Playtest 2
