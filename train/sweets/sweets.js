// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (BigInt). Время O(k) умножений.
const [n, m] = require('fs').readFileSync(0, 'utf8').trim().split(/\s+/).map(Number);
let ans = 1n;
for (let i = 0; i < Math.min(n, m); i++) ans *= BigInt(n - i);
console.log(ans.toString());
