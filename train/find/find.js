// Идея: кладём числа последовательности в хеш-множество Set. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0).map(Number);
const n = nums[0];
const s = new Set(nums.slice(2, 2 + n));
console.log(nums.slice(2 + n).map(x => s.has(x) ? 'YES' : 'NO').join('\n'));
