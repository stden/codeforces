use std::io;

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (i64), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let v: Vec<i64> = s
        .split_ascii_whitespace()
        .map(|x| (x.parse::<f64>().unwrap() * 1000.0).round() as i64)
        .collect();
    let (a, b, c) = (v[0], v[1], v[2]);
    let d = b * b - 4 * a * c;
    if a == 0 && b == 0 {
        println!("{}", if c == 0 { -1 } else { 0 });
    } else if a == 0 {
        println!("1 {:.10}", -c as f64 / b as f64);
    } else if d < 0 {
        println!("0");
    } else if d == 0 {
        println!("1 {:.10}", -b as f64 / (2 * a) as f64);
    } else {
        let x1 = (-b as f64 - (d as f64).sqrt()) / (2 * a) as f64;
        let x2 = (-b as f64 + (d as f64).sqrt()) / (2 * a) as f64;
        println!("2 {:.10} {:.10}", x1.min(x2), x1.max(x2));
    }
}
