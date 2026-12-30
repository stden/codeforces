use std::io::{self, Read};

// Как в q.py: стопки — одна линия (стопка 1 снизу вверх, стопка 2 сверху вниз) со «щелью»,
// шаг k стоит 1 + #{оставшиеся y между a_{k-1} и a_k}, a_0 = n+1 — начальная щель; y между ними
// с вероятностью 1/2, если y > min(a_{k-1}, a_k). Ответ: n + 1/2 · Σ_k #{y взят позже, y > min};
// считаем Фенвиком с конца. O(n log n).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let n = it.next().unwrap();
    let mut a = vec![n + 1; n + 1]; // a[0] = n+1, остальное читаем на место
    for x in &mut a[1..] {
        *x = it.next().unwrap();
    }
    let mut t = vec![0u32; n + 1]; // Фенвик по значениям v -> n+1-v: «больше m» = префикс до n-m
    let mut sum: u64 = 0;
    for k in (1..n + 1).rev() {
        let mut i = n - a[k - 1].min(a[k]);
        while i > 0 {
            sum += t[i] as u64;
            i &= i - 1;
        }
        i = n + 1 - a[k];
        while i <= n {
            t[i] += 1;
            i += i & i.wrapping_neg();
        }
    }
    println!("{:.3}", n as f64 + sum as f64 / 2.0);
}
