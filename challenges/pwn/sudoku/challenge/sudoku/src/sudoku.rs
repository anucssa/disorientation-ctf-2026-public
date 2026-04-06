use std::ops::Range;

use anyhow::Context;
use itertools::Itertools;
use rand::{
    Rng,
    distr::{Distribution, Uniform},
    random_range, rng,
    rngs::SmallRng,
    seq::{IndexedRandom, SliceRandom},
};

use crate::compute_key;

#[derive(Debug, Clone)]
pub struct Sudoku {
    pub inner: Vec<Vec<u8>>,
}

impl Default for Sudoku {
    fn default() -> Self {
        Self::new()
    }
}

impl Sudoku {
    pub fn new() -> Self {
        Self {
            inner: vec![vec![0; 9]; 9],
        }
    }

    pub fn reset(&mut self) {
        self.inner
            .iter_mut()
            .for_each(|row| row.iter_mut().for_each(|cell| *cell = 0));
    }

    pub fn to_chal_str(&self) -> String {
        let mut r = String::from("9x9:");
        r.push_str(
            &self
                .inner
                .iter()
                .map(|row| row.iter().map(|cell| cell.to_string()).join(","))
                .join(":"),
        );

        r
    }

    pub fn zeros(&self) -> Vec<(u8, u8)> {
        self.inner
            .iter()
            .enumerate()
            .flat_map(|(x, row)| {
                row.iter()
                    .enumerate()
                    .filter(|&(_, n)| *n > 0)
                    .map(move |(y, _)| (x as u8, y as u8))
            })
            .collect()
    }

    pub fn parse(s: &str) -> anyhow::Result<Self> {
        let mut iter = s.split(":");
        if iter.next().context("short read")? != "9x9" {
            anyhow::bail!("expected 9x9 sudoku");
        }

        let inner = iter
            .map(|row| row.split(",").map(|cell| cell.parse()).try_collect())
            .try_collect()?;

        Ok(Self { inner })
    }

    // If solvable create a challenge that is solvable (who cares about unique)
    // If unsolvable will create a challenge where the entries do not violate any rules but a
    // solution cannot be found
    pub fn make_chal(&mut self, solvable: bool, cnt: usize) {
        let mut rng: SmallRng = rand::make_rng();
        let mut options = vec![];

        let n = Uniform::new(0u8, 9u8).unwrap();

        'outer: loop {
            self.reset();
            let mut c = cnt;
            let mut seen_numbers = 0;
            while c > 0 {
                let x = n.sample(&mut rng);
                let y = n.sample(&mut rng);

                if self.inner[x as usize][y as usize] > 0 {
                    continue;
                }

                let mask = self.get_mask(x, y);

                options.clear();

                for i in 1u8..=9 {
                    if (mask & (1 << i as usize)) == 0 {
                        options.push(i);
                    }
                }

                let Some(&n) = options.choose(&mut rng) else {
                    continue 'outer;
                };

                self.inner[x as usize][y as usize] = n;

                seen_numbers |= 1 << n;

                c -= 1;
            }

            // Ensure at least one of each number is in the solution
            if seen_numbers != 0b1111111110 {
                continue;
            }

            if self.clone().solve() == solvable {
                return;
            }
        }
    }

    pub fn solve(&mut self) -> bool {
        self.check() && self.solve_inner()
    }

    fn solve_inner(&mut self) -> bool {
        for x in 0..9 {
            for y in 0..9 {
                if self.inner[x as usize][y as usize] == 0 {
                    let mask = self.get_mask(x, y);
                    for i in 1..=9 {
                        if (mask & (1 << i)) == 0 {
                            self.inner[x as usize][y as usize] = i;
                            if self.solve() {
                                return true;
                            }
                        }
                    }

                    self.inner[x as usize][y as usize] = 0;
                    return false;
                }
            }
        }
        true
    }

    pub fn add_impossible(&mut self) {
        loop {
            let x = random_range(1..=9u8);
            let y = random_range(1..=9u8);

            if self.inner[x as usize][y as usize] > 0 {
                continue;
            }

            self.inner[x as usize][y as usize] = random_range(1..=9u8);

            if self.check() {
                self.inner[x as usize][y as usize] = 0;
            } else {
                return;
            }
        }
    }

    pub fn get_mask(&self, x: u8, y: u8) -> usize {
        let mut mask = 0;

        let row = &self.inner[x as usize];
        for &cell in row {
            mask |= 1 << cell;
        }

        for i in 0..9 {
            mask |= 1 << self.inner[i][y as usize];
        }

        mask
    }

    pub fn check_rows(&self) -> bool {
        for row in self.inner.iter() {
            let mut seen = 0usize;
            for cell in row {
                let idx = 1 << cell;
                if seen & idx > 1 {
                    return false;
                }
                seen |= idx;
            }
        }
        true
    }

    pub fn check_cols(&self) -> bool {
        for y in 0..self.inner.len() {
            let mut seen = 0usize;
            for x in 0..self.inner[0].len() {
                let idx = 1 << self.inner[x][y];
                if seen & idx > 1 {
                    return false;
                }
                seen |= idx;
            }
        }
        true
    }

    pub fn check_blocks(&self) -> bool {
        for xbase in (0..9).step_by(3) {
            for ybase in (0..9).step_by(3) {
                let mut seen = 0usize;

                for x in xbase..xbase + 3 {
                    for y in ybase..ybase + 3 {
                        let idx = 1 << self.inner[x][y];
                        if seen & idx > 1 {
                            return false;
                        }
                        seen |= idx;
                    }
                }
            }
        }
        true
    }

    pub fn check(&self) -> bool {
        self.check_rows() && self.check_cols() // self.check_blocks()
    }
}

pub struct CheckSudoku<'a>(pub &'a Sudoku, pub Vec<Vec<Vec<u8>>>);

impl<'a> CheckSudoku<'a> {
    pub fn new(s: &'a Sudoku, str: &str) -> anyhow::Result<Self> {
        let r = str
            .split(":")
            .map(|row| row.split(",").map(hex::decode).try_collect())
            .try_collect()?;

        Ok(Self(s, r))
    }
}

pub struct LockedSudoku<'a>(pub &'a [(u8, u8)], pub &'a Sudoku, pub Vec<Vec<(u8, u64)>>);

impl<'a> LockedSudoku<'a> {
    pub fn new(zeros: &'a [(u8, u8)], s: &'a Sudoku) -> Self {
        let mut mapping = [1, 2, 3, 4, 5, 6, 7, 8, 9];
        let mut r = rng();
        mapping.shuffle(&mut r);

        let keyed = s
            .inner
            .iter()
            .map(|row| {
                row.iter()
                    .map(|&cell| {
                        let num = mapping[cell as usize - 1];
                        let key = r.next_u64();
                        (num, key)
                    })
                    .collect()
            })
            .collect();
        Self(zeros, s, keyed)
    }

    pub fn to_sha_string(&self) -> String {
        self.2
            .iter()
            .map(|row| {
                row.iter()
                    .map(|&(num, key)| hex::encode(compute_key(num, key)))
                    .join(",")
            })
            .join(":")
    }

    pub fn handle_request(&self, req: &str, tracker: &mut Vec<(Range<u8>, u8)>) -> String {
        if req == "INITIAL" {
            tracker.push((0..3, 0));
            return self
                .0
                .iter()
                .map(|&(x, y)| {
                    let c = self.2[x as usize][y as usize];
                    format!("{}:{}", c.0, hex::encode(c.1.to_le_bytes()))
                })
                .join(",");
        }

        let (l, r) = req.split_once(" ").unwrap();
        let n = r.parse::<u8>().unwrap();
        if l == "ROW" {
            tracker.push((0..3, 1));
            tracker.push((1..10, n));
            self.2[n as usize - 1]
                .iter()
                .map(|c| format!("{}:{}", c.0, hex::encode(c.1.to_le_bytes())))
                .join(",")
        } else if l == "COL" {
            tracker.push((0..3, 2));
            tracker.push((1..10, n));
            (0..9)
                .map(|x| {
                    let c = self.2[x as usize][n as usize - 1];
                    format!("{}:{}", c.0, hex::encode(c.1.to_le_bytes()))
                })
                .join(",")
        } else {
            unreachable!()
        }
    }
}
