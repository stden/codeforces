// Сортируем встроенной сортировкой sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sort короче и быстрее.
// Без функции сравнения sort сравнивает числа как строки ("10" < "9"), поэтому (x, y) => x - y.
const nums = require('fs').readFileSync(0, 'utf8').split(/\s+/).filter(x => x.length > 0).map(Number);
const n = nums[0];
const a = nums.slice(1, 1 + n).sort((x, y) => x - y);
console.log(a.join(' '));
