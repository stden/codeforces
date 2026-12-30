use std::io::{self, Read};

const M: u64 = 998244353;

fn pw(mut b: u64, mut e: u64) -> u64 {
    let mut r = 1;
    while e > 0 {
        if e & 1 == 1 {
            r = r * b % M;
        }
        b = b * b % M;
        e >>= 1;
    }
    r
}

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let v: Vec<u64> = s.split_whitespace().map(|x| x.parse().unwrap()).collect();
    let (n, m) = (v[0], v[1]);
    if n < 3 {
        println!("0");
        return;
    }
    // C(m, n-1) через произведение и обратные к факториалам.
    let c = (0..n - 1).fold(1, |acc, i| acc * (m - i) % M * pw(i + 1, M - 2) % M);
    println!("{}", c * (n - 2) % M * pw(2, n - 3) % M);
}
