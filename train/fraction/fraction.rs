use std::fmt::Write;
use std::io;

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
// Самый длинный ответ — 133 символа (N = 919, 60 членов): строку ответа выделяем сразу.
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let n: i32 = s.trim().parse().unwrap();
    let mut r = 0;
    while (r + 1) * (r + 1) <= n {
        r += 1;
    }
    if r * r == n {
        println!("[{}]", r);
        return;
    }
    let (mut m, mut d, mut a) = (0, 1, r);
    let mut ans = String::with_capacity(133);
    write!(ans, "[{};(", r).unwrap();
    while a != 2 * r {
        m = d * a - m;
        d = (n - m * m) / d;
        a = (r + m) / d;
        write!(ans, "{},", a).unwrap();
    }
    ans.pop(); // лишняя запятая после последнего члена
    println!("{})]", ans);
}
