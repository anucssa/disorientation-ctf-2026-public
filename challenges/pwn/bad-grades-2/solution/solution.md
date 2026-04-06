# Solution

**Flag:** `disorientation{c4tastr0ph1c-b0unds-ch3ck!}`

This challenge asks the player to identify an erroneous array bounds check that can enable users to access memory outside of the array set for grades. 

## Explanation

To solve the problem, we must set u2338's grades to 100. Only admins have access to write permissions, and we are unfortunately not admins. To log on as an admin, we are prompted with a password, which we do not know.

Thus, we can solve this challenge if we can find the password. Luckily, the changelog gives us an unusually specific clue:

```
- Admins require a password to log in, the password is loaded along with the grades in a `struct` when the program is initialised.
```
The password is loaded with the grades in a struct. Since we have read access as a standard user, if we can make an array out of bounds read into the password buffer, then we can derive the password characters one by one. This can further be confirmed, when we attempt to load a negative value, as it says UIDs must be greater or equal to 0, and less than 11000, even though there are only 10000 students. 

We know that there are only 10,000 elements in the array from this clue in the changelog:
```
This means we only need 10,000 bytes rather than 40,000 bytes to hold student grades.
```
So, let's start trying to read out-of-bounds indices. Reading the grades from uid 10,000, the first NUL byte we see is `10,015`, so the password is likely held in `[10000, 10014]` excluding the NUL byte. We can convert this by matching each number with it's corresponding ASCII character (executing `man ascii` is helpful here if you are on Mac or Linux), and indeed, the result is `P@ssw0rd1_admin`, which is most certainly the password. 

Now, simply type `EXIT`, log on as admin using the password, and change the grades for `u2338` to 100, and the flag will be displayed to you immediately after.