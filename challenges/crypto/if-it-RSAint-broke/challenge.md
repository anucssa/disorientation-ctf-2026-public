# if-it-RSAint-broke

<!--
Categories:
  - scav: The scavenger hunt!
  - osint: open-source intelligence
  - crypto: cryptography
  - web: web-based challenges (incl. apis)
  - rev: reverse engineering
  - misc: miscallenous (digital) challenges, incl. stega
  - pwn: hack into specially designed environments/programs:w
Difficulties:
  - Beginner: Challenges designed to introduce a core component of its
      respective topic/category. The 'trick' should be obvious enough to
      be derived directly from the description or provided materials.
      Expected to be solved by >75% of teams who attempt it.
  - Easy: Challenges requiring a small amount of insight or research into
      the respective topic/category and/or a reasonable amount of effort into
      solution design. 
      Expected to be solved by 30-75% of teams who attempt it.
  - Medium: Challenges that focus deeper on a particular topic, require the
      combination of multiple ideas, and/or take more effort to develop
      solutions for.
      Expected to be solved by 10-30% of teams who attempt it.
  - Hard: Challenges that call for an intense level of research or solution
      design, requiring a higher level of creativity, analytical skills, or
      experience.
      Expected to be solved by <10% of teams who attempt it. Note that less
      teams will attempt challenges this difficult.
  - Very Hard: Reserved for really crazy challenges. We should ideally not have
      any of these, though 1 or 2 are fine if the ideas are particularly
      beautiful or relevant.
      Expected to have 0-3 solves ig

Authors: feel free to use pseudonym/discord handle

If this challenge is not part of a sequence (one chal after another), remove
the *Predecessor* and *Successor* lines. Else:
Predecessor: The challenge that unlocks this one once completed.
Successor: The challenge that unlockes once this one is completed.
-->

**Author(s):** justjayiguess

**Brief Description:** Hastad broadcast attack on RSA

**Category:** Crypto

**Difficulty:** Hard

**Suggested Point Score:** 400

**Hosting Requirements:** Files Only

<!-- Optional tags for chained challenges. Note that frontend for this is not yet implemented.
**Predecessor**: predecessor_chal_name
**Successor**: successor_chal_name
-->

## noCTF Challenge Description (Markdown):

We've managed to obtain logs from an encrypted broadcast sent by Zoowee Blubberworth to all their accomplices.\
Our analysts believe they have an up-to-date copy of the software used to perform this encryption. They say that the broadcast likely held information relating to an upcoming meeting between cybercriminals.

Can you find a way to crack the code?

## Flag(s) or Flag Regex:

- disorientation{hAst4D-la-v15Ta-b4by}

## List of Challenge Filenames [FileSize <15MB]
<!--
Files listed here will be provided to competitors on the challenge page below
the description. Please store all resources for release in the ctf subdir. 
- eg steganography.png
- eg binary.exe
-->
- [crt.py](ctf/crt.py)
- [log.txt](ctf/log.txt)
