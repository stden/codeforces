use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashSet};
use std::io::{self, Read};

// Идея как в d.py: Дейкстра сразу от всех абонентов, src[v] — перекрёсток ближайшего,
// ответ — 3 * минимум dist[u] + w + dist[v] по рёбрам с src[u] != src[v]. O((K + L) log K).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let mut nx = || it.next().unwrap();
    let (n, k, l) = (nx(), nx(), nx());
    let pos: Vec<usize> = (0..n).map(|_| nx()).collect();
    if pos.iter().collect::<HashSet<_>>().len() < n {
        // Двое на одном перекрёстке встречаются сразу.
        println!("0");
        return;
    }
    let edges: Vec<(usize, usize, usize)> = (0..l).map(|_| (nx(), nx(), nx())).collect();
    // Соседи u — adj[off[u]..off[u + 1]] в порядке ввода: off[u] сначала конец списка u,
    // при заполнении с конца он сдвигается к началу.
    let mut off = vec![0usize; k + 2];
    for &(u, v, _) in &edges {
        off[u] += 1;
        off[v] += 1;
    }
    for u in 1..k + 2 {
        off[u] += off[u - 1];
    }
    let mut adj = vec![(0usize, 0usize); 2 * l];
    for &(u, v, w) in edges.iter().rev() {
        off[u] -= 1;
        adj[off[u]] = (v, w);
        off[v] -= 1;
        adj[off[v]] = (u, w);
    }

    let mut dist = vec![usize::MAX; k + 1];
    let mut src = vec![0; k + 1]; // 0 — перекрёсток недостижим
                                  // Вершина раскрывается один раз, поэтому каждое ребро улучшает dist не больше двух раз.
    let mut heap = BinaryHeap::with_capacity(n + 2 * l);
    for &p in &pos {
        dist[p] = 0;
        src[p] = p;
        heap.push(Reverse((0, p)));
    }
    while let Some(Reverse((d, u))) = heap.pop() {
        if d > dist[u] {
            continue;
        }
        for &(v, w) in &adj[off[u]..off[u + 1]] {
            if d + w < dist[v] {
                dist[v] = d + w;
                src[v] = src[u];
                heap.push(Reverse((d + w, v)));
            }
        }
    }
    // Оба конца такого ребра достижимы, поэтому usize::MAX в сумму не попадает.
    let ans = edges
        .iter()
        .filter(|&&(u, v, _)| src[u] != src[v])
        .map(|&(u, v, w)| dist[u] + w + dist[v])
        .min()
        .unwrap();
    println!("{}", 3 * ans);
}
