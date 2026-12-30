use std::io::{self, Read};

// Как в y.py: DRY не меняет первую и последнюю буквы и набор букв, поэтому ответ — одна буква,
// «ab» или «aba», и он всегда достижим (aa → a, затем abab → ab). O(n).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let b = s.trim().as_bytes();
    let (first, last) = (b[0], b[b.len() - 1]);
    let ans = if b.iter().all(|&c| c == first) {
        vec![first]
    } else if first != last {
        vec![first, last]
    } else {
        vec![first, b'0' + b'1' - first, first]
    };
    println!("{}", String::from_utf8(ans).unwrap());
}
