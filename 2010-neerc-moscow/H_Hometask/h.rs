use std::io;

fn main() {
    let mut s = String::new();
    io::stdin().read_line(&mut s).unwrap();
    let n: u64 = s.trim().parse().unwrap();
    // N! делится на N^2 <=> (N-1)! делится на N: нет для простых N (теорема Вильсона) и для N = 4.
    let prime = n > 1 && (2u64..).take_while(|&d| d * d <= n).all(|d| n % d != 0);
    println!("{}", if prime || n == 4 { "NO" } else { "YES" });
}
