use std::io::{self, Read};

// Вариант 1: точная динамика по префиксам, как в v1.py. Время O(N·K·L) и память O(K·L),
// L ≤ 10^6 — длина ответа, поэтому на полных ограничениях TLE. Итоговое решение — b.rs.

fn better(a: Option<String>, b: String) -> Option<String> {
    match a {
        None => Some(b),
        Some(a) => {
            if (b.len(), &b) > (a.len(), &a) {
                Some(b)
            } else {
                Some(a)
            }
        }
    }
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let n: usize = it.next().unwrap().parse().unwrap();
    let k: usize = it.next().unwrap().parse().unwrap();

    // dp[j] — лучшая строка из обработанного префикса с ровно j удалёнными числами.
    // new — второй буфер: строки из dp забираем take(), поэтому после шага dp пуст и меняется с new.
    let mut dp: Vec<Option<String>> = vec![None; k + 1];
    let mut new: Vec<Option<String>> = vec![None; k + 1];
    dp[0] = Some(String::new());
    for x in it.take(n) {
        for j in 0..=k {
            if let Some(cur) = dp[j].take() {
                new[j] = better(new[j].take(), [cur.as_str(), x].concat());
                if j < k {
                    new[j + 1] = better(new[j + 1].take(), cur);
                }
            }
        }
        std::mem::swap(&mut dp, &mut new);
    }
    println!("{}", dp[k].as_ref().unwrap());
}
