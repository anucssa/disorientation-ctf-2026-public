"""
Sample solution for Flag 1

Objective: buy the Printer Ink
Problem: it's like $300k so we needa insert like 150k coins

Solution: generate the required commands, pipe it in
"""

with open("sol1-out.txt", "w") as file:
    for i in range(200_000):
        file.write("insert $2\n")
    file.write("buy C 3\n")
    file.write("exit")

