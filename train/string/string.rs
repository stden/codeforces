// Идея: read_line читает строку целиком вместе с пробелами и переводом строки; отрезаем
// только перевод строки ("\n" или "\r\n"; trim отрезал бы и пробелы в конце, а в ответе
// они ведущие) и берём символы от последнего к первому.
// Время O(n), память O(n), n — длина строки. Строку ответа выделяем сразу длиной n.
use std::io;

fn main() {
    let mut s = String::new();
    io::stdin().read_line(&mut s).unwrap();
    let s = s.trim_end_matches(['\r', '\n']);
    let mut ans = String::with_capacity(s.len());
    ans.extend(s.chars().rev());
    println!("{}", ans);
}
