// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
// и k раз умножаем его на короткое число с переносом. Время O(k * число цифр).
// Произведение k множителей до 100 меньше 10^(2k + 1): массив цифр выделяем сразу.
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let v: Vec<u32> = s
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    let (n, m) = (v[0], v[1]);
    let k = n.min(m);
    let mut d = Vec::with_capacity(2 * k as usize + 1); // цифры ответа, младшая первая
    d.push(1);
    for i in 0..k {
        let mut c = 0; // перенос
        for x in d.iter_mut() {
            c += *x * (n - i);
            *x = c % 10;
            c /= 10;
        }
        while c > 0 {
            d.push(c % 10);
            c /= 10;
        }
    }
    let ans: String = d
        .iter()
        .rev()
        .map(|&x| char::from_digit(x, 10).unwrap())
        .collect();
    println!("{}", ans);
}
