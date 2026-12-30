// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let n = it.next().unwrap();
    let m = 1 << n;
    let c: Vec<usize> = (0..m).map(|_| it.next().unwrap()).collect();
    let mut f = vec![0; m];
    f[0] = c[0];
    for v in 1..m {
        f[v] = c[v]
            + (0..n)
                .filter(|&j| (v & (1 << j)) != 0)
                .map(|j| f[v ^ (1 << j)])
                .max()
                .unwrap();
    }
    println!("{}", f[m - 1]);
}
