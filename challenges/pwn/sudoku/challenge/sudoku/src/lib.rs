use sha2::{Digest, Sha256};

pub mod sudoku;

pub fn compute_key(number: u8, key: u64) -> [u8; 32] {
    let mut sha = Sha256::new();
    sha.update([number]);
    sha.update(key.to_le_bytes());
    let mut result = [0; 32];
    result.copy_from_slice(&sha.finalize()[..]);
    result
}
