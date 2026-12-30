use std::fmt::Write;
use std::io::{self, Read};

// Как в i.py: прогнозы каждой пары (user_id, category_id) сортируем по create_time и для показа
// бинарным поиском берём последний с create_time < show_time. O((n + m) log n).
// Все прогнозы лежат в одном массиве, отсортированном по (user_id, category_id, create_time):
// у каждой пары свой отрезок, поэтому отдельные списки по парам не нужны.
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<u64>().unwrap());
    let mut nx = || it.next().unwrap();
    let (n, m) = (nx() as usize, nx() as usize);
    let mut ints: Vec<(u64, u64, u64, u64)> = (0..n).map(|_| (nx(), nx(), nx(), nx())).collect();
    ints.sort();
    let mut rows = Vec::with_capacity(m);
    for _ in 0..m {
        let (u, c, adv, show, click) = (nx(), nx(), nx(), nx(), nx());
        // Прогнозов раньше показа у этой пары и у пар, меньших её.
        let k = ints.partition_point(|&(iu, ic, t, _)| (iu, ic, t) < (u, c, show));
        if k > 0 && (ints[k - 1].0, ints[k - 1].1) == (u, c) {
            let (_, _, t, ctr) = ints[k - 1];
            rows.push((ctr, u, c, t, adv, show, click));
        }
    }
    rows.sort();
    // Строка ответа — 7 чисел u64, каждое до 20 цифр и разделитель.
    let mut out = String::with_capacity(21 * (7 * rows.len() + 1));
    writeln!(out, "{}", rows.len()).unwrap();
    for (ctr, u, c, t, adv, show, click) in rows {
        writeln!(out, "{} {} {} {} {} {} {}", u, c, t, ctr, adv, show, click).unwrap();
    }
    print!("{}", out);
}
