use std::io;

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut nums = s
        .split_ascii_whitespace()
        .map(|x| x.parse::<i64>().unwrap());
    let t = nums.next().unwrap();
    let mut out = String::with_capacity(4 * t as usize); // на набор «YES\n» или «NO\n»
    for _ in 0..t {
        let (n, m) = (nums.next().unwrap(), nums.next().unwrap());
        // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
        out.push_str(if n % m == 0 { "YES\n" } else { "NO\n" });
    }
    print!("{}", out);
}
