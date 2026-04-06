The solution script can be run in challenge `cargo run --bin solver`.

Firstly, we know we need to solve extreme difficulty. Having a look at the Sudoku you might notice that it isn't solvable (note: the generator specifically picks puzzles where no constraints are violated but cannot be solved).

As such some other method to get around must be found.

There exists a debug option, enabling it prints errors and also the current state. Crucially this contains the random number generator. This tells us that Xoshiro256PlusPlus the rng in use.

Next one might notice that the seed looks awfully like a timestamp, almost like the UTC timestamp of the start of the request in ms.

We can also see that the operations (pick challenge, and row/col to ask for) use the rng changing its internal state.

Thus, if we solve an easy puzzle and keep track of what it challenges us with we can spray timestamps and replay the rng to see which one we are on.

With the rng secured we can now, "solve" the extreme puzzle by predicting the question and sending data such that it looks like we have solved it.

Finally we get the flag as part of the SOLVED message.

