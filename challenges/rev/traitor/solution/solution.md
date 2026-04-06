# Solution

`main.rs` contains struct definitions for 0 to 10. There are 5 property traits
`CA`, `CB`, `CC`, `CD`, `CE`. `Op2` and `Op3` are used to check property of 
pairs or triplets of numbers.

The list of constraints is listed under the `where` clause in the impl block for
`Question`.

The solution can be found by loading all constraints into a smt solver like Z3
and finding the only solution.

```rs
type Solution = Question<Six, Seven, Ten, Five, Two, Five, Five, Five, Six, One, Three, Three, Six, Nine, Five, Ten, Zero, Ten, Three, Six, Three, Two, Three, Three, Five, Six>;
```
with the flag being `disorientation{6,7,10,5,2,5,5,5,6,1,3,3,6,9,5,10,0,10,3,6,3,2,3,3,5,6}`.

The main idea is we have a large number of trait implementations and requirements, which can
be translated into a SMT problem (finding which numbers satisfy a set of equations).

We can parse the script and pass the data into an SMT solver to get our flag.
The solution script is in `soln.py`. It uses Z3 as the solver but other solvers
should also be able to do this challenge.


The script used to produce this challenge is also available in `makez3q.py`

This challenge is heavily inspired by UIUCTF's `weirdcaml` challenge.
You can access details of that challenge here:

https://github.com/sigpwny/UIUCTF-2025-Public/blob/main/WRITEUPS.md