use std::io::{self, Read};

// Как в t.py: путь A1 → P (по грани) → Q (по земле) → A2, P и Q на сторонах оснований.
// Для Q на прямой стороны |QA2| = hypot(q, l) (q — сдвиг от середины стороны, l — апофема грани),
// поэтому лучшая Q при фиксированной P — пересечение прямой от P до развёрнутой по другую сторону
// вершины, прижатое к отрезку. Длина выпукла по P — тернарный поиск для каждой из 16 пар сторон.
// Время O(16 · 100), память O(1).

// Стороны основания (тело слева): середина, единичный вектор вдоль, полудлина, апофема грани.
fn sides(v: &[f64]) -> Vec<[f64; 6]> {
    let (dx, dy) = (v[2] - v[0], v[3] - v[1]);
    let a = dx.hypot(dy);
    let l = v[4].hypot(a / 2.0);
    let ps = [
        (v[0], v[1]),
        (v[2], v[3]),
        (v[2] - dy, v[3] + dx),
        (v[0] - dy, v[1] + dx),
    ];
    (0..4)
        .map(|i| {
            let ((ax, ay), (bx, by)) = (ps[i], ps[(i + 1) % 4]);
            [
                (ax + bx) / 2.0,
                (ay + by) / 2.0,
                (bx - ax) / a,
                (by - ay) / a,
                a / 2.0,
                l,
            ]
        })
        .collect()
}

// Кратчайший путь от точки P на земле через сторону e до вершины пирамиды.
fn down(px: f64, py: f64, e: &[f64; 6]) -> f64 {
    let (x, y) = (
        (px - e[0]) * e[2] + (py - e[1]) * e[3],
        (px - e[0]) * e[3] - (py - e[1]) * e[2],
    );
    let q = (x * e[5] / (y.abs() + e[5])).min(e[4]).max(-e[4]);
    (x - q).hypot(y) + q.hypot(e[5])
}

fn main() {
    let mut inp = String::new();
    io::stdin().read_to_string(&mut inp).unwrap();
    let v: Vec<f64> = inp
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    let (s1, s2) = (sides(&v[..5]), sides(&v[5..]));
    let mut ans = f64::INFINITY;
    for e1 in &s1 {
        for e2 in &s2 {
            // Путь через точку P = середина e1 + s · (вектор вдоль e1) и лучшую точку на e2.
            let path = |s: f64| s.hypot(e1[5]) + down(e1[0] + s * e1[2], e1[1] + s * e1[3], e2);
            let (mut lo, mut hi) = (-e1[4], e1[4]);
            for _ in 0..100 {
                let (m1, m2) = ((2.0 * lo + hi) / 3.0, (lo + 2.0 * hi) / 3.0);
                if path(m1) < path(m2) {
                    hi = m2;
                } else {
                    lo = m1;
                }
            }
            ans = ans.min(path(lo));
        }
    }
    println!("{:.9}", ans);
}
