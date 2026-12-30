use std::io::{self, Read, Write};

// Фронтир на Rust — тот же алгоритм, что v2.py. Принято на Codeforces за 1342 мс.
// 1. Большее число — сначала более длинное. Поэтому все токены короче d
//    (d — K-я по возрастанию длина) удаляются обязательно, а оставшиеся r удалений
//    выбираются только среди токенов длины ровно d («кандидатов»).
// 2. Тогда длина ответа одинакова у всех вариантов, и нужен лексикографический максимум.
//    Ответ строим по одному символу. Храним состояния, которые дают уже выведенный
//    префикс, и на каждом шаге оставляем только те, что выводят максимальный символ.
// Состояние с j удалениями — (токен, сколько его символов уже выведено).
// На каждое j хватает одного состояния: все j удалённых токенов имеют длину d, поэтому
// после t выведенных символов состояние стоит в позиции t + d·j склеенной строки.
// Время O(L·r) и память O(N + L), L ≤ 10^6 — длина ответа; локально до 0.26 с
// (sol.md, «Замеры»). Итоговое решение — b.rs.

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut it = input.split_ascii_whitespace();
    let n: usize = it.next().unwrap().parse().unwrap();
    let k: usize = it.next().unwrap().parse().unwrap();
    let toks: Vec<&[u8]> = (0..n).map(|_| it.next().unwrap().as_bytes()).collect();

    // Шаг 1: обязательные удаления.
    let mut lens: Vec<usize> = toks.iter().map(|x| x.len()).collect();
    lens.sort_unstable();
    let d = lens[k - 1];
    let r = k - toks.iter().filter(|x| x.len() < d).count();
    let seq: Vec<&[u8]> = toks.into_iter().filter(|x| x.len() >= d).collect(); // в буфере toks
    let m = seq.len();
    let out_len = seq.iter().map(|x| x.len()).sum::<usize>() - r * d;

    // left[i] — сколько кандидатов среди токенов с индексом >= i.
    let mut left = vec![0usize; m + 1];
    for i in (0..m).rev() {
        left[i] = left[i + 1] + (seq[i].len() == d) as usize;
    }

    // Символ, который выводит состояние st с j удалениями, если это допустимо:
    // токен i остаётся, и после него ещё хватает кандидатов на недостающие удаления.
    let emit = |j: usize, st: Option<(usize, usize)>| -> Option<u8> {
        let (i, c) = st?;
        (i < m && r - j <= left[i + 1]).then(|| seq[i][c])
    };

    // Шаг 2: фронтир. state[j] — состояние с j удалениями или None.
    let mut state: Vec<Option<(usize, usize)>> = vec![None; r + 1];
    state[0] = Some((0, 0));
    let mut out = Vec::with_capacity(out_len + 1);
    for _ in 0..out_len {
        // Кандидата в начале токена можно удалить: из состояния j получаем состояние j + 1.
        for j in 0..r {
            if let Some((i, 0)) = state[j] {
                if i < m && seq[i].len() == d && state[j + 1].is_none() {
                    state[j + 1] = Some((i + 1, 0));
                }
            }
        }
        let best = (0..=r).filter_map(|j| emit(j, state[j])).max().unwrap();
        out.push(best);
        // Оставляем состояния, которые выводят best, и сдвигаем их на символ вперёд.
        for j in 0..=r {
            state[j] = match (emit(j, state[j]), state[j]) {
                (Some(ch), Some((i, c))) if ch == best => Some(if c + 1 < seq[i].len() {
                    (i, c + 1)
                } else {
                    (i + 1, 0)
                }),
                _ => None,
            };
        }
    }
    out.push(b'\n');
    io::stdout().write_all(&out).unwrap();
}
