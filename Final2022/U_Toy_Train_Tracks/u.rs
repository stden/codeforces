use std::io::{self, Read};

// Как в u.py: поворотов чётное число и длина чётна, лишние детали отбрасываем; a = s / 2,
// h = c / 2 − 2. При a ≥ 1 — S^a L (RL)^j S^u L S^(a−u) L (RL)^(j+u) L (j = h / 2, u = h % 2),
// без прямых — «ромб» (L RL L (RL)^q)² при c ≥ 12, иначе LLLL. O(s + c).
// Ответ собирается в одну строку, выделенную сразу на s + c + 1 символов.
fn main() {
    let mut inp = String::new();
    io::stdin().read_to_string(&mut inp).unwrap();
    let v: Vec<usize> = inp.split_whitespace().map(|x| x.parse().unwrap()).collect();
    let (a, h) = (v[0] / 2, v[1] / 2 - 2);
    let mut ans = String::with_capacity(v[0] + v[1] + 1);
    // Дописывает к ответу куски (t, k) — k копий t.
    let mut put = |parts: &[(&str, usize)]| {
        for &(t, k) in parts {
            for _ in 0..k {
                ans.push_str(t);
            }
        }
    };
    if a == 0 && h >= 4 {
        let q = h / 2 - 1;
        put(&[("LRLL", 1), ("RL", q), ("LRLL", 1), ("RL", q)]);
    } else if a == 0 {
        put(&[("LLLL", 1)]);
    } else {
        let (j, u) = (h / 2, h % 2);
        put(&[
            ("S", a),
            ("L", 1),
            ("RL", j),
            ("S", u),
            ("L", 1),
            ("S", a - u),
            ("L", 1),
            ("RL", j + u),
            ("L", 1),
        ]);
    }
    ans.push('\n');
    print!("{}", ans);
}
