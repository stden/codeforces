use std::io::{self, Read};

// Как в p.py: кнопка j нажимается x_j ∈ {0, 1, 2} раз; лампа, которой нужно d нажатий, с кнопками
// u, v — ребро x_u + x_v ≡ d, с одной кнопкой u — петля x_u + x_u ≡ 2d, без кнопок — должна быть
// красной. В каждой компоненте пробуем x корня = 0, 1, 2, обходом в ширину находим остальные
// и берём наименьшую сумму без противоречий. O(l + b).
// Все массивы выделяются сразу нужного размера, граф кнопок — плоский (CSR).
const INF: u64 = 1 << 60;

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace();
    let l: usize = it.next().unwrap().parse().unwrap();
    let b: usize = it.next().unwrap().parse().unwrap();
    let col = it.next().unwrap().as_bytes();
    let mut nx = || it.next().unwrap().parse::<usize>().unwrap();
    // Кнопки лампы i — own[i][..k[i]], их не больше двух.
    let (mut own, mut k) = (vec![[0usize; 2]; l], vec![0usize; l]);
    for j in 0..b {
        for _ in 0..nx() {
            let i = nx() - 1;
            own[i][k[i]] = j;
            k[i] += 1;
        }
    }
    let (mut es, mut ans) = (Vec::with_capacity(l), 0);
    for (i, &c) in col.iter().enumerate() {
        let d = match c {
            b'R' => 0,
            b'G' => 2,
            _ => 1,
        };
        let [u, v] = own[i];
        match k[i] {
            2 => es.push((u, v, d)),
            1 => es.push((u, u, 2 * d)),
            _ if d > 0 => ans = INF,
            _ => {}
        }
    }
    // Соседи u — adj[off[u]..off[u + 1]]: off[u] сначала конец списка u, при заполнении с конца
    // он сдвигается к началу.
    let mut off = vec![0usize; b + 1];
    for &(u, v, _) in &es {
        off[u] += 1;
        off[v] += 1;
    }
    for u in 1..b + 1 {
        off[u] += off[u - 1];
    }
    let mut adj = vec![(0usize, 0i32); off[b]];
    for &(u, v, d) in es.iter().rev() {
        off[u] -= 1;
        adj[off[u]] = (v, d);
        off[v] -= 1;
        adj[off[v]] = (u, d);
    }
    // Обход компоненты кнопки r при x_r = t: сумма нажатий или INF; q — общий буфер очереди.
    let run = |x: &mut [i32], q: &mut [usize], r: usize, t: i32| -> u64 {
        x[r] = t;
        q[0] = r;
        let (mut h, mut len, mut ok) = (0, 1, true);
        while h < len {
            let u = q[h];
            h += 1;
            for &(v, d) in &adj[off[u]..off[u + 1]] {
                let w = (d - x[u]).rem_euclid(3);
                if x[v] < 0 {
                    x[v] = w;
                    q[len] = v;
                    len += 1;
                }
                ok &= x[v] == w;
            }
        }
        if ok {
            q[..len].iter().map(|&u| x[u] as u64).sum()
        } else {
            INF
        }
    };
    let (mut xs, mut q) = (vec![vec![-1; b]; 3], vec![0; b]);
    for r in 0..b {
        if xs[0][r] < 0 {
            let m = (0..3)
                .map(|t| run(&mut xs[t], &mut q, r, t as i32))
                .min()
                .unwrap();
            ans = (ans + m).min(INF);
        }
    }
    if ans < INF {
        println!("{}", ans)
    } else {
        println!("impossible")
    }
}
