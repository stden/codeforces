use std::io::{self, Read};

// Как в z.py. Начало — AA…A, мультимножество — свёртка n распределений δ_0 + δ_v над Z_3^k.
// N(x) — число рычагов ±x: проекция на Z_3 по u даёт max − min = 2^(n − m(u)), m(u) — число рычагов
// с u·v ≠ 0; T(x) = Σ m(u) по u·x = 0: N(0) = n − T(0) / w, N(x) = (T(0) − 3·T(x)) / w, w = 2·3^(k−1).
// Знаки: разворот f рычагов класса x сдвигает мультимножество на −f·x; ищем сдвиг s, при котором
// мультимножество от рычагов «+x» плюс s совпадает с данным, и развороты с суммой −s. O(9^k · k).
// Все массивы выделяются сразу нужного размера.
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let mut num = || it.next().unwrap();
    let n: u32 = num().parse().unwrap();
    let k: usize = num().parse().unwrap();
    let t: usize = num().parse().unwrap();
    let kk = 3usize.pow(k as u32);
    // dg[x * k + j] — j-я цифра x в троичной записи.
    let mut dg = vec![0usize; kk * k];
    for x in 0..kk {
        let mut y = x;
        for j in 0..k {
            dg[x * k + j] = y % 3;
            y /= 3;
        }
    }
    let mut cnt = vec![0u64; kk];
    for _ in 0..t {
        let x = num().bytes().rev().fold(0, |a, c| {
            a * 3 + b"AEI".iter().position(|&y| y == c).unwrap()
        });
        cnt[x] = num().parse().unwrap();
    }
    // add[x * kk + y] = x + y и neg[x] = −x в Z_3^k.
    let mut add = vec![0usize; kk * kk];
    let mut neg = vec![0usize; kk];
    for x in 0..kk {
        for j in (0..k).rev() {
            neg[x] = neg[x] * 3 + (3 - dg[x * k + j]) % 3;
        }
        for y in 0..kk {
            for j in (0..k).rev() {
                add[x * kk + y] = add[x * kk + y] * 3 + (dg[x * k + j] + dg[y * k + j]) % 3;
            }
        }
    }
    let dot = |u: usize, x: usize| (0..k).map(|j| dg[u * k + j] * dg[x * k + j]).sum::<usize>() % 3;
    let mut m = vec![0u32; kk];
    for u in 0..kk {
        let mut p = [0u64; 3];
        for x in 0..kk {
            p[dot(u, x)] += cnt[x];
        }
        let diff = p.iter().max().unwrap() - p.iter().min().unwrap();
        m[u] = n + 1 - (64 - diff.leading_zeros());
    }
    let tt = |x: usize| {
        (0..kk)
            .filter(|&u| dot(u, x) == 0)
            .map(|u| m[u])
            .sum::<u32>()
    };
    let w = 2 * 3u32.pow(k as u32 - 1);
    let t0 = tt(0);
    // Классы ±x: представитель (первая ненулевая цифра «+») и число рычагов.
    let mut cls = Vec::with_capacity(kk);
    cls.push((0, n - t0 / w));
    for x in 1..kk {
        if dg[x * k + (0..k).position(|j| dg[x * k + j] != 0).unwrap()] == 1 {
            cls.push((x, (t0 - 3 * tt(x)) / w));
        }
    }
    // Мультимножество от рычагов «+x»: свёртка в двух буферах без новых выделений.
    let (mut mm, mut nx) = (vec![0u64; kk], vec![0u64; kk]);
    mm[0] = 1;
    for &(x, c) in &cls {
        for _ in 0..c {
            for y in 0..kk {
                nx[y] = mm[y] + mm[add[y * kk + neg[x]]];
            }
            std::mem::swap(&mut mm, &mut nx);
        }
    }
    // Достижимые суммы разворотов: для суммы храним, откуда пришли (сумма, класс, сколько развернули).
    let none = usize::MAX;
    let (mut from, mut by, mut fl) = (vec![none; kk], vec![0usize; kk], vec![0u32; kk]);
    let mut order = Vec::with_capacity(kk);
    from[0] = 0;
    order.push(0);
    for (ci, &(x, c)) in cls.iter().enumerate() {
        for oi in 0..order.len() {
            let mut to = order[oi];
            for f in 1..=c.min(2) {
                to = add[to * kk + x];
                if from[to] == none {
                    from[to] = order[oi];
                    by[to] = ci;
                    fl[to] = f;
                    order.push(to);
                }
            }
        }
    }
    let sh = (0..kk)
        .find(|&sh| from[neg[sh]] != none && (0..kk).all(|y| mm[y] == cnt[add[y * kk + sh]]))
        .unwrap();
    let mut flip = vec![0u32; cls.len()];
    let mut st = neg[sh];
    while st != 0 {
        flip[by[st]] = fl[st];
        st = from[st];
    }
    let mut out = String::with_capacity(n as usize * (k + 1));
    for (ci, &(x, c)) in cls.iter().enumerate() {
        for i in 0..c {
            let sym = if i < flip[ci] { b"0-+" } else { b"0+-" };
            for j in 0..k {
                out.push(sym[dg[x * k + j]] as char);
            }
            out.push('\n');
        }
    }
    print!("{}", out);
}
