use std::f64::consts::PI;
use std::io::{self, Read};

// Как в g.py: R = 14·V футов; сфера j закрывает на сфере i шапку выше или ниже высоты
// z0 = (Q_j − Q_i) / (2·(H_j − H_i)), Q = H² − R²; видимый пояс [lo, hi] даёт 2πR·(hi − lo). O(M²).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<f64>().unwrap());
    let m = it.next().unwrap() as usize;
    let mut sp: Vec<(f64, f64)> = (0..m)
        .map(|_| (it.next().unwrap(), 14.0 * it.next().unwrap()))
        .collect();
    // По высоте, а в одной точке оставляем только большую сферу.
    sp.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let mut uniq: Vec<(f64, f64)> = Vec::with_capacity(m);
    for (h, r) in sp {
        if uniq.last().is_some_and(|&(h2, _)| h2 == h) {
            uniq.pop();
        }
        uniq.push((h, r));
    }
    let q: Vec<f64> = uniq.iter().map(|&(h, r)| h * h - r * r).collect();
    let mut ans = 0.0;
    for (i, &(h, r)) in uniq.iter().enumerate() {
        let (mut lo, mut hi) = ((h - r).max(0.0), h + r);
        for (j, &(h2, _)) in uniq.iter().enumerate() {
            if j == i {
                continue;
            }
            let z0 = (q[j] - q[i]) / (2.0 * (h2 - h));
            if j < i {
                lo = lo.max(z0);
            } else {
                hi = hi.min(z0);
            }
        }
        if hi > lo {
            ans += 2.0 * PI * r * (hi - lo);
        }
    }
    println!("{:.6}", ans);
}
