// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0".
// n до 10^18 больше 2^53, поэтому BigInt. Пары «n b» читаем до конца ввода.
// Время O(K * log N), K — количество строк.
const DIG = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const t = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0);
const ans = [];
for (let i = 0; i + 1 < t.length; i += 2) {
    let n = BigInt(t[i]);
    const b = BigInt(t[i + 1]);
    let s = '';
    do {
        s = DIG[Number(n % b)] + s;
        n /= b;
    } while (n > 0n);
    ans.push(s);
}
console.log(ans.join('\n'));
