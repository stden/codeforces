// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
use std::fmt::Write;
use std::io;

fn main() {
    let n: usize = io::read_to_string(io::stdin())
        .unwrap()
        .trim()
        .parse()
        .unwrap();
    let mut s = vec![true; n + 1];
    s[0] = false;
    s[1] = false;
    let mut i = 2;
    while i * i <= n {
        if s[i] {
            for j in (i * i..=n).step_by(i) {
                s[j] = false;
            }
        }
        i += 1;
    }
    // Простые до 10^7 — не больше 7 цифр, с пробелом 8 байт: ответ выделяем сразу по их числу.
    let cnt = s.iter().filter(|&&p| p).count();
    let mut ans = String::with_capacity(8 * cnt);
    for k in (2..=n).filter(|&k| s[k]) {
        write!(ans, "{} ", k).unwrap();
    }
    ans.pop(); // лишний пробел в конце
    println!("{}", ans);
}
