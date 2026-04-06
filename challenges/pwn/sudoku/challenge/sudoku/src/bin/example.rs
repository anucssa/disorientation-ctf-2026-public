use itertools::Itertools;
use rand::{Rng, SeedableRng, rngs::Xoshiro256PlusPlus};
use sudoku::compute_key;

fn main() {
    let sudoku = [[1, 2, 3, 4], [3, 4, 2, 1], [2, 1, 4, 3], [4, 3, 1, 2]];

    let mapping = [4u8, 1, 3, 2];

    let mut rand = Xoshiro256PlusPlus::seed_from_u64(0xdeadbeef);

    let keyed: Vec<Vec<_>> = sudoku
        .iter()
        .map(|row| {
            row.iter()
                .map(|&cell| {
                    let num = mapping[cell - 1_usize];
                    let key = rand.next_u64();
                    (num, key)
                })
                .collect()
        })
        .collect();

    let res = keyed
        .iter()
        .map(|row| {
            row.iter()
                .map(|&(num, key)| {
                    let mut x = hex::encode(compute_key(num, key));
                    x.truncate(6);
                    x
                })
                .join(",")
        })
        .join(":");

    println!("{res}");
}
