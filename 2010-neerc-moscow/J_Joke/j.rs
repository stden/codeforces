use std::io::{self, Read};

// Как в j.py: ответ floor(x / y), но в точной арифметике. Число из записи «целая.дробная»
// превращаем в мантиссу и число знаков после точки: x = xm / 10^fx, y = ym / 10^fy,
// тогда x / y = xm·10^fy / (ym·10^fx) — делим целые u128. O(1).
fn parse(s: &str) -> (u128, u32) {
    let (a, b) = s.split_once('.').unwrap_or((s, ""));
    let digits = format!("{}{}", a, b);
    (digits.parse().unwrap(), b.len() as u32)
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let t: Vec<&str> = s.split_ascii_whitespace().collect();
    let ((xm, fx), (ym, fy)) = (parse(t[0]), parse(t[1]));
    println!("{}", xm * 10u128.pow(fy) / (ym * 10u128.pow(fx)));
}
