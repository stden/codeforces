use std::fmt::Write;
use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let t: usize = it.next().unwrap().parse().unwrap();
    let mut out = String::with_capacity(3 * t); // ответ <= n + 26 <= 76: до двух цифр и перевод строки
    for _ in 0..t {
        let n: usize = it.next().unwrap().parse().unwrap();
        let solved = it
            .next()
            .unwrap()
            .bytes()
            .fold(0u32, |m, c| m | 1 << (c - b'A'));
        writeln!(out, "{}", n + solved.count_ones() as usize).unwrap();
    }
    print!("{}", out);
}
