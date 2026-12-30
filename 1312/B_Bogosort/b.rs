use std::fmt::Write;
use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i32>().unwrap());
    let t = it.next().unwrap();
    // Буфер массива общий для всех наборов (n <= 100). Ответ — те же числа, что во входе,
    // поэтому он не длиннее входа.
    let mut a = Vec::with_capacity(100);
    let mut out = String::with_capacity(s.len());
    for _ in 0..t {
        let n = it.next().unwrap() as usize;
        a.clear();
        a.extend((0..n).map(|_| it.next().unwrap()));
        // Сортируем по убыванию: тогда при i < j всегда a_i >= a_j, и условие выполнено.
        a.sort_by(|x, y| y.cmp(x));
        for (i, x) in a.iter().enumerate() {
            if i > 0 {
                out.push(' ');
            }
            write!(out, "{}", x).unwrap();
        }
        out.push('\n');
    }
    print!("{}", out);
}
