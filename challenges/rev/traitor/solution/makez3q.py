# This file was used to help with creating the challenge.
import string
import z3
import random
letters = list(map(lambda x: z3.Int(x), string.ascii_lowercase))
print(letters)
random.seed(123438207104)
solutions = [random.randint(0, 10) for _ in letters]
print(solutions)
from z3 import *
import itertools
s = Solver()

correct_bundle = []
for (letter, soln) in zip(letters, solutions):
    correct_bundle.append(letter != soln)
correct_statement = Or(*correct_bundle)
# print(correct_statement)
# Add correct_statement just to make sure only soln is valid.
# s.add((correct_statement))

rust_string = ""
rust_string += "trait CA {}\n" # trait A for multiples of 3
rust_string += "struct Op2<A,B>(A, B);\n"
rust_string += "trait CB {}\n" # trait B for lhs less than rhs
rust_string += "trait CE {}\n" # (10 - lhs) > rhs
# add the number structs first
number_to_word = {
    0: "Zero",
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine",
    10: "Ten"
}
for i in range(0, 11):
    # struct definition
    struct_name = number_to_word[i];
    rust_string += f"struct {struct_name};\n"
    if i % 3 == 0:
        rust_string += f"impl CA for {struct_name} {{}}\n"
for i in range(0, 5):
    struct_name = number_to_word[i];
    rust_string += f"impl CE for Op2<{struct_name}, {struct_name}> {{}}\n"
for (a, b) in itertools.permutations(range(0, 11), 2):
    if a == b:
        continue
    if a < b:
        struct_left = number_to_word[a]
        struct_right = number_to_word[b]
        rust_string += f"impl CB for Op2<{struct_left}, {struct_right}> {{}}\n"


for (a, b) in itertools.permutations(range(0, 11), 2):
    if a == b:
        continue
    if (10 - a) > b:
        rust_string += f"impl CE for Op2<{number_to_word[a]}, {number_to_word[b]}> {{}}\n"

rust_string += "struct Op3<A,B,C>(A, B, C);\n"
rust_string += "trait CC {}\n" # A + B == C
rust_string += "trait CD {}\n" # A - B > C
for (a, b, c) in itertools.product(range(0, 11), repeat=3):
    if (a + b) == c:
        rust_string += f"impl CC for Op3<{number_to_word[a]}, {number_to_word[b]}, {number_to_word[c]}> {{}}\n"
    if (a - b) > c:
        rust_string += f"impl CD for Op3<{number_to_word[a]}, {number_to_word[b]}, {number_to_word[c]}> {{}}\n"


constraints = []

for (letter,soln) in zip(letters, solutions):
    if soln % 3 == 0:
        generic_name = str(letter).upper()
        constraints.append(f"{generic_name}: CA")
        s.add(letter % 3 == 0)
# s.add()
for i in range(len(letters) - 1):
    if solutions[i] < solutions[i + 1]:
        lhs = str(letters[i]).upper()
        rhs = str(letters[i + 1]).upper()
        s.add(letters[i] < letters[i + 1])
        constraints.append(f"Op2<{lhs}, {rhs}>: CB")
for (a, b, c) in itertools.combinations(range(len(letters)), 3):
    a_s = str(letters[a]).upper()
    b_s = str(letters[b]).upper()
    c_s = str(letters[c]).upper()
    if random.randint(1, 2) == 1:
        if (solutions[a] + solutions[b] == solutions[c]):
            s.add((letters[a] + letters[b]) == letters[c])
            constraints.append(f"Op3<{a_s}, {b_s}, {c_s}>: CC")
    else:
        if ((solutions[a] - solutions[b]) > solutions[c]):
            s.add((letters[a] - letters[b]) > letters[c])
            constraints.append(f"Op3<{a_s}, {b_s}, {c_s}>: CD")
for (a, b) in itertools.permutations(range(len(letters)), 2):
    a_s = str(letters[a]).upper()
    b_s = str(letters[b]).upper()
    if random.randint(1, 2) == 1:
        if (10 - solutions[a] > solutions[b]):
            s.add((10 - letters[a]) > letters[b])
            constraints.append(f"Op2<{a_s}, {b_s}>: CE")
sum_total = sum(solutions)
letters_sum = 0
for letter in letters:
    letters_sum += letter
s.add(letters_sum == sum_total)


if s.check() == sat:
    m = s.model()
    # Sort declarations by their name
    sorted_decls = sorted(m.decls(), key=lambda d: d.name())
    
    # Print sorted model values
    values = [m[d] for d in sorted_decls]
    print(values)
    # for d in sorted_decls:
    #     print(f"{d.name()} = {m[d]}")
else:
    print("No solution")
random.shuffle(constraints)
constraints_string = ", \n".join(constraints)
solutions_structs = [number_to_word[i] for i in solutions]
solutions_generics = ', '.join(solutions_structs);
# print(f"type Solution = Question<{solutions_generics};")

generics = ', '.join([letter for letter in string.ascii_uppercase])
rust_string += f"use std::marker::PhantomData;\n";
rust_string += f"struct Question<{generics}>(PhantomData<({generics})>);\n"
rust_string += f"""
impl<{generics}> Question<{generics}> where
{constraints_string}
{{
    pub fn new() -> Self {{Self(PhantomData)}}
    pub fn succeed(self) {{
        println!(\"You got the flag!\")
    }}
}}\n
type Solution = Question<{solutions_generics}>;

fn main() {{
    let solution = Solution::new();
    solution.succeed();
}}
"""
import pyperclip
pyperclip.copy(rust_string)

# print(rust_string)
# print(constraints)