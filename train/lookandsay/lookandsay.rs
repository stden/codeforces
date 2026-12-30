use std::fmt::Write;
use std::io;
use std::mem;

// При N <= 30 член не длиннее 5162 цифр, а весь ответ — до 22 241 байта: буферы выделяем сразу.
const LEN: usize = 5162;
const OUT: usize = 22_241;

fn main() {
    let inp = io::read_to_string(io::stdin()).unwrap();
    let mut tok = inp.split_ascii_whitespace();
    let mut s = String::with_capacity(LEN);
    s.push_str(tok.next().unwrap());
    let n: usize = tok.next().unwrap().parse().unwrap();
    // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
    // и для каждой группы пишем её длину, затем саму цифру.
    // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
    // Сложность O(суммарной длины всех членов).
    let mut t = String::with_capacity(LEN); // следующий член; s и t меняем местами
    let mut out = String::with_capacity(OUT);
    out.push_str(&s);
    out.push('\n');
    for _ in 1..n {
        let b = s.as_bytes();
        t.clear();
        let mut i = 0;
        while i < b.len() {
            let mut j = i;
            while j < b.len() && b[j] == b[i] {
                j += 1;
            }
            write!(t, "{}{}", j - i, b[i] as char).unwrap(); // группа s[i..j-1]: длина и цифра
            i = j;
        }
        mem::swap(&mut s, &mut t);
        out.push_str(&s);
        out.push('\n');
    }
    print!("{}", out);
}
