fn main() {
    cc::Build::new()
        .file("src/bank_checker.c")
        .compile("bank_checker");
}