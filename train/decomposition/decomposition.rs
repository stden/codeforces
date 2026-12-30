use std::fmt::Write;
use std::io;

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
// Ответ при N = 30 — 237 862 байта, при меньших N короче: строку ответа выделяем сразу.
const OUT: usize = 237_862;

// s — сколько осталось набрать, m — наибольшее разрешённое слагаемое, parts — слагаемые строки.
// Готовую строку «n = a1 + ... + ak» дописываем в out.
fn rec(n: usize, s: usize, m: usize, parts: &mut Vec<usize>, out: &mut String) {
    if s == 0 {
        write!(out, "{} = {}", n, parts[0]).unwrap();
        for x in &parts[1..] {
            write!(out, " + {}", x).unwrap();
        }
        out.push('\n');
        return;
    }
    for x in (1..=s.min(m)).rev() {
        parts.push(x);
        rec(n, s - x, x, parts, out);
        parts.pop();
    }
}

fn main() {
    let n: usize = io::read_to_string(io::stdin())
        .unwrap()
        .trim()
        .parse()
        .unwrap();
    let mut out = String::with_capacity(OUT);
    rec(n, n, n, &mut Vec::with_capacity(n), &mut out);
    print!("{}", out);
}
