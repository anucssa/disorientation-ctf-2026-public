#set text(font: "Noto Sans")

#show raw: content => {
  if content.lines.len() <= 1 {
    highlight(radius: 2pt, fill: luma(235), top-edge: 1em, extent: 0.1em, bottom-edge: "descender")[#content]

  } else {
    set text(font: "Noto Sans Mono")
    box(fill: luma(235), inset: 8pt, radius: 4pt, width: 100%)[#content]
  }
}

= Sudoku verifier specification V1.1

== 1. Aim:

The purpose of this protocol is to enable a zero knowledge proof of solving a Sudoku puzzle, between a solver and a verifier.

It is designed such that the Verifier learns no information about the solution, but becomes sufficiently confident the submitter holds a valid solution after completing several trials.

== 2. Protocol

Note: For the purpose of this example we will be using a 4x4 Sudoku, at points inputs/outputs will be truncated it is expected that the full data is sent in the protocol.

The rules of Sudoku for the purposes of this protocol is that:

- All numbers in a row are different

- All numbers in a column are different

=== Step 1:

Server issues a challenge in a format such as the one below:

```
4x4:0,0,0,4:0,0,0,0:2,0,0,3:4,0,1,2

```

With this we can construct the Sudoku representing it.

#let cell(body) = square(align(center, body), outset: 0cm)

#stack(
  stack(
    dir: ltr,
    cell(""),
    cell(""),
    cell(""),
    cell(strong("4")),
  ),
  stack(
    dir: ltr,
    cell(""),
    cell(""),
    cell(""),
    cell(""),
  ),
  stack(
    dir: ltr,
    cell(strong("2")),
    cell(""),
    cell(""),
    cell(strong("3")),
  ),
  stack(
    dir: ltr,
    cell(strong("4")),
    cell(""),
    cell(strong("1")),
    cell(strong("2")),
  )
)

We can then find a solution which in this case is:

#stack(
  stack(
    dir: ltr,
    cell("1"),
    cell("2"),
    cell("3"),
    cell(strong("4")),
  ),
  stack(
    dir: ltr,
    cell("3"),
    cell("4"),
    cell("2"),
    cell("1"),
  ),
  stack(
    dir: ltr,
    cell(strong("2")),
    cell("1"),
    cell("4"),
    cell(strong("3")),
  ),
  stack(
    dir: ltr,
    cell(strong("4")),
    cell("3"),
    cell(strong("1")),
    cell(strong("2")),
  )
)

=== Step 2:

Now it's time to verify, the protocol will keep repeating these steps until the verifier is happy (i.e. suffiently confident the solver holds a solution).

=== Step 2.1

If the server sends `CHALLENGE` continue to 2.2.

If it sends `SOLVED` or `FAIL` the protocol has finished.

=== Step 2.2

The solver constructs a random mapping from each number to another (a shuffle works well for this) such as:

#box(inset: (left: 0.5cm))[
  $1 mapsto 4$

  $2 mapsto 1$

  $3 mapsto 3$

  $4 mapsto 2$
]

These numbers will be used in place of the actual numbers for just this challenge, in the next iteration a brand new set should be chosen.

The purpose of this is to ensure that the solver leaks no information. The verifier will only get access to one set of information where any correct answer is indistinguishable from another.

The solver then creates a random key (64bits) for each cell. This is to ensure that the solver cannot lie about what the encoded in each cell as the verifier will later check this value. We know this will prevent lying because SHA-256 is considered to be second pre-image resistant.

Finally, the solver sends in the same order as Step 1 the SHA-256 hash of the number + the key.

The hash can be computed in Rust with the following function:

```rs
/// Make sure the number used here is found from the mapping
fn compute_key(number: u8, key: u64) -> [u8; 32] {
  let mut sha = Sha256::new();
  sha.update([number]);
  sha.update(key.to_le_bytes());
  let mut result = [0; 32];
  result.copy_from_slice(&sha.finalize()[..]);
  result
}

```

So the message the solver would send would be for example (it is expected for the full SHA-256 has in the protocol but here they are truncated for brevity).

```
80fcad,587bc5,39c865,f40b12:30a1ee,339af4,b4e278,75bd28:
cfd0e8,862d1d,beb46c,23c38c:3cfde9,895381,165f0b,8baabf
```

=== Step 2.3

In this stage the solver will be asked to provide one set of information, this will not tell the verifier anything they do not already know about the solution. However, with some probability they will catch a lying solver in their lie as they shouldn't be able to find a second pre-image of the hash to pretend to be correct, or be lucky every single iteration.

The return format is left-right, top-down of the requested set of cells giving their number and key.

E.g. if asked for the first row, the response should be something like the below:

```
2:aaaa,3:bbbb,4:cccc,1:dddd

```

The verifier will ask for one of the below sets of information:

1. The initial set with `INITIAL`.

  The response is expected to be all the cells containing numbers that were provided at the start.

  This is used to ensure the challenge is mathematically the same and the solver didn't just change the problem.

2. A row with `ROW <N>` e.g. `ROW 1`

  The response is expected to be all the cells in the requested row, indexed from 1.

3. A column with `COL <N>` e.g. `COL 1`

  The response is expected to be all the cells in the requested column, index from 1.

=== Step 2.4

The verifier should verify the information provided ensuring that the constraints have been upheld.

For `INITIAL`, the verifier needs to check that all starting cells with same number have the same number in the response.

For `ROW/COL`, the verifier needs to check that there are no duplicate numbers in the response.

For all cases, the verifier needs to check that SHA-256 hash matches the information it was provided in step 2.2.

Then go back to 2.1, either continuing, sending solved or sending fail if one of the above tests failed.

= Recommended implementation guidelines

1. Use Rust to ensure no memory unsafe vulnerabilities.

2. Ensure a different mapping and key per cell each iteration to not leak any information.

3. For security ensure an adequate number of iterations have been performed 10 at minimum, so that the solver cannot cheat.

4. For security use a different random number generator for each different aspect of implementation.

5. For fairness, use `random_range` to pick numbers and options.

