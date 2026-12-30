use std::io::{self, Read};

// Как в v.py: кость D3 — точка выпуклой оболочки точек (g1(x), g2(x)) по x = 1, f, f + 1
// для граней f, где g_s(x) = P(s < x) + P(s = x)/2. Нижняя граница оболочки — выпуклая
// неубывающая ломаная; ответы — её высота при g1 = 1/2 и самая правая точка на высоте
// g2 = 1/2. O(n log n).
// Все массивы выделяются сразу нужного размера.

// 2|s|·g_s(x) = (число граней < x) + (число граней <= x).
fn g(s: &[i64], x: i64) -> i64 {
    (s.partition_point(|&v| v < x) + s.partition_point(|&v| v <= x)) as i64
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let mut die = || -> Vec<i64> {
        let k = it.next().unwrap() as usize;
        (0..k).map(|_| it.next().unwrap()).collect()
    };
    let (mut a, mut b) = (die(), die());
    a.sort_unstable();
    b.sort_unstable();
    if a.iter().map(|&x| g(&b, x)).sum::<i64>() < (a.len() * b.len()) as i64 {
        std::mem::swap(&mut a, &mut b); // теперь a — D1, она сильнее b — D2
    }
    let (n, m) = (a.len() as i64, b.len() as i64);
    let mut xs = Vec::with_capacity(1 + 2 * (a.len() + b.len()));
    xs.push(1);
    for &f in a.iter().chain(b.iter()) {
        xs.push(f);
        xs.push(f + 1);
    }
    xs.sort_unstable();
    xs.dedup();
    // h — нижняя граница оболочки в единицах 1/(2n) и 1/(2m).
    let mut h: Vec<(i64, i64)> = Vec::with_capacity(xs.len());
    for &x in &xs {
        let (qx, qy) = (g(&a, x), g(&b, x));
        while h.len() > 1 {
            let ((ox, oy), (px, py)) = (h[h.len() - 2], h[h.len() - 1]);
            if (px - ox) * (qy - oy) > (py - oy) * (qx - ox) {
                break;
            }
            h.pop();
        }
        h.push((qx, qy));
    }
    let (mut r1, mut r2) = (0.0, 0.0);
    for w in h.windows(2) {
        let ((x0, y0), (x1, y1)) = (w[0], w[1]);
        if x0 <= n && n < x1 {
            r1 = (y0 as f64 + (y1 - y0) as f64 * (n - x0) as f64 / (x1 - x0) as f64)
                / (2 * m) as f64;
        }
        if y0 <= m && m < y1 {
            r2 = (x0 as f64 + (x1 - x0) as f64 * (m - y0) as f64 / (y1 - y0) as f64)
                / (2 * n) as f64;
        }
    }
    println!("{:.9} {:.9}", r1, r2);
}
