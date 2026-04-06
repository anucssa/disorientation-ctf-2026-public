# bad-grades
**Author(s):** Harold Gao
**Brief Description:** Find the UID of a student hacker from a school database.
**Category:** Pwn
**Difficulty:** Medium
**Suggested Point Score:** 250
**Hosting Requirements:** Mixed

## noCTF Challenge Description (Markdown):
There are 10,000 students at the Ostralian National University (ONU). Recently, these students have done very well on a course, many got 100s. To make their achievements visible, professors assigned the lowest student IDs to students with highest grades.

There was one student who didn't get full marks, jealous of those who did, he maliciously set marks of those who didn't get full marks to 100. The school has hired you to find the UID of this hacker. You have been provided the following information.

- Among students who did not receive full marks, the hacker has the lowest UID.
- The school provided you a code snippet of the functions used by the hacker, refer to `bad-grades.c`.
- The system used to process grades is brand new, since the old system was too slow. The first thing that happened when the new system came online was the attack.
- You have read access to the system. Connect to \<ip\> \<port\>, then, enter `load \<uid\>`.

Submit the flag formatted as disorientation{uXXXX} where uXXXX is replaced with the student ID of the hacker. Do you have what it takes? Good luck!

## Flag(s) or Flag Regex:
- disorientation{u6729}