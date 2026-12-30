use std::io::{self, Read};

// Как в f.py: часть, начатая в неделю s следующего года, стоит len · (52 − V), где
// V = (отпуск текущего года в неделях ≥ s) + (недели следующего года до неё). Каждую часть
// выгодно начать как можно раньше, поэтому перебираем 8 разбиений 4 недель на части. O(1).
fn main() {
    let mut s = String::new();
    io::stdin().read_to_string(&mut s).unwrap();
    let cur: Vec<i32> = s
        .split_ascii_whitespace()
        .map(|x| x.parse().unwrap())
        .collect();
    let parts: [&[i32]; 8] = [
        &[4],
        &[3, 1],
        &[1, 3],
        &[2, 2],
        &[2, 1, 1],
        &[1, 2, 1],
        &[1, 1, 2],
        &[1, 1, 1, 1],
    ];
    let mut best = (i32::MAX, vec![]);
    for lens in parts.iter() {
        let (mut cost, mut st, mut done, mut weeks) = (0, 1, 0, vec![]);
        for &ln in lens.iter() {
            let v = cur.iter().filter(|&&w| w >= st).count() as i32 + done;
            cost += ln * (52 - v);
            weeks.extend(st..st + ln);
            done += ln;
            st += ln + 1;
        }
        if cost < best.0 {
            best = (cost, weeks);
        }
    }
    let ans: Vec<String> = best.1.iter().map(|w| w.to_string()).collect();
    println!("{}", ans.join(" "));
}
