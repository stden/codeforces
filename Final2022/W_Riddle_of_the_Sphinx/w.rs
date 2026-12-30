use std::io::{self, BufRead, Write};

// Как в w.py: вопросы 1 0 0, 0 1 0, 0 0 1, 1 1 1, 1 2 3 — любые три из них линейно независимы (код
// с расстоянием 3), поэтому тройка ног, согласная хотя бы с четырьмя ответами, единственна и верна.
// Кандидаты: (x, y, z) из первых трёх ответов и три тройки, где одна нога найдена из d = x + y + z.
// Печатаем первого кандидата, совпавшего хотя бы с четырьмя ответами.
fn main() {
    let q = [[1i64, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1], [1, 2, 3]];
    let stdin = io::stdin();
    let mut lines = stdin.lock().lines();
    let mut out = io::stdout();
    let mut r = [0i64; 5];
    for i in 0..5 {
        writeln!(out, "{} {} {}", q[i][0], q[i][1], q[i][2]).unwrap();
        out.flush().unwrap();
        r[i] = lines.next().unwrap().unwrap().trim().parse().unwrap();
    }
    let (x, y, z, d) = (r[0], r[1], r[2], r[3]);
    let cands = [
        [x, y, z],
        [d - y - z, y, z],
        [x, d - x - z, z],
        [x, y, d - x - y],
    ];
    for v in cands.iter() {
        let ok = (0..5)
            .filter(|&i| q[i][0] * v[0] + q[i][1] * v[1] + q[i][2] * v[2] == r[i])
            .count();
        if ok >= 4 {
            writeln!(out, "{} {} {}", v[0], v[1], v[2]).unwrap();
            out.flush().unwrap();
            return;
        }
    }
}
