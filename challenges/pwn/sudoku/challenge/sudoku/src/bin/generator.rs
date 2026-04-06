use std::{
    fs::File,
    io::{BufWriter, Write},
};

use rand::{RngExt, rng};
use sudoku::sudoku::Sudoku;

pub fn main() -> anyhow::Result<()> {
    let options = &["easy", "medium", "hard", "extreme"];

    for (difficulty, opt) in options.iter().enumerate() {
        let file = File::create(format!("{opt}.txt"))?;
        let mut writer = BufWriter::new(file);

        let cnt = if *opt == "extreme" { 100 } else { 50 };
        for i in 0..cnt {
            println!("{opt} - {i}");
            let mut s = Sudoku::new();
            s.make_chal(
                difficulty != 3,
                30 + rng().random_range((difficulty + 1)..(difficulty + 1) * 4),
            );
            writer.write(s.to_chal_str().as_bytes())?;
            writer.write(b"\n")?;
        }
    }

    Ok(())
}
