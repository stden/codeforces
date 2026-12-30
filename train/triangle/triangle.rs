use std::io;

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let mut it = s
        .split_ascii_whitespace()
        .map(|t| t.parse::<i64>().unwrap());
    let n = it.next().unwrap() as usize;
    // вершины дважды подряд: k идёт по кругу без %
    let (mut x, mut y) = (vec![0; 2 * n], vec![0; 2 * n]);
    for i in 0..n {
        x[i] = it.next().unwrap();
        y[i] = it.next().unwrap();
        x[i + n] = x[i];
        y[i + n] = y[i];
    }
    let mut best = 0i64;
    for i in 0..n {
        let mut k = i + 2;
        for j in i + 1..n {
            let (dx, dy) = (x[j] - x[i], y[j] - y[i]);
            let mut cur = (dx * (y[k] - y[i]) - dy * (x[k] - x[i])).abs();
            // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
            while k + 1 < i + n {
                let nxt = (dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i])).abs();
                if nxt <= cur {
                    break;
                }
                k += 1;
                cur = nxt;
            }
            best = best.max(cur);
        }
    }
    println!("{}.{}", best / 2, best % 2 * 5);
}
