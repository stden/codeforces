use std::fmt::Write;
use std::io::{self, Read};

// Перенос C++-решения на Rust. Обход в глубину сделан явным стеком, потому что глубина дерева до 10^6.
// cnt — номер строки из S в порядке обхода (dfn), h — минимум по предкам величины f - dfn + [u в S].
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();

    let n: usize = it.next().unwrap().parse().unwrap();
    let mut ch = vec![[0usize; 26]; n + 1];
    for i in 1..=n {
        let x: usize = it.next().unwrap().parse().unwrap();
        let c = (it.next().unwrap().as_bytes()[0] - b'a') as usize;
        ch[x][c] = i;
    }

    let m: usize = it.next().unwrap().parse().unwrap();
    // a[x] — номер запроса для строки x (0, если x не в S).
    let mut a = vec![0usize; n + 1];
    for i in 1..=m {
        let x: usize = it.next().unwrap().parse().unwrap();
        a[x] = i;
    }

    let mut f = vec![0i64; n + 1];
    let mut ans = vec![0i64; m + 1];
    let mut cnt: i64 = 0;
    let mut st: Vec<(usize, i64)> = Vec::with_capacity(n + 1); // каждая вершина попадает в стек один раз
    st.push((0, 0));
    while let Some((u, h_in)) = st.pop() {
        let in_s = (a[u] > 0) as i64;
        cnt += in_s;
        let d = cnt;
        if in_s == 1 {
            f[u] = f[u].min(h_in + d);
            ans[a[u]] = f[u];
        }
        let h = h_in.min(f[u] - d + in_s);
        // Дети кладём в обратном порядке, чтобы первой обрабатывалась буква 'a' (порядок лексикографический).
        for c in (0..26).rev() {
            let v = ch[u][c];
            if v != 0 {
                f[v] = f[u] + 1;
                st.push((v, h));
            }
        }
    }

    let mut out = String::with_capacity(8 * m); // ответ <= n <= 10^6: до 7 цифр и пробел
    for i in 1..=m {
        if i > 1 {
            out.push(' ');
        }
        write!(out, "{}", ans[i]).unwrap();
    }
    println!("{}", out);
}
