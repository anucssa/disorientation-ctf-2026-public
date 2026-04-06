# [Challenge Name]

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

**Brief Description:** format string vulnerability to become 'admin' and pop shell

**Category:** Pwn

**Difficulty:** Hard

**Suggested Point Score:** 350

**Hosting Requirements:** Mixed

<!-- Optional tags for chained challenges. Note that frontend for this is not yet implemented.
**Predecessor**: predecessor_chal_name
**Successor**: successor_chal_name
-->

## noCTF Challenge Description (Markdown):

The online hacking villain Zoowee Blubberworth is at it again!

Authorities determined their last location and recovered a mobile phone believed to belong to Zoowee. Our forensics team have cracked the passcode and found it exchanging TCP packets with a server of some sort... it seems to be related to an app Zoowee has been using to remotely check their devices' battery levels?

Now it's up to you to wriggle your way into Zoowee's evil server!

> Connect to the challenge by netcat using\
> `nc <address> 2457`\
> You may need to set up a Linux x86_64 virtual machine to develop your exploit on the supplied executable. Also note that you can run the challenge locally using Docker if you wish.

## Flag(s) or Flag Regex:

- disorientation{%z%o%0%w%3%e_m4m4!}

## List of Challenge Filenames [FileSize <15MB]

- [chal.zip](ctf/chal.zip)
