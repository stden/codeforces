// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
use std::io;

fn main() {
    let table = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ];
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut nums = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i32>().unwrap());
    let t = nums.next().unwrap();
    let mut ans = String::with_capacity(15 * t as usize); // до 14 символов и перевод строки на число
    for _ in 0..t {
        let mut n = nums.next().unwrap();
        for &(v, r) in &table {
            while n >= v {
                ans += r;
                n -= v;
            }
        }
        ans += "\n";
    }
    print!("{}", ans);
}
