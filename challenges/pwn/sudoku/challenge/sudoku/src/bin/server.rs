use std::{
    collections::HashMap,
    fs::File,
    io::{self, BufRead, BufReader, Lines, stdin},
    time::{SystemTime, UNIX_EPOCH},
};

use ::sudoku::sudoku::Sudoku;
use anyhow::Context;
use itertools::Itertools;
use rand::{RngExt, SeedableRng, rng, rngs::Xoshiro256PlusPlus, seq::IndexedRandom};
use sudoku::{compute_key, sudoku::CheckSudoku};

fn main() {
    let now = SystemTime::now();
    let seed = now.duration_since(UNIX_EPOCH).unwrap().as_millis() as u64;

    let mut state = State {
        debug: false,
        ever_debug: false,
        seed,
        rng: Xoshiro256PlusPlus::seed_from_u64(seed),
    };

    if let Err(e) = handler(&mut state) {
        eprintln!("Error handling job: {e:?}");
        if state.debug {
            println!("DEBUG: error {e:?}");
        }
    }
}

#[derive(Debug)]
struct State {
    debug: bool,
    ever_debug: bool,
    #[allow(dead_code)]
    seed: u64,
    rng: Xoshiro256PlusPlus,
}

fn handler(state: &mut State) -> anyhow::Result<()> {
    let mut lines = stdin().lines();

    println!("Welcome to the Sudoku verification server\n");

    loop {
        let menu: &[&str] = &[
            "Please select an option from below:",
            "0: Exit",
            "1: Solve easy",
            "2: Solve medium",
            "3: Solve hard",
            "4: Solve extreme",
            "9: Toggle debug mode",
        ];

        for &line in menu {
            println!("{line}");
        }

        let input = lines.next().context("EOF")??;

        let v = match input.parse::<u8>() {
            Ok(v) => v,
            Err(_) => {
                println!("invalid option (NAN)");
                continue;
            }
        };

        match v {
            0 => {
                println!("bye");
                return Ok(());
            }
            1 => handle_solve(&mut lines, "easy", state)?,
            2 => handle_solve(&mut lines, "medium", state)?,
            3 => handle_solve(&mut lines, "hard", state)?,
            4 => handle_solve(&mut lines, "extreme", state)?,
            9 => {
                state.debug = !state.debug;
                state.ever_debug = true;
            }
            _ => {
                println!("unknown option");
            }
        }
    }
}

fn parse_keys(s: &str) -> anyhow::Result<Vec<(u8, Vec<u8>)>> {
    s.split(",")
        .map(|cell| {
            cell.split_once(":")
                .context("cell missing `:`")
                .and_then(|(n, h)| {
                    let n = n.parse::<u8>().context("parse key number")?;
                    let h = hex::decode(h).context("parse key hex")?;
                    Ok((n, h))
                })
        })
        .try_collect()
}

fn handle_solve<B: BufRead>(
    lines: &mut Lines<B>,
    difficulty: &str,
    state: &mut State,
) -> anyhow::Result<()> {
    let chals = File::open(format!("{difficulty}.txt"))?;
    let reader = BufReader::new(chals);

    let options: Vec<String> = reader.lines().try_collect()?;
    let puzzle = options.choose(&mut rng()).context("empty file")?;

    let s = Sudoku::parse(puzzle).context("invalid sudoku in file")?;

    let mut map: HashMap<u8, Vec<(u8, u8)>> = HashMap::new();
    let mut init_cells = Vec::new();

    for (x, row) in s.inner.iter().enumerate() {
        for (y, &cell) in row.iter().enumerate() {
            if cell != 0 {
                map.entry(cell).or_default().push((x as u8, y as u8));
                init_cells.push((x as u8, y as u8));
            }
        }
    }

    let map = map.values().sorted().collect_vec();

    if state.debug {
        println!("DEBUG: Handle Solve: {state:?}");
    }

    println!("{}", s.to_chal_str());

    let iters = match difficulty {
        "easy" => 10,
        "medium" => 25,
        "hard" => 50,
        "extreme" => 100,
        _ => panic!(),
    };

    for _ in 0..iters {
        println!("CHALLENGE");
        let resp = lines.next().context("EOF")??;
        let check_sudoku = CheckSudoku::new(&s, resp.trim())?;

        let choice = state.rng.random_range(0..3);

        if state.debug {
            println!("DEBUG: Pick choice {choice}: {state:?}");
        }

        match choice {
            0 => {
                println!("INITIAL");

                let keys = lines.next().context("EOF")??;
                let keys = parse_keys(keys.trim())?;

                if keys.len() != init_cells.len() {
                    anyhow::bail!("key length wrong");
                }

                let mut their_map: HashMap<u8, Vec<(u8, u8)>> = HashMap::new();

                for (&(x, y), &(color, ref key)) in init_cells.iter().zip(keys.iter()) {
                    their_map.entry(color).or_default().push((x, y));

                    let key = u64::from_le_bytes(
                        key.as_slice()
                            .try_into()
                            .map_err(|_| io::Error::other("invalid key"))?,
                    );

                    if compute_key(color, key) != *check_sudoku.1[x as usize][y as usize] {
                        println!("FAIL: I caught you cheating :(");
                        anyhow::bail!("CHEATER!!! (INITIAL -- compute key)");
                    }
                }

                if !their_map
                    .values()
                    .sorted()
                    .collect_vec()
                    .iter()
                    .eq(map.iter())
                {
                    println!("FAIL: I caught you cheating :(");
                    anyhow::bail!("CHEATER!!! (INITIAL -- check problems equivilant)");
                }
            }
            1 => {
                let m = state.rng.random_range(1..10);
                if state.debug {
                    println!("DEBUG: Pick row {m}: {state:?}");
                }
                println!("ROW {m}");

                let keys = lines.next().context("EOF")??;
                let keys = parse_keys(keys.trim())?;

                if keys.len() != 9 {
                    anyhow::bail!("expected 9 keys");
                }

                let mut seen = 0;
                for (y, &(color, ref key)) in keys.iter().enumerate() {
                    let key = u64::from_le_bytes(
                        key.as_slice()
                            .try_into()
                            .map_err(|_| io::Error::other("invalid key"))?,
                    );

                    if seen & (1 << color as usize) > 0 {
                        println!("FAIL: I caught you cheating :(");
                        anyhow::bail!("CHEATER!!! (ROW -- check seen)");
                    }

                    seen |= 1 << color as usize;

                    if compute_key(color, key) != *check_sudoku.1[m as usize - 1][y] {
                        println!("FAIL: I caught you cheating :(");
                        anyhow::bail!("CHEATER!!! (ROW -- compute key)");
                    }
                }
            }
            2 => {
                let m = state.rng.random_range(1..10);
                if state.debug {
                    println!("DEBUG: Pick col {m}: {state:?}");
                }
                println!("COL {m}");

                let keys = lines.next().context("EOF")??;
                let keys = parse_keys(keys.trim())?;

                if keys.len() != 9 {
                    anyhow::bail!("expected 9 keys");
                }

                let mut seen = 0;
                for (x, &(color, ref key)) in keys.iter().enumerate() {
                    let key = u64::from_le_bytes(
                        key.as_slice()
                            .try_into()
                            .map_err(|_| io::Error::other("invalid key"))?,
                    );

                    if seen & (1 << color as usize) > 0 {
                        println!("FAIL: I caught you cheating :(");
                        anyhow::bail!("CHEATER!!! (COL -- check seen)");
                    }

                    seen |= 1 << color as usize;

                    if compute_key(color, key) != *check_sudoku.1[x][m as usize - 1] {
                        println!("FAIL: I caught you cheating :(");
                        anyhow::bail!("CHEATER!!! (COL -- compute key)");
                    }
                }
            }
            _ => unreachable!(),
        }
    }

    if state.ever_debug {
        println!("SOLVED: Well done, now do it without debug :)");
    } else if difficulty == "extreme" {
        println!("SOLVED: disorientation{{H0w-d1d-you-s0lv3-it!?}}");
    } else {
        println!("SOLVED");
    }

    Ok(())
}
