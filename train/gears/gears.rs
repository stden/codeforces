use std::io;

// Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a[k] == b[k].
// Перебираем только моменты касания первой шестерёнки: b[0], b[0] + a[0], b[0] + 2 a[0], ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает i32.
// Шагов не больше НОК(a) / a[0] <= 115 150. Время O(N * НОК(a) / a[0]), память O(N).
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let nums: Vec<i32> = s
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    let n = nums[0] as usize;
    let (a, b) = (&nums[1..1 + n], &nums[1 + n..1 + 2 * n]);
    let mut t = b[0];
    while (0..n).any(|k| t % a[k] != b[k]) {
        t += a[0];
    }
    println!("{}", t);
}
