# Solution

`generator.c` takes 1 second to check each digit and returns early if a digit
fails the check so you can use the response time to determine how many digits
you got correct.

For example, `1,4,2,0,0,0` and a response time of 3 seconds would mean the first
3 digits are correct but the 4th one isn't. A script can guess each digit by
finding the digits that extend the response time. My implementation is in
`solution.py`.