// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Number точен только до 2^53 (около 9 * 10^15), поэтому BigInt.
let [a, b] = require('fs').readFileSync(0, 'utf8').trim().split(/\s+/).map(BigInt);
while (b > 0n) {
    [a, b] = [b, a % b];
}
console.log(String(a));
