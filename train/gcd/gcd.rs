use std::io;

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в i32, поэтому i64.
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut nums = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let (mut a, mut b) = (nums.next().unwrap(), nums.next().unwrap());
    while b > 0 {
        (a, b) = (b, a % b);
    }
    println!("{}", a);
}
