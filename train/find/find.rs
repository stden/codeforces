// Идея: кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
// Множество и ответ выделяем сразу: n чисел и до 4 байт («YES\n») на запрос.
use std::collections::HashSet;
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i32>().unwrap());
    let n = it.next().unwrap() as usize;
    let k = it.next().unwrap() as usize;
    let mut set = HashSet::with_capacity(n);
    for _ in 0..n {
        set.insert(it.next().unwrap());
    }
    let mut ans = String::with_capacity(4 * k);
    for x in it {
        ans.push_str(if set.contains(&x) { "YES\n" } else { "NO\n" });
    }
    print!("{}", ans);
}
