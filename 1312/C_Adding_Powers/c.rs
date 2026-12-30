use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut nums = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<u64>().unwrap());

    let t = nums.next().unwrap();
    let mut out = String::with_capacity(4 * t as usize); // на набор «YES\n» или «NO\n»
    for _ in 0..t {
        let n = nums.next().unwrap();
        let k = nums.next().unwrap();

        // В каждом разряде base-k сумма цифр по всем a_j должна быть не больше 1.
        // 10^16 < 2^54, поэтому 64 разряда хватает. Числа a_j разбираем сразу, без массива.
        let mut sum = [0u64; 64];
        for _ in 0..n {
            let mut x = nums.next().unwrap();
            let mut pos = 0;
            while x > 0 {
                sum[pos] += x % k;
                x /= k;
                pos += 1;
            }
        }

        let ok = sum.iter().all(|&s| s <= 1);
        out.push_str(if ok { "YES\n" } else { "NO\n" });
    }
    print!("{}", out);
}
