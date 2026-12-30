// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
const fs = require('fs');
const nums = fs.readFileSync('sort.in', 'utf8').split(/\s+/).filter(t => t.length > 0).map(Number);
const n = nums[0];
const cnt = new Array(1001).fill(0);
for (let i = 1; i <= n; i++) cnt[nums[i]]++;
const ans = [];
for (let v = 1; v <= 1000; v++) {
    for (let k = 0; k < cnt[v]; k++) ans.push(v);
}
fs.writeFileSync('sort.out', ans.join(' ') + '\n');
