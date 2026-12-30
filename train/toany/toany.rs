// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл loop с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — i64.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
// Ответ выделяем сразу: K пар, на число до 63 цифр (основание 2) и перевод строки.
// Цифры пишем прямо в ответ от младшей и затем разворачиваем этот кусок на месте.
use std::io;

const DIG: &[u8] = b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

fn main() {
    let text = io::read_to_string(io::stdin()).unwrap();
    let k = text.split_ascii_whitespace().count() / 2;
    let mut nums = text
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let mut ans = Vec::with_capacity(64 * k);
    while let Some(mut n) = nums.next() {
        let b = nums.next().unwrap();
        let beg = ans.len();
        loop {
            ans.push(DIG[(n % b) as usize]);
            n /= b;
            if n == 0 {
                break;
            }
        }
        ans[beg..].reverse();
        ans.push(b'\n');
    }
    print!("{}", String::from_utf8(ans).unwrap());
}
