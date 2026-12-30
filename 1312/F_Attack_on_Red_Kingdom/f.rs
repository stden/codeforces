use std::fmt::Write;
use std::io::{self, Read};

const LIM: usize = 600;

// g[a][s] — число Гранди замка с a защитниками и последней атакой типа s.
// Для больших a значения периодичны: g[a] = g[s0 + (a - s0) % p].
struct Table {
    g: Vec<[usize; 4]>,
    s0: usize,
    p: usize,
}

// Пересчитывает tb для x, y, z на месте: таблица одна на все наборы, g[0] всегда нули.
fn table(tb: &mut Table, x: usize, y: usize, z: usize) {
    let d = [0, x, y, z];
    let g = &mut tb.g;
    for a in 1..=LIM {
        for s in 0..4 {
            let mut opts = [usize::MAX; 3]; // usize::MAX — атаки этого типа нет
            for t in 1..=3 {
                if t == s && t != 1 {
                    continue;
                }
                opts[t - 1] = g[a.saturating_sub(d[t])][t];
            }
            let mut m = 0;
            while opts.contains(&m) {
                m += 1;
            }
            g[a][s] = m;
        }
    }

    let mut p = 1;
    while !(LIM / 2..=LIM - p).all(|a| g[a] == g[a + p]) {
        p += 1;
    }
    let mut s0 = LIM / 2;
    while s0 > 0 && g[s0 - 1] == g[s0 - 1 + p] {
        s0 -= 1;
    }
    tb.s0 = s0;
    tb.p = p;
}

fn grundy(t: &Table, v: u64, s: usize) -> usize {
    let mut idx = v;
    if idx > LIM as u64 {
        let s0 = t.s0 as u64;
        idx = s0 + (v - s0) % t.p as u64;
    }
    t.g[idx as usize][s]
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<u64>().unwrap());
    let mut nx = || it.next().unwrap();

    let t = nx() as usize;
    // Буферы на все наборы: таблица Гранди и массив a (n <= 3·10^5).
    let mut tb = Table {
        g: vec![[0usize; 4]; LIM + 1],
        s0: 0,
        p: 0,
    };
    let mut a = Vec::with_capacity(300_000);
    let mut out = String::with_capacity(7 * t); // ответ <= 3n <= 9·10^5: до 6 цифр и перевод строки
    for _ in 0..t {
        let n = nx() as usize;
        let (x, y, z) = (nx() as usize, nx() as usize, nx() as usize);
        a.clear();
        a.extend((0..n).map(|_| nx()));

        table(&mut tb, x, y, z);
        let mut xr = 0;
        for &q in &a {
            xr ^= grundy(&tb, q, 0);
        }

        // Ход Белого выигрывает, если после него XOR чисел Гранди равен 0.
        let mut cnt = 0;
        for &q in &a {
            if q == 0 {
                continue;
            }
            let target = xr ^ grundy(&tb, q, 0);
            for (ty, dv) in [(1, x), (2, y), (3, z)] {
                if grundy(&tb, q.saturating_sub(dv as u64), ty) == target {
                    cnt += 1;
                }
            }
        }
        writeln!(out, "{}", cnt).unwrap();
    }
    print!("{}", out);
}
