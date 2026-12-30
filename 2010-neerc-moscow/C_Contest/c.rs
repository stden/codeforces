use std::io::{self, Read};

// Перебираем число команд t от 1, пока каждый процент x не получится как round(100*s/t).
// round(100*s/t) = x  <=>  (2x-1)*t <= 200*s < (2x+1)*t.
// t = 100 подходит всегда (s = x), поэтому O(100 * N).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let v: Vec<i64> = s
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    let p = &v[1..=v[0] as usize];
    // Наибольшее s с 200*s < (2x+1)*t, и проверка левой границы.
    let ok = |t: i64, x: i64| 200 * (((2 * x + 1) * t - 1) / 200) >= (2 * x - 1) * t;
    let mut t = 1;
    while !p.iter().all(|&x| ok(t, x)) {
        t += 1;
    }
    println!("{}", t);
}
