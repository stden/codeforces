// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
use std::fs;

fn main() {
    let s = fs::read_to_string("polygon.in").unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|t| t.parse::<i64>().unwrap());
    let n = it.next().unwrap() as usize;
    let (mut x, mut y) = (vec![0; n], vec![0; n]);
    for i in 0..n {
        x[i] = it.next().unwrap();
        y[i] = it.next().unwrap();
    }
    let (mut left, mut right) = (false, false);
    for i in 0..n {
        let (j, k) = ((i + 1) % n, (i + 2) % n);
        // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
        let cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
        if cr > 0 {
            left = true;
        }
        if cr < 0 {
            right = true;
        }
    }
    fs::write("polygon.out", if left && right { "NO\n" } else { "YES\n" }).unwrap();
}
