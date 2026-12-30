// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// j может стать -1, поэтому индексы знаковые (isize), а не usize.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы i32, поэтому i64.
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let n = it.next().unwrap() as usize;
    let x = it.next().unwrap();
    let a: Vec<i64> = (0..n).map(|_| it.next().unwrap()).collect();
    let (mut i, mut j) = (0isize, n as isize - 1);
    while i <= j && a[i as usize] + a[j as usize] != x {
        if a[i as usize] + a[j as usize] < x {
            i += 1;
        } else {
            j -= 1;
        }
    }
    println!("{}", if i <= j { "YES" } else { "NO" });
}
