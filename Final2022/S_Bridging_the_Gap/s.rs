use std::io::{self, Read};

// Как в s.py: обратно всегда идёт один человек. Рейс туда, кроме последнего, везёт c − h самых
// медленных из оставшихся и h быстрейших помощников (их возвращения стоят p[h]), долг возвращений
// меняется на 1 − h. Остаток долга e гасят пакеты из s быстрейших (s − 1 возвращений за
// t[s−1] + p[s]), g[e] — рюкзак по пакетам. Последний рейс везёт всех оставшихся (≤ c).
// Динамика слоями по числу рейсов K: cur[e] — минимум при долге e, перевезено K(c − 1) + e,
// долг от 0 до n / c. Время O(n² / c), память O(n).
// Все массивы выделяются сразу нужного размера; слои динамики — два буфера, меняются местами.
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let (n, c) = (it.next().unwrap() as usize, it.next().unwrap() as usize);
    let mut t = vec![0i64; n];
    for x in &mut t {
        *x = it.next().unwrap();
    }
    t.sort_unstable();
    let mut p = vec![0i64; n + 1];
    for i in 0..n {
        p[i + 1] = p[i] + t[i];
    }
    const INF: i64 = i64::MAX / 4;
    let dm = n / c;
    let mut g = vec![0i64; dm + 1];
    for k in 1..dm + 1 {
        g[k] = (2..c + 1)
            .map(|s| g[k.saturating_sub(s - 1)] + t[s - 1] + p[s])
            .min()
            .unwrap();
    }
    // Слой — первые len мест буфера на dm + 1.
    let (mut cur, mut nxt) = (vec![INF; dm + 1], vec![INF; dm + 1]);
    cur[0] = 0;
    let (mut len, mut o, mut best) = (1, 0, INF);
    loop {
        let nl = (len + 1).min(dm + 1);
        nxt[..nl].fill(INF);
        let mut moved = false;
        for (e, &x) in cur[..len].iter().enumerate() {
            if x == INF {
                continue;
            }
            let r = n - o - e; // осталось перевезти
            if r >= 1 && r <= c {
                best = best.min(x + t[r - 1] + g[e]); // последний рейс
            }
            if r >= c {
                for h in 0..c.min(e + 2) {
                    let (e2, y) = (e + 1 - h, x + t[r - 1] + p[h]);
                    if e2 < nl && y < nxt[e2] {
                        nxt[e2] = y;
                        moved = true;
                    }
                }
            }
        }
        if !moved {
            break;
        }
        std::mem::swap(&mut cur, &mut nxt);
        len = nl;
        o += c - 1;
    }
    println!("{}", best);
}
