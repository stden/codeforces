use std::io::{self, Read, Write};

// Итоговое решение: та же жадность, что в b.py. Подробно и с доказательством — sol.md,
// раздел «Быстрое решение: жадность».
// 1. Большее число — сначала более длинное. Поэтому все токены короче d (d — K-я по возрастанию
//    длина) удаляются обязательно, а оставшиеся r удалений выбираются только среди токенов
//    длины ровно d («кандидатов»).
// 2. Длина ответа теперь одна и та же, нужен лексикографический максимум. Удалить кандидата p
//    из текущей строки t выгодно, если t[p..] < t[p + d..]. Жадность: r раз удаляем первого
//    выгодного кандидата, а если выгодных нет — последнего.
// 3. Кандидатов просматриваем слева направо, оставленных кладём в стек kept. Выгодные кандидаты
//    в стеке — всегда его верхушка, и удаление любого из них даёт одну и ту же строку,
//    поэтому достаточно проверять вершину.
// Время O(L + N log L + r²·(d + log L)), память O(L), L ≤ 10^6 — длина s;
// на худших тестах около 0.01 с.

// Вставляет p в отсортированный gaps, как insort в Python. В gaps не больше 100 чисел.
fn insort(gaps: &mut Vec<usize>, p: usize) {
    let i = gaps.partition_point(|&g| g <= p);
    gaps.insert(i, p);
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut it = input.split_ascii_whitespace();
    let n: usize = it.next().unwrap().parse().unwrap();
    let k: usize = it.next().unwrap().parse().unwrap();
    let toks: Vec<&[u8]> = (0..n).map(|_| it.next().unwrap().as_bytes()).collect();

    let mut lens: Vec<usize> = toks.iter().map(|x| x.len()).collect();
    lens.sort_unstable();
    let d = lens[k - 1];
    let r = k - toks.iter().filter(|x| x.len() < d).count();
    let seq: Vec<&[u8]> = toks.into_iter().filter(|x| x.len() >= d).collect(); // в буфере toks
    let s = seq.concat();
    let mut starts = Vec::with_capacity(seq.len()); // начала кандидатов в s
    let mut pos = 0;
    for x in &seq {
        if x.len() == d {
            starts.push(pos);
        }
        pos += x.len();
    }
    // Позиции, где s[y] != s[y + d].
    let mut mm = Vec::with_capacity(s.len() - d);
    mm.extend((0..s.len() - d).filter(|&y| s[y] != s[y + d]));
    let mut gaps = Vec::with_capacity(r); // начала удалённых кандидатов, по возрастанию
    let mut kept = Vec::with_capacity(starts.len()); // стек оставленных кандидатов

    // Выгодно ли удалить кандидата p из текущей строки t (s без блоков из gaps):
    // первое несовпадение t[x] != t[x + d] при x >= p должно идти вверх.
    // Позиции p и x — в s, а t[x + d] — символ, который стоит в t на d правее x.
    let better = |gaps: &[usize], p: usize| -> bool {
        let mut lo = p; // отсюда ищем несовпадение
        let mut gi = gaps.partition_point(|&g| g <= p); // первый удалённый блок правее p
        loop {
            // Начало этого блока или «за концом».
            let g = gaps.get(gi).copied().unwrap_or(s.len() + d);
            let i = mm.partition_point(|&y| y < lo);
            // Левее g - d сдвиг на d блоков не задевает.
            if i < mm.len() && mm[i] < g - d {
                let y = mm[i];
                return s[y] < s[y + d];
            }
            if gi == gaps.len() {
                return false; // несовпадений нет: t[p + d..] — начало t[p..]
            }
            // Окно перед блоком: сдвиг перепрыгивает блоки.
            for x in lo.max(g - d)..g {
                let mut q = x + d;
                let mut j = gi;
                while j < gaps.len() && gaps[j] <= q {
                    q += d;
                    j += 1;
                }
                if q >= s.len() {
                    return false;
                }
                if s[x] != s[q] {
                    return s[x] < s[q];
                }
            }
            lo = g + d; // блок [g, g + d) удалён, ищем дальше за ним
            gi += 1;
        }
    };

    // Пока удалений не хватает и вершину стека выгодно удалить — удаляем её.
    let pop_better = |gaps: &mut Vec<usize>, kept: &mut Vec<usize>| {
        while gaps.len() < r && kept.last().is_some_and(|&p| better(gaps, p)) {
            insort(gaps, kept.pop().unwrap());
        }
    };

    for &p in &starts {
        kept.push(p);
        pop_better(&mut gaps, &mut kept);
    }
    while gaps.len() < r {
        // Выгодных удалений нет — удаляем последнего кандидата.
        insort(&mut gaps, kept.pop().unwrap());
        pop_better(&mut gaps, &mut kept);
    }

    let mut ans = Vec::with_capacity(s.len() - r * d + 1);
    let mut prev = 0;
    for &g in &gaps {
        ans.extend_from_slice(&s[prev..g]);
        prev = g + d;
    }
    ans.extend_from_slice(&s[prev..]);
    ans.push(b'\n');
    io::stdout().write_all(&ans).unwrap();
}
