use std::fmt::Write;
use std::io::{self, Read};

// Как в r.py: мосты режут граф на компоненты рёберной двусвязности, в каждой мультимножества b и e
// совпадают. Компонента-цикл допускает только повороты (e по циклу — подстрока b + b). Иначе
// доступна любая чётная перестановка, а при чётном цикле или повторе типа — любая.
// Обход в глубину на явном стеке, покрытие рёбер дерева обратными рёбрами: 0 — мост,
// 2 и больше — есть чётный цикл. O(n log n + m).
// Все массивы выделяются сразу нужного размера, граф — плоский (CSR).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let mut nx = || it.next().unwrap();
    let (n, m) = (nx(), nx());
    let (mut b, mut e) = (vec![0; n], vec![0; n]);
    for v in 0..n {
        b[v] = nx();
        e[v] = nx();
    }
    let ed: Vec<(usize, usize)> = (0..m).map(|_| (nx() - 1, nx() - 1)).collect();
    // Соседи v — adj[off[v]..off[v + 1]] в порядке рёбер: off[v] сначала конец списка v,
    // при заполнении с конца он сдвигается к началу.
    let mut off = vec![0usize; n + 1];
    for &(x, y) in &ed {
        off[x] += 1;
        off[y] += 1;
    }
    for v in 1..n + 1 {
        off[v] += off[v - 1];
    }
    let mut adj = vec![0usize; 2 * m];
    for &(x, y) in ed.iter().rev() {
        off[x] -= 1;
        adj[off[x]] = y;
        off[y] -= 1;
        adj[off[y]] = x;
    }

    const NO: usize = usize::MAX;
    let (mut par, mut dep, mut cov, mut vis) =
        (vec![NO; n], vec![0; n], vec![0i64; n], vec![false; n]);
    // В стек кладём не больше n + 2m раз: по разу на корень и на каждое направление ребра.
    let (mut order, mut st) = (Vec::with_capacity(n), Vec::with_capacity(n + 2 * m));
    for s in 0..n {
        st.push(s);
        while let Some(v) = st.pop() {
            if vis[v] {
                continue;
            }
            vis[v] = true;
            order.push(v);
            if par[v] != NO {
                dep[v] = dep[par[v]] + 1;
            }
            for &w in &adj[off[v]..off[v + 1]] {
                if !vis[w] {
                    par[w] = v;
                    st.push(w);
                }
            }
        }
    }

    let mut back = Vec::with_capacity(m);
    for &(x, y) in &ed {
        if par[x] != y && par[y] != x {
            let (u, a) = if dep[x] < dep[y] { (y, x) } else { (x, y) };
            back.push((u, a));
            cov[u] += 1;
            cov[a] -= 1;
        }
    }
    for &v in order.iter().rev() {
        if par[v] != NO {
            let c = cov[v];
            cov[par[v]] += c;
        }
    }

    let (mut comp, mut k) = (vec![0; n], 0);
    for &v in &order {
        if par[v] != NO && cov[v] > 0 {
            comp[v] = comp[par[v]];
        } else {
            comp[v] = k;
            k += 1;
        }
    }

    let (mut cnt, mut cyc) = (vec![0; k], vec![(0, 0); k]);
    let (mut ev, mut dup, mut sg) = (vec![false; k], vec![false; k], vec![false; k]);
    for v in 0..n {
        if cov[v] >= 2 {
            ev[comp[v]] = true;
        }
    }
    for &(u, a) in &back {
        let c = comp[u];
        cnt[c] += 1;
        cyc[c] = (u, a);
        if (dep[u] - dep[a]) % 2 == 1 {
            ev[c] = true;
        }
    }

    let kb: Vec<usize> = (0..n).map(|v| comp[v] << 20 | b[v]).collect();
    let ke: Vec<usize> = (0..n).map(|v| comp[v] << 20 | e[v]).collect();
    let (mut ob, mut oe): (Vec<usize>, Vec<usize>) = ((0..n).collect(), (0..n).collect());
    ob.sort_unstable_by_key(|&v| kb[v]);
    oe.sort_unstable_by_key(|&v| ke[v]);
    let mut ok = (0..n).all(|i| kb[ob[i]] == ke[oe[i]]);
    for i in 1..n {
        if kb[ob[i]] == kb[ob[i - 1]] {
            dup[comp[ob[i]]] = true;
        }
    }

    // to[v] — откуда приходит животное в v; чётность перестановки по компонентам.
    let (mut to, mut seen) = (vec![0; n], vec![false; n]);
    for i in 0..n {
        to[oe[i]] = ob[i];
    }
    for s in 0..n {
        if seen[s] {
            continue;
        }
        seen[s] = true;
        let mut v = to[s];
        while v != s {
            seen[v] = true;
            sg[comp[s]] ^= true;
            v = to[v];
        }
    }

    // Буферы на все компоненты-циклы: путь по циклу и типы на нём строкой ",x,y,…," (тип до 10^6 —
    // не больше 8 байт на вершину, b по циклу пишем дважды).
    let mut p = Vec::with_capacity(n);
    let (mut tb, mut te) = (
        String::with_capacity(16 * n + 1),
        String::with_capacity(8 * n + 1),
    );
    for c in 0..k {
        if !ok {
            break;
        }
        if cnt[c] >= 2 {
            ok = ev[c] || dup[c] || !sg[c];
        } else if cnt[c] == 1 {
            let (u, a) = cyc[c];
            p.clear();
            p.push(u);
            while p[p.len() - 1] != a {
                let x = par[p[p.len() - 1]];
                p.push(x);
            }
            let f = |t: &mut String, w: &[usize], r: usize| {
                t.clear();
                for _ in 0..r {
                    for &v in &p {
                        write!(t, ",{}", w[v]).unwrap();
                    }
                }
                t.push(',');
            };
            f(&mut tb, &b, 2);
            f(&mut te, &e, 1);
            ok = tb.contains(te.as_str());
        }
    }
    println!("{}", if ok { "possible" } else { "impossible" });
}
