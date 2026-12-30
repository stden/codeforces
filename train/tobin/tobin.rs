use std::fmt::Write;
use std::io;

// Идея: формат {:b} даёт запись n в двоичной системе без ведущих нулей, для 0 — "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в i64, поэтому u64.
// Время O(T * log N). Ответ выделяем сразу: до 64 цифр и перевод строки на число.
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut nums = s.split_ascii_whitespace();
    let t: usize = nums.next().unwrap().parse().unwrap();
    let mut ans = String::with_capacity(65 * t);
    for _ in 0..t {
        let n: u64 = nums.next().unwrap().parse().unwrap();
        writeln!(ans, "{:b}", n).unwrap();
    }
    print!("{}", ans);
}
