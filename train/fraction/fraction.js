// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
const n = Number(require('fs').readFileSync(0, 'utf8').trim());
let r = 0;
while ((r + 1) * (r + 1) <= n) r++;
if (r * r === n) {
    console.log(`[${r}]`);
} else {
    let m = 0, d = 1, a = r;
    const per = [];
    while (a !== 2 * r) {
        m = d * a - m;
        d = Math.floor((n - m * m) / d);
        a = Math.floor((r + m) / d);
        per.push(a);
    }
    console.log(`[${r};(${per.join(',')})]`);
}
