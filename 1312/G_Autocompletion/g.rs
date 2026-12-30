use std::fmt::Write;
use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let n: usize = it.next().unwrap().parse().unwrap();

    let mut par = vec![0usize; n + 1];
    let mut ch = vec![0u8; n + 1];
    // Дети v — kids[off[v]..off[v + 1]]: off[v] сначала конец списка v, при заполнении с конца
    // он сдвигается к началу.
    let mut off = vec![0usize; n + 2];
    for i in 1..=n {
        let p: usize = it.next().unwrap().parse().unwrap();
        par[i] = p;
        ch[i] = it.next().unwrap().as_bytes()[0];
        off[p] += 1;
    }
    for v in 1..n + 2 {
        off[v] += off[v - 1];
    }
    let mut kids = vec![0usize; n];
    for i in (1..=n).rev() {
        off[par[i]] -= 1;
        kids[off[par[i]]] = i;
    }
    let k: usize = it.next().unwrap().parse().unwrap();
    let a: Vec<usize> = (0..k)
        .map(|_| it.next().unwrap().parse().unwrap())
        .collect();

    let mut in_s = vec![false; n + 1];
    for &x in &a {
        in_s[x] = true;
    }
    for v in 0..=n {
        kids[off[v]..off[v + 1]].sort_by_key(|&c| ch[c]);
    }

    // f[v] — минимум секунд, чтобы получить строку v; pm[v] — минимум по предкам u величины f[u] - C(u) + [u in S].
    const INF: i64 = i64::MAX / 4;
    let mut f = vec![0i64; n + 1];
    let mut pm = vec![INF; n + 1];
    let mut cnt: i64 = 0;
    let mut stack: Vec<usize> = Vec::with_capacity(n); // каждая вершина попадает в стек один раз
    for &c in kids[off[0]..off[1]].iter().rev() {
        pm[c] = 0;
        stack.push(c);
    }
    while let Some(v) = stack.pop() {
        let p = par[v];
        let g = if in_s[v] {
            cnt += 1;
            f[v] = (f[p] + 1).min(pm[v] + cnt);
            f[v] - cnt + 1
        } else {
            f[v] = f[p] + 1;
            f[v] - cnt
        };
        for &c in kids[off[v]..off[v + 1]].iter().rev() {
            pm[c] = pm[v].min(g);
            stack.push(c);
        }
    }

    let mut out = String::with_capacity(8 * k); // f[x] <= n <= 10^6: до 7 цифр и пробел
    for (i, &x) in a.iter().enumerate() {
        if i > 0 {
            out.push(' ');
        }
        write!(out, "{}", f[x]).unwrap();
    }
    println!("{}", out);
}
