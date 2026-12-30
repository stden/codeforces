use std::io::{self, Write};

// Как в k.py: цель = начальная клетка + известный сдвиг (dx, dy). Начальная клетка возможна, пока
// лежит в прямоугольнике [lo_x, hi_x] × [lo_y, hi_y] (её путь не выходил за поле) и не проверена.
// Перебираем начальные клетки по порядку и сканируем текущее место каждой возможной: ≤ N·M запросов.
fn main() {
    let inp = io::stdin();
    let mut out = io::stdout();
    // Одна строка-буфер на все строки ввода: перед каждым чтением ответа очищаем.
    let mut s = String::with_capacity(16);
    inp.read_line(&mut s).unwrap();
    let mut nm = s.split_whitespace().map(|x| x.parse::<i32>().unwrap());
    let (n, m) = (nm.next().unwrap(), nm.next().unwrap());
    let (mut dx, mut dy) = (0, 0);
    let (mut lo_x, mut hi_x, mut lo_y, mut hi_y) = (1, n, 1, m);
    for a in 1..=n {
        for b in 1..=m {
            if !(lo_x <= a && a <= hi_x && lo_y <= b && b <= hi_y) {
                continue;
            }
            writeln!(out, "{} {}", a + dx, b + dy).unwrap();
            out.flush().unwrap();
            s.clear();
            inp.read_line(&mut s).unwrap();
            match s.trim() {
                "U" => dx -= 1,
                "D" => dx += 1,
                "L" => dy -= 1,
                "R" => dy += 1,
                _ => return, // DETECTED
            }
            lo_x = lo_x.max(1 - dx);
            hi_x = hi_x.min(n - dx);
            lo_y = lo_y.max(1 - dy);
            hi_y = hi_y.min(m - dy);
        }
    }
}
