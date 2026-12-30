use std::fmt::Write;
use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let mut nx = || it.next().unwrap();

    let n: usize = nx().parse().unwrap();
    let mut ch = vec![0u32; (n + 1) * 26];
    for i in 1..=n {
        let x: usize = nx().parse().unwrap();
        let c = (nx().as_bytes()[0] - b'a') as usize;
        ch[x * 26 + c] = i as u32;
    }
    let m: usize = nx().parse().unwrap();
    let mut a = vec![0usize; n + 1];
    for i in 1..=m {
        a[nx().parse::<usize>().unwrap()] = i;
    }

    let (mut f, mut h) = (vec![0i64; n + 1], vec![0i64; n + 1]);
    let mut ans = vec![0i64; m + 1];
    let (mut cnt, mut st) = (0i64, Vec::with_capacity(n + 1));
    st.push(0usize);
    while let Some(u) = st.pop() {
        let s = (a[u] > 0) as i64;
        cnt += s;
        if s == 1 {
            f[u] = f[u].min(h[u] + cnt);
            ans[a[u]] = f[u];
        }
        let g = f[u] - cnt + s;
        for c in (0..26).rev() {
            let v = ch[u * 26 + c] as usize;
            if v != 0 {
                f[v] = f[u] + 1;
                h[v] = h[u].min(g);
                st.push(v);
            }
        }
    }
    let mut out = String::with_capacity(8 * m); // ответ <= n <= 10^6: до 7 цифр и пробел
    for (i, x) in ans[1..].iter().enumerate() {
        if i > 0 {
            out.push(' ');
        }
        write!(out, "{}", x).unwrap();
    }
    println!("{}", out);
}
