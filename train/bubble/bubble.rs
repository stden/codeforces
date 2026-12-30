// Сортируем встроенной сортировкой sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sort короче и быстрее.
// Числа до 10^9 помещаются в 32-битный i32. Массив и строку ответа выделяем сразу.
use std::fmt::Write;
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i32>().unwrap());
    let n = it.next().unwrap() as usize;
    let mut a: Vec<i32> = (0..n).map(|_| it.next().unwrap()).collect();
    a.sort();
    let mut ans = String::with_capacity(11 * n); // до 10 цифр и пробел на число
    for x in &a {
        write!(ans, "{} ", x).unwrap();
    }
    ans.pop(); // лишний пробел в конце
    println!("{}", ans);
}
