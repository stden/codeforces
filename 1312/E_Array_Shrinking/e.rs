use std::io::{self, Read};

fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<usize>().unwrap());
    let n = it.next().unwrap();
    let a: Vec<usize> = (0..n).map(|_| it.next().unwrap()).collect();

    // f[l][r] — значение, в которое сворачивается отрезок a[l..=r] (0 — не сворачивается).
    let mut f = vec![vec![0usize; n]; n];
    for i in 0..n {
        f[i][i] = a[i];
    }
    for len in 2..=n {
        for l in 0..=n - len {
            let r = l + len - 1;
            for m in l..r {
                if f[l][m] > 0 && f[l][m] == f[m + 1][r] {
                    f[l][r] = f[l][m] + 1;
                    break;
                }
            }
        }
    }

    // dp[i] — минимальная длина префикса из i элементов.
    let mut dp = vec![0usize; n + 1];
    for i in 1..=n {
        dp[i] = dp[i - 1] + 1;
        for j in 0..i {
            if f[j][i - 1] > 0 {
                dp[i] = dp[i].min(dp[j] + 1);
            }
        }
    }
    println!("{}", dp[n]);
}
