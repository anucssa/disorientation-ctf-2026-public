# Solution

PSREE is a pwn challenge and not a rev challenge. The SHA hashing logic is 
completely irrelevant to the challenge other than disguising the code below
as reasonable but badly written and formatted Rust like the rest of the code.
```rs
pub fn sha_apply<'a, 'b>(hasher: &'a &'b RefCell<Sha256>, val_b: &'b ExprValue) -> &'a ExprValue {
    match val_b {
        ExprValue::Number(n) => hasher.borrow_mut().update(n.to_le_bytes()),
        _ => {}
    }
    val_b
}
pub fn attach_hash<'a, 'b, 'c, 'd>(x: &'a ExprValue, hasher: &'static &'static RefCell<Sha256>) -> &'b ExprValue {
    let f: for<'x> fn(_, &'x ExprValue) -> &'b ExprValue = sha_apply;
    f(hasher, x)
}
```

These 2 pieces of code exploit an existing soundness bug in the Rust compiler
that allows us to alter any lifetime from one to another. See
https://github.com/Speykious/cve-rs/blob/main/src/lifetime_expansion.rs for
a source code this piece of code was derived from. The Rust compiler bug report
is here https://github.com/rust-lang/rust/issues/25860. The excessive use of 
unnecessary lifetimes in other functions are there to help hide these 2 functions
from inspection by the ctf players.

In PSREE this is used to trick the Rust compiler into thinking that the `ExpressionTree`
initialisation in `recompute_tree` looks valid.
```rs
fn recompute_tree<'a, 'b, 'c, 'd>(
    array: &'a [ExprValue],
    tree: &'b mut Option<ExpressionTree<'c>>,
    hasher: &'static &'static RefCell<Sha256>,
) -> &'a [ExprValue] {
    // just make a new one for now, bit too hard otherwise :(
    let mut leftover_array = array;
    let mut new_tree = None;
    while leftover_array.len() > 0 {
        match &leftover_array[0] {
            ExprValue::Number(n) => {
                // time to end it
                if new_tree.is_none() {
                    new_tree = Some(ExpressionTree {
                        // sneakily transform &leftover_array[0]'s local lifetime to 'b
                        operation: attach_hash(&leftover_array[0], hasher).into(),
                        left_child: None,
                        right_child: None,
                    });
                    leftover_array = &leftover_array[1..];
                }
                break;
            }
            ExprValue::Expr(e) => {
                if new_tree.is_none() {
                    // do the illegal transformation here as well!
                    let operation = attach_hash(&leftover_array[0], hasher).into();
                    leftover_array = &leftover_array[1..];
                    let mut left_child = None;
                    let mut right_child = None;
                    leftover_array = 
                        recompute_tree(leftover_array, &mut left_child, hasher);
                    leftover_array = 
                        recompute_tree(leftover_array, &mut right_child, hasher);
                    let left_child = left_child.map(Box::new);
                    let right_child = right_child.map(Box::new);
                    new_tree = Some(ExpressionTree {
                        operation,
                        left_child,
                        right_child,
                    })
                }
                break;
            }
        }
    }
    if let Some(new_tree) = new_tree {
        let _ = tree.insert(new_tree);
    }
    leftover_array
}
```

This means the compiler will happily let us modify and annihilate any values
inside the queue `Vec` while still thinking that the tree is valid. The tree holds
```rs
enum TreeRef<'a> {
    Expr(&'a Box<dyn Expression>),
    Number(&'a i64)
}
```
in each node. Its worth noting that a `&'a ExprValue` isn't used here to reference
the array, which means the enum discriminant is stored locally in the tree and
not updated when the array is. We can use option `(1)` to modify the array after
having already constructed the tree using `(3)` which will make the tree misinterpret
one enum variant as another.

`Box<dyn Trait>`s in Rust are (as of writing this challenge) represented as a
fat pointer where the first 32 bits are a pointer to struct data and the last
32 bits are a pointer to the vtable associated with the trait object.

Since an `i64` and a `Box<dyn Expression>` both take up 64 bits, we can make
the tree misinterpret an `i64` as a `Box<dyn Expression>` to then control the
vtable address and jump to the `PrintFlag` vtable address.

We don't know the exact vtable address because PIE is turned on for the
executable but we know the relative distance between where the vtables are placed.
If we make the tree misinterpret a `Box<Add>` as an `i64` and use the print
function, it will leak `Add`'s vtable address. According to Ghidra it is placed `0xd8`
behind `PrintFlag`'s vtable. We can compute `PrintFlag`'s vtable address by doing
`flag_addr = ((add_addr >> 32 + 0xd8) << 32) | (add_addr & 0xFFFFFFFF)`

We can then make the tree misinterpret an `i64` as a `Box<dyn Expression>` to
finish the challenge.

The exact steps are:

Insert original equation:
1. (2) "+"
2. (2) "1"
3. (2) "1"

Construct tree that believes the 0th slot is a `+`:
4. (3)

Set slot 2 to a `+` so that the tree leaks its vtable address.
5. (1) 2 "+"
6. (4)

Compute `flag_addr = ((add_addr >> 32 + 0xd8) << 32) | (add_addr & 0xFFFFFFFF)`
to get the flag vtable addr and reinsert into tree to force wrong computation
7. (1) 2 "1"
8. (1) 0 "flag_addr value"
9. (5)

Finally we get the flag `disorientation{1s_th3t_a_s0und3ss_h0le?!}` printed.