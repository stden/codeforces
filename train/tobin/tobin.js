// Идея: BigInt(s).toString(2) даёт запись числа в двоичной системе без ведущих нулей, для 0 — "0".
// Number точен только до 2^53, а в тестах есть 2^63, поэтому BigInt. Время O(T * log N).
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0);
const t = Number(nums[0]);
console.log(nums.slice(1, t + 1).map(s => BigInt(s).toString(2)).join('\n'));
