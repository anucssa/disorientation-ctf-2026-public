# Traitor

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

**Author(s):** Eisverygoodletter

**Brief Description:** Rust trait bounds puzzle

**Category:** Rev

**Difficulty:** Hard

**Suggested Point Score:** 450 points

**Hosting Requirements:** Files Only

<!-- Optional tags for chained challenges. Note that frontend for this is not yet implemented.
**Predecessor**: predecessor_chal_name
**Successor**: successor_chal_name
-->

## noCTF Challenge Description (Markdown):
<!-- 
The description of the challenge, displayed as-is on the challenge page.
Feel free to embed any images or web links, but include attachments in
the relevant section. Aim to keep it below 1 page, the shorter the better.
-->
The cybervillain Zoowee Blubberworth has been hiring a lot of (unpaid) interns.
One of these interns have leaked one of Zoowee's passwords using heavily
obfuscated code! Can you figure out what it is?

Flag format is the generics of the solution as numbers separated by commas. 
For example if the solution is `Question<One, Two, Three> then the flag is `disorientation{1,2,3}`.
Spaces should not be included, i.e. `disorientation{1, 2, 3}` is not a valid solution.


## Flag(s) or Flag Regex:
<!--
- disorientation{first_flag_here}
- disorientation{optional_second_flag_here}
- etc
-->
disorientation{6,7,10,5,2,5,5,5,6,1,3,3,6,9,5,10,0,10,3,6,3,2,3,3,5,6}

## List of Challenge Filenames [FileSize <15MB]
<!--
Files listed here will be provided to competitors on the challenge page below
the description. Please store all resources for release in the ctf subdir. 
- eg steganography.png
- eg binary.exe
-->
[main.rs](main.rs)
