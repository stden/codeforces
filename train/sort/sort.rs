// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
// Число до 1000 с пробелом — не больше 5 байт: строку ответа выделяем сразу.
use std::fmt::Write;
use std::fs;

fn main() {
    let s = fs::read_to_string("sort.in").unwrap();
    let mut nums = s
        .split_ascii_whitespace()
        .map(|t| t.parse::<usize>().unwrap());
    let n = nums.next().unwrap();
    let mut cnt = [0; 1001];
    for v in nums.take(n) {
        cnt[v] += 1;
    }
    let mut ans = String::with_capacity(5 * n);
    for v in 1..=1000 {
        for _ in 0..cnt[v] {
            write!(ans, "{} ", v).unwrap();
        }
    }
    ans.pop(); // лишний пробел в конце
    ans.push('\n');
    fs::write("sort.out", ans).unwrap();
}
