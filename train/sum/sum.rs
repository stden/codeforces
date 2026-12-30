// Идея: числа и их сумма доходят до 2^63 - 1. В i32 (до 2^31 - 1) они не помещаются,
// а 64-битный знаковый i64 вмещает ровно до 2^63 - 1, поэтому складываем в нём
// без переполнения. Время O(1), память O(1).
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let v: Vec<i64> = s
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    println!("{}", v[0] + v[1]);
}
