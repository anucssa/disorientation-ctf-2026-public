# tROPhy-collection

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

**Brief Description:** A vulnerable service is exposed on the target's machine... can you find a way in?

**Category:** Pwn

**Difficulty:** Hard

**Suggested Point Score:** 400

**Hosting Requirements:** Mixed

<!-- Optional tags for chained challenges. Note that frontend for this is not yet implemented.
**Predecessor**: predecessor_chal_name
**Successor**: successor_chal_name
-->

## noCTF Challenge Description (Markdown):
The online menace _Zoowee Blubberworth_ was apparently a bit of an athletics prodigy back in the day.\
Our team has found an exposed service on their machine - it seems to be some sort of debugging service for an IoT trophy cabinet...

We need you to find a way into the server so we can thwart Zoowee's evil plots!

> Connect to the challenge by netcat\
> ```nc <address> 1346```\
> You may also want to run the challenge locally using the `Dockerfile`, or analyse the supplied code & binary.

> This challenge may require you to set up an x86_64 Linux VM to test your solutions locally.

## Flag(s) or Flag Regex:

- disorientation{st0p_ROP_4nd_r011!}

## List of Challenge Filenames [FileSize <15MB]
<!--
Files listed here will be provided to competitors on the challenge page below
the description. Please store all resources for release in the ctf subdir. 
- eg steganography.png
- eg binary.exe
-->
- [chal.zip](ctf/chal.zip)
