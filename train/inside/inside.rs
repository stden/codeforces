use std::io;

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N). Массивы и строку ответа выделяем сразу.
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|t| t.parse::<i64>().unwrap());
    let mut num = || it.next().unwrap();
    let n = num() as usize;
    let (x0, y0) = (num(), num());
    let mut x = vec![0; n]; // координаты вершин относительно p0, у самой p0 — нули
    let mut y = vec![0; n];
    for i in 1..n {
        x[i] = num() - x0;
        y[i] = num() - y0;
    }
    if x[1] * y[2] - y[1] * x[2] < 0 {
        // обход по часовой стрелке: разворачиваем, p0 остаётся первой
        x[1..].reverse();
        y[1..].reverse();
    }
    let k = num() as usize;
    let mut ans = String::with_capacity(8 * k); // до 8 байт («OUTSIDE\n») на точку
    for _ in 0..k {
        let a = num() - x0; // q относительно p0
        let b = num() - y0;
        let c1 = x[1] * b - y[1] * a; // > 0: q левее луча p0→p1
        let c2 = x[n - 1] * b - y[n - 1] * a; // < 0: q правее луча p0→p[n-1]
        if c1 < 0 || c2 > 0 {
            ans.push_str("OUTSIDE\n");
            continue;
        }
        let (mut lo, mut hi) = (1, n - 1);
        while hi - lo > 1 {
            let mid = (lo + hi) / 2;
            if x[mid] * b - y[mid] * a >= 0 {
                lo = mid;
            } else {
                hi = mid;
            }
        }
        let c = (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo]);
        if c < 0 {
            ans.push_str("OUTSIDE\n");
        } else if c == 0 || c1 == 0 || c2 == 0 {
            ans.push_str("BORDER\n");
        } else {
            ans.push_str("INSIDE\n");
        }
    }
    print!("{}", ans);
}
