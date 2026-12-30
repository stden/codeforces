use std::io::{self, Read};

// Идея как в e.py: перебираем сдвиг сетки по строкам oy < A; полоса из A строк занимает столбцы
// [x, y], x = min L и y = max R по её строкам. L сначала не растёт, потом не убывает, а R наоборот,
// поэтому min L по полосе — это L в строке полосы, ближайшей к argmin L; так же max R.
// Число плиток как функция ox: d[0] при ox = 0 и ступеньки +1 при ox = B - y % B, -1 при ox = B - x % B.
// O(M + A * B). Ответ до 10^10, поэтому i64.
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let mut nx = || it.next().unwrap();
    let (m, _, a, b) = (nx(), nx(), nx(), nx());
    let (mut l, mut r) = (vec![0; m], vec![0; m]);
    for i in 0..m {
        l[i] = nx();
        r[i] = nx();
    }
    let pl = (0..m).min_by_key(|&i| l[i]).unwrap();
    let pr = (0..m).max_by_key(|&i| r[i]).unwrap();
    let mut ans = i64::MAX;
    // Ступенька при ox = B уже вне диапазона: сумма там равна сумме при ox = 0.
    // Буфер d общий для всех oy, перед каждым сдвигом обнуляем.
    let mut d = vec![0i64; b + 1];
    for oy in 0..a {
        d.fill(0);
        let (mut top, mut end) = (0, a - oy); // полоса — строки [top, end), первая короче
        while top < m {
            let bot = end.min(m) - 1;
            let (x, y) = (l[pl.clamp(top, bot)], r[pr.clamp(top, bot)]);
            d[0] += (y / b - x / b + 1) as i64;
            d[b - y % b] += 1;
            d[b - x % b] -= 1;
            (top, end) = (end, end + a);
        }
        let mut sum = 0;
        for &t in &d {
            sum += t;
            ans = ans.min(sum);
        }
    }
    println!("{}", ans);
}
