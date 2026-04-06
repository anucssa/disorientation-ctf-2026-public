use std::{
    io::{BufRead, BufReader, Write},
    net::TcpStream,
    time::{SystemTime, UNIX_EPOCH},
};

use anyhow::Context;
use rand::{RngExt, SeedableRng, rngs::Xoshiro256PlusPlus};
use sudoku::sudoku::{LockedSudoku, Sudoku};

fn main() -> anyhow::Result<()> {
    let mut tcp = TcpStream::connect("localhost:1337")?;

    println!("Connected");

    let read = BufReader::new(tcp.try_clone()?);
    let mut lines = read.lines();

    loop {
        let line = lines.next().context("EOF")??;
        println!("{line}");
        if line.starts_with("9") {
            break;
        }
    }

    // Get the time once we get some response
    let time = SystemTime::now();
    let start = time.duration_since(UNIX_EPOCH).unwrap().as_millis() as u64;

    tcp.write_all(b"1\n")?;

    let sudoku = lines.next().context("EOF")??;

    let mut sudoku = Sudoku::parse(sudoku.trim()).context("invalid sudoku")?;

    let zeros = sudoku.zeros();

    if !sudoku.solve() {
        anyhow::bail!("not solvable")
    }

    let mut tracker = vec![];

    loop {
        let line = lines.next().context("EOF")??;
        let line = line.trim();
        if line.starts_with("SOLVED") {
            break;
        }
        assert_eq!(line, "CHALLENGE");

        println!("{line}");

        let locked = LockedSudoku::new(&zeros, &sudoku);

        tcp.write_all(locked.to_sha_string().as_bytes())?;
        tcp.write_all(b"\n")?;

        let query = lines.next().context("EOF")??;

        println!("Q: {query}");

        tcp.write_all(locked.handle_request(query.trim(), &mut tracker).as_bytes())?;
        tcp.write_all(b"\n")?;
    }

    println!("Solved: {tracker:?}");

    let mut found_rng = None;
    'outer: for time in start - 1000..start + 1000 {
        let mut rng = Xoshiro256PlusPlus::seed_from_u64(time);

        for (range, result) in tracker.iter().cloned() {
            if rng.random_range(range) != result {
                continue 'outer;
            }
        }

        found_rng = Some(rng);
        println!("Potential time: {time}");
        break;
    }

    let mut rng = found_rng.unwrap();

    loop {
        let line = lines.next().context("EOF")??;
        println!("{line}");
        if line.starts_with("9") {
            break;
        }
    }

    tcp.write_all(b"4\n")?;

    let sudoku = lines.next().context("EOF")??;

    println!("s {sudoku}");
    let sudoku = Sudoku::parse(&sudoku).context("invalid sudoku")?;

    let zeros = sudoku.zeros();

    // no need to solve :)

    loop {
        let line = lines.next().context("EOF")??;
        println!("{line}");
        if line.starts_with("SOLVED") {
            break;
        }
        assert_eq!(line, "CHALLENGE");

        let mut bad_sudoku = sudoku.clone();

        // We know what the server will ask, so ensure that is valid
        match rng.random_range(0..3) {
            // We will be asked for INITIAL
            0 => (),
            // We will be asked row
            1 => {
                let y = rng.random_range(1..10);

                for i in 0..9 {
                    bad_sudoku.inner[y - 1][i] = i as u8 + 1;
                }
            }
            // We will be asked col
            2 => {
                let x = rng.random_range(1..10);

                for i in 0..9 {
                    bad_sudoku.inner[i][x - 1] = i as u8 + 1;
                }
            }
            _ => unreachable!(),
        }

        // fill Sudoku with dummy data
        bad_sudoku
            .inner
            .iter_mut()
            .for_each(|row| row.iter_mut().filter(|c| **c == 0).for_each(|c| *c = 1));

        let locked = LockedSudoku::new(&zeros, &bad_sudoku);

        tcp.write_all(locked.to_sha_string().as_bytes())?;
        tcp.write_all(b"\n")?;

        let query = lines.next().context("EOF")??;

        println!("Q: {query}");

        tcp.write_all(locked.handle_request(&query, &mut tracker).as_bytes())?;
        tcp.write_all(b"\n")?;
    }

    tcp.write_all(b"0\n")?;

    Ok(())
}
